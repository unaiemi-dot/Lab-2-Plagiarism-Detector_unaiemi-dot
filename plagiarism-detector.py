import string
import os

STOP_WORDS = {'a', 'an', 'the', 'is', 'in', 'of', 'and', 'to', 'for', 'with', 'on', 'at', 'by'}

def process_text(text):
    """Process raw text: lowercase, remove punctuation, filter stop words"""
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    return [word for word in words if word not in STOP_WORDS]

def search_word(word, essay1_words, essay2_words):
    """Count word occurrences in both essays"""
    count1 = essay1_words.count(word.lower())
    count2 = essay2_words.count(word.lower())
    return count1, count2

def get_common_words(essay1_words, essay2_words):
    """Find words common to both essays"""
    return set(essay1_words) & set(essay2_words)

def calculate_similarity(essay1_words, essay2_words):
    """Calculate Jaccard similarity between two essays"""
    set1, set2 = set(essay1_words), set(essay2_words)
    intersection = set1 & set2
    union = set1 | set2
    return (len(intersection) / len(union)) * 100 if union else 0

def main():
    try:
        with open('essays/essay1.txt', 'r') as f:
            essay1_clean = process_text(f.read())
        with open('essays/essay2.txt', 'r') as f:
            essay2_clean = process_text(f.read())
    except FileNotFoundError:
        print("Error: Essay files not found. Ensure essays/ directory exists with essay1.txt and essay2.txt")
        return

    search_term = input("Enter a word to search: ").strip()
    if search_term:
        count1, count2 = search_word(search_term, essay1_clean, essay2_clean)
        print(f"'{search_term}' appears {count1} times in essay1 and {count2} times in essay2")

    common_words = get_common_words(essay1_clean, essay2_clean)
    similarity = calculate_similarity(essay1_clean, essay2_clean)

    print(f"\nCommon words ({len(common_words)}): {sorted(common_words)}")
    print(f"Similarity: {similarity:.2f}%")
    print("Similarity likely" if similarity >= 50 else "Similarity unlikely")

    if input("\nSave report? (y/n): ").lower() == 'y':
        os.makedirs('reports', exist_ok=True)
        with open('reports/similarity_report.txt', 'w') as f:
            f.write("Common Words Report\n")
            f.write("===================\n")
            f.write('\n'.join(sorted(common_words)))
        print("Report saved to reports/similarity_report.txt")

if __name__ == "__main__":
    main()
import requests
from bs4 import BeautifulSoup

def scrape_headlines():
    url = "https://www.bbc.com/news"
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
    }

    try:
        response = requests.get(url, headers=headers)

        # Check request status
        if response.status_code != 200:
            print("Failed to fetch page. Status Code:", response.status_code)
            return

        soup = BeautifulSoup(response.text, "html.parser")

        # Finding headlines (BBC uses <h2> for major headlines)
        headlines = soup.find_all("h2")

        cleaned_headlines = []

        for h in headlines:
            text = h.get_text(strip=True)
            if text and len(text) > 10:   # small filter to remove ads
                cleaned_headlines.append(text)

        # Save to text file
        with open("headlines.txt", "w", encoding="utf-8") as f:
            for h in cleaned_headlines:
                f.write(h + "\n")

        print("Scraping completed! Headlines saved to headlines.txt")

    except Exception as e:
        print("Error occurred:", e)


if __name__ == "__main__":
    scrape_headlines()

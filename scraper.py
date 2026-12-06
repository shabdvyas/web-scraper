"""Web Scraper — by Shabd Vyas. Needs: pip install requests beautifulsoup4"""
import sys

def scrape(url):
    try:
        import requests
        from bs4 import BeautifulSoup
    except ImportError:
        print("Install first: pip install requests beautifulsoup4"); return
    soup = BeautifulSoup(requests.get(url, timeout=10).text, "html.parser")
    print("Title:", soup.title.string if soup.title else "No title")
    print("\nHeadings:")
    for h in soup.find_all(["h1", "h2"])[:10]:
        print(" -", h.get_text(strip=True))
    print("\nLinks:")
    for a in soup.find_all("a", href=True)[:10]:
        print(" -", a["href"])

if __name__ == "__main__":
    scrape(sys.argv[1] if len(sys.argv) > 1 else "https://example.com")

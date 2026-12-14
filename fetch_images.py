import urllib.request
import re
import os

urls = [
    "https://www.instagram.com/p/DgpVWlFE_PU/",
    "https://www.instagram.com/p/DJPwjA8TeVe/",
    "https://www.instagram.com/p/DH3r3UtTNmh/",
    "https://www.instagram.com/p/DHnH3PeTiMW/",
    "https://www.instagram.com/p/DZkIXliDzZK/",
    "https://www.instagram.com/p/Dbk38cXj4tu/"
]

headers = {
    'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36'
}

for i, url in enumerate(urls, 1):
    try:
        print(f"Fetching {url}...")
        req = urllib.request.Request(url, headers=headers)
        with urllib.request.urlopen(req, timeout=10) as response:
            html = response.read().decode('utf-8')
            # Look for og:image meta tag
            match = re.search(r'<meta[^>]*property="og:image"[^>]*content="([^"]+)"', html)
            if not match:
                match = re.search(r'<meta[^>]*content="([^"]+)"[^>]*property="og:image"', html)

            if match:
                img_url = match.group(1).replace("&amp;", "&")
                print(f"Found image URL: {img_url}")
                img_req = urllib.request.Request(img_url, headers=headers)
                with urllib.request.urlopen(img_req, timeout=10) as img_res:
                    img_data = img_res.read()
                    dest = f"/Users/rosharma/Documents/AntiGravity/website/assets/posts/p{i}.jpg"
                    with open(dest, 'wb') as f:
                        f.write(img_data)
                    print(f"Saved to {dest}")
            else:
                print("og:image meta tag not found!")
    except Exception as e:
        print(f"Error: {e}")

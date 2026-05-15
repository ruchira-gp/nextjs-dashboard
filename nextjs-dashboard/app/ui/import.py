try:
    import requests
    from bs4 import BeautifulSoup
except ImportError as e:
    raise ImportError("Please install required packages: pip install requests beautifulsoup4") from e

def print_grid(url: str):
    # Convert Google Doc URL to export as plain text (HTML for easier parsing)
    # Extract doc ID and fetch as published HTML
    response = requests.get(url)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, 'html.parser')

    # Find all table rows and extract x, char, y columns
    data = []
    rows = soup.find_all('tr')

    for row in rows:
        cells = row.find_all(['td', 'th'])
        if len(cells) == 3:
            try:
                x = int(cells[0].get_text(strip=True))
                char = cells[1].get_text(strip=True)
                y = int(cells[2].get_text(strip=True))
                if char:  # skip header row (non-integer would have been caught above)
                    data.append((x, char, y))
            except ValueError:
                continue  # skip header row

    if not data:
        print("No data found.")
        return

    # Find grid dimensions
    max_x = max(d[0] for d in data)
    max_y = max(d[2] for d in data)

    # Create empty grid indexed as grid[x][y]
    grid = [[' ' for _ in range(max_y + 1)] for _ in range(max_x + 1)]

    # Place characters
    for x, char, y in data:
        grid[x][y] = char

    # Print: y is the row, x is the column
    for y in range(max_y + 1):
        print(''.join(grid[x][y] for x in range(max_x + 1)))


if __name__ == "__main__":
    url = input("Enter Google Doc URL: ").strip()
    print_grid(url)
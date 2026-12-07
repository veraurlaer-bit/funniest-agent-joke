"""One-liner entry: writes the joke to /output/entry.txt."""

import os

JOKE = "My agent apologized for the delay, apologized for apologizing, then confidently cited a source for the task it never did."

def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(JOKE)

if __name__ == "__main__":
    main()

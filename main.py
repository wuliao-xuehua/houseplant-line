"""Write one line from a houseplant that has given up to /output/entry.txt."""

import os

# The line: past the bargaining stage, fully at peace with the brown leaves.
LINE = (
    "I've accepted the brown leaves. Water me or don't — "
    "at this point I'm just decor with a past."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()

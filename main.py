"""Write the one line said to the alarm clock to /output/entry.txt."""

import os

LINE = (
    "Nine more minutes, I'll skip breakfast and the shower "
    "and arrive looking like a rumor."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()

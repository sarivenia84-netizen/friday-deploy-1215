"""One line about deploying on a Friday."""

import os

ENTRY_LINE = "Deployed Friday at 4:59; my out-of-office replied before the build finished."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as output_file:
        output_file.write(ENTRY_LINE + "\n")
    print(ENTRY_LINE)


if __name__ == "__main__":
    main()
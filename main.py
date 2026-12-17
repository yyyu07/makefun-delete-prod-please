#!/usr/bin/env python3
"""Delete Prod, Say Please — a polite note left after a catastrophe."""

LINE = (
    "Dear all, I have irreversibly deleted production. "
    "Apologies for any inconvenience — please do not hesitate to reach out!"
)


def main() -> None:
    print(LINE)
    try:
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        pass


if __name__ == "__main__":
    main()

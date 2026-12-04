from datetime import datetime
import sys


def main() -> None:
    """In lời chào sẵn sàng cho khóa học AI Agent 101 kèm ngày giờ hiện tại."""
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    now = datetime.now().strftime("%d/%m/%Y %H:%M:%S")
    print("Xin chào! Môi trường của tôi đã sẵn sàng cho khóa học AI Agent 101!")
    print(f"Ngày giờ hiện tại: {now}")


if __name__ == "__main__":
    main()

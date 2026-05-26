user_name = ""
video_title = ""
describe = ""
List_of_hashtags = []
while True:
    try:
        choice = int(input("""
        =============================================
        |       HỆ THỐNG QUẢN LÝ NỘI DUNG TIKTOK    |
        =============================================
        |1. Nhập và phân tích thông tin vieo        |
        |2. Chuẩn hóa tên tài khoản                 |
        |3. Kiểm tra tính hợp lệ của hashtag        |
        |4. Tìm kiếm và thay thế từ khóa trong mô tả|
        |5. Thoát chương trình                      |
        =============================================
        > Mời bạn chọn chức năng (1-5): 
    """))
    except:
        print("Bạn cần nhập số, mời bạn nhập lại!")
        continue
    match choice:
        case 1:
            while True:
                user_name = input("Tên tài khoản người đăng video: ").strip()
                if user_name == "":
                    print("Tên tài khoản không được rỗng")
                    continue
                else:
                    break
            video_title = input("Nhập tiêu đề video: ").strip()
            while True:
                describe = input("Mô tả video: ").strip()
                if describe == "":
                    print("mô tả video không được rỗng")
                    continue
                else:
                    break
            List_of_hashtags = input(" Nhập danh sách hashtag, cách nhau bởi dấu phẩy: ").strip().split(",")
            print(f"Tên tài khoản sau khi loại bỏ khoảng trắng đầu và cuối:{user_name}")
            print(f"Tiêu đề sau khi loại bỏ khoảng trắng đầu và cuối, viết hoa chữ cái đầu mỗi từ: {video_title.title()}")
            print(f"Mô tả sau khi loại bỏ khoảng trắng đầu và cuối: {describe}")
            print(f"Độ dài mô tả video: {len(describe)}")
            print(f"Số lượng từ trong mô tả video: {len(describe.split())}")
            print(f"Danh sách hashtag sau khi chuẩn hóa khoảng trắng: {List_of_hashtags}")
            print(f"Số lượng hashtag: {len(List_of_hashtags)}")
            print(f"Mô tả video được chuyển toàn bộ sang chữ thường: {describe.lower()}")
            print(f"Mô tả video được chuyển toàn bộ sang chữ Hoa: {describe.upper()}")
        case 2:
            print(f"Tên tài khoản ban đầu: {user_name}")
            print(f"Tên tài khoản sau khi được chuẩn hoá: {"@" + user_name.strip().lower()}")
        case 3: 
            while True:
                hashtag = input("Nhập một hashtag: ").strip()
                if hashtag == "":
                    print("Hashtag không được rỗng")
                elif not hashtag.startswith("#"):
                    print("Hashtag phải bắt đầu bằng ký tự #")
                elif len(hashtag) < 2:
                    print("chưa đủ ký tự")
                elif not hashtag[1:].replace("_", "").isalnum():
                    print("Hashtag chỉ được chứa chữ cái, số hoặc dấu gạch dưới")
                else:
                    print("Hashtag hợp lệ")
                    List_of_hashtags.append(hashtag)
                    break
        case 4:
            search_input = input("Nhập từ khóa cần tìm kiếm trong mô tả: ")
            count = 0
            if search_input in describe:
                new_describe = input("Nhập từ thay thế: ")
                count = describe.count(search_input)
                describe = describe.replace(search_input,new_describe)
                print(f"Mô tả sau khi thay thế: {describe}")
                print(f"Số lần từ khóa xuất hiện: {count}")
            else:
                print("Không tìm thấy từ khóa trong mô tả")
        case 5: 
            print("Thoát chương trình")
            break
        case _:
            print("Không có lựa chọn hợp lệ")
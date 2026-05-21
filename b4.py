branch_count = int(input("Nhập số lượng chi nhánh: "))

# Duyệt từng chi nhánh
for branch_index in range(1, branch_count + 1):
    print(f"\nChi nhánh {branch_index}:")

    # Mỗi chi nhánh có 2 lớp
    for class_index in range(1, 3):

        # Kiểm tra dữ liệu hợp lệ
        while True:
            attendance = int(
                input(
                    f"Nhập số học viên đi học của lớp {class_index}: "
                )
            )

            # Edge case: số âm
            if attendance < 0:
                print("Số học viên không hợp lệ. Vui lòng nhập lại.")
            else:
                break

        # Edge case: lớp vắng toàn bộ
        if attendance == 0:
            print(
                f"Chi nhánh {branch_index} - "
                f"Lớp {class_index}: "
                "Lớp vắng toàn bộ. Bỏ qua kiểm tra trạng thái."
            )

        # Lớp ổn định
        elif attendance >= 20:
            print(
                f"Chi nhánh {branch_index} - "
                f"Lớp {class_index}: "
                "Lớp học ổn định"
            )

        # Lớp cần theo dõi
        else:
            print(
                f"Chi nhánh {branch_index} - "
                f"Lớp {class_index}: "
                "Lớp cần được nhắc nhở theo dõi"
            )
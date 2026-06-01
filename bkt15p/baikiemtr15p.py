
parking_lot = []

next_id = 1

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ BÃI XE =====")
    print("1. Thêm xe mới")
    print("2. Hiển thị danh sách xe")
    print("3. Tìm kiếm xe theo ID")
    print("4. Xóa xe khỏi bãi")
    print("5. Thoát")

    choice = input("Chọn chức năng: ")

    if choice == "1":
        while True:
            vehicle_type = input("Nhập loại xe: ").strip()
            if vehicle_type != "":
                break
            print("Loại xe không được để trống!")

        while True:
            owner = input("Nhập tên chủ xe: ").strip()
            if owner != "":
                break
            print("Tên chủ xe không được để trống!")

        vehicle = {
            "id": next_id,
            "type": vehicle_type,
            "owner": owner
        }

        parking_lot.append(vehicle)
        print(f"Đã thêm xe ID {next_id}")

        next_id += 1
    elif choice == "2":
        if len(parking_lot) == 0:
            print("Bãi xe hiện đang trống!")
        else:
            print("\n{:<5} {:<15} {:<20}".format("ID", "Loại xe", "Chủ xe"))
            print("-" * 40)

            for vehicle in parking_lot:
                print("{:<5} {:<15} {:<20}".format(
                    vehicle["id"],
                    vehicle["type"],
                    vehicle["owner"]
                ))
    elif choice == "3":
        search_id = int(input("Nhập ID cần tìm: "))

        found = False

        for vehicle in parking_lot:
            if vehicle["id"] == search_id:
                print("Thông tin xe:")
                print(vehicle)
                found = True
                break

        if not found:
            print(f"Không tìm thấy xe có ID {search_id}!")

    elif choice == "4":
        delete_id = int(input("Nhập ID cần xóa: "))

        found = False

        for vehicle in parking_lot:
            if vehicle["id"] == delete_id:
                parking_lot.remove(vehicle)
                print(f"Đã xóa xe ID {delete_id} thành công!")
                found = True
                break

        if not found:
            print("Không tìm thấy xe để xóa!")
    elif choice == "5":
        print("Tạm biệt!")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng chọn lại!")
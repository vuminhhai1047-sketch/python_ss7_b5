#  Phân tích và thiết kế giải pháp (Bắt buộc)
# Phân tích Input/Output: Xác định rõ dữ liệu đầu vào (kiểu dữ liệu), dữ liệu đầu ra mong đợi.
# Đề xuất giải pháp: Cách sử dụng các hàm, phương thức hợp lệ, kiểm tra dữ liệu hợp lệ và các bước thực hiện chương trình.
# Thiết kế thuật toán: Viết Pseudocode hoặc mô tả luồng chương trình.
# input nhập vào lựa chọn trong menu , và nhập số seri cuối của lô hàng , out put in ra thông báo khi sai , in ra báo cáo kiểm kê và sản phẩm được tra cứu , thêm một biến status để lưu lại trạng thái đơn hàng xem đã thỏa mãn hay chưa , tạo thêm 1 biến lưu lại các mặt hàng sai khi split()
# sử dụng while đee trực hiện cho nhập các lựa chọn trong menu , sử dụng các phương thức string method để chuânr hóa dữ liệu , dùng fo4r để duyệt qua từng sản loại hàng , sau đó cho sử dùnhj f string để in ra các nội dụng theo djng bảng , sử dùng câu điều kiện để ktra lỗi trong lô hành .


raw_batch = " LAP-VN-23-001 ; mou-us-24-012 ; KEY-vn-23-abc ; lap-JP-22-045 ; MOn-vn-24-099 " 

while True :
    choice = int(input("""
===== HỆ THỐNG GIẢI MÃ DỮ LIỆU KHO HÀNG =====
1. Hiển thị chuỗi mã vạch gốc
2. Giải mã, làm sạch và in báo cáo kiểm kê
3. Tra cứu nhanh theo đuôi Serial
4. Thoát chương trình
Nhập lựa chọn của bạn (1-4):
"""))
    match choice:
        case 1:
            print(raw_batch)
        case 2:
            new_raw_batch = raw_batch.split(";")
            count = 0
            print('-' * 70)
            print(f"| {'Mã SP' :<10} | {'Xuất Xứ' :<15} | {'Năm SX' :<10} | {'SERIAL':<10} | {'TRẠNG THÁI':<10} |")
            print('-' * 70)
            for batch in new_raw_batch:
                status = ""
                id = batch.split("-")[0].strip().upper()
                origin = batch.split("-")[1].strip().upper()
                export_year = int("20"+ batch.split("-")[2].strip())
                serial = batch.split("-")[3].strip()
                if serial.isdigit() == False:
                    status = "Reject"
                else:
                    status = "Pass"
                    count += 1
                print(f"| {id :<10} | {origin :<15} | { export_year:<10} | {serial:<10} | {status:<10} |")
            print(f"Đã giải mã {count} sản phẩm hợp lệ / Tổng số {len(new_raw_batch)} sản phẩm")
        case 3:
            new_raw_batch = raw_batch.split(";")
            search_serial = input("Nhập vào 2 số cuối serial cần tìm: ").strip()
            check_seri = False
            for batch in new_raw_batch:
                id = batch.split("-")[0].strip().upper()
                origin = batch.split("-")[1].strip().upper()
                export_year = int("20"+ batch.split("-")[2].strip())
                serial = batch.split("-")[3].strip()
                if search_serial in serial:
                    print(f"Mã SP : {id}")
                    print(f"Xuất xứ: {origin}")
                    print(f"Năm sản xuất : {export_year}")
                    print(f"Serial : {serial}")
                    check_seri = True
                    break
            if check_seri == False:
                print("Không tìm thấy đơn hàng.")
        case 4:
                print("Thoát chương trình.")
                break
        case _:
            print("Lựa chọn không hợp lệ . Vui lòng nhập lại")
print("—— PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ——")

# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    # Khởi tạo chiếc hộp đựng tổng tiền
    total_budget = 0

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VND): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("⇒ KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")

""" do biến total_budget được khai báo trong vòng lặp khi chạy vòng lặp thì giá trị được cộng
dồn sẽ mất sau mỗi lần lặp , giá trị đều bị reset về 0 

lỗi logic kinh điển : khởi tạo biến tích lũy trong vòng lặp khiến biến đều bị reset sau mỗi lần vòng lặp chạy 

 """

# sware code

print("—— PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ——")

 # Khởi tạo chiếc hộp đựng tổng tiền 
total_budget = 0
# Vòng lặp chạy 3 lần để nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)
    # Nhập mức lương
    salary = int(input(" Nhập mức lương (VND): "))

    # Thực hiện thao tác cộng dồn tiền vào chiếc hộp
    total_budget = total_budget + salary

# Sau khi nhập xong cả 3 người, in tổng tiền ra màn hình
print("⇒ KẾT QUẢ: TỔNG NGÂN SÁCH CẦN CHUẨN BỊ LÀ:", total_budget, "VND")
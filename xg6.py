import streamlit as st
import pandas as pd
import numpy as np
from collections import defaultdict
import random
import io

# 设置页面
st.set_page_config(page_title="盘点计划系统", page_icon="📊", layout="wide")

# 标题
st.title("📊 品牌盘点计划系统")
st.markdown("---")

# 模拟数据 - 班表数据
schedule_data = """
组别,工号,姓名,1月5日,1月6日,1月7日,1月8日,1月9日,1月10日,1月11日,1月12日,1月13日,1月14日,1月15日,1月16日,1月17日,1月18日,1月19日,1月20日,1月21日
第1组,1082,潘舜杰,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第1组,122004,郭世柔,A,A,A,休,B,A,A,A,休,休,B,B,A,A,休,休,B,B
第1组,123121,周海天,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第1组,1706,钟丽琴,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第2组,122726,林扬,B,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第2组,121189,林学伟,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第2组,123040,杨玉富,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第3组,2772,蓝亚程,B,B,B,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第3组,121630,黄耀晖,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第3组,3527,苏运礼,B,A,A,A,休,B,B,B,A,A,休,休,B,B,A,A,休,休
第4组,121196,董海浪,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第4组,120739,杨文立,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第4组,121211,陈荣弟,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第5组,121998,何泽坚,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第5组,120779,叶树鸿,B,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第5组,6790,沈维,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第6组,120405,陈余富,B,A,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第6组,123041,吴可,B,A,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第6组,1068,宋帮谋,B,B,B,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第7组,121435,朱华庆,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第7组,120453,李先行,A,A,休,休,B,A,A,A,休,休,B,B,A,A,休,休,B,B
第8组,1487,陈俊帆,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第8组,2636,文振国,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第8组,1637,王东,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第9组,122110,符盟思,B,A,A,A,休,B,B,B,A,A,休,休,B,B,A,A,休,休
第9组,120270,陈永核,B,A,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第9组,121339,黄强,B,B,A,A,休,B,B,B,A,A,休,休,B,B,A,A,休,休
第10组,120194,陈志良,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第10组,120124,钟祥浩,A,A,A,休,B,B,A,A,休,休,B,B,A,A,休,休,B,B
第11组,2781,陈道平,B,B,休,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第11组,5867,林师彬,B,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第11组,120701,何子好,休,B,B,B,A,A,休,休,B,B,A,A,休,休,B,B,A,A
第12组,3647,冼衍光,B,A,A,A,休,休,B,B,A,A,休,休,B,B,A,A,休,休
第12组,1011,蓝代,B,B,B,A,休,B,B,B,A,A,休,休,B,B,A,A,休,休
"""

# 模拟数据 - 品牌数据
brand_data = """
品牌名称,品牌代码,数量
Chanel香奈儿,030031,49050
CD 迪奥,030032,46200
Estee Lauder 雅诗兰黛,030025,45995
Lancome 兰蔻,030017,47559
YSL 圣罗兰,030037,42057
MAC 魅可,030185,28196
Cle de Peau Beaute 肌肤之钥,030155,22341
La Mer 海蓝之谜,030113,22639
Nars 纳斯,030215,22831
Giorgio Armani 乔治阿玛尼,030016,23096
Shiseido 资生堂,030085,16827
Clarins 娇韵诗,030052,16268
Tom Ford Beauty 汤姆福特,030205,17254
Bobbi Brown 芭比波朗,030149,12612
shu uemura 植村秀,030115,12563
Clinique 倩碧,030036,11613
Kiehl’s/科颜氏,030110,19106
L'occitane 欧舒丹,030058,18674
GIVENCHY 纪梵希,030021,13984
Guerlain 娇兰,030001,13954
HR/赫莲娜,030108,8129
Jo Malone 祖玛珑,030180,8354
Skin Ceuticals 修丽可,030224,8152
HERMES 爱马仕,030050,8319
AESOP伊索,030305,8700
SKII,030107,7222
Gucci 古驰,030056,7256
La Prairie 莱珀妮,030080,7020
FRESH 馥蕾诗,030188,6943
Whoo 后,030164,6362
L'oreal 欧莱雅,030041,7603
Make Up Forever玫珂菲,030211,6566
Laneige 兰芝,030092,5979
Biotherm 碧欧泉,030018,4974
Origins 悦木之源,030150,4728
A.H.C 爱和纯,030199,4823
Hourglass,030258,4887
DECORTE 黛珂,030156,4613
Sisley 希思黎,030112,4583
Aveda 艾梵达,030220,4424
PRADA 普拉达,030082,4137
Valentino 华伦天奴,030119,5119
KERASTASE 卡诗,030179,10090
"""

def extract_a_shift_workers():
    """从模拟数据中提取A班人员"""
    try:
        schedule_df = pd.read_csv(io.StringIO(schedule_data))
        a_shift_workers = defaultdict(list)
        date_columns = schedule_df.columns[3:]
        
        for _, row in schedule_df.iterrows():
            group = row['组别']
            if not isinstance(group, str) or not group.startswith('第'):
                continue
                
            for date_col in date_columns:
                shift = row[date_col]
                if shift == 'A':
                    a_shift_workers[date_col].append({
                        'name': row['姓名'],
                        'group': group,
                        'employee_id': row['工号']
                    })
        
        return a_shift_workers, date_columns
    except Exception as e:
        st.error(f"提取A班人员时出错: {e}")
        return defaultdict(list), []

def create_extraction_plan(a_shift_workers, date_columns):
    """创建人员提取计划"""
    try:
        target_dates = [col for col in date_columns if '1月5日' <= col <= '1月21日']
        extraction_count = defaultdict(int)
        last_extraction = {}
        extraction_plan = {}
        
        for date in target_dates:
            available_workers = a_shift_workers.get(date, [])
            group_workers = defaultdict(list)
            
            for worker in available_workers:
                group_workers[worker['group']].append(worker)
            
            selected_workers = []
            group_list = list(group_workers.keys())
            random.shuffle(group_list)
            
            for group in group_list:
                if len(selected_workers) >= 6:
                    break
                    
                workers_in_group = group_workers[group]
                random.shuffle(workers_in_group)
                
                count_from_group = 0
                for worker in workers_in_group:
                    if len(selected_workers) >= 6:
                        break
                        
                    name = worker['name']
                    can_extract = True
                    
                    if name in last_extraction:
                        last_date_index = target_dates.index(last_extraction[name])
                        current_date_index = target_dates.index(date)
                        if current_date_index - last_date_index == 1:
                            can_extract = False
                    
                    if can_extract and extraction_count[name] < 3:
                        selected_workers.append(worker)
                        count_from_group += 1
                        extraction_count[name] += 1
                        last_extraction[name] = date
                        
                        if count_from_group >= 2:
                            break
            
            extraction_plan[date] = selected_workers
        
        return extraction_plan, extraction_count
    except Exception as e:
        st.error(f"创建提取计划时出错: {e}")
        return {}, defaultdict(int)

def assign_brands(extraction_plan):
    """分配品牌给每个盘点日"""
    try:
        brand_df = pd.read_csv(io.StringIO(brand_data))
        brand_df = brand_df.sort_values('数量', ascending=False)
        
        brands = []
        for _, row in brand_df.iterrows():
            brands.append({
                '品牌名称': row['品牌名称'],
                '品牌代码': row['品牌代码'],
                '数量': int(row['数量'])
            })
        
        # 按数量分组
        high_brands = brands[:len(brands)//3]
        medium_brands = brands[len(brands)//3:2*len(brands)//3]
        low_brands = brands[2*len(brands)//3:]
        
        brand_assignment = {}
        days = list(extraction_plan.keys())
        
        for i, day in enumerate(days):
            assigned_brands = []
            
            # 从不同级别品牌中各取一部分
            high_idx = i * 2 % len(high_brands)
            medium_idx = i * 3 % len(medium_brands)
            low_idx = i * 2 % len(low_brands)
            
            assigned_brands.extend(high_brands[high_idx:high_idx+2])
            assigned_brands.extend(medium_brands[medium_idx:medium_idx+3])
            assigned_brands.extend(low_brands[low_idx:low_idx+2])
            
            brand_assignment[day] = assigned_brands
        
        return brand_assignment
    except Exception as e:
        st.error(f"分配品牌时出错: {e}")
        return {}

def main():
    """主函数"""
    st.sidebar.title("控制面板")
    
    if st.sidebar.button("生成盘点计划", type="primary"):
        with st.spinner("正在生成盘点计划..."):
            # 提取A班人员
            a_shift_workers, date_columns = extract_a_shift_workers()
            
            # 创建提取计划
            extraction_plan, extraction_count = create_extraction_plan(a_shift_workers, date_columns)
            
            # 分配品牌
            brand_assignment = assign_brands(extraction_plan)
            
            # 显示结果
            st.success("盘点计划生成完成！")
            
            # 显示统计信息
            col1, col2, col3 = st.columns(3)
            with col1:
                st.metric("总盘点天数", len(extraction_plan))
            with col2:
                st.metric("总分配品牌数", sum(len(brands) for brands in brand_assignment.values()))
            with col3:
                st.metric("参与人员数", len(extraction_count))
            
            # 显示详细计划
            st.subheader("📅 详细盘点计划")
            
            for date in extraction_plan.keys():
                with st.expander(f"{date} - 盘点安排", expanded=False):
                    workers = extraction_plan[date]
                    brands = brand_assignment[date]
                    
                    col1, col2 = st.columns(2)
                    
                    with col1:
                        st.write("**盘点人员:**")
                        for worker in workers:
                            st.write(f"- {worker['name']} ({worker['group']})")
                    
                    with col2:
                        st.write("**分配品牌:**")
                        for brand in brands:
                            st.write(f"- {brand['品牌名称']} ({brand['数量']}件)")
            
            # 显示人员统计
            st.subheader("👥 人员提取统计")
            stats_data = []
            for name, count in extraction_count.items():
                stats_data.append({"姓名": name, "提取次数": count})
            
            stats_df = pd.DataFrame(stats_data)
            st.dataframe(stats_df, use_container_width=True)
            
            # 显示品牌分配汇总
            st.subheader("🏷️ 品牌分配汇总")
            brand_summary = []
            for date, brands in brand_assignment.items():
                for brand in brands:
                    brand_summary.append({
                        "日期": date,
                        "品牌名称": brand['品牌名称'],
                        "数量": brand['数量']
                    })
            
            brand_df = pd.DataFrame(brand_summary)
            st.dataframe(brand_df, use_container_width=True)
    
    # 显示说明
    st.sidebar.markdown("---")
    st.sidebar.subheader("使用说明")
    st.sidebar.info("""
    1. 点击"生成盘点计划"按钮
    2. 系统会自动：
       - 提取A班人员
       - 安排每日盘点小组
       - 分配品牌任务
       - 确保每人盘点3次
    3. 查看下方的详细计划
    """)

if __name__ == "__main__":
    main()
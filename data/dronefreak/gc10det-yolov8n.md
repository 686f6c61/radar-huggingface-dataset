# dronefreak/gc10det-yolov8n

## Resumen

gc10det-yolov8n es un modelo de deteccion de objetos basado en YOLOv8n (la variante nano de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos GC10-DET, un benchmark de deteccion de defectos superficiales en acero laminado. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un marco que unifica receta de entrenamiento y evaluacion para comparar familias de detectores sobre distintos datasets.

El modelo resuelve la localizacion y clasificacion de diez tipos de defectos industriales (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en imagenes de linea de escaneo en escala de grises. Con 3,02 millones de parametros y 8,7 GFLOPs a 640 px, esta pensado para inspeccion industrial en tiempo real sobre hardware modesto.

Es relevante porque forma parte de un zoo comparativo donde se evaluan YOLOv8, YOLO11, YOLO26 y RF-DETR bajo la misma receta, lo que permite medir de forma homogenea el rendimiento de detectores ligeros en un dominio industrial con clases muy desbalanceadas. El checkpoint alcanza 73,25 de mAP@50 y 38,74 de mAP@50-95 en el split de test.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (detector de objetos de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 3.023.198 (3,2 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; resolucion de entrada 640 px) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y PyTorch (best.pt via libreria ultralytics) |

## Arquitectura y entrenamiento

YOLOv8n es un detector de objetos de una etapa con backbone y cabeza anchor-free, disenado por Ultralytics para inferencia de baja latencia. El checkpoint tiene 3,2 M de parametros y 8,7 GFLOPs a 640 px. No es un transformer generativo ni un modelo de lenguaje: es una red convolucional de deteccion que devuelve cajas y clases.

El fine-tuning se realizo con la receta de DetectionBench: 180 epocas configuradas con parada temprana en la epoca 120, paciencia 25, batch automatico, resolucion 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. El dataset GC10-DET contiene 2.300 imagenes en total (1.840 de entrenamiento) repartidas en 10 clases; como el paper original no define split oficial, el autor creo una division determinista 80/10/10 sobre la lista de imagenes ordenada y barajada. No se menciona uso de RLHF, DPO ni tecnicas de aumento especificas mas alla de las del pipeline de Ultralytics.

## Capacidades

- Deteccion de objetos en imagenes industriales en escala de grises (superficies de acero laminado).
- Clasificacion en 10 clases de defecto superficial: crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line.
- Localizacion de cajas delimitadoras con puntuaciones de confianza por instancia.
- Inferencia de baja latencia apta para linea de produccion (3,2 M de parametros, 8,7 GFLOPs a 640 px).
- Integracion directa con la libreria ultralytics (`YOLO(...).predict(...)`).
- No soporta tool calling, agentes, razonamiento multi-paso, vision generativa ni capacidades multilingues: es exclusivamente un detector visual.

## Casos de uso

- Inspeccion en linea de produccion de acero: el modelo procesa imagenes de camaras de linea de escaneo a 640 px y marca defectos como rolled_pit o crescent_gap en tiempo real, aprovechando su tamano reducido para ejecutarse en GPU de gama media o incluso CPU.
- Control de calidad automatizado en planta: clasifica cada pieza como conforme o defectuosa segun las detecciones y su confianza, integrándose en el sistema MES/SCADA para rechazar lotes.
- Precribado de imagenes antes de revision humana: al tener 67,99 de precision y 70,87 de recall, sirve como primera pasada que prioriza las imagenes con mayor probabilidad de defecto para que un operario las revise.
- Monitorizacion de desgaste de utillaje: la deteccion sistematica de clases como punching_hole o welding_line permite correlacionar la aparicion de defectos con el estado de la maquinaria.
- Prototipado rapido de sistemas de vision industrial: al ser un YOLOv8n con receta reproducible (DetectionBench), sirve como linea base para comparar con modelos mayores (YOLOv8s/m, YOLO11, YOLO26, RF-DETR) antes de escalar.
- Despliegue en dispositivos edge: los 3,2 M de parametros y 8,7 GFLOPs permiten ejecutar el modelo en Jetson, mini-PC con GPU integrada o camaras inteligentes con aceleracion, sin necesidad de servidores dedicados.
- Analisis offline de archivos historicos de inspeccion: procesamiento por lotes de imagenes almacenadas para auditar la tasa de defectos por clase y periodo.

## Benchmarks y rendimiento

Resultados declarados por el autor en el split de test de GC10-DET a 640 px (Ultralytics `val`, conf 0,001, IoU 0,7; precision y recall al mejor F1). No verificados por terceros.

| Metrica | Valor |
|---|---|
| mAP@50 | 73,25 |
| mAP@50-95 | 38,74 |
| Precision | 67,99 |
| Recall | 70,87 |

Comparativa del zoo GC10-DET (misma receta DetectionBench, split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| **YOLOv8n** | **73,25** | **38,74** | **67,99** | **70,87** |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

Resultados por clase de YOLOv8n:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 32,63 | 13,23 |
| crescent_gap | 96,78 | 61,17 |
| inclusion | 40,45 | 9,81 |
| oil_spot | 47,72 | 21,42 |
| punching_hole | 90,23 | 49,13 |
| rolled_pit | 99,5 | 69,65 |
| silk_spot | 54,39 | 19,51 |
| waist_folding | 94,14 | 56,46 |
| water_spot | 87,65 | 57,78 |
| welding_line | 89,01 | 29,19 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 3,2 M de parametros y 8,7 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer (por debajo de 1 GB en FP32, previsiblemente unos cientos de MB).
- GPU recomendadas: cualquier GPU moderna sirve; para produccion en linea de alta cadencia se recomienda NVIDIA T4, L4, A10G o superiores; para prototipado, RTX 3060/4060 o superiores.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1650, RTX 3050, RTX 4090, etc.), asi como en CPUs modernas y dispositivos edge tipo Jetson.
- Opciones de despliegue: libreria Ultralytics (PyTorch), exportacion a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; no se documentan en la informacion proporcionada formatos GGUF ni despliegue con vLLM/TGI (no aplicables a un detector visual).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| **gc10det-yolov8n** | 3,2 M | 640 px | 73,25 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLO11n (GC10-DET) | no disponible | 640 px | 70,44 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |
| YOLO26n (GC10-DET) | no disponible | 640 px | 74,25 | no disponible | Zoo DetectionBench |
| RF-DETR Nano (GC10-DET) | no disponible | no disponible | 70,17 | no disponible | Zoo DetectionBench |
| YOLOv8s (GC10-DET) | no disponible | 640 px | 72,54 | AGPL-3.0 (Ultralytics) | Zoo DetectionBench |

En el zoo comparativo, YOLOv8n queda por debajo de RF-DETR Small/Medium y de YOLO26s/n en mAP@50, pero por encima de YOLO11n, YOLOv8s, YOLOv8m y RF-DETR Nano. Su mAP@50-95 (38,74) es competitivo con los modelos mas grandes del zoo.

## Limitaciones y advertencias

- Sesgos de dominio: GC10-DET son imagenes industriales en escala de grises de linea de escaneo; el modelo no esta entrenado para escenas naturales ni para deteccion de objetos pequenos o densos (1,55 instancias por imagen de media, cajas que ocupan de mediana el 3,48 % del area).
- Desbalanceo severo de clases: silk_spot representa el 24,8 % de las cajas, mientras que crease solo tiene 74 instancias (2,1 %) en todo el dataset; su mAP@50 de 32,63 y mAP@50-95 de 13,23 se miden sobre muy pocos ejemplos y son ruidosos.
- Splits no oficiales: GC10-DET no define division train/valid/test en su paper; el autor creo un split 80/10/10 determinista, por lo que los resultados no son directamente comparables con publicaciones que usen otra particion.
- Datos escasos: solo 1.840 imagenes de entrenamiento (2.300 totales), lo que hace que las metricas absolutas sean sensibles al split concreto.
- Riesgo de falsos positivos y negativos: precision de 67,99 y recall de 70,87 al mejor F1; en produccion habra que calibrar el umbral de confianza segun el coste de cada error.
- Licencia AGPL-3.0: uso comercial permitido, pero con obligaciones copyleft (publicar el codigo fuente de modificaciones y del software que lo integre distribuido); revisar implicaciones legales antes de integrarlo en productos propietarios.
- No es un modelo de lenguaje: no tiene capacidades de generacion de texto, tool calling ni multilingues; cualquier descripcion textual de los resultados debe hacerse con un componente externo.
- Resultados no verificados: las metricas provienen del model-index del autor y no han sido validadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolov8n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Paper GC10-DET (Lv et al., 2020): https://doi.org/10.3390/s20061562

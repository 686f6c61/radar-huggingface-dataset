# dronefreak/gc10det-rfdetr-small

## Resumen

`dronefreak/gc10det-rfdetr-small` es un modelo de deteccion de objetos especializado en defectos superficiales de acero laminado, obtenido mediante fine-tuning de Roboflow `rf-detr-small` (familia de transformers de deteccion en tiempo real, RF-DETR) sobre el dataset GC10-DET. Lo publica el usuario `dronefreak` dentro del proyecto DetectionBench, que agrupa recetas de entrenamiento y evaluacion homogeneas para deteccion en distintos dominios; este es el primer conjunto de datos de inspeccion industrial del proyecto.

La arquitectura es de tipo detection transformer (DETR) con backbone preentrenado derivado de DINOv2, sin NMS, y suministra cajas en espacio de imagen. El checkpoint tiene 32,1 millones de parametros, supera el rendimiento en mAP@50 de todos los detectores comparados en la model card y alcanza 610 FPS con TensorRT en bf16 sobre una RTX 4070 SUPER. Su interes tecnico actual reside en que establece una referencia reproducible para defectos de superficie en acero laminado con licencia Apache 2.0, cambia el foco respecto a los detectores tipo YOLO en escenas naturales, y documenta con transparencia las clases de defecto mas y menos representadas.

El modelo detecta en 10 clases: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot` y `welding_line`. Su dominio son imagenes grayscale de linea de inspeccion industrial, no fotografias en escena natural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection transformer (RF-DETR) con backbone DINOv2, sin NMS |
| Parametros totales | 32,1 M (declarado en la model card; recuento no verificado por la plataforma) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision con entrada fija de 512 px en entrenamiento) |
| Tipos de cuantizacion | no disponible (la model card solo indica bf16 con TensorRT) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en el repo; `checkpoint_best_total.pth` (PyTorch) para `rfdetr.RFDETRSmall` |
| Tamano del repo | 0,3 GB |
| Libreria | rfdetr |
| Pipeline | object-detection |
| Dataset de entrenamiento | dronefreak/GC10-DET (2300 imagenes, 1840 de entrenamiento, 10 clases) |
| Resolucion de inferencia | 512 px (mencionada en la model card) |

## Arquitectura y entrenamiento

RF-DETR es un detector basado en transformer con prediccion directa de cajas sin supresion de no maximos (NMS), lo que simplifica el pipeline y favorece el despliegue en entornos de latencia reducida. El backbone preentrenado del checkpoint original es `Roboflow/rf-detr-small`, que a su vez emplea caracteristicas preentrenadas de DINOv2 (citado en el paper `arxiv:2304.07193`). La variante Small tiene 32,1 M de parametros y se evalua a 512 px.

El ajuste fino se realizo con el recetario de DetectionBench: 180 epocas planificadas con parada temprana en la epoca 48, paciencia 25, batch 6, 512 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. No se ha documentado en la model card el uso de RLHF, DPO ni otras tecnicas de alineacion; no consta tampoco ninguna innovacion de entrenamiento especifica mas alla de la receta y la particion estratificada propia.

Sobre la particion: GC10-DET no define split oficial en su paper original (Lv et al., 2020, Sensors), por lo que el autor genera un reparto determinista 80/10/10 sobre la lista de imagenes ordenada y permutada con una semilla concreta. Esto implica que los resultados no son comparables con los de articulos que usen un reparto distinto y que la variabilidad estadistica de las metricas es mayor de lo habitual por el tamano del dataset (2300 imagenes, 1840 de train).

## Capacidades

- Deteccion de objetos en imagenes con 10 clases de defectos superficiales de acero laminado: `crease`, `crescent_gap`, `inclusion`, `oil_spot`, `punching_hole`, `rolled_pit`, `silk_spot`, `waist_folding`, `water_spot`, `welding_line`.
- Salida de cajas delimitadoras con puntuaciones de confianza; el umbral es configurable (`threshold` en `model.predict`).
- Inferencia en tiempo real: 1,64 ms por imagen (610 FPS) con TensorRT bf16 en batch 1 sobre RTX 4070 SUPER.
- Integracion directa con la libreria `rfdetr` (`RFDETRSmall`) y carga del checkpoint desde Hugging Face Hub mediante `hf_hub_download`.
- No incluye tool calling, capacidades de razonamiento, agentes, vision-lenguaje ni audio.

## Casos de uso

- Control de calidad en linea de produccion de acero laminado: el modelo se ejecuta sobre las imagenes capturadas por camaras de linea y permite filtrar piezas con `oil_spot`, `water_spot` o `welding_line` en funcion del umbral de confianza, gracias a su latencia de 1,64 ms por imagen con TensorRT.
- Aplicaciones de inspeccion industrial en grayscale: dado que GC10-DET es imagenes de linea en escala de grises, permite integrar deteccion en cadenas existentes sin cambiar el paradigma de captura y con tranquilidad por la convergencia en defectos de mayor area relativa (mediana 3,48 % del area de imagen).
- Prototipado rapido de pipelines de defectos con `rfdetr`: la API `rfdetr.RFDETRSmall(pretrain_weights=...)` y la carga del checkpoint permiten poblar un sistema de deteccion con una linea de codigo y evaluar rendimiento antes de invertir en entrenamiento propio.
- Sistemas de triaje y priorizacion de defectos: el modelo proporciona puntuaciones de confianza por caja que pueden usarse para enviar piezas a revision humana cuando la confianza cae entre dos umbrales, reduciendo el volumen de inspeccion manual.
- Benchmark y evaluacion de metodos de deteccion en dominio industrial: el modelo forma parte del zoo de GC10-DET del proyecto DetectionBench, por lo que sirve como linea base para comparar arquitecturas (YOLO26, YOLOv8, YOLO11, RF-DETR Medium/Nano) en este dominio.
- Deteccion de defectos en imagenes de tamano controlado: con 512 px y prediccion sin NMS, el pipeline es especialmente adecuado para entornos con imagenes de resolucion fija, como camaras industriales con encuadre constante.
- Integracion con sistemas de control de proceso: la salida estructurada (cajas y confidencias) permite registrar eventos de defecto y enlazarlos con identificadores de lote o linea.

## Benchmarks y rendimiento

Datos declarados en la model-index y en la model card (particion test, 512 px, supervision mAP; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, red solamente):

| Metrica | Valor | Verificado |
|---|---|---|
| mAP@50 | 76,07 | no |
| mAP@50-95 | 42,51 | no |
| Precision | 87,86 | no |
| Recall | 65,03 | no |
| Parametros | 32,1 M | no |
| FLOPs | no disponible | no |

Comparativa de modelos en el zoo GC10-DET (mismos datos y receta de evaluacion; latencias TensorRT bf16, batch 1, RTX 4070 SUPER, YOLO a 640 px y RF-DETR a 384/512/576 px para Nano/Small/Medium; no se incluye NMS para YOLOv8, YOLO11 y YOLO26):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| RF-DETR Small (este modelo) | 76,07 | 42,51 | 87,86 | 65,03 | 1,64 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 | 2,22 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 | 0,85 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 | 0,53 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 | 1,73 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 | 0,44 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 | 0,79 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 | 0,80 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 | 1,94 |
| YOLO11n | 70,44 | 40,09 | 78,93 | 62,64 | 0,48 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 | 1,20 |

Resultados por clase (particion test):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 25,05 | 12,4 |
| crescent_gap | 97,66 | 60,76 |
| inclusion | 37,42 | 9,83 |
| oil_spot | 69,72 | 26,69 |
| punching_hole | 85,23 | 47,21 |
| rolled_pit | 100,0 | 70,0 |
| silk_spot | 67,2 | 29,15 |
| waist_folding | 88,36 | 55,35 |
| water_spot | 90,57 | 59,33 |
| welding_line | 99,45 | 54,41 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la model card. El autor mide latencia con TensorRT bf16 en batch 1 sobre una RTX 4070 SUPER (16 GB de VRAM nominales); el modelo, con 32,1 M de parametros, es pequeno para segmentos de gama media.
- GPU recomendadas: RTX 4070 SUPER (configuracion de referencia del autor, 610 FPS). GPU con soporte TensorRT y bf16 nativo permiten alcanzar rendimiento similar; el backbone DINOv2 y la resolucion de 512 px determinan la carga de calculo.
- Cabe en GPU de consumo: si, por la naturaleza del modelo (32,1 M de parametros, 512 px). No hay mediciones publicadas en GPU de gama de entrada ni en CPU.
- Opciones de despliegue: libreria `rfdetr` en PyTorch, carga del checkpoint con `huggingface_hub.hf_hub_download` y ejecucion con `rfdetr.RFDETRSmall`. La model card solo menciona TensorRT bf16 para latencia; no hay constancia de exportacion a ONNX, OpenVINO, TFLite ni otra, y tampoco de soporte en llama.cpp, vLLM, Ollama o TGI (no aplican al ser modelo de vision).
- Latencia y throughput: 1,64 ms por imagen (610 FPS) con TensorRT bf16, batch 1, RTX 4070 SUPER, red only. Precision y recall no se midieron sobre el motor bf16, solo en PyTorch.

## Comparativa con modelos similares

La comparativa relevante es con los modelos del mismo zoo GC10-DET (misma receta y evaluacion) y con la familia YOLO para inspeccion industrial. La tabla anterior ya aporta la comparativa numerica del autor; aqui se resumen los atributos clave.

| Modelo | Parametros | Resolucion | mAP@50 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| RF-DETR Small (este modelo) | 32,1 M | 512 px | 76,07 | Apache 2.0 | Hugging Face |
| RF-DETR Medium (mismo zoo) | no disponible | 576 px | 75,93 | Apache 2.0 | Hugging Face |
| RF-DETR Nano (mismo zoo) | no disponible | 384 px | 70,17 | Apache 2.0 | Hugging Face |
| YOLO26s (mismo zoo) | no disponible | 640 px | 75,77 | no disponible para esta variante | Hugging Face (mismo zoo) |
| YOLOv8n (mismo zoo) | no disponible | 640 px | 73,25 | no disponible para esta variante | Hugging Face (mismo zoo) |

Frente a RF-DETR Medium del mismo zoo, el modelo Small obtiene un mAP@50 ligeramente superior (76,07 frente a 75,93), pero menor recall (65,03 frente a 67,76) y menor latencia (1,64 frente a 2,22 ms). Frente a la familia YOLO, RF-DETR Small lidera en mAP@50 y mAP@50-95 pero no en recall ni en latencia: YOLO26s, YOLO11n y YOLOv8n son mas rapidos (0,44 a 0,85 ms), a cambio de una metrica de precision inferior.

## Limitaciones y advertencias

- Particion de evaluacion propia: GC10-DET no define un split oficial en su paper, por lo que el autor crea un reparto 80/10/10 determinista con semilla. Los resultados no son directamente comparables con articulos que usen otro reparto.
- Dataset pequeno: 2300 imagenes totales (1840 de entrenamiento) en 10 clases, lo que hace que las metricas absolutas dependan mucho de la particion elegida y que las de clases raras sean ruidosas.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` tiene solo 74 instancias (2,1 %) en todo el dataset. Su mAP@50 de 25,05 y su mAP@50-95 de 12,4 se miden sobre muy pocos ejemplos y deben interpretarse con cautela; lo mismo aplica a `inclusion` (mAP@50 37,42, mAP@50-95 9,83).
- Escenas mayoritariamente monodefecto: 1,55 instancias por imagen de media (mediana 1, maximo 11), distante de datasets con escenas densas (PKLot, VisDrone, UAVDT). Es una tarea de localizacion de objetos grandes (mediana 3,48 % del area de imagen) y no de deteccion densa de objetos pequenos.
- Dominio visual restringido: GC10-DET son imagenes grayscale de linea industrial de acero laminado, no fotografias de escena natural. Los resultados no indican nada sobre el rendimiento en deteccion outdoor y viceversa.
- Riesgo de confusion en produccion: la precision reportada (87,86 %) y el recall (65,03 %) se calculan al umbral de confianza que maximiza F1 e IoU 0,5, en PyTorch. Antes de desplegar conviene recalibrar el umbral sobre imagenes propias y volver a medir sobre el motor de inferencia (bf16 no fue evaluado en exactitud).
- Licencia: Apache 2.0, lo que permite uso comercial con atribucion; el dataset GC10-DET original (Lv et al., 2020, Sensors) debe verificarse independientemente para uso comercial segun sus propios terminos.
- Sesgos: no se documentan analisis de sesgos; por la naturaleza del dataset (linea de acero laminado, iluminacion y captura fijas) la capacidad de generalizacion a otras lineas o tipos de superficie es limitada.
- Sin informacion sobre cuantizacion mas alla de bf16 en TensorRT: no hay resultados publicados de INT8, FP16 en otras GPUs, ONNX ni despliegue en dispositivo embebido.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-rfdetr-small
- Dataset GC10-DET (espejo del autor): https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Paper RF-DETR (arxiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arxiv:2304.07193): https://arxiv.org/abs/2304.07193
- Paper original GC10-DET, Lv et al. (2020), Sensors 20(6):1562: doi 10.3390/s20061562
- Imagen de demostracion en la model card: gc10det_rfdetr-small_showcase.jpg (en el repositorio)

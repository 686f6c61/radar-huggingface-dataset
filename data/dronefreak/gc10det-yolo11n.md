# dronefreak/gc10det-yolo11n

## Resumen

`dronefreak/gc10det-yolo11n` es un modelo de deteccion de objetos YOLO11n (variante nano de Ultralytics) ajustado mediante fine-tuning sobre el conjunto de datos GC10-DET, que contiene imagenes industriales en escala de grises de superficies de acero laminado con defectos superficiales. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, un banco de pruebas que entrena y evalua de forma homogenea distintas familias de detectores sobre varios datasets.

El modelo tiene 2.607.166 parametros y 6,6 GFLOPs a 640 px, por lo que esta pensado para inferencia en tiempo real en hardware modesto, incluidos dispositivos de borde. Resuelve la tarea de localizar y clasificar diez tipos de defecto superficial (crease, crescent_gap, inclusion, oil_spot, punching_hole, rolled_pit, silk_spot, waist_folding, water_spot y welding_line) en inspeccion industrial y control de calidad.

Su relevancia radica en que ofrece una linea base ligera y reproducible para deteccion de defectos en manufactura, con receta de entrenamiento y evaluacion documentadas, y con resultados comparables dentro del zoo de modelos del propio proyecto. El modelo se distribuye con licencia AGPL-3.0 y esta disponible en formato de pesos PyTorch (`.pt`) para la libreria Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (Ultralytics), red neuronal convolucional de deteccion de objetos en una etapa |
| Parametros totales | 2.607.166 (2,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (el repo solo publica pesos `best.pt` en PyTorch; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`), libreria Ultralytics; el repo declara `safetensors` en metadatos pero la carga documentada usa `best.pt` |
| Coste computacional | 6,6 GFLOPs a 640 px |
| Pipeline | object-detection |
| Modelo base | Ultralytics/YOLO11 |
| Dataset de entrenamiento | dronefreak/GC10-DET |

## Arquitectura y entrenamiento

YOLO11n es la variante nano de la familia YOLO11 de Ultralytics, una arquitectura de deteccion en una etapa basada en convoluciones con backbone y cuello de agregacion de caracteristicas y cabeza de prediccion anclada. No existe un paper oficial de Ultralytics para YOLO11; la model card cita como referencia el analisis independiente de Khanam y Hussain (arXiv:2410.17725). El modelo parte de los pesos preentrenados de Ultralytics/YOLO11 y se ajusta mediante fine-tuning sobre GC10-DET con la receta de DetectionBench.

El entrenamiento se realizo durante 180 epocas con parada temprana en la epoca 64 (paciencia 25), batch automatico, resolucion de 640 px, optimizador AdamW con learning rate 0,001 y semilla 0. GC10-DET no define una division oficial de train/valid/test, por lo que la receta crea una particion determinista 80/10/10 con semilla sobre la lista de imagenes ordenada y despues mezclada. El conjunto tiene 2.300 imagenes en total (1.840 de entrenamiento) repartidas en 10 clases. La evaluacion se hace con `val` de Ultralytics a 640 px, confianza 0,001 e IoU 0,7.

## Capacidades

- Deteccion de objetos en una etapa: localizacion con cajas delimitadoras y clasificacion en 10 clases de defecto superficial.
- Inspeccion industrial de superficies metalicas: entrenado especificamente sobre imagenes en escala de grises de acero laminado (GC10-DET).
- Inferencia en tiempo real: 6,6 GFLOPs a 640 px y 2,6 M de parametros, apto para dispositivos de borde y CPU.
- Salida estandar de Ultralytics: cajas, etiquetas de clase y puntuaciones de confianza, con utilidades de visualizacion (`results[0].show()`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.
- No dispone de modo de razonamiento, vision generativa, audio ni generacion de texto.

## Casos de uso

- Control de calidad en linea de produccion de acero laminado: el modelo inspecciona imagenes de linea en escala de grises y localiza defectos como rolled_pit o crescent_gap con alta precision (mAP@50 de 99,5 y 98,61 respectivamente), permitiendo descartar o marcar bobinas defectuosas en tiempo real.
- Despliegue en camaras industriales de borde: con 2,6 M de parametros y 6,6 GFLOPs, puede ejecutarse en dispositivos con GPU integrada o CPU junto a la camara, sin necesidad de servidores dedicados.
- Clasificacion y localizacion de manchas de aceite y agua: detecta oil_spot, water_spot y silk_spot, utiles para monitorizar contaminacion en superficies antes de procesos de recubrimiento o pintura.
- Deteccion de defectos de soldadura: la clase welding_line (mAP@50 de 89,66) permite verificar cordones de soldadura en piezas metalicas.
- Linea base para investigacion en deteccion de defectos: al formar parte del zoo de DetectionBench con receta y evaluacion homogeneas, sirve como referencia para comparar nuevos detectores sobre GC10-DET.
- Prototipado rapido de sistemas de inspeccion visual: la API de Ultralytics y la descarga directa desde Hugging Face permiten integrar el modelo en pocas lineas en pipelines de analisis de imagenes.
- Auditoria y monitorizacion post-produccion: el modelo puede procesar lotes de imagenes archivadas para cuantificar la tasa de defectos por clase y alimentar informes de trazabilidad.

## Benchmarks y rendimiento

Resultados declarados por el autor (test split de GC10-DET a 640 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall al mejor F1). No verificados de forma independiente.

| Metrica | Valor |
|---|---:|
| mAP@50 | 70,44 |
| mAP@50-95 | 40,09 |
| Precision | 78,93 |
| Recall | 62,64 |
| Parametros | 2,6 M |
| FLOPs | 6,6 B @ 640 px |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| crease | 21,51 | 7,38 |
| crescent_gap | 98,61 | 61,02 |
| inclusion | 23,34 | 6,56 |
| oil_spot | 50,87 | 20,04 |
| punching_hole | 85,94 | 42,31 |
| rolled_pit | 99,5 | 99,5 |
| silk_spot | 52,26 | 21,2 |
| waist_folding | 89,45 | 46,16 |
| water_spot | 93,27 | 55,56 |
| welding_line | 89,66 | 41,12 |

Comparativa dentro del zoo de GC10-DET del propio autor (mismos datos y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Small | 76,07 | 42,51 | 87,86 | 65,03 |
| RF-DETR Medium | 75,93 | 41,93 | 78,25 | 67,76 |
| YOLO26s | 75,77 | 38,15 | 77,16 | 74,07 |
| YOLO26n | 74,25 | 38,31 | 80,5 | 67,99 |
| YOLO26m | 73,97 | 36,94 | 75,7 | 68,19 |
| YOLOv8n | 73,25 | 38,74 | 67,99 | 70,87 |
| YOLO11s | 72,54 | 35,07 | 72,39 | 66,8 |
| YOLOv8s | 72,54 | 37,79 | 78,54 | 65,23 |
| YOLOv8m | 71,88 | 38,8 | 69,77 | 70,84 |
| YOLO11n (este modelo) | 70,44 | 40,09 | 78,93 | 62,64 |
| RF-DETR Nano | 70,17 | 38,06 | 77,08 | 71,04 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 2,6 M de parametros y 6,6 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer (menos de 1 GB de VRAM en precision FP32 con batch pequeno, estimacion orientativa).
- GPU recomendadas: cualquier GPU NVIDIA consumer (RTX 3060, RTX 4090, etc.) o incluso CPU; tambien es viable en dispositivos de borde con GPU integrada.
- Cabe en GPU consumer: si, en practicamente cualquier modelo actual y en muchos sistemas embebidos.
- Opciones de despliegue: libreria Ultralytics (`YOLO(...)` con `predict`), exportacion a ONNX, TensorRT, OpenVINO u otros formatos soportados por Ultralytics; descarga de pesos via `huggingface_hub`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (GC10-DET) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11n (este modelo) | 2,6 M | 640 px | 70,44 | AGPL-3.0 | Hugging Face, libreria Ultralytics |
| YOLOv8n | no disponible en la ficha | 640 px | 73,25 | AGPL-3.0 (Ultralytics) | zoo de DetectionBench |
| YOLO26n | no disponible en la ficha | 640 px | 74,25 | no disponible en la informacion | zoo de DetectionBench |
| RF-DETR Nano | no disponible en la ficha | 640 px | 70,17 | no disponible en la informacion | zoo de DetectionBench |

Dentro del zoo de GC10-DET, YOLO11n obtiene el segundo mAP@50-95 mas alto (40,09) solo por detras de RF-DETR Small (42,51), pese a ser uno de los modelos mas pequenos. En mAP@50 queda por debajo de YOLOv8n, YOLO26n, YOLO11s, YOLOv8s y RF-DETR Nano, pero con mejor precision (78,93) que la mayoria de ellos. La comparacion directa con los modelos del zoo debe hacerse con cautela porque la division train/valid/test es propia de la receta y no la oficial del dataset.

## Limitaciones y advertencias

- Sin division oficial del dataset: GC10-DET no define particion train/valid/test, por lo que los resultados no son directamente comparables con papers que usen otra division.
- Dataset pequeno: 1.840 imagenes de entrenamiento (2.300 totales) en 10 clases, lo que hace que las puntuaciones absolutas sean sensibles a la particion concreta.
- Desequilibrio severo de clases: `silk_spot` representa el 24,8 % de las cajas, mientras que `crease` solo tiene 74 instancias (2,1 %) en todo el dataset; las metricas por clase de las clases raras son ruidosas (crease mAP@50-95 de 7,38; inclusion de 6,56).
- Imagenes dispersas con un solo defecto: 1,55 instancias por imagen de media (mediana 1, maximo 11); es una tarea de localizacion de cajas grandes (mediana del 3,48 % del area de la imagen), no de deteccion densa de objetos pequenos.
- Dominio visual muy especifico: imagenes industriales en escala de grises de superficies de acero laminado; los resultados no dicen nada sobre el rendimiento en escenas naturales o exteriores, ni viceversa.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; conviene revisar las implicaciones antes de integrarlo en productos comerciales cerrados.
- Riesgo de alucinacion y falsos positivos/negativos: como todo detector, puede producir detecciones espurias o pasar por alto defectos, especialmente en las clases con pocos ejemplos; se recomienda umbral de confianza ajustado al caso de uso.
- Sin datos de cuantizacion ni latencias publicadas: no hay informacion sobre variantes cuantizadas ni rendimiento medido en hardware concreto.
- Modelo de vision puro: no tiene capacidades linguisticas, de razonamiento ni de agentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/gc10det-yolo11n
- Dataset GC10-DET: https://huggingface.co/datasets/dronefreak/GC10-DET
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper de referencia de YOLO11: https://arxiv.org/abs/2410.17725
- Paper del dataset GC10-DET (Lv et al., 2020, Sensors): https://doi.org/10.3390/s20061562
- Modelo base: https://huggingface.co/Ultralytics/YOLO11

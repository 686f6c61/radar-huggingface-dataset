# dronefreak/visdrone-rfdetr-nano

## Resumen

visdrone-rfdetr-nano es un modelo de deteccion de objetos para imagenes aereas obtenidas con dron, resultado del ajuste fino de Roboflow/rf-detr-nano sobre el conjunto de datos VisDrone-DET. Lo publica el usuario dronefreak en Hugging Face dentro del proyecto DetectionBench, que agrupa una familia de detectores evaluados con una misma receta y protocolo de medicion. La arquitectura es un Detection Transformer (DETR) de la familia RF-DETR, con backbone derivado de DINOv2, y el checkpoint tiene 30,5 millones de parametros.

El modelo resuelve la deteccion de objetos pequenos y muy densos en escenas capturadas desde altitud: el conjunto de VisDrone-DET contiene de media unas 53 cajas anotadas por imagen, y aproximadamente el 69% de ellas ocupan menos del 0,1% del area de la imagen. Sobre el split de test a 640 px alcanza un mAP@50 de 37,92 y un mAP@50-95 de 20,88, con una latencia de red de 2,31 ms (433 FPS) medida con TensorRT en bf16 sobre una RTX 4070 SUPER.

Su relevancia actual es practica: es una alternativa ligera y Apache 2.0 (en lo relativo a los pesos) frente a detectores YOLO de tamano nano y small en tareas de vision aerea, con la particularidad de que no requiere NMS en la etapa de inferencia. Conviene advertir que la licencia del conjunto de datos de origen, CC BY-NC-SA 3.0, restringe el uso a investigacion no comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detection Transformer (RF-DETR Nano), backbone derivado de DINOv2 |
| Parametros totales | 30,5 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen a 640 px durante el entrenamiento) |
| Tipos de cuantizacion | no disponible (la model card solo documenta ejecucion en bf16 con TensorRT) |
| Idiomas soportados | no disponible (modelo de vision sin componente de lenguaje) |
| Licencia | apache-2.0 (pesos); el dataset de origen VisDrone es CC BY-NC-SA 3.0 |
| Formato de pesos | checkpoint PyTorch (.pth); repositorio en safetensors segun los metadatos de Hugging Face |

## Arquitectura y entrenamiento

El modelo parte de Roboflow/rf-detr-nano, un detector de la familia RF-DETR publicada en ICLR 2026, que combina un backbone visual preentrenado tipo DINOv2 con un decoder de transformer para deteccion. Al ser un DETR, la asignacion de objetivos y la prediccion de cajas se resuelven de extremo a extremo, de modo que la inferencia no necesita supresion de no maximos (NMS), tal como indica la model card al medir la latencia.

El ajuste fino se realizo sobre Voxel51/VisDrone2019-DET con la receta de DetectionBench: 100 epocas configuradas, con parada temprana en la epoca 68 y paciencia de 20, batch de 14, resolucion de 640 px, optimizador AdamW con tasa de aprendizaje 0,0001 y semilla 42. El conjunto de entrenamiento presenta un desequilibrio de clases severo: `car` (42,21%) y `pedestrian` (23,12%) concentran dos tercios de las cajas anotadas, mientras que `awning-tricycle` (0,95%) y `tricycle` (1,40%) son minoritarias, y la clase `others` no tiene ninguna instancia anotada en entrenamiento, por lo que su AP es siempre cero. No se documentan fases de refinamiento adicional ni tecnicas de decodificacion especulativa.

## Capacidades

- Deteccion de objetos en imagenes aereas y capturas de dron, con las once clases de VisDrone-DET: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Deteccion de objetos extremadamente pequenos y escenas de alta densidad (unas 53 cajas por imagen de media).
- Inferencia de red sin NMS, lo que simplifica el postprocesado y reduce la latencia.
- Integracion directa con la libreria `rfdetr` de Python mediante `RFDETRNano(pretrain_weights=...)` y llamadas `model.predict(...)` con umbral de confianza configurable.
- Exportacion a TensorRT en bf16 documentada por el autor para despliegue de baja latencia.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multimodales de lenguaje.

## Casos de uso

- Vigilancia y analisis de trafico aereo urbano: deteccion de vehiculos (car, van, truck, bus) en imagenes de dron; la clase `car` alcanza 74,24 de mAP@50, lo que la hace fiable para conteo y seguimiento de flujo vehicular.
- Monitorizacion de aglomeraciones de personas: las clases `pedestrian` y `people` permiten estimar densidad de personas en eventos o espacios publicos, siempre con la cautela de su menor precision (30,04 y 23,86 de mAP@50 respectivamente).
- Inspeccion de infraestructura con dron: deteccion de vehiculos y elementos en imagenes capturadas a altitud, integrada en pipelines de procesamiento por lotes o en tiempo real si se exporta a TensorRT.
- Analitica de aparcamiento y ocupacion: conteo de vehiculos por imagen en vuelos programados, aprovechando la ventaja de latencia (2,31 ms por imagen en RTX 4070 SUPER) para procesar secuencias de video completas.
- Investigacion academica en deteccion de objetos pequenos: el modelo sirve como linea base reproducible de la familia RF-DETR en el benchmark VisDrone-DET, con codigo y datos de evaluacion en DetectionBench.
- Prototipado de sistemas de vision embarcados en dron: con 30,5 M de parametros y un repositorio de 0,4 GB, el modelo es lo bastante ligero para pruebas en plataformas con recursos limitados, aunque la latencia en hardware embarcado no esta documentada.
- Seguimiento de obras y urbanismo: deteccion de vehiculos y maquinaria en vuelos periodicos para inventariar cambios en una zona, comparando detecciones entre fechas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (split de test a 640 px, metrica de Supervision; precision y recall al umbral de confianza que maximiza F1 con IoU 0,5; valores marcados como no verificados en el model-index):

| Metrica | Valor |
|---|---|
| mAP@50 | 37,92 |
| mAP@50-95 | 20,88 |
| Precision | 69,02 |
| Recall | 46,21 |
| Parametros | 30,5 M |
| FLOPs | no disponible |
| Latencia | 2,31 ms (433 FPS), TensorRT bf16, batch 1, RTX 4070 SUPER, solo red |

Resultados por clase (mismo split de test):

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| pedestrian | 30,04 | 12,08 |
| people | 23,86 | 8,43 |
| bicycle | 16,54 | 6,70 |
| car | 74,24 | 45,23 |
| van | 39,92 | 24,77 |
| truck | 48,56 | 30,87 |
| tricycle | 25,28 | 12,42 |
| awning-tricycle | 21,91 | 11,85 |
| bus | 62,48 | 42,59 |
| motor | 36,35 | 13,84 |
| others | 0,00 | 0,00 |

Comparativa del zoo VisDrone-DET publicado por el autor con la misma receta:

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---|---|---|---|---|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | no medido |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano (este modelo) | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Nota del autor sobre la comparativa: las latencias se midieron con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red; los YOLO se evaluaron a 1280 px y los RF-DETR a 640 px, y el NMS de YOLOv8, YOLOv9 y YOLO11 no esta incluido en los tiempos. La exactitud se midio en PyTorch, no sobre el motor bf16.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card; el autor no publica cifras de memoria. Con 30,5 M de parametros, el peso en bf16 es del orden de decenas de megabytes, pero el espacio de activaciones a 640 px no esta cuantificado en la informacion proporcionada.
- GPU recomendadas: RTX 4070 SUPER es la unica GPU documentada en las mediciones del autor (2,31 ms por imagen con TensorRT bf16). No se publican mediciones en A100, H100 ni otras GPU de centro de datos.
- GPU de consumo: el rendimiento se mide precisamente en una GPU de consumo (RTX 4070 SUPER), por lo que la inferencia en tarjetas de esa gama esta verificada por el autor; el rendimiento en GPUs de gama inferior no esta documentado.
- Opciones de despliegue: libreria `rfdetr` para PyTorch y exportacion a TensorRT bf16 documentada. No se mencionan soporte de llama.cpp, Ollama ni TGI, logicos por otra parte en un detector de vision.
- Latencia y throughput: 2,31 ms por imagen (433 FPS) con TensorRT bf16, batch 1, solo red, en RTX 4070 SUPER. El rendimiento en PyTorch no esta cuantificado.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (VisDrone) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RF-DETR Nano (este) | 30,5 M | 37,92 | 20,88 | 2,31 | apache-2.0 (pesos); dataset CC BY-NC-SA 3.0 | Hugging Face |
| RF-DETR Small | no disponible | 39,13 | 21,68 | 2,36 | no disponible en la informacion | Hugging Face |
| RF-DETR Medium | no disponible | 39,62 | 21,99 | 2,42 | no disponible en la informacion | Hugging Face |
| YOLOv11n | no disponible | 39,52 | 23,00 | 1,30 | no disponible en la informacion | no disponible |
| YOLOv8n | no disponible | 39,69 | 23,03 | 1,18 | no disponible en la informacion | no disponible |
| YOLO26n | no disponible | 39,90 | 22,95 | 1,32 | no disponible en la informacion | no disponible |

Observaciones: frente a los YOLO nano de la comparativa, este modelo obtiene un mAP@50 ligeramente inferior (37,92 frente a 39,52-39,90) pero una precision notablemente superior (69,02 frente a 51,14-52,02) y una latencia comparable o mejor sin necesidad de NMS. Frente a RF-DETR Small y Medium, el Nano saca 1,2 y 1,7 puntos de mAP@50 respectivamente, a cambio de menor precision que Small (64,38) y menor que Medium (70,62), aunque su latencia es la mas baja de la familia RF-DETR. La comparativa de latencias es aproximada porque los YOLO se evaluaron a 1280 px y los RF-DETR a 640 px.

## Limitaciones y advertencias

- Desequilibrio de clases severo: `car` y `pedestrian` concentran dos tercios de las anotaciones de entrenamiento; las clases `tricycle` y `awning-tricycle` tienen menos del 1,5% de las cajas y su rendimiento es bajo (25,28 y 21,91 de mAP@50).
- La clase `others` no tiene instancias anotadas en entrenamiento y su AP es siempre cero; no debe usarse en produccion.
- Riesgo de falsos positivos y omisiones en objetos muy pequenos: aproximadamente el 69% de las cajas de VisDrone ocupan menos del 0,1% del area de la imagen, un regimen donde la deteccion es intrinsecamente dificil (recall global de 46,21).
- Restriccion de licencia relevante: aunque los pesos se publican bajo Apache 2.0, el conjunto VisDrone es CC BY-NC-SA 3.0, de investigacion no comercial; el autor advierte de que esta restriccion se aplica a cualquier modelo entrenado con el, no solo a las imagenes.
- Los resultados de los benchmarks estan marcados como no verificados en el model-index y proceden del propio autor; la exactitud se midio en PyTorch y no sobre el motor TensorRT bf16 utilizado para la latencia.
- No hay informacion sobre sesgos demograficos ni geograficos mas alla del desequilibrio de clases, ni sobre dominios distintos de las capturas aereas de VisDrone.
- El entrenamiento se detuvo antes de completar las 100 epocas previstas (parada en la 68), por lo que el margen de mejora con un entrenamiento completo no esta documentado.
- No se documentan cuantizaciones (INT8, FP16 fuera de bf16, etc.) ni requisitos de memoria, lo que dificulta planificar despliegues fuera de GPUs de gama alta de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-rfdetr-nano
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper de VisDrone (Vision meets drones): https://arxiv.org/abs/1804.07437
- Paper de RF-DETR (ICLR 2026): https://arxiv.org/abs/2511.09554
- Paper de DINOv2: https://arxiv.org/abs/2304.07193
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano

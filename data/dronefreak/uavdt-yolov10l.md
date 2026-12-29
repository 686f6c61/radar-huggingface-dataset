# dronefreak/uavdt-yolov10l

## Resumen
dronefreak/uavdt-yolov10l es un modelo de deteccion de objetos basado en YOLOv10l de Ultralytics, afinado sobre el dataset UAVDT (Unmanned Aerial Vehicle Detection and Tracking) por el usuario dronefreak. Resuelve la deteccion de vehiculos (coche, camion y autobus) en imagenes aereas captadas por drones, un escenario especialmente dificil por el reducido tamano de los objetos (la caja mediana ocupa solo el 0,14% del area de la imagen).

El modelo emplea la arquitectura YOLOv10 large, un detector de una sola etapa con 25,87 millones de parametros y sin necesidad de NMS (non-maximum suppression) gracias al entrenamiento dual asignacion de YOLOv10. Se distribuye en formato safetensors y se usa a traves de la libreria ultralytics con el pipeline object-detection.

Su relevancia radica en que forma parte del zoo de modelos UAVDT de DetectionBench, una comparativa reproducible de 27 detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) bajo una receta y evaluacion unicas, lo que permite elegir arquitectura para deteccion aerea con criterios homogeneos. La licencia AGPL-3.0 y las restricciones del dataset lo orientan a investigacion.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector CNN de una etapa, large) |
| Parametros totales | 25.867.874 (~25,9 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 1024 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo 0,1 GB); el quick start carga best.pt con ultralytics |
| Tamano del repo | 0,1 GB |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | dronefreak/UAVDT (~40,7k imagenes etiquetadas) |
| Libreria / pipeline | ultralytics / object-detection |
| Descargas / likes (Hub) | 372 / 0 |
| Fecha de creacion / actualizacion | 2026-10-03 / 2026-12-28 |

## Arquitectura y entrenamiento
YOLOv10l es un detector completamente convolutional de una sola etapa. Su rasgo distintivo frente a YOLOv8/9/11 es la eliminacion de la NMS en inferencia mediante asignacion dual consistente (consistent dual assignments) durante el entrenamiento, lo que simplifica el despliegue y reduce latencia. El backbone y el cuello siguen el diseno top-down/eficaide de YOLO con modulos C2f/C2fCIB y ataques de precision escalable segun la variante (l en este caso, 25,9 M de parametros y 327,4 B FLOPs a 1024 px).

El afinado sobre UAVDT se realizo con la receta de DetectionBench: 30 epocas planificadas detenidas a la 11 por early stopping (patience 8), batch 16, resolucion de 1024 px, optimizador AdamW con learning rate 0,0005 y seed 0. El dataset contiene aproximadamente 40,7k imagenes procedentes de 50 secuencias de video, con tres clases (car 94,6%, truck 3,1%, bus 2,3%). La validacion se separo por secuencia (no por fotograma) para evitar fuga de datos; los 50 conjuntos solo-tracking de UAVDT no tienen etiquetas de deteccion y se excluyeron.

## Capacidades
- Deteccion de objetos en imagenes aereas de dron, en particular vehiculos de tres clases: car, truck y bus.
- Deteccion de objetos muy pequenos en regimen de alta densidad (28,0 instancias por imagen en validacion; 22,7 en test).
- Inferencia de una sola etapa sin NMS, integrable directamente con Ultralytics (model.predict).
- Compatible con el pipeline object-detection de Hugging Face y con la carga mediante hf_hub_download.
- No soporta generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling; es exclusivamente un detector.
- No dispone de modo thinking, capacidades multimodales ni multilingues.

## Casos de uso
- Vigilancia de trafico aereo con drones: el modelo localiza vehiculos en fotogramas de video captados por UAV; su entrenamiento especifico en UAVDT a 1024 px lo hace adecuado para imagenes de resolucion alta con objetos pequenos.
- Analisis de videos de carretera desde dron para conteo de vehiculos: permite procesar fotogramas consecutivos y agregar detecciones por clase (car, truck, bus) a lo largo de una secuencia.
- Investigacion reproducible de deteccion aerea: forma parte del zoo de DetectionBench, por lo que sirve como linea base comparativa frente a YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR con una receta y evaluacion comunes.
- Prototipado rapido en pipelines Ultralytics: el quick start (hf_hub_download + YOLO) permite integrar el detector en pocas lineas y desplegarlo en entornos con TensorRT o PyTorch.
- Sistemas de alerta en zonas rurales o de dificil acceso: su capacidad de distinguir coches, camiones y autobuses sobre imagenes aereas puede alimentar alertas de congestion o presencia de vehiculos pesados, aunque con las limitaciones de precision/recall documentadas.
- Benchmark de modelos de deteccion de objetos pequenos: el modelo y su matriz de confusion normalizada permiten analizar fallos por clase (especialmente en truck y bus, con mAP bajo) y guiar decisiones de mejora del dataset.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px (Ultralytics val, conf 0,001, IoU 0,7; precision/recall en el mejor F1). No verificados por un tercero.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 29,16 |
| mAP@50-95 (%) | 16,54 |
| Precision (%) | 36,9 |
| Recall (%) | 35,6 |

Resultados por clase (test, segun la model card):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,99 | 39,54 |
| truck | 6,32 | 4,24 |
| bus | 8,17 | 5,84 |

Comparativa del zoo UAVDT de DetectionBench (test split, mismos criterios; latencia TensorRT bf16 batch 1 en RTX 4070 SUPER, red sola, YOLO a 1024 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no disponible |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no disponible |
| YOLOv10l (este modelo) | 29,16 | 16,54 | 36,90 | 35,60 | no disponible |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no disponible |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no disponible |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

Nota de la model card: la latencia se midio con TensorRT bf16, batch 1, en una RTX 4070 SUPER, solo red (YOLO a 1024 px; RF-DETR a 640 px); la NMS de YOLOv8, YOLOv9, YOLO11 y YOLO26 no esta incluida. El guion significa no medido.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; con 25,9 M de parametros y 327,4 B FLOPs a 1024 px es un modelo de despliegue ligero en GPU consumer.
- GPU recomendadas: el autor reporta latencias en una RTX 4070 SUPER con TensorRT bf16, indicando que el modelo es viable en GPU consumer de gama media-alta. No se proporcionan datos para A100, H100, RTX 4090 ni otros modelos concretos.
- Cabe en consumer GPU: si, segun el punto de medida del autor (RTX 4070 SUPER). No se detallan otras GPUs consumer.
- Opciones de despliegue: libreria ultralytics (PyTorch) y TensorRT (bf16, segun la medicion de latencia de la model card); no se confirma soporte explicito para vLLM, llama.cpp, Ollama ni TGI (no disponible).
- Latencia y throughput: la latencia de este modelo concreto figura como no disponible (guion). Para comparar, en la misma tabla los YOLO26 miden entre 0,98 ms (YOLO26n) y 10,00 ms (YOLO26x), y RF-DETR entre 2,31 y 2,43 ms. El throughput no se publica.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto / entrada | mAP@50 (UAVDT) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---:|---:|---|---|
| dronefreak/uavdt-yolov10l | 25,9 M | imagen 1024 px | 29,16 | 16,54 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov10l) |
| dronefreak/uavdt-yolo26m | no disponible en la informacion | imagen 1024 px | 33,43 | 19,56 | no disponible | zoo DetectionBench |
| dronefreak/uavdt-rf-detr-medium | no disponible en la informacion | imagen 640 px | 33,28 | 20,54 | no disponible | zoo DetectionBench |
| dronefreak/uavdt-yolov8m | no disponible en la informacion | imagen 1024 px | 31,42 | 18,80 | no disponible | zoo DetectionBench |
| dronefreak/uavdt-yolo11m | no disponible en la informacion | imagen 1024 px | 30,47 | 17,71 | no disponible | zoo DetectionBench |
| dronefreak/uavdt-yolov10m | no disponible en la informacion | imagen 1024 px | 30,12 | 17,33 | no disponible | zoo DetectionBench |

Observacion: en la comparativa del zoo, YOLOv10l se situa por debajo de YOLOv10m (30,12), YOLO26m (33,43) y RF-DETR Medium (33,28) en mAP@50, y por debajo de practicamente todos los modelos de su rango de parametros (YOLO11m 30,47, YOLOv8m 31,42). Los RF-DETR destacan en precision y recall (73,03/70,03 en Medium) frente a 36,90/35,60 de YOLOv10l.

## Limitaciones y advertencias
- Desequilibrio severo de clases: car representa el 94,6% de las cajas anotadas, truck el 3,1% y bus el 2,3%. El rendimiento en truck (mAP@50 de 6,32) y bus (8,17) es muy bajo y se mide sobre pocos ejemplos.
- Objetos extremadamente pequenos: la caja mediana cubre solo el 0,14% del area de la imagen (media 0,26%), lo que hunde el mAP absoluto. Los valores deben leerse como comparacion relativa entre modelos, no como calidad de produccion.
- Fotogramas altamente correlacionados: las ~40,7k imagenes provienen de 50 secuencias de video, por lo que fotogramas consecutivos son casi duplicados; la diversidad efectiva es menor de lo que sugiere el numero de imagenes.
- Densidad distinta por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test, por lo que las metricas de validacion no predicen directamente las de test.
- Datos solo para investigacion: UAVDT se distribuye "for research purpose only" sin permiso de redistribucion; el dataset no esta espejado en el repo y debe obtenerse de la fuente oficial y revisarse sus terminos antes de cualquier uso mas alla de la investigacion.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre obras derivadas y sobre el uso en red; conviene revisar su compatibilidad con un despliegue comercial cerrado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si en detecciones falsas o confianzas erroneas; no hay datos publicados sobre calibracion ni curvas de confianza.
- Estado del modelo: metricas no verificadas por terceros (verified: false en el model-index) y sin datos de benchmarks generales (COCO u otros) en la informacion disponible.
- Sin informacion sobre cuantizacion, idiomas ni despliegue en motores distintos de ultralytics/TensorRT.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10l
- Dataset: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Modelo base: Ultralytics/YOLOv10 (referenciado en la model card; sin URL directa en la informacion proporcionada)
- Demo (poster/video): https://huggingface.co/dronefreak/uavdt-yolov10l/resolve/main/assets/demo_banner_poster.jpg y https://huggingface.co/dronefreak/uavdt-yolov10l/resolve/main/assets/demo_banner.mp4
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolov10l/resolve/main/confusion_matrix_normalized.png

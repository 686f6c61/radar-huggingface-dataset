# dronefreak/visdrone-yolov8n

## Resumen

visdrone-yolov8n es un modelo de deteccion de objetos en imagenes aereas de dron, resultado de ajustar (finetune) YOLOv8n de Ultralytics sobre el conjunto de datos VisDrone-DET. Lo publica el usuario dronefreak en Hugging Face dentro del proyecto DetectionBench, una iniciativa que estandariza la receta de entrenamiento y evaluacion de distintos detectores sobre el mismo dataset para poder compararlos de forma homogenea.

El modelo parte de la arquitectura YOLOv8n (la variante nano de la familia YOLOv8), con 3.023.393 parametros totales, y se entrenado 100 epocas a 1280 px sobre Voxel51/VisDrone2019-DET. Resuelve la deteccion de objetos pequenos y densos capturados desde altitud, un escenario notoriamente dificil para detectores genericos: el conjunto contiene de media unos 53 objetos anotados por imagen, con aproximadamente el 69 % de las cajas ocupando menos del 0,1 % del area de la imagen.

Su relevancia radica en que ofrece un punto de referencia reproducible y ligero (3,2 M de parametros, 34,8 GFLOPs a 1280 px, 1,18 ms por imagen en TensorRT bf16 sobre una RTX 4070 SUPER) para tareas de vigilancia, inspeccion y analisis de trafico con drones, ademas de una tabla comparativa con otras variantes de YOLO y con RF-DETR bajo la misma receta. La licencia es AGPL-3.0 y el dataset de origen impone ademas restricciones no comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8n (familia YOLOv8 de Ultralytics, detector de una etapa) |
| Parametros totales | 3.023.393 (3,2 M segun la model card) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de vision) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada; la model card reporta latencia con motor TensorRT en bf16 |
| Idiomas soportados | no disponible (no aplica: modelo de deteccion de imagenes) |
| Licencia | AGPL-3.0 (con restricciones adicionales derivadas del dataset VisDrone, CC BY-NC-SA 3.0) |
| Formato de pesos | safetensors (tag del repositorio), con best.pt en PyTorch para Ultralytics |
| Resolucion de entrenamiento | 1280 px |
| FLOPs | 34,8 GFLOPs a 1280 px |
| Tamano del repositorio | 0,1 GB |
| Tarea | object-detection |
| Dataset de entrenamiento | Voxel51/VisDrone2019-DET |
| Latencia reportada | 1,18 ms (849 FPS) en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8n de Ultralytics, un detector de objetos de una etapa basado en red neuronal convolucional (CNN) que combina un backbone tipo CSPDarknet con un cuello de agregacion multiescala y una cabeza de deteccion anclaje-libre (anchor-free) con asignacion dinamica de tareas. La variante nano (n) es la mas pequena de la familia, con 3,2 M de parametros y 34,8 GFLOPs a 1280 px, lo que la hace adecuada para inferencia en tiempo real en hardware modesto. No se dispone de informacion detallada sobre innovaciones tecnicas adicionales en la model card mas alla de las propias de YOLOv8.

El entrenamiento se realizo con 100 epocas, paciencia de early stopping de 25 epocas, tamano de batch automatico, resolucion de 1280 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0. No se especifica el numero total de tokens (no aplica) ni el volumen exacto de imagenes de entrenamiento, aunque si se conocen las caracteristicas del dataset: fuerte desequilibrio de clases (car con un 42,21 % y pedestrian con un 23,12 % concentran dos tercios de las anotaciones, mientras que awning-tricycle con 0,95 % y tricycle con 1,40 % son clases raras; la clase others no tiene ninguna instancia anotada en el conjunto de entrenamiento) y alta densidad de objetos pequenos (aproximadamente 53 cajas por imagen, con cerca del 69 % por debajo del 0,1 % del area de la imagen). No consta el uso de tecnicas de alineamiento como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes aereas capturadas desde dron, con clases especificas de VisDrone: pedestrian, people, bicycle, car, van, truck, tricycle, awning-tricycle, bus, motor y others.
- Localizacion y clasificacion de objetos pequenos y densos en escenas de alta resolucion (entrenado a 1280 px).
- Deteccion multiescala, util para escenas con objetos de tamanos muy dispares.
- Inferencia en tiempo real: 1,18 ms por imagen (849 FPS) en la configuracion medida.
- Integracion directa con el ecosistema Ultralytics (API `YOLO.predict`, `val`, exportacion a TensorRT, etc.).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de capacidades de vision-lenguaje ni generacion de texto: es exclusivamente un detector de objetos.

## Casos de uso

- Vigilancia urbana con drones: el modelo puede procesar directo o en tiempo real secuencias de video aereo para contar vehiculos y peatones, aprovechando su baja latencia (1,18 ms por imagen en TensorRT bf16) y su entrenamiento especifico en imagenes de dron a 1280 px.
- Gestion y analisis de trafico: deteccion de coches, autobuses, camiones y furgonetas en imagenes aereas para estimar densidad de trafico o ocupacion de vias; la clase car obtiene el mejor rendimiento (mAP@50 de 79,03), lo que lo hace especialmente adecuado para este escenario.
- Inspeccion de infraestructuras: identificacion de vehiculos y personas en entornos rurales o industriales capturados desde altitud, donde los objetos pequenos predominan.
- Sistemas de alerta temprana en plataformas dron: como primer estadio de un pipeline de deteccion, el modelo nano cabe en hardware embebido o en GPUs de consumo y permite filtrar fotogramas antes de un analisis mas costoso.
- Investigacion en vision artificial: punto de referencia reproducible (receta DetectionBench, semilla fija, misma metrica y evaluacion) para comparar detectores en el reto de objetos pequenos de VisDrone-DET.
- Despliegue en produccion con Ultralytics: exportacion a TensorRT o a otros formatos soportados por la libreria para servir inferencia de baja latencia en entornos con GPU o edge.
- Prototipado rapido de aplicaciones de conteo de personas: util para estimar aforos en eventos al aire libre o espacios urbanos vistos desde dron, aunque con las limitaciones de precision de las clases people y pedestrian.
- Telemetria de flotas de drones: analisis offline de imagenes grabadas para generar inventarios de objetos detectados en zonas de interes.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo en la model card (split de test a 1280 px, validacion de Ultralytics con confianza 0,001 e IoU 0,7; la precision y el recall son al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 39,69 |
| mAP@50-95 (%) | 23,03 |
| Precision (%) | 52,02 |
| Recall (%) | 41,36 |

Comparativa con otros detectores evaluados con la misma receta DetectionBench sobre VisDrone-DET (latencia medida en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red; YOLO a 1280 px y RF-DETR a 640 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,3 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,4 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | no medido |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | no medido |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| YOLOv8s | 43,47 | 25,77 | 56,09 | 44,51 | 2,53 |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,9 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,8 | 23,08 | 51,22 | 41,5 | no medido |
| **YOLOv8n (este modelo)** | **39,69** | **23,03** | **52,02** | **41,36** | **1,18** |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,0 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase del propio modelo:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 38,26 | 15,89 |
| people | 23,61 | 8,37 |
| bicycle | 17,56 | 7,9 |
| car | 79,03 | 50,92 |
| van | 44,74 | 30,65 |
| truck | 45,58 | 29,68 |
| tricycle | 25,4 | 13,75 |
| awning-tricycle | 22,27 | 13,34 |
| bus | 60,1 | 42,9 |
| motor | 40,4 | 16,89 |
| others | 0,0 | 0,0 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Con 3,02 M de parametros, los pesos en precision completa ocupan aproximadamente 12 MB (0,1 GB el repositorio completo), por lo que el consumo de memoria en inferencia es muy reducido y dominado por las activaciones a 1280 px; una estimacion orientativa estaria por debajo de 1 GB en bf16/fp16.
- GPU recomendadas: cualquier GPU moderna con soporte de TensorRT o CUDA. La latencia reportada (1,18 ms, 849 FPS) se midio en una NVIDIA RTX 4070 SUPER con motor TensorRT bf16 y batch 1, sin incluir NMS.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU de consumo actual y tambien en hardware integrado o embebido con soporte de PyTorch/ONNX; no se han publicado medidas especificas para esos dispositivos.
- Opciones de despliegue: Ultralytics (PyTorch, `YOLO.predict`), exportacion a TensorRT (la configuracion medida), y en general los formatos de exportacion soportados por Ultralytics (ONNX, etc.). La model card no menciona despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput estimados: 1,18 ms por imagen y 849 FPS en TensorRT bf16, batch 1, RTX 4070 SUPER, solo red (sin NMS), a 1280 px. La precision del modelo se midio en PyTorch, no sobre el motor bf16.

## Comparativa con modelos similares

Comparacion con alternativas de la misma categoria (detectores ligeros evaluados en VisDrone-DET con la receta DetectionBench; datos tomados de la tabla del autor):

| Modelo | Parametros | mAP@50 | mAP@50-95 | Latencia (ms) | Licencia |
|---|---:|---:|---:|---:|---|
| **YOLOv8n (este modelo)** | 3,2 M | 39,69 | 23,03 | 1,18 | AGPL-3.0 |
| YOLO11n | no disponible | 39,52 | 23,0 | 1,30 | AGPL-3.0 (Ultralytics) |
| YOLO26n | no disponible | 39,9 | 22,95 | 1,32 | no disponible |
| YOLOv10n | no disponible | 39,8 | 23,08 | no medido | no disponible |
| YOLOv9t | no disponible | 40,67 | 23,73 | 1,95 | no disponible |
| RF-DETR Nano | no disponible | 37,92 | 20,88 | 2,31 | no disponible |
| RF-DETR Small | no disponible | 39,13 | 21,68 | 2,36 | no disponible |
| YOLOv8s | no disponible | 43,47 | 25,77 | 2,53 | AGPL-3.0 (Ultralytics) |

En la misma gama de modelos nano, visdrone-yolov8n es el mas rapido de la comparativa (1,18 ms) con un mAP@50-95 (23,03) ligeramente superior al de YOLO11n (23,0), YOLO26n (22,95) y YOLOv10n (23,08), y por debajo de YOLOv9t (23,73). Los modelos RF-DETR de gama nano y small quedan por detras en mAP@50 y mAP@50-95, aunque destacan en precision (por su convencion de mejor F1). Para escenarios que exijan mayor exactitud, las variantes s (YOLOv8s con 25,77 de mAP@50-95) o m (YOLOv8m con 26,94) mejoran el rendimiento a costa de 2,2 a 5,5 veces mas latencia.

## Limitaciones y advertencias

- Fuerte desequilibrio de clases: car (42,21 %) y pedestrian (23,12 %) concentran dos tercios de las anotaciones del conjunto de entrenamiento, mientras que awning-tricycle (0,95 %) y tricycle (1,40 %) son clases raras; el rendimiento en estas ultimas es bajo (mAP@50 de 22,27 y 25,4 respectivamente).
- La clase others tiene cero instancias anotadas en el conjunto de entrenamiento y resulta inutilizable (siempre 0 AP).
- La clase people obtiene un rendimiento pobre (mAP@50 de 23,61 y mAP@50-95 de 8,37), lo que limita aplicaciones de conteo o analisis fino de grupos de personas.
- Alta densidad de objetos pequenos: alrededor de 53 cajas por imagen, con aproximadamente el 69 % de las cajas por debajo del 0,1 % del area de la imagen; la deteccion de objetos muy pequenos o parcialmente ocultos sigue siendo un reto.
- El dataset VisDrone esta licenciado por sus autores bajo CC BY-NC-SA 3.0 (uso no comercial en investigacion unicamente), restriccion que se extiende a cualquier modelo entrenado sobre el, no solo a las imagenes; esto choca con el uso comercial incluso aunque el codigo del modelo sea AGPL-3.0.
- Licencia del modelo: AGPL-3.0, con las obligaciones de copyleft que ello implica para productos derivados o servicios en red.
- Las metricas de precision y recall se reportan a la mejor configuracion F1; la latencia se midio sin incluir NMS y la precision se evaluo en PyTorch, no sobre el motor TensorRT bf16, por lo que las cifras de despliegue real pueden diferir.
- No hay informacion sobre sesgos geograficos o de dominio del dataset (por ejemplo, paises o condiciones de captura concretas) mas alla de las caracteristicas descritas en la model card.
- El modelo no genera texto ni razona: cualquier interpretacion de los resultados o toma de decisiones debe hacerse en capas superiores del sistema, con riesgo de falsos positivos y negativos inherentes a los 39,69 de mAP@50.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov8n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset VisDrone2019-DET: https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Paper VisDrone: https://arxiv.org/abs/1804.07437
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Demo (video de detecciones): https://huggingface.co/dronefreak/visdrone-yolov8n/resolve/main/assets/demo_banner.mp4
- Poster de la demo: https://huggingface.co/dronefreak/visdrone-yolov8n/resolve/main/assets/demo_banner_poster.jpg

# dronefreak/uavdt-yolo11l

## Resumen

`dronefreak/uavdt-yolo11l` es un modelo de deteccion de objetos YOLO11 en su variante *large* (25,4 M de parametros), afinado por el usuario dronefreak sobre el conjunto UAVDT de imagenes aereas captadas desde drones. Su tarea es localizar vehiculos (coche, camion y autobus) en fotogramas de video aereo con objetos muy pequenos, un regimen especialmente dificil para detectores genericos. El modelo se publica como un checkpoint de Ultralytics (`best.pt`) listo para usarse con la libreria `ultralytics` y con pesos exportables a formatos de despliegue como TensorRT.

La relevancia practica es acotada pero clara: forma parte del zoo de modelos de DetectionBench, una receta y evaluacion comunes que comparan mas de 25 detectores (familias YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) sobre el mismo split de test. Con 28,64 de mAP@50 y 17,16 de mAP@50-95, el modelo ocupa una posicion intermedia: por debajo de YOLO26l (32,64 mAP@50) y RF-DETR Medium (33,28), y ligeramente por encima de YOLO11n (28,56) y YOLOv8n (27,80). Su utilidad principal es servir como linea base reproducible y comparable, no como detector listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (Ultralytics), red de deteccion en una etapa basada en CNN |
| Parametros totales | 25.375.129 (25,4 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision por computador) |
| Tipos de cuantizacion | no disponible; el autor reporta latencia con TensorRT bf16 |
| Idiomas soportados | no disponible (modelo de vision, sin componente textual) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch/Ultralytics); exportable a TensorRT y otros formatos de Ultralytics |

## Arquitectura y entrenamiento

El modelo es un YOLO11 *large* de Ultralytics, afinado sobre el split de UAVDT. La model card reporta 25,4 M de parametros y 224,3 GFLOPs a resolucion de entrada de 1024 px. El entrenamiento se realizo con la receta de DetectionBench: 30 epocas configuradas con parada temprana en la epoca 10, paciencia 8, batch de 16, imagenes a 1024 px, optimizador AdamW con tasa de aprendizaje 0,0005 y semilla 0. No se documenta preentrenamiento adicional ni tecnicas de mejora especificas más alla del propio ajuste fino.

El conjunto UAVDT tiene caracteristicas que condicionan el resultado. Los ~40,7 k imagenes etiquetadas provienen de 50 secuencias de video, por lo que los fotogramas consecutivos son casi duplicados y la diversidad efectiva es mucho menor de lo que sugiere el recuento. Hay un desbalance severo de clases: `car` representa el 94,6 % de las cajas, `truck` el 3,1 % y `bus` el 2,3 %. Ademas, los objetos son extraordinariamente pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen (media del 0,26 %). El split de validacion se separa por secuencia (no por fotograma) para evitar fuga de informacion, pero la densidad de instancias por imagen varia entre splits (15,7 en train, 28,0 en valid y 22,7 en test).

## Capacidades

- Deteccion de objetos en una etapa sobre imagenes aereas captadas por drones, con tres clases: `car`, `truck` y `bus`.
- Localizacion de objetos muy pequenos (cajas que ocupan una fraccion minima del fotograma) a resolucion de 1024 px.
- Inferencia de alto rendimiento: el autor reporta 5,11 ms por imagen (196 FPS) con TensorRT bf16 en una RTX 4070 SUPER.
- Integracion directa con la libreria `ultralytics` mediante `YOLO(...)` y `model.predict(...)`.
- Exportacion a formatos de despliegue soportados por Ultralytics (TensorRT, ONNX, etc.), con el caveat de que la latencia reportada es solo de red y no incluye NMS.
- No dispone de capacidades de texto, razonamiento, tool calling, agentes ni multilingues: es un modelo puramente de vision por computador.
- No dispone de salida de segmentacion, pose, clasificacion ni vision-lenguaje; solo cajas delimitadoras.

## Casos de uso

- Linea base reproducible para investigacion en deteccion aerea: el modelo forma parte de un zoo que comparte receta y evaluacion, por lo que sirve para comparar nuevas propuestas contra 25 detectores sobre el mismo split de test de UAVDT.
- Prototipado de vigilancia de trafico con drones: el modelo localiza vehiculos en fotogramas aereos a 1024 px y puede integrarse en pipelines de conteo o seguimiento ligero, aunque la precision reportada es baja para uso operativo.
- Analisis de video aereo en entornos de investigacion: permite extraer cajas de vehiculos en secuencias de UAVDT para estudios de comportamiento o estimacion de densidad, aprovechando la velocidad de inferencia.
- Benchmark de despliegue en hardware consumer: con 25,4 M de parametros y 5,11 ms de latencia en una RTX 4070 SUPER, es util para medir rendimiento de pipelines TensorRT bf16 en GPUs de gama media-alta.
- Comparacion de familias de detectores: permite ajustar YOLO11l frente a variantes YOLO26, RF-DETR, YOLOv9, YOLOv10 y YOLOv8 en un regimen controlado y reproducible.
- Deteccion de vehiculos en imagenes aereas de pequena escala para demostraciones academicas o clases practicas, donde su baja precision no impide ilustrar el funcionamiento de un detector en etapa unica.
- Generacion de etiquetas preliminares para curacion manual: con un umbral de confianza bajo (por ejemplo 0,25), puede producir candidatos que un revisor humano valide, reduciendo el esfuerzo de etiquetado en nuevas secuencias.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT a 1024 px (Ultralytics `val`, conf 0,001, IoU 0,7). Precision y recall se calculan en el umbral de confianza de mejor F1. Miden exactitud en PyTorch, no en el motor bf16.

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 28,64 |
| mAP@50-95 (%) | 17,16 |
| Precision (%) | 34,75 |
| Recall (%) | 34,02 |
| Parametros | 25,4 M |
| FLOPs | 224,3 G @ 1024 px |
| Latencia | 5,11 ms (196 FPS) en RTX 4070 SUPER, TensorRT bf16, batch 1, solo red sin NMS |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 69,98 | 40,06 |
| truck | 8,86 | 6,16 |
| bus | 7,08 | 5,28 |

Comparativa dentro del zoo de UAVDT de DetectionBench (mismo split de test, misma receta; latencia con TensorRT bf16 en RTX 4070 SUPER, solo red, YOLO a 1024 px y RF-DETR a 640 px):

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
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | no medido |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | no medido |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 | no medido |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | no medido |
| **YOLO11l (este modelo)** | **28,64** | **17,16** | **34,75** | **34,02** | **5,11** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,80 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,30 | 31,21 | no medido |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 25,4 M de parametros en bf16, los pesos ocupan aproximadamente 50 MB; a 1024 px de entrada, la memoria de activaciones domina y situa el consumo tipico en el rango de 1 a 2 GB en GPUs modernas.
- GPUs recomendadas: el autor reporta latencias con TensorRT bf16 en una RTX 4070 SUPER. No se publican mediciones en A100, H100 ni otras GPUs.
- Cabe en GPU consumer: si; el modelo de 25,4 M de parametros y 50 MB de pesos es compatible con practicamente cualquier GPU consumer reciente. El punto critico es la resolucion de 1024 px, no el tamano del modelo.
- Opciones de despliegue: Ultralytics (PyTorch) para inferencia y evaluacion, exportacion a TensorRT, ONNX y otros formatos soportados por la libreria. No se documenta soporte de llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision.
- Latencia y throughput estimados: 5,11 ms por imagen (196 FPS) con TensorRT bf16, batch 1, solo red y sin NMS, en RTX 4070 SUPER. No se publican mediciones con NMS ni en otros lotes.

## Comparativa con modelos similares

Los modelos comparables del mismo zoo comparten dataset, receta y evaluacion, lo que permite comparacion directa.

| Modelo | Parametros | Resolucion | mAP@50 | mAP@50-95 | Precision | Recall | Licencia |
|---|---|---:|---:|---:|---:|---:|---|
| YOLO11l (este) | 25,4 M | 1024 px | 28,64 | 17,16 | 34,75 | 34,02 | AGPL-3.0 |
| YOLO11m | no disponible | 1024 px | 30,47 | 17,71 | 37,70 | 37,01 | AGPL-3.0 |
| YOLO11x | no disponible | 1024 px | 31,05 | 18,31 | 37,40 | 36,38 | AGPL-3.0 |
| YOLO26l | no disponible | 1024 px | 32,64 | 18,75 | 40,17 | 36,45 | no disponible |
| RF-DETR Medium | no disponible | 640 px | 33,28 | 20,54 | 73,03 | 70,03 | no disponible |

Observaciones derivadas de estos datos: YOLO11l queda por debajo de variantes mas ligeras de la misma familia como YOLO11m y YOLO11s en esta tarea concreta; RF-DETR Medium supera a YOLO11l en todas las metricas de exactitud y lo hace a menor resolucion (640 px frente a 1024 px). La precision y el recall de los modelos RF-DETR (73,03 y 70,03) son mas del doble que los de YOLO11l, con la salvedad de que precision y recall se calculan bajo la convencion de mejor F1 de cada framework. No hay datos publicados para YOLO11l en benchmarks fuera de UAVDT.

## Limitaciones y advertencias

- Los valores absolutos de mAP son bajos: 28,64 de mAP@50 y 17,16 de mAP@50-95. El propio autor advierte que las cifras deben leerse como comparacion relativa entre modelos y no como un detector de calidad de produccion.
- Desbalance severo de clases: `car` concentra el 94,6 % de las cajas y alcanza 69,98 de mAP@50, mientras que `truck` (8,86) y `bus` (7,08) tienen un rendimiento muy bajo. El escaso numero de ejemplos de las clases minoritarias hace que sus metricas sean poco fiables.
- Objetos extremadamente pequenos: la caja mediana cubre solo el 0,14 % del area de la imagen. Es un regimen dificil para cualquier arquitectura y limita la utilidad del modelo fuera de condiciones similares.
- Datos derivados de video: las ~40,7 k imagenes provienen de 50 secuencias, con fotogramas casi duplicados. La diversidad efectiva es mucho menor de lo que indica el recuento de imagenes.
- Densidades distintas por split: 15,7 instancias por imagen en train, 28,0 en valid y 22,7 en test, porque los splits contienen secuencias diferentes. Las metricas de validacion no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft al distribuir o modificar el modelo en productos de red, lo que condiciona el uso comercial.
- Restriccion del dataset UAVDT: se distribuye solo "for research purpose only" y sin permiso de redistribucion; por eso no se replica en el Hub y debe obtenerse de la fuente oficial revisando sus terminos.
- La latencia reportada (5,11 ms) es solo de red y no incluye NMS, aunque las variantes YOLOv8, YOLOv9 y YOLO11 si lo requieren en produccion.
- La exactitud se midio en PyTorch, no sobre el motor bf16 de TensorRT, lo que puede introducir diferencias numericas menores en despliegue.
- No se han publicado resultados de benchmarks fuera de UAVDT (COCO, etc.) en la informacion disponible, ni tampoco verificacion independiente de las metricas declaradas.
- No hay informacion sobre sesgos ni sobre comportamiento en entornos distintos a imagenes aereas de drone (camaras en tierra, resoluciones distintas, otras clases de vehiculos).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11l
- Dataset UAVDT: https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Paper referenciado en los tags (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Recursos audiovisuales de demostracion citados en la model card:
  - https://huggingface.co/dronefreak/uavdt-yolo11l/resolve/main/assets/demo_banner.mp4
  - https://huggingface.co/dronefreak/uavdt-yolo11l/resolve/main/assets/demo_banner_poster.jpg
- Matriz de confusion: https://huggingface.co/dronefreak/uavdt-yolo11l/blob/main/confusion_matrix_normalized.png

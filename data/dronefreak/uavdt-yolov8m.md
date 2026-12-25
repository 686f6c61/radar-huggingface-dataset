# dronefreak/uavdt-yolov8m

## Resumen

`dronefreak/uavdt-yolov8m` es un ajuste fino (fine-tuning) de YOLOv8m, el detector de objetos de la familia Ultralytics, especializado en deteccion de vehiculos en imagenes aereas capturadas por drones (UAV). Lo publica el usuario `dronefreak` como parte de un zoo de modelos de deteccion entrenados con una receta comun denominada DetectionBench sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking).

El modelo resuelve un problema concreto: la deteccion de objetos muy pequenos (vehiculos) en secuencias de video aereo, un regimen dificil donde la mediana de las cajas anotadas cubre solo el 0,14 % del area de la imagen. Cuenta con 25,89 millones de parametros, procesa imagenes a 1024 px y reporta un mAP@50 de 31,42 % y un mAP@50-95 de 18,8 % en el split de test, con una latencia de red de 4,16 ms (240 FPS) en TensorRT bf16 sobre una RTX 4070 SUPER.

Su relevancia actual es doble: por un lado, ofrece un punto de partida listo para usar con la API de Ultralytics; por otro, su model card publica una comparativa extensa y homogenea frente a otras 27 configuraciones (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR), lo que permite contextualizar el rendimiento real en este regimen de objetos pequenos. La licencia AGPL-3.0 y el uso exclusivamente investigador del dataset condicionan fuertemente su aplicabilidad en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de objetos tipo anchor-free, red neuronal convolucional de una sola etapa, Ultralytics) |
| Parametros totales | 25.891.177 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada de imagen a 1024 px en evaluacion) |
| Tipos de cuantizacion | No disponible (la model card reporta latencia con TensorRT bf16; no se listan cuantizaciones publicadas) |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (tag del repo); la model card descarga `best.pt` (formato PyTorch/Ultralytics) |

## Arquitectura y entrenamiento

El modelo parte de `Ultralytics/YOLOv8` en su variante mediana (m) y se ajusta sobre el conjunto UAVDT. YOLOv8 es un detector de una sola etapa con cabeza anchor-free y asignacion dinamica de etiquetas; el repositorio ocupa 0,2 GB y los metadatos del Hub declaran 25,89 M de parametros y un coste de 202,0 GFLOPs a 1024 px segun la model card.

El entrenamiento se realizo con la receta de DetectionBench: 30 epocas configuradas, parada efectiva en la epoca 11 con paciencia 8, batch automatico, resolucion de 1024 px, optimizador AdamW con lr 0,0005 y semilla 0. El conjunto de datos tiene aproximadamente 40,7k imagenes etiquetadas derivadas de 50 secuencias de video; las 50 secuencias de solo seguimiento (tracking) se excluyen por no tener etiquetas de deteccion. El split de validacion se separa por secuencia, no por fotograma, para evitar fuga de datos. No se menciona RLHF, DPO ni tecnicas de refuerzo: es un ajuste supervisado estandar de deteccion, con tres clases (`car`, `truck`, `bus`).

## Capacidades

- Deteccion de objetos en imagenes aereas o capturas de drone, con tres clases: coche, camion y autobus.
- Deteccion de objetos muy pequenos a 1024 px (mediana de caja de 0,14 % del area de imagen).
- Inferencia integrable via Ultralytics (`YOLO` de la libreria `ultralytics`) con `predict` y visualizacion directa.
- Exportacion y ejecucion con TensorRT en precision bf16 (latencia medida: 4,16 ms por imagen en red, sin NMS).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente de vision.
- Sin capacidades multilingues ni de texto; no hay modo thinking ni vision multimodal generativa.

## Casos de uso

- **Vigilancia de trafico desde un drone:** el modelo detecta vehiculos en fotogramas a 1024 px y puede alimentar un contador de trafico por clase, aprovechando su baja latencia (240 FPS en TensorRT bf16) para procesar video casi en tiempo real.
- **Analisis forense de secuencias UAVDT:** al estar entrenado y evaluado en la distribucion exacta de UAVDT, es util como baseline de investigacion para comparar nuevos detectores en objetos pequenos con la misma receta.
- **Monitorizacion de ocupacion en carreteras aéreas:** las detecciones de clase `car` (mAP@50 de 71,24 %) permiten estimar densidad vehicular en tramos captados por drone, aunque la precision sobre camion y autobus es baja.
- **Prototipado rapido con Ultralytics:** el snippet de la model card descarga `best.pt` con `hf_hub_download` y ejecuta `model.predict("image.jpg", conf=0.25)`; ideal para validar un pipeline de deteccion en minutos.
- **Benchmark interno de arquitecturas de deteccion:** la tabla comparativa del zoo (YOLOv8, v9, v10, 11, 26, RF-DETR) sirve para elegir arquitectura segun el compromiso mAP/latencia en regimen de objetos pequenos.
- **Investigacion academica en deteccion aerea:** con licencia AGPL-3.0 y dataset de uso exclusivamente investigador, encaja en trabajos academicos que requieran un detector de referencia sobre UAVDT.
- **Deteccion en entornos con recursos GPU moderados:** 25,9 M de parametros y 0,2 GB de repo permiten ejecutarlo en GPUs de consumo como la RTX 4070 SUPER donde se midio la latencia.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo sobre el split de test de UAVDT (1024 px, `val` de Ultralytics con conf 0,001 e IoU 0,7; precision y recall en el mejor F1; la exactitud se midio en PyTorch, no en el motor bf16). Los datos no estan verificados (`verified: false`).

| Metrica | Valor |
|---|---:|
| mAP@50 (%) | 31,42 |
| mAP@50-95 (%) | 18,8 |
| Precision (%) | 40,27 |
| Recall (%) | 37,79 |
| Parametros | 25,9 M |
| FLOPs | 202,0 B @ 1024 px |
| Latencia | 4,16 ms (240 FPS), TensorRT bf16, lote 1, RTX 4070 SUPER, solo red, sin NMS |

Resultados por clase:

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---:|---:|
| car | 71,24 | 39,93 |
| truck | 7,22 | 4,88 |
| bus | 15,8 | 11,6 |

Comparativa del zoo UAVDT reportada por el autor (mismas condiciones; latencia en TensorRT bf16, RTX 4070 SUPER, red sin NMS; YOLO a 1024 px, RF-DETR a 640 px; guion = no medido):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 | 4,03 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 | 2,43 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 | 1,79 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 | 2,31 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 | 10,00 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 | 5,13 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 | 2,37 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 | 2,35 |
| **YOLOv8m (este modelo)** | **31,42** | **18,8** | **40,27** | **37,79** | **4,16** |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 | 3,95 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | - |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 | 4,98 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 | 1,46 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 | - |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 | - |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 | 6,73 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 | 1,69 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 | 0,98 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 | 7,47 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 | - |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 | 5,11 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | 32,54 | 23,43 |
| YOLOv8n | 27,8 | 15,34 | 35,42 | 33,61 | 0,83 |
| YOLOv10n | 27,17 | 15,16 | 33,3 | 31,21 | - |
| YOLOv8s | 27,12 | 15,33 | 34,65 | 31,87 | 1,75 |

## Requisitos de hardware

- **VRAM estimada:** no disponible de forma explicita; con 25,9 M de parametros y 202 GFLOPs a 1024 px, el modelo es pequeno para una GPU moderna, pero no se publica un valor medido de memoria.
- **GPU recomendadas:** la model card reporta latencias en una RTX 4070 SUPER con TensorRT bf16 (lote 1). No se indican A100, H100 ni otras.
- **GPU de consumo:** si cabe en GPUs consumer como la RTX 4070 SUPER usada en las mediciones; no se aportan datos de otras tarjetas.
- **Despliegue:** Ultralytics (`YOLO` de `ultralytics`) en Python; ejecucion con TensorRT bf16; exportacion y cuantizacion adicionales no estan documentadas mas alla de lo indicado.
- **Latencia y throughput:** 4,16 ms por imagen y ~240 FPS en TensorRT bf16, solo red y sin NMS, en RTX 4070 SUPER a 1024 px.
- **Formato de descarga:** `best.pt` (PyTorch) via `hf_hub_download`; el repo ocupa 0,2 GB.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| **dronefreak/uavdt-yolov8m** | 31,42 | 18,8 | 4,16 | 25,9 M | AGPL-3.0 | Hugging Face (`dronefreak/uavdt-yolov8m`) |
| YOLO26m (zoo DetectionBench) | 33,43 | 19,56 | 4,03 | no disponible | no disponible | modelo del zoo UAVDT del autor |
| RF-DETR Medium (zoo DetectionBench) | 33,28 | 20,54 | 2,43 | no disponible | no disponible | modelo del zoo UAVDT del autor |
| YOLOv9s (zoo DetectionBench) | 31,82 | 18,71 | 2,35 | no disponible | no disponible | modelo del zoo UAVDT del autor |
| YOLO11m (zoo DetectionBench) | 30,47 | 17,71 | 3,95 | no disponible | no disponible | modelo del zoo UAVDT del autor |

En la tabla comparativa del autor, YOLOv8m queda en novena posicion de 28 configuraciones evaluadas: por debajo de YOLO26m, RF-DETR Medium, YOLO26s, RF-DETR Nano, YOLO26x, YOLO26l, RF-DETR Small y YOLOv9s, y por encima de YOLO11x, YOLO11m, YOLOv8x y el resto.

## Limitaciones y advertencias

- **Desequilibrio severo de clases:** `car` concentra el 94,6 % de las cajas anotadas frente al 3,1 % de `truck` y el 2,3 % de `bus`; el rendimiento en las clases minoritarias es muy bajo (truck: 7,22 % mAP@50) y se mide sobre muy pocos ejemplos.
- **Regimen de objetos muy pequenos:** la mediana de caja ocupa el 0,14 % del area de imagen; los valores absolutos de mAP son bajos para todas las arquitecturas y, segun el autor, deben leerse como comparativa relativa, no como detector de calidad de produccion.
- **Fotogramas muy correlacionados:** las ~40,7k imagenes etiquetadas provienen de 50 secuencias de video, por lo que la diversidad efectiva es mucho menor de lo que sugiere el conteo.
- **Densidad distinta por split:** 15,7 instancias por imagen en entrenamiento, 28,0 en validacion y 22,7 en test; las metricas de validacion no son directamente predictivas de test y las de test corresponden al autor sin verificacion independiente.
- **Metricas no verificadas:** el `model-index` marca todos los valores como `verified: false`; las cifras de exactitud se midieron en PyTorch, no sobre el motor bf16.
- **Licencia AGPL-3.0:** obliga a liberar codigo derivado en determinados usos y es una restriccion relevante para integracion comercial cerrada.
- **Datos solo para investigacion:** UAVDT se distribuye "for research purpose only" sin concesion de redistribucion; el dataset no se replica en el repo y debe obtenerse de la fuente oficial, revisando sus condiciones antes de cualquier uso productivo.
- **Alcance limitado:** solo tres clases, sin deteccion de peatones ni otros objetos; no aplica a dominios de camara fija o escenas no aereas sin evaluacion adicional.
- **Latencia sin NMS:** los 4,16 ms excluyen el postprocesado NMS, por lo que el tiempo real de un pipeline completo sera mayor.

## Enlaces

- Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8m
- Dataset UAVDT en el Hub: https://huggingface.co/datasets/dronefreak/UAVDT
- Codigo y receta DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLOv8 (Ultralytics): https://huggingface.co/Ultralytics/YOLOv8
- Demo banner (assets del repo): https://huggingface.co/dronefreak/uavdt-yolov8m/resolve/main/assets/demo_banner.mp4

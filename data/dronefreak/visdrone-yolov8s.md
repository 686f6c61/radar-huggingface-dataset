# dronefreak/visdrone-yolov8s

## Resumen
`dronefreak/visdrone-yolov8s` es un detector de objetos YOLOv8s afinado sobre el conjunto VisDrone2019-DET para deteccion en imagenes aereas captadas desde dron. Lo publica el usuario dronefreak dentro del proyecto DetectionBench, que agrupa una familia de detectores (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) entrenados con la misma receta y evaluados con el mismo protocolo.

El modelo parte de Ultralytics/YOLOv8s, con 11,2 millones de parametros, y se ha ajustado durante 100 epocas a resolucion de 1280 px sobre las 10 clases de VisDrone-DET (peaton, persona, bicicleta, coche, furgoneta, camion, triciclo, ciclomotor, autobus, etc.). En el split de test obtiene 43,47 de mAP@50 y 25,77 de mAP@50-95, con 56,09 de precision y 44,51 de recall.

Su interes practico esta en dos frentes: por un lado, sirve como linea base reproducible y documentada para deteccion de objetos pequenos en vistas aereas; por otro, advierte explicitamente de las limitaciones del dominio (desbalance extremo de clases, objetos diminutos y una clase `others` sin instancias en entrenamiento) y del licenciamiento no comercial del dataset original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (familia Ultralytics YOLOv8, red convolutional de deteccion en una etapa) |
| Parametros totales | 11.159.889 (11,2 M segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrenamiento 1280 px |
| Tipos de cuantizacion | bf16 (motor TensorRT empleado en la medicion de latencia); no se documentan otras |
| Idiomas soportados | No disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 (con la restriccion derivada del dataset VisDrone, CC BY-NC-SA 3.0) |
| Formato de pesos | Safetensors en el repositorio del Hub; pesos PyTorch `best.pt` para Ultralytics |
| Libreria | Ultralytics |
| Tarea (pipeline) | object-detection |
| Tamano del repositorio | 0,2 GB |
| Modelo base | Ultralytics/YOLOv8 |
| Entrenamiento | 100 epocas, paciencia 25, batch automatico, 1280 px, SGD con lr 0,01, semilla 0 |
| FLOPs | 114,4 B @ 1280 px |

## Arquitectura y entrenamiento
Se trata de un detector YOLOv8 en su variante small, una arquitectura convolucional de una sola etapa con extractor de caracteristicas tipo CSP, cuello PAN-FPN y cabeza desacoplada de deteccion. El modelo hereda los pesos preentrenados de Ultralytics/YOLOv8 y se reentrena sobre VisDrone2019-DET en su variante de deteccion, siguiendo la receta comun del proyecto DetectionBench: 100 epocas con paciencia de 25, batch automatico, resolucion de 1280 px, optimizador SGD con tasa de aprendizaje 0,01 y semilla 0.

El conjunto de entrenamiento presenta un desbalance severo: `car` concentra el 42,21 % de las cajas anotadas y `pedestrian` el 23,12 %, mientras que `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) son clases raras. La clase `others` no tiene ninguna instancia anotada en entrenamiento. Ademas, la densidad de objetos es muy alta (unas 53 cajas por imagen) y aproximadamente el 69 % de las cajas cubren menos del 0,1 % del area de la imagen, lo que refleja el reto de deteccion de objetos pequenos a gran altitud. No se documenta en la informacion disponible el uso de tecnicas adicionales como RLHF, DPO o decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades
- Deteccion de objetos en imagenes aereas tomadas desde dron, con 10 clases del dominio VisDrone-DET.
- Localizacion de objetos muy pequenos a resolucion de 1280 px (peatones, vehiculos, ciclomotores, etc.).
- Salida de cajas delimitadoras con puntuaciones de confianza; permite umbral de confianza configurable (la demo usa `conf=0.25`).
- Inferencia de una sola etapa apta para procesamiento en tiempo casi real (2,53 ms por imagen en TensorRT bf16 sobre RTX 4070 SUPER, sin incluir NMS).
- Integracion sencilla con la libreria Ultralytics (carga via `hf_hub_download` y `YOLO.predict`).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso, capacidades multilingues, audio ni vision generalista; es un detector puro.

## Casos de uso
- Inspeccion de trafico aereo con dron: el modelo detecta y clasifica vehiculos (coche, furgoneta, camion, autobus, ciclomotor) en fotogramas aereos a 1280 px, adecuado para conteo vehicular y analisis de congestion dado su rendimiento de 395 FPS en RTX 4070 SUPER.
- Conteo y localizacion de peatones en espacios publicos: con un mAP@50 de 43,83 en la clase `pedestrian`, permite estimar aglomeraciones o afluencia en imagenes aereas, util para planificacion urbana y seguridad.
- Vigilancia de infraestructuras criticas: deteccion de vehiculos y personas en entornos con vision aerea para monitorizar accesos, aparcamientos o zonas restringidas, usando la precision de 56,09 y el recall de 44,51 como umbrales para calibrar alertas.
- Linea base en investigacion de deteccion de objetos pequenos: el proyecto DetectionBench y la tabla comparativa permiten emplear este modelo como referencia reproducible (misma receta y mismo split de test) al evaluar nuevas arquitecturas.
- Analisis de movilidad urbana: uso en pipelines de videovigilancia aerea para extraer series temporales de ocupacion de calzada, dado el buen rendimiento en clases frecuentes como `car` (mAP@50 de 81,99) y `bus` (62,63).
- Prototipado rapido en aplicaciones de dron con Ultralytics: la carga en una sola linea y la compatibilidad con `best.pt` permiten integrar el detector en scripts de Python para pruebas de concepto de vision aerea, aunque con la restriccion de uso no comercial derivada del dataset.

## Benchmarks y rendimiento
Resultados declarados por el autor sobre el split de test de VisDrone-DET (evaluacion con `val` de Ultralytics, conf 0,001, IoU 0,7; precision y recall al mejor F1):

| Metrica | Valor |
|---|---:|
| mAP@50 | 43,47 |
| mAP@50-95 | 25,77 |
| Precision | 56,09 |
| Recall | 44,51 |

Comparativa dentro del zoo de DetectionBench (misma receta y evaluacion; latencia TensorRT bf16, batch 1, RTX 4070 SUPER, red solo, YOLO a 1280 px):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall | Latencia (ms) |
|---|---:|---:|---:|---:|---:|
| YOLO26m | 49,11 | 29,24 | 60,21 | 49,76 | 6,31 |
| YOLO11m | 48,03 | 28,56 | 59,34 | 48,30 | 6,14 |
| YOLOv9m | 47,62 | 28,52 | 59,26 | 48,40 | 7,75 |
| YOLOv10m | 46,73 | 27,72 | 59,23 | 47,35 | – |
| YOLOv8m | 45,47 | 26,94 | 57,86 | 46,39 | 6,49 |
| YOLOv9s | 45,38 | 26,95 | 56,95 | 46,19 | 3,31 |
| YOLO26s | 44,87 | 26,43 | 56,44 | 45,41 | 2,65 |
| YOLOv10s | 44,51 | 26,28 | 55,97 | 45,61 | – |
| YOLO11s | 43,64 | 25,88 | 54,48 | 45,01 | 2,49 |
| **YOLOv8s (este modelo)** | **43,47** | **25,77** | **56,09** | **44,51** | **2,53** |
| YOLOv9t | 40,67 | 23,73 | 52,84 | 41,78 | 1,95 |
| YOLO26n | 39,90 | 22,95 | 51,14 | 42,08 | 1,32 |
| YOLOv10n | 39,80 | 23,08 | 51,22 | 41,50 | – |
| YOLOv8n | 39,69 | 23,03 | 52,02 | 41,36 | 1,18 |
| RF-DETR Medium | 39,62 | 21,99 | 70,62 | 46,76 | 2,42 |
| YOLO11n | 39,52 | 23,00 | 51,49 | 41,02 | 1,30 |
| RF-DETR Small | 39,13 | 21,68 | 64,38 | 49,47 | 2,36 |
| RF-DETR Nano | 37,92 | 20,88 | 69,02 | 46,21 | 2,31 |

Resultados por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| pedestrian | 43,83 | 18,75 |
| people | 27,18 | 10,09 |
| bicycle | 22,34 | 10,13 |
| car | 81,99 | 53,56 |
| van | 47,71 | 33,21 |
| truck | 50,00 | 33,68 |
| tricycle | 30,14 | 17,70 |
| awning-tricycle | 23,52 | 14,78 |
| bus | 62,63 | 45,78 |
| motor | 45,32 | 20,06 |
| others | 0,00 | 0,00 |

## Requisitos de hardware
- VRAM estimada para inferencia: no se proporciona un dato explicito; con 11,2 M de parametros y 1280 px de entrada cabe holgadamente en GPU consumer actuales (referencia medida: RTX 4070 SUPER).
- GPU recomendadas: RTX 4070 SUPER (medicion oficial: 2,53 ms por imagen, 395 FPS en TensorRT bf16, batch 1, sin NMS); probablemente funciona bien en cualquier GPU Ampere/Ada/Hopper (A100, H100, RTX 4090) con margen sobrado.
- Cabida en GPU consumer: si, dado el tamano de 11,2 M de parametros y 0,2 GB de repositorio.
- Opciones de despliegue: libreria Ultralytics (`YOLO.predict`), exportacion a TensorRT (formato empleado en la medicion), y presumiblemente formatos adicionales soportados por Ultralytics (ONNX, etc.) aunque no se documentan en la informacion disponible.
- Latencia y throughput: 2,53 ms por imagen y 395 FPS en RTX 4070 SUPER con TensorRT bf16 (red sola, batch 1, sin NMS). No se documentan cifras para otras GPUs ni para PyTorch.

## Comparativa con modelos similares

| Modelo | mAP@50 | mAP@50-95 | Latencia (ms) | Parametros | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|---|
| YOLOv8s (este) | 43,47 | 25,77 | 2,53 | 11,2 M | AGPL-3.0 (+ CC BY-NC-SA 3.0 del dataset) | Hugging Face, via Ultralytics |
| YOLO11s | 43,64 | 25,88 | 2,49 | No disponible | No disponible | En el zoo de DetectionBench |
| YOLOv10s | 44,51 | 26,28 | – | No disponible | No disponible | En el zoo de DetectionBench |
| YOLO26s | 44,87 | 26,43 | 2,65 | No disponible | No disponible | En el zoo de DetectionBench |
| YOLOv8m | 45,47 | 26,94 | 6,49 | No disponible | AGPL-3.0 (familia YOLOv8) | En el zoo de DetectionBench |
| RF-DETR Small | 39,13 | 21,68 | 2,36 | No disponible | No disponible | En el zoo de DetectionBench |

En la categoria de modelos pequenos (sufijo `s`), YOLOv8s queda ligeramente por debajo de YOLO11s, YOLOv10s y YOLO26s en mAP, pero con una latencia comparable. La version `m` de YOLOv8 ofrece +2,0 de mAP@50 a costa de mas que duplicar la latencia (6,49 ms frente a 2,53 ms).

## Limitaciones y advertencias
- Desbalance extremo de clases: `car` y `pedestrian` suponen dos tercios de las cajas anotadas; clases como `awning-tricycle` (0,95 %) y `tricycle` (1,40 %) tienen rendimiento bajo.
- La clase `others` no tiene instancias en entrenamiento y su AP es siempre 0; no debe usarse en produccion.
- Riesgo de falsos negativos en objetos muy pequenos (aproximadamente el 69 % de las cajas cubren menos del 0,1 % del area) y en escenas con alta densidad (unas 53 cajas por imagen).
- Limitacion de dominio: el modelo esta afinado para imagenes aereas de VisDrone y no se garantiza su rendimiento en vision terrestre, otras camaras o condiciones climaticas distintas.
- Licencia AGPL-3.0 del modelo combinada con la restriccion CC BY-NC-SA 3.0 del dataset VisDrone: el autor advierte de que el uso del dataset es solo para investigacion no comercial, y esa restriccion se extiende a cualquier modelo entrenado con el. Es imprescindible revisarlo antes de un uso comercial.
- Las metricas declaradas no estan verificadas (`verified: false` en el model-index) y se han medido en PyTorch, no sobre el motor bf16 de TensorRT.
- No se documentan sesgos demograficos ni linguisticos (no aplican), pero el sesgo de clases del dataset puede trasladarse a las predicciones.
- No se documentan idiomas ni contexto; el modelo es exclusivamente de vision.

## Enlaces
- Hugging Face: https://huggingface.co/dronefreak/visdrone-yolov8s
- Dataset VisDrone2019-DET (Voxel51): https://huggingface.co/datasets/Voxel51/VisDrone2019-DET
- Proyecto DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper VisDrone (arXiv:1804.07437): https://arxiv.org/abs/1804.07437
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Modelo base Ultralytics/YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Demo (video en la model card): https://huggingface.co/dronefreak/visdrone-yolov8s/resolve/main/assets/demo_banner.mp4

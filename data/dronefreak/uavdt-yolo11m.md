# dronefreak/uavdt-yolo11m

## Resumen

`dronefreak/uavdt-yolo11m` es un modelo de detección de objetos basado en YOLO11m (Ultralytics) y ajustado con el conjunto de datos UAVDT para detectar vehículos (coche, camión y autobús) en imágenes aéreas capturadas desde drones. Lo publica el usuario `dronefreak` en Hugging Face y está pensado para experimentación en visión por computador aplicada a vigilancia de tráfico y análisis de imágenes UAV.

El modelo parte de los pesos preentrenados de YOLO11 y se reentrena siguiendo la receta del repositorio DetectionBench, con 30 épocas planificadas (detenido en la 14 por paciencia), resolución de 1024 px y optimizador AdamW con tasa de aprendizaje 0,0005. Cuenta con 20,1 millones de parámetros y un coste de 175,4 GFLOPs a 1024 px, lo que lo sitúa en la gama media de la familia YOLO11.

Es relevante porque aporta una referencia reproducible de detección de objetos pequeños en un dominio especialmente difícil (objetos que ocupan de media un 0,26 % del área de la imagen) y permite comparar arquitecturas YOLO y RF-DETR bajo una misma receta. Sus métricas absolutas son bajas, por lo que debe entenderse como una línea base de investigación más que como un detector listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11m (detector de objetos de una etapa, red con backbone y cabeza de detección) |
| Parametros totales | 20.101.273 (20,1 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible de forma explícita; el autor reporta latencia con TensorRT en bf16; al ser pesos PyTorch es compatible con las cuantizaciones habituales de Ultralytics (FP16/INT8) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo del Hub; el ejemplo de uso descarga `best.pt` (PyTorch) |
| Tarea | object-detection (pipeline de Hugging Face: object-detection) |
| Libreria | ultralytics |
| Dataset de entrenamiento | UAVDT (`dronefreak/UAVDT`) |
| Modelo base | Ultralytics/YOLO11 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de YOLO11m de Ultralytics, un detector de objetos convolucional de una etapa entrenado originalmente sobre datos generales y especializado aquí en imágenes aéreas de drones. La evaluación y el entrenamiento siguen la receta del repositorio DetectionBench, que unifica la comparación entre distintas familias de modelos (YOLO26, YOLO11, YOLOv8, YOLOv9, YOLOv10, RF-DETR) sobre el mismo conjunto y protocolo.

El entrenamiento se realizó durante 30 épocas planificadas, aunque se detuvo en la 14 por paciencia 8, con tamaño de lote automático, resolución de 1024 px, optimizador AdamW, tasa de aprendizaje 0,0005 y semilla 0. El conjunto UAVDT contiene unas 40,7 mil imágenes etiquetadas provenientes de 50 secuencias de vídeo, con un fuerte desequilibrio de clases: los coches representan el 94,6 % de las cajas, mientras que camiones (3,1 %) y autobuses (2,3 %) son clases minoritarias. La validación se separa por secuencia (no por fotograma) para evitar fugas de datos, y los objetos son extremadamente pequeños (la caja mediana ocupa un 0,14 % del área de la imagen).

## Capacidades

- Detección de objetos en imágenes aéreas capturadas por drones, con tres clases: `car`, `truck` y `bus`.
- Detección de objetos pequeños, diseñada para escenarios donde la mediana de la caja ocupa el 0,14 % del área de la imagen.
- Inferencia en una sola pasada con salida de cajas, clases y puntuaciones de confianza.
- Uso en vídeo a través del procesamiento fotograma a fotograma (el entrenamiento proviene de secuencias de vídeo).
- Integración directa con la librería Ultralytics (API `YOLO.predict`) y con el Hub de Hugging Face.
- Exportación potencial a otros formatos compatibles con Ultralytics (el autor reporta latencia con TensorRT bf16); no se documentan otras capacidades como segmentación, pose, tool calling o generación de texto.

## Casos de uso

- Vigilancia de tráfico aéreo: procesar fotogramas de vídeo de drones para contar y localizar coches, camiones y autobuses en carreteras y zonas urbanas, aprovechando que el modelo está ajustado exactamente a ese dominio.
- Línea base de investigación en detección de objetos pequeños: usar las métricas del modelo como referencia reproducible frente a otras arquitecturas evaluadas con la misma receta DetectionBench.
- Evaluación comparativa de arquitecturas: integrar el modelo en un pipeline de benchmarking junto a YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR para decidir qué familia conviene en un caso concreto.
- Prototipado de analítica de afluencia en aparcamientos o recintos captados desde dron, aprovechando la clase `car` que concentra la mayor parte de los datos de entrenamiento.
- Investigación académica sobre desequilibrio de clases: estudiar estrategias de muestreo o pérdidas ponderadas al ver la brecha entre `car` (72,5 de mAP@50) y las clases minoritarias (en torno a 9).
- Despliegue en entornos de baja latencia con TensorRT bf16: el autor mide 3,95 ms por inferencia (unas 253 FPS) a 1024 px en una RTX 4070 SUPER, lo que permite exploración en tiempo real en hardware de gama media.
- Preetiquetado asistido: usar el modelo para generar propuestas iniciales de cajas que luego un anotador revise, reduciendo el coste de etiquetado en nuevos conjuntos de vídeo UAV.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split de test de UAVDT:

| Metrica | Valor |
|---|---:|
| mAP@50 | 30,47 |
| mAP@50-95 | 17,71 |
| Precision (mejor F1) | 37,7 |
| Recall (mejor F1) | 37,01 |
| Latencia (TensorRT bf16, batch 1, RTX 4070 SUPER, sin NMS) | 3,95 ms (253 FPS) |
| FLOPs | 175,4 GFLOPs @ 1024 px |
| Parametros | 20,1 M |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| car | 72,5 | 40,21 |
| truck | 9,33 | 6,0 |
| bus | 9,58 | 6,91 |

Comparativa con otros modelos del zoo UAVDT (misma receta DetectionBench, split de test):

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
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 | 4,16 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 | 10,01 |
| **YOLO11m (este modelo)** | **30,47** | **17,71** | **37,7** | **37,01** | **3,95** |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 | 11,71 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 | – |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 | 0,89 |

Nota: la precisión y el recall siguen la convención de mejor F1 de cada framework. La latencia se mide con TensorRT bf16, batch 1, en RTX 4070 SUPER, solo red (sin NMS); YOLO a 1024 px y RF-DETR a 640 px. Un guion indica que no se midió.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Para un modelo de 20,1 M de parámetros en FP16, la inferencia en batch 1 requiere típicamente menos de 2 GB de VRAM; valores exactos no documentados.
- GPU de referencia del autor: NVIDIA RTX 4070 SUPER, con 3,95 ms por inferencia (253 FPS) usando TensorRT en bf16 a 1024 px.
- Cabe en GPU de consumo: sí, con toda probabilidad en tarjetas de la gama RTX 3060/4060 y superiores; el autor lo ejecuta en una RTX 4070 SUPER.
- Opciones de despliegue: la librería Ultralytics (PyTorch) y la exportación a TensorRT bf16 están documentadas directamente; al ser un formato estándar de Ultralytics, es habitual su exportación a ONNX y otros runtimes, aunque el autor no lo detalla.
- Latencia y throughput: 3,95 ms por imagen (253 FPS) en RTX 4070 SUPER, batch 1, solo red y sin NMS. La precisión se midió en PyTorch, no sobre el motor bf16 de TensorRT.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 | Latencia (ms) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| dronefreak/uavdt-yolo11m | 20,1 M | 30,47 | 17,71 | 3,95 | AGPL-3.0 | Hugging Face (ultralytics) |
| YOLO26m (misma receta) | no disponible | 33,43 | 19,56 | 4,03 | no disponible en la información | zoo UAVDT de DetectionBench |
| RF-DETR Medium (misma receta) | no disponible | 33,28 | 20,54 | 2,43 | no disponible en la información | zoo UAVDT de DetectionBench |
| YOLOv8m (misma receta) | no disponible | 31,42 | 18,8 | 4,16 | no disponible en la información | zoo UAVDT de DetectionBench |
| YOLO11x (misma receta) | no disponible | 31,05 | 18,31 | 10,01 | no disponible en la información | zoo UAVDT de DetectionBench |

En esta comparativa, YOLO11m queda por detrás de YOLO26m, RF-DETR Medium y YOLOv8m en mAP y por delante de YOLOv10m, YOLO11l y YOLO11n. La ventaja de las variantes RF-DETR es notable en precision (73,03 frente a 37,7) y recall (70,03 frente a 37,01), aunque se evalúan a 640 px frente a los 1024 px de YOLO.

## Limitaciones y advertencias

- Métricas absolutas bajas: mAP@50 de 30,47 y mAP@50-95 de 17,71; el propio autor señala que los números deben leerse como comparación relativa entre modelos, no como un detector de calidad de producción.
- Fuerte desequilibrio de clases: `car` concentra el 94,6 % de las cajas y alcanza 72,5 de mAP@50, mientras que `truck` (9,33) y `bus` (9,58) tienen muy pocos ejemplos y un rendimiento muy inferior.
- Objetos extremadamente pequeños: la caja mediana ocupa solo el 0,14 % del área de la imagen (media 0,26 %), un régimen muy difícil para todas las arquitecturas evaluadas.
- Datos altamente correlacionados: las 40,7 mil imágenes etiquetadas provienen de 50 secuencias de vídeo, por lo que fotogramas consecutivos son casi duplicados y la diversidad efectiva es menor de lo que sugiere el número de imágenes.
- Diferencias de densidad entre splits: 15,7 instancias por imagen en entrenamiento, 28,0 en validación y 22,7 en test, por lo que las métricas de validación no predicen directamente las de test.
- Licencia AGPL-3.0: impone obligaciones de copyleft que deben revisarse antes de integrar el modelo en productos o servicios comerciales.
- Datos solo para investigación: UAVDT se distribuye "for research purpose only" sin permiso de redistribución, por lo que el conjunto no está replicado en el Hub y debe obtenerse de la fuente oficial.
- Corta duración efectiva de entrenamiento: 14 épocas completadas de las 30 planificadas, lo que puede haber dejado margen de mejora.
- Precisión medida en PyTorch y latencia en TensorRT bf16: el autor advierte de que la exactitud no se midió sobre el motor bf16, de modo que puede haber pequeñas diferencias entre ambos entornos.
- Modelo únicamente de visión: no dispone de capacidades de texto, tool calling ni agentes; cualquier integración debe combinarlo con otros componentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11m
- Dataset UAVDT (dronefreak): https://huggingface.co/datasets/dronefreak/UAVDT
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base: https://huggingface.co/Ultralytics/YOLO11
- Paper de referencia (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Demo (vídeo de detecciones sobre clips de test de UAVDT): https://huggingface.co/dronefreak/uavdt-yolo11m/resolve/main/assets/demo_banner.mp4

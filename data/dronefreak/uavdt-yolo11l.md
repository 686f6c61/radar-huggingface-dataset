# dronefreak/uavdt-yolo11l

## Resumen

uavdt-yolo11l es un detector de objetos YOLO11l afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un benchmark de visión aérea centrado en la detección de vehículos desde drones en escenarios de tráfico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo que busca hacer reproducible la comparación de detectores modernos aplicando recetas de entrenamiento y métricas de evaluación idénticas sobre múltiples conjuntos de datos del mundo real.

El modelo parte de los pesos preentrenados de YOLO11 (Ultralytics/YOLO11), en su variante "large", y se afina específicamente para la detección de objetos pequeños en imágenes aéreas capturadas por UAV. Cuenta con 25.375.129 parámetros y un coste computacional de 87,6 GFLOPs a resolución de 640 px. Su relevancia radica en que ofrece un punto de referencia reproducible y transparente dentro del zoo de modelos UAVDT de DetectionBench, con resultados declarados públicamente y comparables frente a otros detectores como YOLO26, RF-DETR, YOLOv8, YOLOv9 y YOLOv10.

El modelo se distribuye con licencia AGPL-3.0, lo que condiciona su uso comercial, y está pensado para tareas de vigilancia de tráfico, análisis de imágenes de drones y detección de objetos pequeños en entornos aéreos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11l (detector de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 25.375.129 (25,4 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo), best.pt (PyTorch, Ultralytics) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa basado en la arquitectura YOLO11 en su variante "large". YOLO11 emplea un backbone convolucional con bloques C3k2 y mecanismos de atención, junto con una cabeza de detección que predice cajas y clases directamente. El modelo parte de los pesos preentrenados de Ultralytics/YOLO11 y se afina sobre el conjunto UAVDT, un dataset de imágenes aéreas de tráfico urbano capturadas desde drones, caracterizado por objetos de pequeño tamaño y alta densidad.

El entrenamiento se realizó dentro del marco DetectionBench, que aplica una receta de entrenamiento estandarizada y un pipeline de evaluación común (`detectionbench-evaluate`) para garantizar la reproducibilidad y la comparabilidad con otros detectores. No se dispone de información detallada sobre el número de tokens (no aplica), la composición exacta del dataset más allá de UAVDT, ni sobre el uso de técnicas de refuerzo o destilación. El coste computacional declarado es de 87,6 GFLOPs a 640 px.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas por drones (UAV).
- Detección de vehículos y objetos de pequeño tamaño en escenarios de tráfico urbano.
- Salida de cajas delimitadoras con puntuaciones de confianza y clases.
- Inferencia sobre imágenes individuales o vídeo mediante la librería Ultralytics.
- Integración con el pipeline de evaluación DetectionBench.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general (más allá de detección), tool calling, agentes ni multilingüismo.

## Casos de uso

- Vigilancia de tráfico urbano con drones: el modelo detecta vehículos en imágenes aéreas de UAVDT, adecuado para monitorizar flujos de tráfico en tiempo real desde plataformas aéreas.
- Análisis de imágenes de vigilancia aérea: permite localizar y contar vehículos en escenas capturadas por UAV, útil para informes de ocupación de vías.
- Detección de objetos pequeños en imágenes de alta altitud: su ajuste sobre UAVDT lo hace apropiado para escenarios donde los objetos ocupan pocos píxeles.
- Procesamiento por lotes de clips de vídeo: mediante `model.predict` sobre fuentes de vídeo, se pueden generar detecciones frame a frame para análisis posteriores.
- Benchmarking reproducible de detectores: sirve como referencia dentro del zoo UAVDT de DetectionBench para comparar recetas y arquitecturas bajo condiciones idénticas.
- Prototipado en investigación de visión aérea: punto de partida para experimentos de detección en dominios UAV con recetas estandarizadas.
- Integración en pipelines de análisis de tráfico: las detecciones pueden alimentar sistemas de conteo, seguimiento o estimación de densidad vehicular.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, evaluados con el pipeline estándar de DetectionBench (`detectionbench-evaluate`):

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 28,64 |
| mAP@50-95 | 17,16 |
| Precision | 34,75 |
| Recall | 34,02 |
| F1 Score | 34,38 |
| Parámetros | 25,4 M |
| FLOPs | 87,6 B (a 640 px) |

Comparativa dentro del zoo UAVDT de DetectionBench (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,90 | 35,60 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| **YOLO11l (este modelo)** | **28,64** | **17,16** | **34,75** | **34,02** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv9e | 28,10 | 16,60 | 35,51 | 32,54 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 25,4 M de parámetros y 87,6 GFLOPs a 640 px; en FP32 ocupa aproximadamente 100 MB de pesos, y en FP16 alrededor de 50 MB. La VRAM total necesaria para inferencia es baja, típicamente inferior a 2 GB incluyendo activaciones a 640 px.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en NVIDIA RTX 3060, RTX 4090, A100 o H100 sin problemas. Para alto throughput, A100/H100 o GPUs de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2-4 GB de VRAM (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO y TFLite mediante las utilidades de Ultralytics; también es posible servir con TorchServe o frameworks de inferencia compatibles con ONNX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparación con alternativas de la misma categoría (detección de objetos en UAVDT) según los resultados declarados en DetectionBench:

| Modelo | Parámetros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11l (este modelo) | 25,4 M | 28,64 | 17,16 | AGPL-3.0 | Hugging Face |
| YOLO26l | no disponible | 32,64 | 18,75 | no disponible | DetectionBench |
| YOLO11m | no disponible | 30,47 | 17,71 | AGPL-3.0 | Ultralytics |
| RF-DETR Small | no disponible | 32,62 | 20,21 | no disponible | DetectionBench |
| YOLOv8l | no disponible | 28,86 | 17,27 | AGPL-3.0 | Ultralytics |

El modelo se sitúa en la parte media-baja del zoo UAVDT en cuanto a mAP@50, por debajo de YOLO26l, RF-DETR Small y YOLO11m, y ligeramente por debajo de YOLOv8l. Su principal valor es la reproducibilidad dentro del marco DetectionBench y su disponibilidad pública en Hugging Face.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial requiere cumplir con las obligaciones de copyleft de la AGPL, lo que puede ser restrictivo para productos propietarios.
- Rendimiento modesto: mAP@50 de 28,64 % y mAP@50-95 de 17,16 %, por debajo de varios detectores del mismo zoo (YOLO26, RF-DETR, YOLO11m).
- Especialización limitada: entrenado específicamente sobre UAVDT (vehículos en escenarios aéreos de tráfico); su rendimiento fuera de ese dominio no está garantizado.
- Riesgo de falsos positivos y negativos: precision y recall en torno al 34 %, lo que implica una tasa considerable de errores en detección.
- Sin capacidades lingüísticas ni multimodales más allá de la detección de objetos.
- No se dispone de información sobre sesgos del dataset UAVDT ni sobre su composición demográfica o geográfica.
- No hay datos publicados sobre latencia, throughput ni comportamiento en producción.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false`).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11l
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base YOLO11 (Ultralytics): https://huggingface.co/Ultralytics/YOLO11
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper YOLO11 (arXiv:2410.17725): https://arxiv.org/abs/2410.17725
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT

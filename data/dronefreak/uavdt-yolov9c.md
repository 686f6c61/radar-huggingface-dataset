# dronefreak/uavdt-yolov9c

## Resumen

dronefreak/uavdt-yolov9c es un detector de objetos YOLOv9c afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un benchmark de visión aérea centrado en la detección de vehículos desde drones en entornos de tráfico urbano. Lo desarrolla el autor dronefreak como parte de DetectionBench, un marco de trabajo cuyo objetivo es evaluar de forma reproducible detectores modernos aplicando recetas de entrenamiento y métricas idénticas sobre múltiples conjuntos de datos del mundo real. El modelo parte de los pesos oficiales de Ultralytics/YOLOv9 y se reentrena específicamente para el dominio aéreo.

El modelo resuelve el problema de la detección de objetos pequeños (vehículos, coches, autobuses, camiones) en imágenes capturadas desde UAV, donde los objetos ocupan pocos píxeles, aparecen con oclusiones frecuentes y presentan gran variabilidad de escala y perspectiva. Con 25,6 millones de parámetros y 104,0 GFLOPs a 640 px, es un detector de tamaño medio, adecuado para despliegue en tiempo real sobre hardware moderado.

Su relevancia actual radica en la reproducibilidad: forma parte de un zoo de modelos UAVDT entrenados bajo la misma receta, lo que permite comparar arquitecturas (YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26, RF-DETR) de forma justa. El checkpoint se publica con licencia AGPL-3.0, la habitual de Ultralytics, y se distribuye en formato safetensors y pesos .pt de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv9c (CNN, single-stage detector, familia Ultralytics YOLOv9) |
| Parametros totales | 25.583.769 (25,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato PyTorch/Ultralytics; soporta exportación a ONNX, TensorRT, OpenVINO mediante Ultralytics, no documentado en la model card) |
| Idiomas soportados | no aplica (modelo de detección de objetos, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y best.pt (PyTorch / Ultralytics) |

## Arquitectura y entrenamiento

YOLOv9c es un detector de objetos de una sola etapa basado en redes convolucionales, con la innovación arquitectónica de Programmable Gradient Information (PGI) y Generalized Efficient Layer Aggregation Network (GELAN) introducida en el paper de YOLOv9. El modelo base se entrena sobre COCO y aquí se afina sobre UAVDT, un conjunto de imágenes aéreas de tráfico urbano con anotaciones de vehículos. La model card no detalla el número de épocas, la composición exacta del dataset ni si se aplicaron técnicas de aumento específicas más allá de las estándar de Ultralytics.

El entrenamiento y la evaluación se realizan dentro de DetectionBench, que estandariza la receta (resolución de 640 px, pipeline de evaluación `detectionbench-evaluate`) para permitir comparaciones homogéneas entre arquitecturas. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo puramente de visión. La innovación destacable es la propia metodología de benchmark reproducible más que el modelo en sí.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas desde drones (UAV).
- Detección de vehículos en entornos de tráfico urbano: coches, autobuses, camiones y motocicletas según las clases de UAVDT.
- Detección de objetos pequeños, escenario para el que el modelo está específicamente afinado.
- Inferencia sobre imágenes individuales y vídeo mediante la API de Ultralytics (`model.predict`).
- Exportación a formatos de despliegue (ONNX, TensorRT, OpenVINO, CoreML) a través de Ultralytics, aunque no documentada explícitamente en la model card.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un detector visual puro.

## Casos de uso

- Vigilancia de tráfico aéreo: el modelo detecta vehículos en secuencias de vídeo capturadas por drones, permitiendo contar y rastrear flujos de tráfico en tiempo real gracias a su bajo coste computacional (104 GFLOPs a 640 px).
- Monitorización de aparcamientos y vías urbanas: con 25,6 M de parámetros puede desplegarse en estaciones base o GPUs de borde para analizar imágenes de cámaras aéreas y estimar ocupación.
- Análisis de congestión en ciudades: integrado en pipelines de visión, procesa fotogramas de UAV para generar métricas de densidad vehicular y apoyar la gestión del tráfico.
- Investigación en detección de objetos pequeños: sirve como línea base reproducible en UAVDT para comparar nuevas arquitecturas bajo la misma receta de DetectionBench.
- Búsqueda y rescate asistida por dron: detección de vehículos u objetivos en terrenos abiertos donde la cámara aérea ofrece cobertura amplia, aprovechando la inferencia rápida en hardware moderado.
- Automatización de auditorías de infraestructura viaria: procesamiento por lotes de imágenes aéreas para inventariar vehículos o verificar estado de carreteras, con exportación a ONNX para despliegue en producción.
- Docencia y prototipado: ejemplo práctico de fine-tuning de YOLOv9 sobre un dominio específico con métricas estandarizadas y código de carga reproducible.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 29,16 |
| mAP@50-95 | 16,46 |
| Precision | 35,38 |
| Recall | 34,35 |
| F1 Score | 34,86 |
| Parametros | 25,6 M |
| FLOPs | 104,0 B (a 640 px) |

Comparativa dentro del zoo UAVDT de DetectionBench (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| **YOLOv9c (este)** | **29,16** | **16,46** | **35,38** | **34,35** |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, aproximadamente 0,1 GB de pesos (25,6 M de parámetros); con overhead de activaciones y batch, alrededor de 1-2 GB en una GPU moderna a 640 px. En FP16 o INT8 se reduce aún más.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema. También es viable en GPUs de borde (Jetson Orin Nano, Jetson Xavier NX) y en CPU para inferencia no crítica en tiempo real.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU consumer moderna desde una GTX 1650 en adelante.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX Runtime, TensorRT, OpenVINO, CoreML y TFLite mediante la API de Ultralytics. No se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la model card. Como referencia orientativa, un YOLOv9c a 640 px suele alcanzar decenas de FPS en GPUs consumer modernas, pero el dato no está publicado para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dronefreak/uavdt-yolov9c | 25,6 M | 29,16 | 16,46 | AGPL-3.0 | Hugging Face |
| YOLOv9s (mismo zoo) | no disponible | 31,82 | 18,71 | AGPL-3.0 | Hugging Face |
| YOLO26s (mismo zoo) | no disponible | 32,98 | 19,61 | no disponible | Hugging Face |
| RF-DETR Nano (mismo zoo) | no disponible | 32,78 | 20,31 | no disponible | Hugging Face |

Dentro del propio zoo UAVDT, este YOLOv9c queda por debajo de variantes más ligeras como YOLOv9s y YOLO26s en mAP@50, y muy por debajo de RF-DETR Nano y Medium en precisión y recall, lo que sugiere que la receta de fine-tuning no favorece especialmente a esta arquitectura o que el checkpoint no está optimizado para UAVDT. Los datos de parámetros de los modelos comparables no están disponibles en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto: mAP@50 de 29,16 % y recall de 34,35 % indican que el modelo pierde una fracción importante de objetos, especialmente en escenas densas o con objetos muy pequeños.
- Métricas no verificadas: los resultados del model-index tienen `verified: false`; no han sido validados de forma independiente.
- Especialización estrecha: entrenado solo sobre UAVDT (vehículos en tráfico urbano aéreo); su rendimiento en otros dominios (peatones, interiores, imágenes satelitales) no está documentado y probablemente sea pobre.
- Riesgo de falsos positivos y negativos en condiciones de baja iluminación, oclusiones o movimiento, típicas de la captura con dron.
- Licencia AGPL-3.0: el uso comercial en productos o servicios en red exige cumplir con las obligaciones copyleft de la AGPL, lo que puede ser restrictivo para despliegues propietarios. Verificar la licencia de Ultralytics y del dataset UAVDT antes de uso comercial.
- Sin información sobre sesgos del dataset UAVDT (posible sesgo geográfico, de condiciones meteorológicas o de tipos de vehículos).
- No es un modelo de lenguaje: no admite prompts, tool calling ni razonamiento; cualquier caso de uso debe plantearse como pipeline de visión.
- La model card no documenta el proceso de entrenamiento (épocas, aumentos, splits), lo que dificulta la reproducibilidad exacta fuera de DetectionBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov9c
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics YOLOv9: https://github.com/ultralytics/ultralytics
- Paper de YOLOv9 (arxiv:2402.13616): https://arxiv.org/abs/2402.13616
- Paper de UAVDT (arxiv:1804.00518): https://arxiv.org/abs/1804.00518
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Demo (vídeo de detecciones): https://huggingface.co/dronefreak/uavdt-yolov9c/resolve/main/assets/demo_banner.mp4

# dronefreak/uavdt-yolov8m

## Resumen

dronefreak/uavdt-yolov8m es un detector de objetos YOLOv8m afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de vídeo aéreo capturado con drones en entornos de tráfico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo orientado a comparar detectores modernos bajo recetas de entrenamiento y métricas de evaluación idénticas. El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se especializa en la detección de vehículos y objetos pequeños vistos desde perspectiva aérea.

La relevancia de esta ficha reside en su carácter reproducible: no es un modelo de propósito general, sino un checkpoint de referencia dentro de un zoo de modelos evaluados sobre el mismo split de test. Con 25,9 millones de parámetros y 78,9 GFLOPs a 640 píxeles, se sitúa en la gama media de la familia YOLOv8, lo que lo hace viable en hardware de consumo moderado y en plataformas embarcadas de visión aérea.

Arquitectura YOLOv8 (CNN de una etapa con cabeza desacoplada), sin contexto textual ni capacidades generativas: es exclusivamente un detector de objetos. Su interés práctico está en vigilancia de tráfico, análisis de imágenes de drones y como línea base cuantitativa frente a otros detectores (RF-DETR, YOLO26, YOLOv9, YOLO10, YOLO11) bajo el mismo protocolo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (CNN de una etapa, backbone CSPDarknet con C2f, cuello PAN-FPN, cabeza desacoplada) |
| Parametros totales | 25.891.177 (25,9 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (el autor no documenta cuantizaciones; el formato nativo es FP32/FP16 en PyTorch) |
| Idiomas soportados | no aplica (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | best.pt (PyTorch, librería Ultralytics); el repo incluye safetensors según los tags |
| Resolución de entrada | 640 px (FLOPs declarados: 78,9 B a 640 px) |
| Tarea | object-detection |
| Dataset de entrenamiento/ evaluación | UAVDT (dronefreak/UAVDT) |
| Modelo base | Ultralytics/YOLOv8 (fine-tune) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

YOLOv8m es un detector de una sola etapa con backbone CSPDarknet y bloques C2f, cuello PAN-FPN para la fusión multiescala y cabeza desacoplada (ramas separadas de clasificación y regresión). El modelo se inicializa desde los pesos oficiales de Ultralytics/YOLOv8 y se afina sobre UAVDT, un dataset de secuencias de vídeo aéreo con anotaciones de vehículos en escenas de tráfico. El autor no detalla en la información disponible el número de épocas, la composición exacta del dataset, el tamaño del split ni si se aplicaron técnicas de aumento específicas para objetos pequeños; únicamente indica que el entrenamiento y la evaluación siguen la receta estándar de DetectionBench.

No se documenta RLHF, DPO ni ninguna fase de alineación (no aplica a un detector). La innovación metodológica relevante no está en el modelo en sí, sino en el marco DetectionBench: mismos hiperparámetros, mismo pipeline de evaluación (`detectionbench-evaluate`) y mismo split de test para todos los checkpoints del zoo, lo que permite comparaciones justas entre familias de detectores. Los FLOPs declarados (78,9 B a 640 px) confirman una carga computacional propia de la variante media de YOLOv8.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas por drones (UAV), con foco en vehículos y objetos pequeños.
- Salida estándar de detección: cajas delimitadoras con clase y puntuación de confianza.
- Entrenado y evaluado específicamente sobre UAVDT; no se documenta un rendimiento generalista fuera de ese dominio.
- Compatible con la API de Ultralytics (`YOLO(...).predict(...)`), incluida la inferencia sobre imágenes, vídeo y streams.
- Soporte de umbral de confianza configurable (`conf`) y, por herencia de Ultralytics, parámetros habituales de NMS e IoU.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües, visión generativa ni modo de pensamiento: es un detector puro.
- No se documentan capacidades de seguimiento (tracking) ni segmentación en la información disponible.

## Casos de uso

- Vigilancia de tráfico urbano con drones: el modelo detecta vehículos en secuencias aéreas de UAVDT, adecuado para estimación de densidad de tráfico y conteo de vehículos en calzadas.
- Análisis post-vuelo de grabaciones: procesar vídeo de dron fotograma a fotograma con Ultralytics para extraer trayectorias aproximadas de vehículos y generar informes de ocupación.
- Línea base reproducible en investigación: servir como referencia cuantitativa (mAP@50 = 31,42) frente a otros detectores evaluados con la misma receta en DetectionBench.
- Sistemas de alerta en infraestructuras: detección de vehículos en zonas restringidas o de estacionamiento irregular vistas desde el aire, con umbral de confianza ajustable según la tolerancia a falsos positivos.
- Prototipado rápido en visión aérea: al ser un checkpoint Ultralytics, se integra en pipelines existentes con `pip install ultralytics` y unas pocas líneas de código, lo que acelera la validación de conceptos.
- Docencia y evaluación de detectores: ejemplo práctico de fine-tuning de YOLOv8 sobre un dataset aéreo y de comparación metodológica entre familias de modelos.
- Despliegue en hardware moderado: con 25,9 M de parámetros, es candidato para inferencia en GPUs de consumo o en plataformas embarcadas tras la conversión y optimización oportuna (no documentada por el autor).

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente):

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 31,42 |
| mAP@50-95 | 18,80 |
| Precision | 40,27 |
| Recall | 37,79 |
| F1 Score | 38,99 |
| Parámetros | 25,9 M |
| FLOPs (640 px) | 78,9 B |

Comparativa dentro del zoo de UAVDT de DetectionBench (mismos datos y pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m (este modelo) | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,70 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 25,9 M de parámetros y pesos FP32, el checkpoint ocupa aproximadamente 0,1 GB, por lo que la inferencia cabe holgadamente en GPUs con 4-8 GB de VRAM.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA (RTX 3060 en adelante) es suficiente; A100/H100 no son necesarias para un modelo de este tamaño, aunque pueden aumentar el throughput en procesamiento por lotes.
- GPU de consumo: sí, cabe en RTX 3050/3060/4060, RTX 4090 y similares; también es viable en CPU para inferencia puntual, con mayor latencia.
- Opciones de despliegue: Ultralytics (PyTorch nativo), exportación a ONNX, TensorRT, OpenVINO o CoreML mediante las utilidades de Ultralytics (no documentadas explícitamente por el autor); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector CNN.
- Latencia y throughput: no disponibles en la información proporcionada; los 78,9 GFLOPs a 640 px sirven como referencia orientativa de carga computacional.

## Comparativa con modelos similares

| Modelo | Parámetros | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv8m (este modelo) | 25,9 M | 31,42 | AGPL-3.0 | Hugging Face (dronefreak) |
| YOLOv9s | no disponible | 31,82 | GPL-3.0 (Ultralytics) | Hugging Face / GitHub |
| YOLO11x | no disponible | 31,05 | AGPL-3.0 | Ultralytics |
| RF-DETR Medium | no disponible | 33,28 | no disponible | Roboflow / Hugging Face |

En mAP@50 el modelo queda ligeramente por debajo de YOLOv9s y de los modelos YOLO26, y por encima de YOLOv8x, YOLO10m, YOLO11m y YOLOv9m en el mismo protocolo. Destaca la diferencia de precisión/recall de RF-DETR (73/70) frente a YOLOv8m (40/38), lo que sugiere estrategias de umbral distintas entre familias; la comparación directa de mAP sigue siendo la métrica más homogénea. No se dispone de datos de parámetros ni de licencia de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento modesto en términos absolutos: mAP@50 de 31,42 y recall de 37,79 indican que se pierden bastantes objetos, especialmente en escenas con oclusión o movimiento.
- Especialización estrecha: entrenado sobre UAVDT (tráfico aéreo de vehículos); no hay evidencia de generalización a otros dominios, clases u ópticas de cámara.
- Sesgos del dataset: UAVDT está capturado en entornos urbanos concretos; el modelo puede degradarse en condiciones de iluminación, climatología o geografía distintas a las del conjunto de entrenamiento.
- Riesgo de falsos positivos y negativos en objetos pequeños: la detección aérea de objetos de pocos píxeles es intrínsecamente difícil y las métricas declaradas reflejan esa dificultad.
- Resultados no verificados: todas las métricas proceden del model-index del autor (`verified: false`); no se han reproducido de forma independiente en esta ficha.
- Licencia AGPL-3.0: el uso comercial en servicios de red exige cumplir las obligaciones de copyleft de la AGPL; conviene revisar con asesoría legal antes de integrarlo en productos propietarios. Además, hereda las condiciones del modelo base Ultralytics.
- Sin documentación de cuantizaciones ni de exportaciones: el autor no detalla recetas de despliegue en producción ni rendimiento en hardware embarcado.
- Sin soporte de idiomas, texto ni agentes: no es un modelo de lenguaje y no debe evaluarse con criterios de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Documentación de Ultralytics: https://docs.ultralytics.com
- Paper de referencia UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518

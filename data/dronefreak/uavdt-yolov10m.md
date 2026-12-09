# dronefreak/uavdt-yolov10m

## Resumen

uavdt-yolov10m es un detector de objetos YOLOv10m afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imágenes aéreas capturadas por drones para detección de vehículos en entornos de tráfico y vigilancia. El modelo parte de los pesos preentrenados de Ultralytics YOLOv10 y se ha reentrenado y evaluado dentro de DetectionBench, un marco de trabajo del mismo autor orientado a comparar detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas.

El interés del checkpoint reside en su papel como pieza de una comparativa reproducible: el autor publica una tabla con más de veinte detectores (familias YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR) entrenados sobre el mismo dataset y evaluados con el mismo pipeline. Esto permite a desarrolladores e investigadores situar el rendimiento de YOLOv10m en detección de objetos pequeños en imágenes aéreas sin necesidad de reproducir el entrenamiento. El modelo tiene 16,6 millones de parámetros y 64,5 GFLOPs a 640 píxeles, lo que lo sitúa en la gama media de la familia YOLO.

La relevancia práctica es acotada pero clara: es un detector especializado en un dominio concreto (vehículos vistos desde dron), con licencia AGPL-3.0 y pesos en formato PyTorch (best.pt) compatibles con la librería Ultralytics. No es un modelo de lenguaje ni un modelo multimodal: es un detector de objetos de una sola etapa, sin capacidades de generación de texto ni de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de objetos de una etapa, CNN, sin NMS en inferencia) |
| Parametros totales | 16.555.090 (16,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | no disponible (el autor solo publica pesos PyTorch; no se documentan variantes INT8/FP16) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt, best.pt); el repo incluye también safetensors según los tags |
| Resolución de entrada | 640 px (FLOPs declarados a 640 px) |
| FLOPs | 64,5 B a 640 px |
| Tarea | Detección de objetos (pipeline: object-detection) |
| Dataset de entrenamiento | UAVDT (dronefreak/UAVDT) |
| Modelo base | Ultralytics/YOLOv10 (YOLOv10m) |
| Framework | Ultralytics |
| Tamaño del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un YOLOv10m, la variante media de la familia YOLOv10 de Ultralytics. YOLOv10 introduce un diseño de extremo a extremo sin supresión no máxima (NMS) en inferencia, mediante un entrenamiento consistente con doble asignación y una cabeza de detección que elimina la necesidad del postprocesado NMS. La red es una CNN de una etapa con backbone y cuello de agregación de características multi-escala, y una cabeza que predice cajas y clases directamente. Con 16,6 M de parámetros y 64,5 GFLOPs a 640 px, se sitúa entre las variantes pequeña (s) y grande (l) de la familia.

El entrenamiento consiste en un ajuste fino supervisado sobre UAVDT, un dataset de imágenes aéreas de tráfico capturadas por drones, con anotaciones de vehículos. El autor no documenta en la model card el número de épocas, la composición exacta del dataset, el uso de aumentos de datos ni si hubo etapas de destilación o ajuste con refuerzo (no aplicable en detección). La evaluación se realiza con el pipeline estándar de DetectionBench (`detectionbench-evaluate`) sobre el split de test de UAVDT. No se documenta ninguna innovación técnica adicional más allá del propio diseño YOLOv10.

## Capacidades

- Detección de objetos en imágenes aéreas: identifica vehículos y objetos pequeños en escenas capturadas por drones.
- Detección en una sola etapa sin NMS en inferencia, gracias al diseño de YOLOv10.
- Inferencia sobre imágenes individuales y, por la API de Ultralytics, sobre vídeo y streams (el autor publica una demo en vídeo con dos clips de test de UAVDT).
- Integración con la librería Ultralytics: carga mediante `YOLO(weights)` y predicción con `model.predict(source=..., conf=...)`.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta razonamiento multi-paso ni agentes.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión general, audio ni otras modalidades más allá de la imagen de entrada.

## Casos de uso

- Vigilancia de tráfico con drones: el modelo detecta vehículos en imágenes aéreas de UAVDT y puede integrarse en un pipeline de conteo y seguimiento de vehículos en carretera; su resolución de 640 px y 64,5 GFLOPs permiten procesar fotogramas en tiempo casi real en GPU de gama media.
- Análisis de imágenes de UAV para estimación de densidad de tráfico: al detectar vehículos individuales, se puede agregar el número de detecciones por fotograma para estimar la ocupación de una vía; el modelo está entrenado específicamente en el dominio de tráfico aéreo.
- Monitorización de aparcamientos y zonas urbanas desde dron: las detecciones de vehículos permiten construir mapas de ocupación; el checkpoint está afinado sobre UAVDT, cuyas escenas incluyen tráfico urbano y de autopista.
- Prototipado e investigación en detección de objetos pequeños: sirve como línea base reproducible dentro de DetectionBench para comparar con YOLOv8, YOLOv9, YOLO11, YOLO26 y RF-DETR bajo la misma receta.
- Evaluación comparativa de detectores en dominios aéreos: investigadores pueden usar este checkpoint como referencia de la familia YOLOv10 en la tabla del model zoo de UAVDT publicada por el autor.
- Integración en sistemas de inspección con dron: detección de vehículos en imágenes capturadas por UAV para tareas de auditoría de infraestructuras viarias, con la salvedad de que la precisión y el recall declarados (40,13 % y 35,68 %) limitan su uso en producción sin un ajuste adicional o umbrales calibrados.
- Docencia y demostraciones de detección aérea: el repo incluye un vídeo de demostración y un script de inferencia mínimo, lo que facilita su uso en talleres y prácticas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT con el pipeline de DetectionBench (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 30,12 |
| mAP@50-95 | 17,33 |
| Precision | 40,13 |
| Recall | 35,68 |
| F1 | 37,77 |
| Parametros | 16,6 M |
| FLOPs | 64,5 B (a 640 px) |

Comparativa dentro del model zoo de UAVDT publicado por el autor (mismos datos y pipeline):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,6 | 66,98 |
| YOLO26x | 32,65 | 19,22 | 41,85 | 38,19 |
| YOLO26l | 32,64 | 18,75 | 40,17 | 36,45 |
| RF-DETR Small | 32,62 | 20,21 | 73,83 | 71,63 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,8 | 40,27 | 37,79 |
| YOLO11x | 31,05 | 18,31 | 37,4 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,7 | 37,01 |
| YOLOv8x | 30,47 | 17,66 | 39,61 | 36,16 |
| YOLOv10m (este modelo) | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLOv9m | 29,43 | 16,97 | 35,92 | 35,7 |
| YOLOv9t | 29,42 | 17,03 | 35,75 | 36,47 |
| YOLOv10x | 29,38 | 17,15 | 37,29 | 35,15 |
| YOLOv10l | 29,16 | 16,54 | 36,9 | 35,6 |
| YOLOv9c | 29,16 | 16,46 | 35,38 | 34,35 |
| YOLO11s | 29,1 | 17,16 | 34,32 | 37,31 |
| YOLO26n | 28,88 | 16,79 | 33,14 | 35,66 |
| YOLOv8l | 28,86 | 17,27 | 38,33 | 32,86 |
| YOLOv10s | 28,85 | 16,48 | 36,53 | 33,16 |
| YOLO11l | 28,64 | 17,16 | 34,75 | 34,02 |
| YOLO11n | 28,56 | 16,3 | 38,04 | 32,26 |
| YOLOv9e | 28,1 | 16,6 | 35,51 | no disponible en el extracto |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la model card; con 16,6 M de parámetros, el peso en FP32 ocupa aproximadamente 66 MB y en FP16 unos 33 MB, por lo que la VRAM necesaria es reducida y dominada por los buffers de activación de la imagen de entrada.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; no se documentan recomendaciones específicas del autor.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior); no se aportan cifras de latencia ni de throughput.
- Opciones de despliegue: librería Ultralytics (carga con `YOLO(weights)` y `model.predict`); el autor no documenta exportaciones a ONNX, TensorRT, OpenVINO ni integraciones con vLLM, llama.cpp, Ollama o TGI (estas últimas no aplican a un detector de objetos).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10m (este modelo) | 16,6 M | 640 px | 30,12 | AGPL-3.0 | Hugging Face (dronefreak/uavdt-yolov10m) |
| YOLOv8m | no disponible en la información | 640 px (por defecto en Ultralytics) | 31,42 | AGPL-3.0 (Ultralytics) | Pesos base en Ultralytics; checkpoint UAVDT vía DetectionBench |
| YOLO11m | no disponible en la información | 640 px (por defecto en Ultralytics) | 30,47 | AGPL-3.0 (Ultralytics) | Pesos base en Ultralytics; checkpoint UAVDT vía DetectionBench |
| RF-DETR Medium | no disponible en la información | no disponible | 33,28 | no disponible en la información | Checkpoint UAVDT vía DetectionBench |

En la tabla del autor, YOLOv10m queda por debajo de YOLOv8m, YOLO11m, YOLO26m y RF-DETR Medium en mAP@50 sobre UAVDT, aunque con una precisión competitiva (40,13 %) frente a las variantes YOLO y muy inferior a la de RF-DETR (73,03 %).

## Limitaciones y advertencias

- Rendimiento moderado: mAP@50 de 30,12 % y recall de 35,68 % sobre el test de UAVDT; insuficiente para producción en escenarios que requieran alta exhaustividad sin un ajuste adicional o calibración de umbrales.
- Sesgo de dominio: entrenado exclusivamente sobre UAVDT (imágenes aéreas de tráfico capturadas por dron); su rendimiento fuera de ese dominio (otras altitudes, sensores, condiciones meteorológicas o tipos de objeto) no está documentado y previsiblemente se degradará.
- Riesgo de falsos negativos y falsos positivos: la precisión y el recall declarados implican una tasa de error considerable; no se documentan curvas precisión-recall ni umbrales óptimos.
- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y puede ser incompatible con productos propietarios; es necesario revisar las condiciones antes de un uso comercial.
- Resultados no verificados: las métricas del model-index están marcadas como `verified: false` y proceden del propio autor; no hay una evaluación independiente publicada.
- Idiomas y contexto: no aplica, pero conviene señalar que el modelo no procesa texto ni mantiene contexto conversacional.
- Modelo de nicho: 45 descargas y 0 likes en el momento de la consulta; la comunidad de usuarios y el soporte son muy reducidos.
- Fecha de creación y actualización: el repo indica creación en 2026-09-20 y actualización en 2026-11-21; verificar la vigencia de los pesos antes de desplegarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10m
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper de YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Paper de UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Demo en vídeo del checkpoint: https://huggingface.co/dronefreak/uavdt-yolov10m/resolve/main/assets/demo_banner.mp4

# dronefreak/uavdt-yolov10n

## Resumen

El modelo `dronefreak/uavdt-yolov10n` es un detector de objetos YOLOv10n afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de vídeo aéreo capturado con drones en escenarios de tráfico urbano. Lo desarrolla el autor independiente `dronefreak` como parte de DetectionBench, un marco de trabajo cuyo objetivo es reproducir de forma rigurosa la comparación entre detectores modernos aplicando recetas de entrenamiento y métricas de evaluación idénticas sobre múltiples conjuntos de datos del mundo real.

El modelo parte de los pesos preentrenados de Ultralytics YOLOv10 y se especializa en la detección de vehículos (coches, camiones, autobuses) en imágenes aéreas de baja altitud, donde los objetos son pequeños, aparecen densamente agrupados y presentan oclusiones frecuentes. Con 2.728.338 parámetros y 8,7 GFLOPs a 640 píxeles, es un detector extremadamente ligero, pensado para inferencia en tiempo real sobre hardware modesto o incluso embarcado.

Su relevancia actual radica en que forma parte de un zoo de modelos UAVDT evaluados de manera homogénea, lo que permite comparar de forma justa arquitecturas como YOLOv8, YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR bajo las mismas condiciones. Es, por tanto, una pieza útil tanto para investigación en detección aérea como para pipelines de vigilancia de tráfico con drones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10n (CNN, detección de objetos en una sola etapa, sin NMS) |
| Parametros totales | 2.728.338 (2,8 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (formato PyTorch nativo; cuantización INT8/FP16 posible vía Ultralytics, no documentada por el autor) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors y `best.pt` (PyTorch, Ultralytics) |
| FLOPs | 8,7 B a 640 px |
| Tarea | object-detection |
| Modelo base | Ultralytics/YOLOv10 |
| Dataset de entrenamiento | dronefreak/UAVDT |

## Arquitectura y entrenamiento

YOLOv10 es una familia de detectores CNN de una sola etapa que introduce la predicción dual consistente (dual-label assignment) y la eliminación de la supresión no máxima (NMS-free) en inferencia, lo que reduce la latencia de extremo a extremo frente a generaciones anteriores. La variante `n` (nano) es la de menor tamaño de la familia, con un backbone y una cabeza de detección escalados para minimizar cómputo y memoria.

El modelo se ha afinado sobre UAVDT, un conjunto de secuencias de vídeo aéreo con anotaciones de vehículos, siguiendo la receta estandarizada de DetectionBench. La model card no detalla el número de épocas, la resolución de entrenamiento, las técnicas de aumento de datos ni si se aplicaron fases de ajuste fino específicas; tampoco se documenta el número de tokens ni la composición exacta del dataset más allá de su procedencia. La evaluación se realizó con el pipeline `detectionbench-evaluate` sobre el split de test de UAVDT.

## Capacidades

- Detección de objetos en imágenes aéreas: identificación y localización de vehículos (coches, camiones, autobuses) en escenas capturadas con drones.
- Detección de objetos pequeños: diseñado para escenarios donde los vehículos ocupan pocos píxeles debido a la altitud de captura.
- Inferencia sin NMS: la arquitectura YOLOv10 elimina la supresión no máxima, lo que simplifica el postprocesado y reduce la latencia.
- Procesamiento de vídeo: al ser un detector por fotograma, puede aplicarse secuencialmente sobre clips de vídeo para tareas de seguimiento o conteo.
- Integración con Ultralytics: compatible con la API `YOLO` de Ultralytics para predicción, validación y exportación.
- Exportación a formatos desplegables: al usar Ultralytics, puede exportarse a ONNX, TensorRT, OpenVINO y otros formatos (no documentado explícitamente por el autor, pero soportado por la librería).
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingües ni modo de pensamiento: es un modelo puramente visual y de detección.

## Casos de uso

- Vigilancia de tráfico con drones: el modelo puede procesar fotogramas de vídeo aéreo para detectar y contar vehículos en carreteras y cruces, aprovechando su ligereza para operar en tiempo real sobre la emisión del dron.
- Monitorización de aparcamientos: detección de vehículos en imágenes cenitales de zonas de estacionamiento para estimar ocupación, con un coste computacional mínimo gracias a sus 2,8 M de parámetros.
- Análisis de congestión urbana: integración en pipelines que procesan secuencias aéreas para estimar densidad de tráfico y detectar retenciones en vías urbanas.
- Sistemas embarcados en UAV: su reducido tamaño permite desplegarlo en hardware de borde (Jetson Nano, Raspberry Pi con acelerador) para detección a bordo sin depender de conectividad.
- Búsqueda y rescate asistida: detección de vehículos en zonas remotas o siniestradas a partir de imágenes de dron, como paso previo a la localización de personas o vehículos accidentados.
- Generación de datasets aumentados: uso del detector para preetiquetar grandes volúmenes de imágenes aéreas y acelerar la anotación manual en proyectos de visión.
- Investigación comparativa: servir como referencia ligera en estudios que comparan arquitecturas de detección sobre UAVDT bajo condiciones controladas, gracias a su integración en DetectionBench.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente, campo `verified: false` en el model-index):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 27,17 |
| mAP@50-95 | 15,16 |
| Precision | 33,30 |
| Recall | 31,21 |
| F1 Score | 32,22 |

Comparativa dentro del zoo UAVDT de DetectionBench (resultados del mismo autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |
| YOLOv8n | 27,80 | no disponible | no disponible | no disponible |
| **YOLOv10n (este modelo)** | **27,17** | **15,16** | **33,30** | **31,21** |

El modelo se sitúa en la parte baja de la tabla, coherente con su condición de variante nano: los modelos de mayor tamaño y las arquitecturas RF-DETR obtienen mAP@50 superiores a 30 puntos, mientras que este checkpoint queda en 27,17. Destaca la brecha de precisión y recall frente a RF-DETR, que supera el 70 % en ambas métricas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños, dado el reducido tamaño del modelo (2,8 M de parámetros, unos 11 MB de pesos en FP32). En FP16, la huella se reduce a la mitad.
- GPU recomendadas: cualquier GPU moderna es suficiente; se puede ejecutar en RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad. El cuello de botella será el preprocesado y el ancho de banda de memoria, no el cómputo.
- GPU de consumo: sí, cabe holgadamente en cualquier GPU de consumo, incluidas GTX 1650, RTX 3050 y superiores. También es viable en CPU para lotes pequeños.
- Despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO o TFLite mediante la API de Ultralytics. No se documenta soporte nativo en vLLM, llama.cpp ni Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada. Con 8,7 GFLOPs a 640 px, se espera una latencia de pocos milisegundos en GPU modernas, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 (UAVDT) | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10n (este modelo) | 2,8 M | 27,17 | 15,16 | AGPL-3.0 | Hugging Face |
| YOLO11n | no disponible | 28,56 | 16,30 | AGPL-3.0 | Ultralytics / HF |
| YOLOv8n | no disponible | 27,80 | no disponible | AGPL-3.0 | Ultralytics / HF |
| YOLOv9t | no disponible | 29,42 | 17,03 | GPL-3.0 | GitHub / HF |
| RF-DETR Nano | no disponible | 32,78 | 20,31 | Apache-2.0 (Roboflow) | GitHub / HF |

Frente a sus competidores directos de tamaño nano, el modelo queda ligeramente por debajo de YOLO11n y YOLOv9t en mAP@50, y muy por debajo de RF-DETR Nano, que además ofrece una licencia permisiva (Apache-2.0) frente a la AGPL-3.0 de la familia Ultralytics. La ventaja de este checkpoint es su integración en el pipeline reproducible de DetectionBench y su formato listo para usar con Ultralytics.

## Limitaciones y advertencias

- Rendimiento modesto: un mAP@50 de 27,17 y un recall del 31,21 % implican que el modelo pierde aproximadamente dos tercios de los objetos reales en el conjunto de test; no es adecuado para aplicaciones donde la exhaustividad sea crítica.
- Precisión baja: con una precisión del 33,3 %, genera un número elevado de falsos positivos, lo que puede requerir umbrales de confianza altos y filtrado posterior.
- Sesgo de dominio: entrenado exclusivamente sobre UAVDT, un dataset de tráfico urbano capturado con drones en condiciones concretas; su generalización a otras altitudes, sensores, condiciones meteorológicas o tipos de objeto no está garantizada.
- Sin datos sobre sesgos demográficos o geográficos: la model card no documenta la composición del dataset ni posibles sesgos en la anotación.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero sí existe riesgo de detecciones espurias en escenas con texturas o estructuras que se asemejen a vehículos.
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el código fuente derivado bajo la misma licencia; es una restricción relevante para productos propietarios. Además, hereda las condiciones de Ultralytics YOLOv10.
- Resultados no verificados: las métricas del model-index tienen `verified: false`; no han sido replicadas de forma independiente.
- Idiomas: no aplica, pero conviene subrayar que el modelo no procesa texto ni instrucciones en lenguaje natural.
- Sin documentación de entrenamiento: no se detallan hiperparámetros, épocas ni aumentos de datos, lo que dificulta la reproducibilidad completa más allá de lo que ofrece DetectionBench.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Paper UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Repositorio Ultralytics YOLOv10: https://github.com/THU-MIG/yolov10
- Documentación de Ultralytics: https://docs.ultralytics.com
- Demo (vídeo de detecciones): https://huggingface.co/dronefreak/uavdt-yolov10n/resolve/main/assets/demo_banner.mp4

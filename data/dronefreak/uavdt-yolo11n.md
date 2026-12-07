# dronefreak/uavdt-yolo11n

## Resumen

uavdt-yolo11n es un detector de objetos YOLO11n afinado sobre el conjunto de datos UAVDT (Unmanned Aerial Vehicle Detection and Tracking), un benchmark de visión aérea centrado en la detección de vehículos en secuencias capturadas por drones en entornos de tráfico urbano. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo orientado a reproducir la evaluación de detectores modernos bajo recetas de entrenamiento y métricas idénticas, de modo que las comparaciones entre arquitecturas sean justas.

El modelo parte de los pesos preentrenados de Ultralytics YOLO11 y se reentrena específicamente para el régimen de objetos pequeños característico de la imagen aérea: vehículos vistos desde arriba, con escalas de pocos píxeles y oclusiones frecuentes. Con 2,6 millones de parámetros y 6,6 GFLOPs a 640 px, es un checkpoint extremadamente ligero, pensado para despliegue en el borde o en plataformas con recursos limitados, no para maximizar precisión absoluta.

Su relevancia actual es doble: por un lado, ofrece un punto de referencia reproducible dentro del zoo de modelos UAVDT de DetectionBench, que ya incluye comparativas con YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR; por otro, documenta con transparencia un rendimiento modesto (mAP@50 de 28,56 %) que sirve para calibrar expectativas sobre lo que un detector nano puede lograr en dominios aéreos difíciles frente a variantes mayores de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11n (CNN de detección en una etapa, familia Ultralytics YOLO11) |
| Parametros totales | 2.605.801 (2,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos en formato PyTorch `best.pt`; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de visión sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`, cargable con Ultralytics); el repo incluye safetensors según los tags de Hugging Face |

## Arquitectura y entrenamiento

La arquitectura es la de YOLO11n de Ultralytics: un detector en una etapa con backbone y cuello convolucionales y una cabeza de predicción densa que produce cajas y clases directamente en múltiples escalas. El checkpoint se obtiene por fine-tuning de los pesos oficiales de YOLO11 sobre el split de entrenamiento de UAVDT, con la receta estandarizada de DetectionBench y evaluación con su pipeline `detectionbench-evaluate` sobre el split de test. No se documentan en la información disponible el número de épocas, el tamaño de imagen de entrenamiento (aunque las métricas se reportan a 640 px), las técnicas de aumento de datos aplicadas ni si hubo etapas de destilación o ajuste fino adicional.

La innovación principal no reside en el modelo en sí, sino en el marco de evaluación: DetectionBench impone la misma receta y las mismas métricas a todos los detectores comparados, lo que permite contrastar YOLO11n con YOLOv8, YOLOv9, YOLOv10, YOLO26 y RF-DETR en igualdad de condiciones sobre UAVDT. El modelo declara 6,6 GFLOPs a 640 px, coherente con la variante nano de la familia, y su entrenamiento se apoya en el dataset UAVDT alojado en Hugging Face bajo el identificador `dronefreak/UAVDT`.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas por drones, con foco en vehículos y tráfico urbano.
- Detección de objetos pequeños, el régimen dominante en UAVDT, donde los vehículos ocupan pocos píxeles.
- Salida estándar de Ultralytics: cajas delimitadoras, clases y puntuaciones de confianza, con utilidades integradas de visualización (`results[0].show()`).
- Inferencia sobre imágenes individuales, lotes, vídeo y streams en tiempo real mediante la API de Ultralytics.
- Exportación a otros formatos de despliegue a través del ecosistema Ultralytics (no se detallan en la model card los formatos validados para este checkpoint concreto).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión por computador.

## Casos de uso

- Vigilancia de tráfico con drones: el modelo detecta vehículos en fotogramas aéreos y puede alimentar un contador de flujo vehicular o un sistema de alertas, aprovechando su bajo coste computacional para procesar vídeo en el propio dron o en una estación en tierra.
- Monitorización de aparcamiento en exteriores: al detectar vehículos desde perspectiva cenital, permite estimar ocupación de plazas en grandes superficies donde no hay sensores individuales.
- Análisis offline de grabaciones UAV: integrado en un pipeline de Ultralytics, procesa lotes de vídeo para extraer trayectorias y estadísticas de tráfico con un modelo de 2,6 M de parámetros que cabe en cualquier GPU.
- Prototipado rápido en investigación aérea: sirve como línea base ligera y reproducible (receta DetectionBench) contra la que comparar detectores mayores o nuevas propuestas sobre UAVDT.
- Despliegue en el borde: sus 6,6 GFLOPs a 640 px y su tamaño reducido permiten ejecutarlo en plataformas embebidas con aceleración, como parte de una carga de percepción a bordo.
- Búsqueda y rescate asistida: como detector genérico de objetos aéreos, puede reentrenarse o adaptarse para localizar vehículos u objetivos en imágenes de dron en operaciones de emergencia, siempre que el dominio se parezca al de UAVDT.
- Docencia y benchmarking de visión aérea: útil para demostrar el flujo completo de fine-tuning y evaluación reproducible con Ultralytics y DetectionBench sin requerir hardware de gama alta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente), evaluados con el pipeline de DetectionBench:

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 28,56 |
| mAP@50-95 | 16,30 |
| Precision | 38,04 |
| Recall | 32,26 |
| F1 | 34,91 |
| Parámetros | 2,6 M |
| FLOPs | 6,6 B (a 640 px) |

Comparativa dentro del zoo UAVDT de DetectionBench (mismos datos y métricas, según la model card):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLO11x | 31,05 | 18,31 | 37,40 | 36,38 |
| YOLO11m | 30,47 | 17,71 | 37,70 | 37,01 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLO11n (este modelo) | 28,56 | 16,30 | 38,04 | 32,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para un modelo de 2,6 M de parámetros; en la práctica, el consumo lo domina el tamaño del lote y la resolución de entrada, no los pesos.
- GPU recomendadas: cualquier GPU moderna sirve; para producción en tiempo real se recomiendan RTX 4090, L4, A10, A100 o H100 si se procesan muchos streams en paralelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 o superiores; también en iGPU y en CPU para inferencia por lotes no crítica en latencia.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO y TFLite mediante las herramientas de Ultralytics; también es viable su conversión a formatos GGUF para llama.cpp si se dispone de la ruta de exportación correspondiente.
- Latencia y throughput: no se publican cifras medidas para este checkpoint; por su tamaño, es esperable un throughput alto en GPU, pero no se dispone de números verificables en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | mAP@50 en UAVDT | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uavdt-yolo11n (este) | 2,6 M | imagen, 640 px | 28,56 | AGPL-3.0 | Hugging Face, Ultralytics |
| YOLO11s | mayor que 2,6 M (no disponible en la información) | imagen, 640 px | 29,10 | AGPL-3.0 | Ultralytics, Hugging Face |
| YOLO11m | no disponible | imagen, 640 px | 30,47 | AGPL-3.0 | Ultralytics, Hugging Face |
| RF-DETR Nano | no disponible | imagen | 32,78 | no disponible en la información | Hugging Face, repo RF-DETR |

La comparativa muestra el compromiso típico de la variante nano: pierde entre 0,5 y 2 puntos de mAP@50 frente a variantes mayores de la misma familia y alrededor de 4 puntos frente a RF-DETR Nano, a cambio de un coste computacional mínimo. RF-DETR Nano destaca además en precision y recall, lo que sugiere que la arquitectura transformer de detección maneja mejor el régimen de objetos pequeños de UAVDT en esta receta.

## Limitaciones y advertencias

- Rendimiento modesto en términos absolutos: mAP@50 de 28,56 % y recall de 32,26 % implican que se pierden muchos objetos, especialmente en escenas densas u objetos muy pequeños.
- Sesgo de dominio: entrenado exclusivamente sobre UAVDT (tráfico urbano aéreo), por lo que su generalización a otros sensores, altitudes, condiciones meteorológicas o clases de objeto no está garantizada.
- Riesgo de falsos positivos y negativos: la precision de 38,04 % indica una proporción considerable de detecciones incorrectas con el umbral de confianza por defecto; requiere calibración del umbral en producción.
- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código que lo integre y sobre la distribución de servicios en red; para uso comercial cerrado conviene evaluar una licencia comercial de Ultralytics o revisar el cumplimiento legal.
- Métricas no verificadas: los resultados proceden del propio autor y no han sido validados de forma independiente.
- Ausencia de datos sobre cuantización, exportaciones validadas y latencias medidas: cualquier decisión de despliegue debe validarse empíricamente en el hardware objetivo.
- No apto para tareas de lenguaje, razonamiento o agentes: es un detector de objetos puro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolo11n
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base YOLO11 de Ultralytics: https://huggingface.co/Ultralytics/YOLO11
- Documentación de Ultralytics: https://docs.ultralytics.com
- Paper de UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper de referencia citado en los tags (arXiv:2410.17725): https://arxiv.org/abs/2410.17725

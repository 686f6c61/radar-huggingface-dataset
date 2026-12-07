# dronefreak/uavdt-yolov8s

## Resumen

`dronefreak/uavdt-yolov8s` es un detector de objetos YOLOv8s afinado sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de visión aérea centrado en la detección de vehículos desde drones en escenarios de tráfico urbano y carretera. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un marco de trabajo para comparar de forma reproducible detectores modernos con recetas de entrenamiento y métricas de evaluación idénticas. El modelo resuelve el problema de la detección de objetos pequeños en imágenes aéreas capturadas por UAV, un dominio donde los detectores genéricos entrenados en COCO rinden por debajo de lo esperado.

Técnicamente es un YOLOv8s de Ultralytics, una arquitectura CNN de una sola etapa (single-stage) con 11,2 millones de parámetros y 28,6 GFLOPs a 640 píxeles. Se distribuye en formato PyTorch (`best.pt`) y safetensors, con licencia AGPL-3.0. Su relevancia actual radica en que sirve como referencia base dentro del zoo de modelos UAVDT de DetectionBench, que incluye comparativas homogéneas frente a YOLOv9, YOLOv10, YOLO11, YOLO26 y RF-DETR.

Los resultados publicados son modestos en términos absolutos (mAP@50 de 27,12 % en el split de test), pero deben interpretarse dentro de un benchmark especialmente difícil por la escala reducida de los objetos, el movimiento de cámara y las condiciones de iluminación variables. El modelo está pensado para investigación y experimentación en visión aérea, no como solución de producción lista para usar.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN de una etapa, Ultralytics) |
| Parámetros totales | 11.156.793 (11,2 M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | no disponible (pesos PyTorch en FP32; cuantización INT8/FP16 posible vía exportación Ultralytics, no documentada por el autor) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`best.pt`), safetensors |
| Tarea | Detección de objetos |
| Dataset de entrenamiento | dronefreak/UAVDT |
| Modelo base | Ultralytics/YOLOv8 (YOLOv8s) |
| FLOPs | 28,6 B a 640 px |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8s, la variante "small" de la familia YOLOv8 de Ultralytics. Se trata de un detector de una sola etapa con backbone CSPDarknet, cuello PAN-FPN y cabecera de detección desacoplada (decoupled head) con asignación dinámica de etiquetas. El modelo parte de pesos preentrenados en COCO y se afina sobre UAVDT, lo que implica una transferencia de dominio desde imágenes naturales genéricas a imágenes aéreas de tráfico.

El entrenamiento se realizó dentro del marco DetectionBench, que impone una receta común (idénticos hiperparámetros, aumentos de datos y pipeline de evaluación) para todos los detectores comparados. No se detalla en la información disponible el número exacto de épocas, el tamaño de lote, la resolución de entrenamiento ni la composición exacta del split de UAVDT utilizado. La evaluación se realizó con la herramienta `detectionbench-evaluate` sobre el split de test. No se menciona el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. Tampoco se documentan innovaciones técnicas específicas más allá de las propias de YOLOv8.

## Capacidades

- Detección de objetos en imágenes aéreas capturadas por drones (UAV), orientada a vehículos y tráfico.
- Localización con cajas delimitadoras y etiquetas de clase sobre imágenes individuales.
- Detección de objetos pequeños, escenario para el que el dataset UAVDT está diseñado.
- Inferencia sobre vídeo o secuencias de fotogramas (el autor incluye una demo con clips de test de UAVDT).
- Integración con el ecosistema Ultralytics: predicción, validación, exportación a ONNX, TensorRT, OpenVINO y otros formatos.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Monitorización de tráfico desde drones: el modelo detecta vehículos en fotogramas aéreos y puede alimentar un sistema de conteo o seguimiento; es adecuado porque ha sido afinado específicamente sobre UAVDT, cuyas condiciones de cámara e iluminación coinciden con las de este escenario.
- Investigación en detección de objetos pequeños: sirve como línea base reproducible dentro de DetectionBench para comparar nuevos detectores con la misma receta de entrenamiento y evaluación.
- Vigilancia de aparcamientos y vías urbanas con UAV: permite localizar vehículos en imágenes de alta altitud, aunque con las limitaciones de precisión indicadas en los benchmarks.
- Prototipado rápido con Ultralytics: al cargarse con `YOLO(weights)` y `model.predict()`, es útil para validar pipelines de visión aérea antes de invertir en modelos mayores.
- Generación de pseudoetiquetas: sus detecciones pueden servir para preetiquetar grandes volúmenes de imágenes aéreas y reducir el coste de anotación manual, revisando después los resultados.
- Educación y demostraciones: ejemplo práctico de fine-tuning de YOLOv8 sobre un dataset de dominio específico, con métricas públicas y código de evaluación reproducible.
- Análisis offline de grabaciones de vuelo: procesamiento por lotes de vídeos de drones para extraer estadísticas de ocupación viaria.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT (no verificados de forma independiente):

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 27,12 |
| mAP@50-95 | 15,33 |
| Precision | 34,65 |
| Recall | 31,87 |
| F1 Score | 33,2 |

Comparativa dentro del zoo UAVDT de DetectionBench (mAP@50 / mAP@50-95):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| YOLOv8n | 27,80 | 15,30 | no disponible | no disponible |
| **YOLOv8s (este modelo)** | **27,12** | **15,33** | **34,65** | **31,87** |

El modelo se sitúa en la parte baja de la tabla: queda por debajo de YOLOv8n en mAP@50 y muy lejos de YOLO26s o RF-DETR Nano, que superan el 32 % de mAP@50. Los detectores RF-DETR destacan además por precisiones superiores al 70 %.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para lotes pequeños a 640 px; en torno a 0,5 GB en FP16.
- GPU recomendadas: cualquier GPU moderna es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo es tan pequeño que no aprovecha GPUs de gama alta.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes pequeños; también es viable en dispositivos embebidos tipo Jetson tras exportar a TensorRT.
- Opciones de despliegue: Ultralytics (nativo, `best.pt`), exportación a ONNX Runtime, TensorRT, OpenVINO, TFLite y CoreML mediante `model.export()`.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño (28,6 GFLOPs a 640 px) se espera un throughput alto en GPU moderna, pero el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | mAP@50 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|
| YOLOv8s UAVDT (este) | 11,2 M | 27,12 | AGPL-3.0 | Hugging Face |
| YOLOv8n UAVDT | no disponible | 27,80 | AGPL-3.0 | Hugging Face (DetectionBench) |
| YOLOv9s UAVDT | no disponible | 31,82 | GPL-3.0 (Ultralytics) | Hugging Face (DetectionBench) |
| YOLO26s UAVDT | no disponible | 32,98 | no disponible | Hugging Face (DetectionBench) |
| RF-DETR Nano UAVDT | no disponible | 32,78 | no disponible | Hugging Face (DetectionBench) |

Dentro de la misma familia YOLOv8, la variante nano obtiene un mAP@50 ligeramente superior con menos parámetros, lo que sugiere que el tamaño "small" no aporta ventaja en este dominio concreto. Los modelos más recientes del zoo (YOLO26, RF-DETR) superan claramente a este checkpoint.

## Limitaciones y advertencias

- Rendimiento modesto: mAP@50 de 27,12 % y recall de 31,87 % implican que se pierden aproximadamente dos tercios de los objetos reales en el split de test.
- Métricas no verificadas: los resultados proceden del model-index del autor y no han sido replicados de forma independiente.
- Dominio restringido: entrenado sobre UAVDT; el rendimiento puede degradarse fuera de escenarios de tráfico aéreo con condiciones similares.
- Riesgo de falsos positivos y negativos en objetos muy pequeños, oclusiones y movimiento de cámara, propios del dominio UAV.
- Sesgos desconocidos: la información disponible no documenta análisis de sesgo por geografía, hora del día o tipo de vehículo.
- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el código fuente derivado; es una restricción relevante para productos propietarios.
- Sin garantías de producción: el autor no publica curvas de latencia, pruebas de robustez ni validación cruzada entre splits.
- Fecha de creación futura en los metadatos (2026), lo que conviene verificar antes de citar el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov8s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Paper de referencia UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Demo (vídeo): https://huggingface.co/dronefreak/uavdt-yolov8s/resolve/main/assets/demo_banner.mp4

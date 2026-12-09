# dronefreak/uavdt-yolov10s

## Resumen

UAVDT-YOLOv10s es un detector de objetos de la familia YOLOv10, en su variante small, afinado por el usuario dronefreak sobre el conjunto de datos UAVDT (UAV Detection and Tracking), un benchmark de imágenes aéreas capturadas por drones para detección de vehículos. El modelo parte de los pesos Ultralytics/YOLOv10 y se entrena y evalúa dentro de DetectionBench, un marco de trabajo que busca reproducibilidad: recetas de entrenamiento idénticas y métricas de evaluación comunes para comparar detectores modernos sobre varios conjuntos de datos reales.

Con 8,11 millones de parámetros y 25,1 GFLOPs a 640 píxeles, es un modelo compacto pensado para inferencia en tiempo real en entornos con recursos limitados, como plataformas aéreas no tripuladas. Su relevancia radica en que ofrece un punto de comparación reproducible frente a otras familias (YOLOv8, YOLOv9, YOLO11, YOLO26, RF-DETR) bajo exactamente la misma receta sobre UAVDT, lo que permite aislar el efecto de la arquitectura y del tamaño del modelo.

La ficha se basa únicamente en la información publicada en Hugging Face y en la model card del autor. Los resultados declarados no están verificados de forma independiente y las métricas absolutas sobre UAVDT son moderadas (mAP@50 de 28,85 %), lo que refleja la dificultad del dominio aéreo con objetos pequeños y densos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (variante small), detector de una etapa tipo CNN, framework Ultralytics |
| Parametros totales | 8.110.978 (8,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible en la model card (el framework Ultralytics permite exportación a FP16, INT8 y formatos como ONNX/TensorRT, pero el autor no lo documenta) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors en el repo; pesos operativos en `best.pt` (PyTorch) según las instrucciones de uso |
| Cómputo (FLOPs) | 25,1 GFLOPs a 640 px |
| Tarea | Detección de objetos (pipeline `object-detection`) |
| Dataset de entrenamiento/evaluación | UAVDT (`dronefreak/UAVDT`) |

## Arquitectura y entrenamiento

El modelo es un YOLOv10s, es decir, un detector de una sola etapa con arquitectura CNN y un esquema de asignación de etiquetas sin NMS (non-maximum suppression) en la cabeza de detección, característico de la familia YOLOv10. La variante small se sitúa en el rango bajo de capacidad de la familia, con 8,1 M de parámetros y 25,1 GFLOPs a resolución de 640 píxeles, lo que la orienta a inferencia en tiempo real.

El entrenamiento consiste en un ajuste fino (fine-tuning) de los pesos preentrenados Ultralytics/YOLOv10 sobre el conjunto UAVDT, que contiene imágenes aéreas de tráfico y vehículos captadas por drones. La model card no detalla el número de épocas, el tamaño del conjunto, la composición de clases, ni si se aplicaron técnicas de aumento de datos específicas. Tampoco se documenta el uso de RLHF, DPO ni mecanismos de decodificación especulativa, que no aplican a un detector de objetos. La evaluación se realizó con el pipeline estándar de DetectionBench (`detectionbench-evaluate`) sobre el split de test de UAVDT.

## Capacidades

- Detección de objetos en imágenes aéreas, orientada a vehículos y tráfico captado por drones.
- Detección de objetos pequeños, uno de los retos centrales del dominio UAV.
- Inferencia sobre imágenes individuales y vídeo mediante el API de Ultralytics (`model.predict`).
- Integración con el ecosistema Ultralytics: carga desde Hugging Face con `hf_hub_download` y clase `YOLO`.
- Ajuste de umbral de confianza en inferencia (`conf=0.25` en el ejemplo de la model card).
- No soporta tool calling, function calling, razonamiento multi-paso ni capacidades de agente.
- No tiene capacidades multilingües ni de generación de texto: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión multimodal, audio ni otras capacidades generativas.

## Casos de uso

- Vigilancia de tráfico aéreo: el modelo detecta vehículos en imágenes de drones y puede alimentar un sistema de conteo o seguimiento de flujo vehicular en carreteras, aprovechando su bajo coste computacional para procesar secuencias de vídeo.
- Monitorización de aparcamientos: con 8,1 M de parámetros y 25,1 GFLOPs, puede ejecutarse en hardware embebido a bordo de un dron para estimar ocupación de plazas en tiempo real.
- Análisis de congestión urbana: integrado en un pipeline de procesamiento por lotes sobre capturas aéreas periódicas, permite generar estadísticas de densidad de vehículos por zona.
- Búsqueda y rescate asistida: detección de vehículos u objetos en terrenos abiertos captados desde aeronaves no tripuladas, como primera etapa de un sistema de triaje visual.
- Inspección de infraestructuras viarias: detección de vehículos y elementos en calzadas para auditorías de tráfico o detección de incidentes a partir de imágenes de dron.
- Prototipado e investigación en detección aérea: al formar parte de DetectionBench, sirve como línea base reproducible para comparar nuevas arquitecturas o recetas de entrenamiento sobre UAVDT con métricas homogéneas.
- Despliegue en el borde (edge computing): su tamaño reducido permite exportarlo a formatos optimizados y ejecutarlo en GPUs de consumo o aceleradores embebidos para aplicaciones de campo.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de UAVDT, evaluados con DetectionBench. No verificados de forma independiente.

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 28,85 |
| mAP@50-95 | 16,48 |
| Precision | 36,53 |
| Recall | 33,16 |
| F1 Score | 34,76 |

Comparación dentro del zoo de modelos UAVDT de DetectionBench (mismos datos y pipeline, según el autor):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| YOLO26m | 33,43 | 19,56 | 38,14 | 39,84 |
| RF-DETR Medium | 33,28 | 20,54 | 73,03 | 70,03 |
| YOLO26s | 32,98 | 19,61 | 43,86 | 40,38 |
| RF-DETR Nano | 32,78 | 20,31 | 73,60 | 66,98 |
| YOLOv9s | 31,82 | 18,71 | 39,83 | 38,12 |
| YOLOv8m | 31,42 | 18,80 | 40,27 | 37,79 |
| YOLOv10m | 30,12 | 17,33 | 40,13 | 35,68 |
| YOLO11s | 29,10 | 17,16 | 34,32 | 37,31 |
| **YOLOv10s (este modelo)** | **28,85** | **16,48** | **36,53** | **33,16** |
| YOLO11n | 28,56 | 16,30 | 38,04 | 32,26 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja, del orden de cientos de megabytes en FP32/FP16 para un modelo de 8,1 M de parámetros; no se publica una cifra oficial.
- GPU recomendadas: cualquier GPU moderna es suficiente; para producción en tiempo real se recomiendan NVIDIA T4, L4, RTX 4090 o A100/H100 si se procesan muchos flujos en paralelo. También es viable en GPUs integradas y aceleradores embebidos (Jetson Orin, Coral, etc.) mediante exportación.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO y TFLite a través del propio framework; no se documenta soporte nativo de vLLM o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada. Los 25,1 GFLOPs a 640 px sugieren tiempos de inferencia de pocos milisegundos en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | mAP@50 (UAVDT) | mAP@50-95 (UAVDT) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv10s (este modelo) | 8,1 M | 28,85 | 16,48 | AGPL-3.0 | Hugging Face |
| YOLO11s | no disponible en la información | 29,10 | 17,16 | AGPL-3.0 (Ultralytics) | Hugging Face / Ultralytics |
| YOLOv9s | no disponible en la información | 31,82 | 18,71 | GPL-3.0 (según el proyecto original) | Hugging Face / GitHub |
| RF-DETR Nano | no disponible en la información | 32,78 | 20,31 | no disponible en la información | Hugging Face / Roboflow |

Los datos de mAP proceden del zoo UAVDT de DetectionBench publicado por el autor. Las cifras de parámetros de los modelos comparables no se detallan en la información disponible.

## Limitaciones y advertencias

- Métricas absolutas moderadas: un mAP@50 de 28,85 % y un recall de 33,16 % implican una tasa alta de objetos no detectados, poco adecuada para aplicaciones críticas sin revisión humana.
- Resultados no verificados: las métricas están declaradas por el autor y no han sido validadas de forma independiente.
- Dominio restringido: entrenado sobre UAVDT, con imágenes aéreas de tráfico; el rendimiento puede degradarse en otros dominios (imágenes terrestres, otras altitudes, condiciones meteorológicas distintas).
- Sensibilidad a objetos pequeños: aunque el modelo está orientado a detección aérea, los objetos muy pequeños o muy densos siguen siendo un reto, como refleja el bajo recall.
- Sesgos desconocidos: la model card no documenta análisis de sesgos por tipo de vehículo, iluminación, geografía o condiciones climáticas.
- Licencia AGPL-3.0: el uso comercial en servicios en red exige cumplir las obligaciones de copyleft de la AGPL, lo que puede condicionar su integración en productos propietarios.
- Sin información sobre cuantización ni latencias: no hay datos publicados de rendimiento en producción ni de precisión tras cuantización.
- Sin soporte de lenguaje ni de agentes: no es un modelo de propósito general; cualquier uso conversacional o de razonamiento requiere otro modelo complementario.
- Repositorio pequeño y con pocas descargas (29 en el momento de la consulta), lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/uavdt-yolov10s
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Dataset UAVDT en Hugging Face: https://huggingface.co/datasets/dronefreak/UAVDT
- Modelo base Ultralytics YOLOv10: https://huggingface.co/Ultralytics/YOLOv10
- Paper de UAVDT (arXiv:1804.00518): https://arxiv.org/abs/1804.00518
- Paper de YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Documentación de Ultralytics: https://docs.ultralytics.com

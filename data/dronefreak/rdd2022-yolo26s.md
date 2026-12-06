# dronefreak/rdd2022-yolo26s

## Resumen

rdd2022-yolo26s es un detector de objetos YOLO26s ajustado (fine-tuned) sobre el conjunto de datos RDD2022 de daños en carretera, publicado por el usuario dronefreak. El modelo parte de los pesos preentrenados de Ultralytics/YOLO26 y se ha entrenado con el toolkit DetectionBench, un marco que busca reproducir recetas de entrenamiento idénticas y métricas de evaluación homogéneas para comparar detectores modernos sobre datos reales. El resultado es un detector especializado en cuatro clases de deterioro del firme: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.

Se trata de un modelo de visión por computador de tamaño pequeño, con 9.988.944 parámetros (aproximadamente 10,0 M) y 22,8 GFLOPs a 640 píxeles de resolución de entrada. Su relevancia práctica radica en que ofrece un punto de referencia reproducible dentro del zoo de modelos de DetectionBench, permitiendo comparar arquitecturas como YOLOv8, YOLO11, YOLO26 y RF-DETR bajo condiciones controladas sobre el mismo conjunto de datos de daño viario.

El modelo se distribuye en formato PyTorch (.pt) a través de la librería Ultralytics y con licencia AGPL-3.0. Está orientado a tareas de inspección de infraestructuras, mantenimiento de carreteras y sistemas de asistencia a la conducción, no a generación de texto ni a razonamiento multimodal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26s (detector de objetos de una etapa, familia Ultralytics YOLO) |
| Parametros totales | 9.988.944 (aproximadamente 10,0 M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (repo) y best.pt (PyTorch, según la model card) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una etapa perteneciente a la familia YOLO26 de Ultralytics, en su variante "s" (small). La arquitectura sigue el paradigma de detección densa con extracción de características jerárquicas y predicción directa de cajas y clases, con un coste computacional de 22,8 GFLOPs a 640 px. No se dispone de detalles adicionales sobre el diseño interno de la red en la información proporcionada (por ejemplo, mecanismos de atención, estructura del neck o tipo de cabeza de detección).

El entrenamiento se realizó con el toolkit DetectionBench sobre el conjunto RDD2022, con un máximo de 50 épocas configuradas y 50 efectivamente completadas, paciencia de early stopping de 10 épocas, tamaño de lote 16, resolución de imagen 640, optimizador Adam, tasa de aprendizaje inicial de 0,001 y semilla 0. No se especifica en la información disponible el número de tokens de entrenamiento (no aplica), la composición exacta del dataset más allá de sus cuatro clases, ni si se aplicaron técnicas de aumento de datos, destilación o ajuste fino adicional más allá del fine-tuning supervisado sobre los pesos base.

## Capacidades

- Detección de objetos en imágenes: localiza y clasifica cuatro tipos de daño en el firme (grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache).
- Inferencia sobre imágenes individuales o lotes mediante la API de Ultralytics (`model.predict`).
- Salida de cajas delimitadoras con puntuaciones de confianza y clases, apta para postprocesado y análisis cuantitativo.
- Integración con el ecosistema Ultralytics (entrenamiento, validación, exportación a otros formatos según las capacidades de la librería).
- Capacidad de servir como referencia reproducible dentro de DetectionBench para comparativas entre detectores.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, multilingüismo ni modalidades de audio o vídeo descritas en la información disponible.

## Casos de uso

- Inspección automatizada de carreteras: procesar imágenes capturadas por vehículos de inspección o drones para detectar y contabilizar grietas y baches, usando la salida de cajas y confianzas para priorizar reparaciones.
- Mantenimiento predictivo de infraestructuras: alimentar un sistema de gestión de activos viales con detecciones georreferenciadas que permitan planificar el sellado de grietas antes de que degeneren en baches.
- Sistemas de asistencia a la conducción: integrar el detector en un pipeline de percepción que advierta de baches o deterioro del firme en tiempo real, dado su bajo coste computacional (22,8 GFLOPs a 640 px).
- Cartografiado de estado del pavimento a escala municipal: ejecutar inferencia por lotes sobre ortomosaicos o imágenes de drones para generar mapas de deterioro y estimar superficies afectadas.
- Control de calidad en obras y rehabilitaciones: comparar detecciones antes y después de una intervención para verificar la reducción de daños detectados.
- Investigación en visión por computador: utilizar el modelo como línea base reproducible en experimentos de detección de daño viario, comparando con las otras variantes del zoo de DetectionBench bajo la misma receta.
- Automatización de informes de inspección: combinar las detecciones con metadatos de captura para generar informes estructurados de incidencias por tramo de carretera.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022, evaluados con el pipeline de DetectionBench (`detectionbench-evaluate`). No están verificados de forma independiente.

| Métrica | Valor (%) |
|---|---|
| mAP@50 | 61,27 |
| mAP@50-95 | 33,3 |
| Precision | 64,42 |
| Recall | 57,13 |
| F1 Score | 60,55 |

Rendimiento por clase (mAP@50 / mAP@50-95):

| Clase | mAP@50 (%) | mAP@50-95 (%) |
|---|---|---|
| longitudinal_crack | 54,67 | 29,67 |
| transverse_crack | 53,81 | 25,94 |
| alligator_crack | 62,08 | 32,12 |
| pothole | 74,52 | 45,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con aproximadamente 10,0 M de parámetros y 22,8 GFLOPs a 640 px, el modelo es muy ligero y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente para inferencia; para entrenamiento, se recomienda una GPU con 8-16 GB o superior (por ejemplo, RTX 3060/4070/4090, A100, H100) según el tamaño de lote y la resolución.
- Cabe en GPU de consumo: sí, previsiblemente en modelos como RTX 3050, RTX 3060, RTX 4060, RTX 4070 o superiores, así como en iGPU con suficiente memoria compartida para inferencia a baja resolución.
- Opciones de despliegue: Ultralytics (PyTorch), exportación a ONNX, TensorRT, OpenVINO u otros formatos soportados por la librería; no se confirma en la información disponible el soporte de vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

Comparativa dentro del zoo de DetectionBench sobre RDD2022 (split de test), según los datos declarados por el autor:

| Modelo | mAP@50 (%) | mAP@50-95 (%) | Precision (%) | Recall (%) | Licencia |
|---|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 | no disponible |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 | no disponible |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 | AGPL-3.0 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 | AGPL-3.0 |
| YOLO26s (este modelo) | 61,27 | 33,3 | 64,42 | 57,13 | AGPL-3.0 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 | AGPL-3.0 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 | no disponible |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 | AGPL-3.0 |
| YOLO11x | 51,05 | 26,54 | 56,64 | 49,54 | AGPL-3.0 |

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente (campo `verified: false` en el model-index).
- El modelo está especializado exclusivamente en cuatro clases de daño viario; no es un detector de propósito general ni un modelo de lenguaje.
- Riesgo de falsos positivos y falsos negativos: el recall del 57,13 % implica que una fracción significativa de daños reales puede no detectarse, lo que es crítico en aplicaciones de seguridad vial.
- La precisión del 64,42 % indica que aproximadamente un tercio de las detecciones pueden ser incorrectas, lo que exige revisión humana en flujos de trabajo sensibles.
- El rendimiento por clase es desigual: los baches se detectan mucho mejor (mAP@50 de 74,52) que las grietas transversales (53,81), lo que puede sesgar las prioridades de mantenimiento.
- No se dispone de información sobre sesgos demográficos o geográficos, pero el rendimiento puede degradarse en condiciones de iluminación, climatología o tipos de pavimento no representados en RDD2022.
- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el código fuente derivado; es necesario revisar las implicaciones legales antes de integrarlo en productos propietarios.
- No se dispone de información sobre cuantizaciones soportadas ni sobre latencia real en hardware específico.
- El modelo se distribuye principalmente como `best.pt` (PyTorch); aunque el repo incluye safetensors, la carga recomendada en la model card usa el archivo .pt.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-yolo26s
- Dataset RDD2022 en Hugging Face: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base Ultralytics/YOLO26: https://huggingface.co/Ultralytics/YOLO26
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper referenciado en tags (arXiv:2606.03748): https://arxiv.org/abs/2606.03748

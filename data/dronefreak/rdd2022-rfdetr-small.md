# dronefreak/rdd2022-rfdetr-small

## Resumen

RF-DETR Small finetuneado sobre RDD2022 Road Damage es un detector de objetos especializado en la identificación de daños en pavimentos y calzadas. Lo desarrolla el usuario dronefreak como parte de DetectionBench, un framework de evaluación comparativa reproducible que entrena y evalúa detectores modernos con recetas de entrenamiento y métricas idénticas sobre múltiples datasets del mundo real. El modelo parte de Roboflow/rf-detr-small, el detector DETR de Roboflow, y se ha ajustado sobre el dataset RDD2022 para detectar cuatro clases de daño estructural: grietas longitudinales, grietas transversales, grietas de cocodrilo y baches.

La relevancia del modelo reside en su relación entre precisión y coste computacional: con solo 31,8 millones de parámetros alcanza un mAP@50 de 64,71 % en el split de test de RDD2022, superando a detectores YOLO de mayor tamaño como YOLOv8m (62,03 %) o YOLO11x (51,05 %) bajo la misma receta de entrenamiento. Está pensado para tareas de inspección de infraestructuras, mantenimiento predictivo de carreteras y sistemas de asistencia a la conducción, donde la detección temprana de deterioros reduce costes de reparación.

El modelo se distribuye con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales, y sigue el pipeline de object-detection de Hugging Face con la librería rfdetr. Su reducido tamaño (0,3 GB de repositorio) facilita el despliegue en entornos con recursos limitados, incluidos dispositivos edge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer detector basado en DETR con backbone ligero) |
| Parametros totales | 31.801.742 (32,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos en safetensors y checkpoint .pth; no se documentan variantes GGUF/ONNX) |
| Idiomas soportados | no disponible (modelo de visión, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint_best_total.pth (PyTorch) |

## Arquitectura y entrenamiento

El modelo es un finetune de Roboflow/rf-detr-small, un detector de la familia DETR (Detection Transformer) que combina un backbone convolucional ligero con un decoder transformer para la predicción de cajas y clases. RF-DETR emplea un enfoque de detección end-to-end sin necesidad de anclas ni de supresión no máxima (NMS) en la fase de decodificación, lo que simplifica el pipeline de inferencia. El modelo base fue preentrenado por Roboflow y posteriormente ajustado por DetectionBench sobre el dataset RDD2022 con una receta de entrenamiento estandarizada y reproducible.

El entrenamiento se realizó sobre RDD2022 Road Damage, un benchmark de daños en carreteras con cuatro clases (longitudinal_crack, transverse_crack, alligator_crack y pothole). La model card no detalla el número exacto de épocas, el tamaño del dataset ni la composición del split de entrenamiento; solo se indica que la evaluación se hizo sobre el split de test con el pipeline detectionbench-evaluate. No se documenta el uso de RLHF, DPO ni técnicas de alineación, algo esperable en un modelo de visión. La innovación principal del trabajo es metodológica: DetectionBench aplica la misma receta y métricas a todos los detectores comparados, lo que permite una comparación justa entre arquitecturas.

## Capacidades

- Detección de objetos en imágenes de carreteras con cuatro clases de daño: grietas longitudinales, grietas transversales, grietas de cocodrilo y baches.
- Localización de instancias mediante cajas delimitadoras con puntuaciones de confianza por detección.
- Inferencia end-to-end sin NMS, lo que reduce la latencia en pipelines de producción.
- Umbral de confianza configurable en la llamada a `predict` (por defecto 0,25 en el ejemplo de la model card).
- Integración con la librería rfdetr y con huggingface_hub para la descarga de pesos.
- Evaluación con métricas estándar de detección (mAP@50, mAP@50-95, precision, recall, F1) mediante el pipeline de DetectionBench y Supervision.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingües ni de generación de texto.

## Casos de uso

- Inspección automatizada de carreteras: el modelo se integra en vehículos con cámara o drones que recorren la calzada y detectan baches y grietas en tiempo real, permitiendo priorizar reparaciones según la severidad y la frecuencia de los daños detectados.
- Mantenimiento predictivo de infraestructuras: las detecciones se acumulan en un sistema de gestión de activos (por ejemplo, un SIG) para modelar la evolución del deterioro del pavimento y planificar el presupuesto de reparación con datos objetivos.
- Asistencia a la conducción: el detector puede alimentar sistemas ADAS que alerten al conductor o ajusten la suspensión ante baches y grietas profundas, gracias a su bajo coste computacional (32,1 M de parámetros) que permite ejecución en tiempo real en hardware embebido.
- Análisis de imágenes satelitales o aéreas: con imágenes de dron o satélite de alta resolución, el modelo identifica tramos deteriorados en grandes extensiones de red viaria sin necesidad de inspección presencial.
- Control de calidad en obras: durante la construcción o el reasfaltado, el modelo verifica que la superficie entregada no presenta grietas ni baches antes de la recepción de la obra.
- Investigación en visión por computador: DetectionBench proporciona una receta reproducible que permite a investigadores comparar nuevos detectores contra este baseline con métricas idénticas, facilitando la reproducibilidad de resultados.
- Monitorización de flotas: empresas de transporte pueden procesar imágenes de cámaras de vehículos para mapear el estado de las rutas habituales y evitar tramos con daños que incrementan el desgaste de los neumáticos.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 Road Damage (no verificados de forma independiente):

| Metrica | Valor (%) |
|---|---|
| mAP@50 | 64,71 |
| mAP@50-95 | 35,73 |
| Precision | 65,69 |
| Recall | 59,41 |
| F1 Score | 62,39 |
| Parametros | 32,1 M |
| FLOPs | no disponible |

Comparativa del model zoo de DetectionBench sobre RDD2022 (mismo pipeline de evaluación):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---|---|---|---|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| **RF-DETR Small (este modelo)** | **64,71** | **35,73** | **65,69** | **59,41** |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |
| YOLO11x | 51,05 | 26,54 | 56,64 | 49,54 |

Rendimiento por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 58,38 | 30,83 |
| transverse_crack | 58,96 | 29,61 |
| alligator_crack | 66,66 | 35,23 |
| pothole | 74,86 | 47,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 para los 32,1 M de parámetros (aproximadamente 128 MB de pesos) más las activaciones; en la práctica, un lote de imágenes a resolución típica de detección consume entre 1 y 4 GB según el tamaño del lote.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. Para entrenamiento o finetune se recomienda al menos 8-12 GB.
- Cabe en GPU de consumo: sí, en todas las GPU consumer modernas (GTX 1650 en adelante) e incluso en dispositivos edge con aceleración (Jetson Nano, Coral, NPU integradas) tras exportación.
- Opciones de despliegue: la librería rfdetr con PyTorch es la vía oficial; también es posible exportar a ONNX o TensorRT para producción. No se documentan integraciones nativas con vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no se publican cifras concretas. Por el tamaño del modelo (32,1 M de parámetros y ausencia de NMS), se espera latencia de milisegundos por imagen en GPU moderna, pero el dato exacto no está disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | mAP@50 (RDD2022) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RF-DETR Small (este modelo) | 32,1 M | no aplica | 64,71 | Apache 2.0 | Hugging Face |
| RF-DETR Medium | no disponible | no aplica | 65,08 | Apache 2.0 | Hugging Face (Roboflow) |
| YOLOv8m | no disponible | no aplica | 62,03 | AGPL-3.0 | Ultralytics / Hugging Face |
| YOLOv8s | no disponible | no aplica | 61,45 | AGPL-3.0 | Ultralytics / Hugging Face |
| RF-DETR Nano | no disponible | no aplica | 60,85 | Apache 2.0 | Hugging Face (Roboflow) |

La comparación se limita al mismo dataset y pipeline de evaluación; los parámetros de los modelos YOLO no se detallan en la información proporcionada. La ventaja principal de este modelo frente a YOLOv8m es que obtiene mayor mAP@50 con presumiblemente menos parámetros y con licencia Apache 2.0, frente a la AGPL-3.0 de Ultralytics, lo que simplifica el uso comercial.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrenó exclusivamente sobre RDD2022, por lo que su rendimiento puede degradarse en condiciones de iluminación, climatología o tipos de pavimento no representados en el dataset (por ejemplo, carreteras de tierra, nieve o asfalto mojado).
- Riesgo de alucinación: como todo detector, puede generar falsos positivos en texturas que se parezcan a grietas (sombras, marcas viales, juntas de dilatación) y falsos negativos en daños pequeños o poco contrastados.
- Limitaciones de contexto o idioma: no aplica el concepto de contexto textual; el modelo no procesa lenguaje. La resolución de entrada y el tamaño mínimo de objeto detectable vienen determinados por la configuración de RF-DETR Small y no se documentan en la model card.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no obstante, conviene revisar la licencia del dataset RDD2022 por si impone condiciones adicionales sobre los pesos derivados.
- Caveat para producción: los resultados de benchmarks están declarados por el autor y marcados como no verificados; se recomienda validar el modelo sobre imágenes del dominio objetivo antes de desplegarlo. El rendimiento por clase muestra que las grietas longitudinales y transversales (mAP@50 en torno al 58 %) son más difíciles que los baches (74,86 %), lo que puede requerir umbrales ajustados por clase.
- No se documenta el número de épocas, el tamaño del dataset ni la composición exacta del split, lo que limita la reproducibilidad completa del entrenamiento a partir de la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dronefreak/rdd2022-rfdetr-small
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Modelo base RF-DETR Small: https://huggingface.co/Roboflow/rf-detr-small
- Repositorio Supervision (métricas de evaluación): https://github.com/roboflow/supervision
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper referenciado arXiv:2511.09554: https://arxiv.org/abs/2511.09554
- Paper referenciado arXiv:2304.07193: https://arxiv.org/abs/2304.07193

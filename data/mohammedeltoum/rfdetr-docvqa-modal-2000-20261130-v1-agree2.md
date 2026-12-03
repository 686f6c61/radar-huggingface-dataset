# MohammedEltoum/rfdetr-docvqa-modal-2000-20261130-v1-agree2

## Resumen

rfdetr-docvqa-modal-2000-20261130-v1-agree2 es un modelo de deteccion de objetos basado en RF-DETR (Roboflow Detection Transformer) y afinado sobre el modelo base Roboflow/rf-detr-large. Lo desarrolla el usuario MohammedEltoum y esta orientado a la deteccion de elementos estructurales en documentos (tablas, imagenes, diagramas, figuras y graficos), un paso previo habitual en pipelines de Document Visual Question Answering (DocVQA) y extraccion de informacion documental.

El modelo parte de la arquitectura RF-DETR en su variante large, un transformer de deteccion con 33,6 millones de parametros, y se ha reentrenado con un regimen supervisado convencional (AdamW, cosine schedule, 20 epocas, batch de 8 y learning rate 5e-5). El resultado es un checkpoint de 2,8 GB en formato safetensors, compatible con la libreria transformers y con la etiqueta endpoints_compatible, lo que facilita su despliegue en Inference Endpoints.

Es relevante porque ejemplifica el patron de especializacion de detectores genericos en dominios documentales: en lugar de entrenar desde cero, se reutiliza un detector fuerte y se adapta a categorias propias de documentos. No obstante, las metricas reportadas por el autor son muy bajas (mAP de 0,0355), por lo que debe considerarse un experimento en fase temprana mas que un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Detection Transformer), variante large |
| Parametros totales | 33.623.790 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Roboflow/rf-detr-large, un detector de objetos basado en transformer (DETR) desarrollado por Roboflow. RF-DETR combina un backbone de extraccion de caracteristicas con un decoder transformer que predice conjuntos de cajas y clases, siguiendo el paradigma set-prediction de la familia DETR. El checkpoint afinado conserva esa arquitectura y solo modifica los pesos mediante fine-tuning supervisado.

El entrenamiento se realizo con los siguientes hiperparametros declarados en la model card: learning rate 5e-5, batch de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW (variante fused, betas 0,9 y 0,999, epsilon 1e-8), scheduler cosine con warmup del 5 % y 20 epocas. El conjunto de datos de entrenamiento no se especifica ("unknown dataset" en la model card), aunque el nombre del modelo sugiere un subconjunto de DocVQA con 2000 muestras y una anotacion de consenso ("agree2"). No se documenta el numero de tokens ni la composicion del dataset, ni si hubo etapas de RLHF o DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes de documentos, con categorias especificas de tipo chart, diagram, figure, image y table.
- Localizacion de cajas delimitadoras con puntuaciones de confianza por clase.
- Salida compatible con el pipeline object-detection de transformers.
- Integracion con Inference Endpoints (tag endpoints_compatible).
- No soporta generacion de texto, razonamiento, codigo ni matematicas: es exclusivamente un modelo de vision.
- No dispone de tool calling ni de capacidades de agente.
- No se documentan capacidades multilingues (no aplica a un detector).
- No se documenta modo thinking, vision adicional, audio ni otras capacidades especiales.

## Casos de uso

- Extraccion de tablas en documentos escaneados: el modelo localiza regiones de tabla (mAP Table 0,1152; MAR@100 Table 0,731) que despues pueden pasarse a un OCR o a un modelo de reconocimiento de estructura para reconstruir la tabla.
- Preprocesado para DocVQA: detectar imagenes, figuras y diagramas permite recortar regiones y enviarlas a un modelo vision-language para responder preguntas sobre el documento.
- Analisis de informes financieros: identificar graficos y tablas en memorias anuales para enrutar cada region a un extractor especializado.
- Digitalizacion de articulos cientificos: localizar figuras y diagramas para indexarlos o generar resumenes visuales.
- Clasificacion y filtrado de paginas: usar las detecciones como senal para decidir si una pagina contiene contenido visual relevante.
- Anotacion asistida: emplear el modelo como pre-etiquetador en herramientas de anotacion humana, reduciendo el coste de etiquetado en dominios documentales.
- Prototipado de pipelines de document AI: servir como componente inicial en un sistema modular antes de sustituirlo por un detector mas preciso.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto de evaluacion (no verificados de forma independiente):

| Metrica | Valor |
|---|---|
| Loss | 16,8947 |
| mAP | 0,0355 |
| mAP@50 | 0,065 |
| mAP@75 | 0,0319 |
| mAP small | -1,0 (sin muestras) |
| mAP medium | 0,0 |
| mAP large | 0,0371 |
| MAR@1 | 0,1451 |
| MAR@10 | 0,3024 |
| MAR@100 | 0,3759 |
| mAP chart | 0,0051 |
| MAR@100 chart | 0,5067 |
| mAP diagram | 0,0004 |
| MAR@100 diagram | 0,14 |
| mAP figure | 0,0 |
| MAR@100 figure | 0,0 |
| mAP image | 0,0569 |
| MAR@100 image | 0,5019 |
| mAP table | 0,1152 |
| MAR@100 table | 0,731 |

El model-index del autor no incluye resultados adicionales. No se han publicado comparaciones con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 33,6 millones de parametros en fp32 el modelo ocupa aproximadamente 135 MB de pesos; el repositorio de 2,8 GB incluye probablemente checkpoints del entrenador y optimizador, no solo los pesos finales.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia en fp32 o fp16; una RTX 3060, RTX 4090 o A100 funcionan sin problema.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna.
- Opciones de despliegue: transformers (pipeline object-detection), Inference Endpoints, y exportacion a ONNX si se necesita servir con runtime optimizado. No se documenta soporte nativo de vLLM, llama.cpp ni Ollama (no aplican a un detector).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| rfdetr-docvqa-modal-2000-20261130-v1-agree2 | 33,6 M | Deteccion en documentos | Apache 2.0 | Hugging Face |
| Roboflow/rf-detr-large (base) | no disponible | Deteccion de objetos generica | no disponible | Hugging Face |
| DETR / Deformable DETR (referencia) | variable | Deteccion de objetos generica | Apache 2.0 (original) | Repositorios oficiales |
| LayoutLMv3 (referencia documental) | no disponible | Comprension de documentos | no disponible | Hugging Face |

No se dispone de metricas comparables publicadas para estos modelos en el mismo conjunto de evaluacion, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Rendimiento muy bajo: mAP global de 0,0355 y mAP de 0 en las clases figure y medium, lo que indica que el modelo no detecta de forma fiable varias categorias.
- Clase figure sin detecciones utiles (mAP 0,0 y MAR@100 0,0): no debe usarse para localizar figuras.
- mAP small de -1,0 y mAP medium de 0,0: el modelo no evalua ni detecta objetos pequenos o medianos, un problema serio en documentos con elementos de tamano reducido.
- Dataset de entrenamiento no documentado ("unknown dataset"): imposible reproducir el entrenamiento o conocer la distribucion de clases.
- Model card generica y sin secciones de usos previstos, limitaciones o datos de evaluacion cumplimentadas.
- Riesgo de alucinacion de detecciones: con umbrales de confianza bajos pueden aparecer cajas espurias; requiere calibracion del umbral en produccion.
- Sesgos desconocidos: al no documentarse el dataset, no se pueden evaluar sesgos por tipo de documento, idioma o dominio.
- Licencia Apache 2.0 permite uso comercial, pero el rendimiento actual desaconseja su uso en produccion sin reentrenamiento o validacion adicional.
- No apto para tareas de lenguaje, razonamiento o generacion: es exclusivamente un detector de objetos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MohammedEltoum/rfdetr-docvqa-modal-2000-20261130-v1-agree2
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- Repositorio RF-DETR de Roboflow: no disponible en la informacion proporcionada
- Paper de RF-DETR: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada

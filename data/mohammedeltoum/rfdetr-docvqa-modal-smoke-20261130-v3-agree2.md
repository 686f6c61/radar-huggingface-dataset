# MohammedEltoum/rfdetr-docvqa-modal-smoke-20261130-v3-agree2

## Resumen

El modelo `rfdetr-docvqa-modal-smoke-20261130-v3-agree2` es un ajuste fino de RF-DETR Large, un detector de objetos basado en la arquitectura DETR (DEtection TRansformer) desarrollado originalmente por Roboflow. Este checkpoint concreto ha sido entrenado por el usuario MohammedEltoum y está orientado a tareas de detección de objetos en documentos, presumiblemente en el contexto de DocVQA (Document Visual Question Answering), aunque la model card no documenta el conjunto de datos de entrenamiento ni los usos previstos.

Con 33,6 millones de parámetros, se trata de un modelo compacto dentro de la familia de detectores transformer. El nombre del repositorio sugiere un experimento de "smoke test" (prueba rápida de humo) con fecha futura (2026-11-30) y una variante de entrenamiento denominada "agree2", lo que indica que probablemente se trata de un checkpoint de validación de pipeline más que de un modelo listo para producción.

La relevancia de esta ficha es limitada: los resultados de evaluación declarados por el autor son muy bajos (mAP de 0,0064 en el conjunto de validación), lo que sugiere que el entrenamiento no convergió adecuadamente o que el conjunto de datos era extremadamente pequeño. Se documenta aquí como referencia técnica de un experimento de ajuste fino sobre RF-DETR, no como un modelo recomendado para uso real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | RF-DETR (DETR con backbone transformer, variante Large) |
| Parámetros totales | 33.616.594 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de detección, no de lenguaje) |
| Tipos de cuantización | No disponible (pesos safetensors en precisión original) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Roboflow/rf-detr-large |
| Pipeline | object-detection |
| Tamaño del repositorio | 2,8 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es RF-DETR, un detector de objetos basado en el paradigma DETR (Detection Transformer) que combina un backbone de extracción de características con un decoder transformer para la predicción de cajas delimitadoras y clases. La variante "Large" de Roboflow emplea un backbone de mayor capacidad que las variantes Small o Medium, aunque la model card no detalla la composición exacta del backbone ni el número de capas del decoder.

El entrenamiento se realizó con los siguientes hiperparámetros declarados: learning rate de 5e-05, batch size de 8 (tanto en entrenamiento como en evaluación), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler coseno con warmup del 5%, 20 épocas y semilla 42. No se especifica el número de tokens ni la composición del conjunto de datos (la model card indica "unknown dataset"). No se menciona el uso de RLHF, DPO ni ninguna técnica de alineación, lo cual es esperable en un modelo de detección de objetos. Tampoco se documentan innovaciones técnicas adicionales más allá de las propias de RF-DETR.

## Capacidades

- Detección de objetos en imágenes de documentos: el modelo está ajustado para predecir cajas delimitadoras y clases sobre imágenes, presumiblemente de documentos (tablas, gráficos, imágenes embebidas).
- Clasificación de regiones documentales: según las métricas de evaluación, el modelo distingue categorías como "Chart", "Image" y "Table", aunque los resultados para Chart y Table son -1,0 (sin detecciones válidas).
- Procesamiento de imágenes a resolución nativa del backbone RF-DETR Large (no especificada en la model card).
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües (no procesa texto).
- No dispone de modo "thinking", visión general, audio ni otras capacidades especiales más allá de la detección de objetos.

## Casos de uso

- **Prototipado de pipelines de DocVQA**: el modelo puede usarse como componente de detección de regiones (tablas, gráficos, imágenes) en un sistema de pregunta-respuesta sobre documentos, aunque los resultados actuales (mAP 0,0064) hacen necesario un reentrenamiento con datos adecuados antes de cualquier uso real.
- **Validación de infraestructura de entrenamiento**: dado su carácter de "smoke test", sirve para verificar que el pipeline de fine-tuning de RF-DETR funciona correctamente (carga de datos, cálculo de pérdidas, evaluación de métricas COCO) antes de lanzar entrenamientos a mayor escala.
- **Detección de regiones en documentos escaneados**: con un reentrenamiento sobre un dataset etiquetado de documentos, podría emplearse para localizar tablas e imágenes en facturas, informes o artículos científicos, facilitando su posterior extracción y OCR.
- **Investigación sobre detección de objetos en dominios documentales**: como checkpoint de referencia para comparar estrategias de ajuste fino sobre RF-DETR Large en tareas de análisis de documentos.
- **Generación de datasets sintéticos anotados**: el modelo puede integrarse en un pipeline de pre-anotación (con revisión humana) para acelerar el etiquetado de grandes volúmenes de documentos, siempre que se reentrene previamente con datos representativos.
- **Evaluación comparativa de arquitecturas DETR**: útil en entornos de investigación para medir el impacto del ajuste fino en modelos DETR de tamaño medio (33,6 M de parámetros) frente a alternativas como YOLO o Faster R-CNN en tareas documentales.

## Benchmarks y rendimiento

Los resultados declarados por el autor en la model card (conjunto de evaluación no especificado) son los siguientes:

| Métrica | Valor |
|---|---|
| Loss (evaluación) | 21,4945 |
| mAP | 0,0064 |
| mAP@50 | 0,015 |
| mAP@75 | 0,0026 |
| mAP Small | -1,0 (sin datos) |
| mAP Medium | -1,0 (sin datos) |
| mAP Large | 0,0064 |
| MAR@1 | 0,0 |
| MAR@10 | 0,0 |
| MAR@100 | 0,6 |
| MAR Small | -1,0 (sin datos) |
| MAR Medium | -1,0 (sin datos) |
| MAR Large | 0,6 |
| mAP Chart | -1,0 (sin datos) |
| MAR@100 Chart | -1,0 (sin datos) |
| mAP Image | 0,0064 |
| MAR@100 Image | 0,6 |
| mAP Table | -1,0 (sin datos) |
| MAR@100 Table | -1,0 (sin datos) |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Los valores de mAP son extremadamente bajos (0,0064), lo que indica que el modelo no ha aprendido representaciones útiles para la tarea. Las métricas para las categorías Chart y Table son -1,0, lo que sugiere que no se generaron detecciones válidas para esas clases.

## Requisitos de hardware

- **VRAM estimada para inferencia**: al tratarse de un modelo de 33,6 M de parámetros con pesos en safetensors (2,8 GB de repositorio, que incluye posiblemente el optimizador y otros artefactos), la inferencia en FP32 requiere aproximadamente 135 MB solo para los pesos, más el espacio para activaciones y el backbone. En la práctica, con un batch size pequeño, cabría en GPUs con 4-6 GB de VRAM.
- **GPU recomendadas**: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia. Para entrenamiento, se recomienda al menos una RTX 3090 o A100 para batch sizes mayores.
- **¿Cabe en GPU consumer?**: sí, en todas las GPUs consumer con al menos 6 GB de VRAM.
- **Opciones de despliegue**: al estar basado en `transformers` y safetensors, puede servirse con la API de `transformers` (pipeline de object-detection), con TGI (Text Generation Inference no aplica, pero sí con un servidor de inferencia de visión) o mediante un script personalizado con PyTorch. No se documenta soporte para vLLM, llama.cpp u Ollama (no aplicables a detección de objetos).
- **Latencia y throughput estimados**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | mAP (COCO) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rfdetr-docvqa-modal-smoke-20261130-v3-agree2 | 33,6 M | No aplica | 0,0064 (evaluación propia) | Apache 2.0 | Hugging Face |
| Roboflow/rf-detr-large (base) | No disponible | No aplica | No disponible en la información | Apache 2.0 | Hugging Face |
| DETR (ResNet-50, original) | ~41 M | No aplica | ~42 (COCO) | Apache 2.0 | Hugging Face |
| YOLOv8n | ~3,2 M | No aplica | ~37 (COCO) | AGPL-3.0 | Ultralytics |

La comparación directa es difícil porque el modelo evaluado no reporta métricas sobre COCO y sus resultados en su propio conjunto de validación son muy bajos. El modelo base RF-DETR Large de Roboflow no tiene métricas publicadas en la información disponible. Se recomienda consultar la model card del modelo base para obtener datos de rendimiento en COCO.

## Limitaciones y advertencias

- **Rendimiento muy bajo**: el mAP de 0,0064 en el conjunto de evaluación indica que el modelo no es funcional para detección de objetos en producción. Probablemente el entrenamiento no convergió o el dataset era insuficiente.
- **Dataset desconocido**: la model card indica "unknown dataset", por lo que no se puede evaluar la representatividad de los datos de entrenamiento ni el riesgo de sesgos.
- **Sin documentación de sesgos**: no se han documentado sesgos conocidos, pero al ser un modelo entrenado sobre datos no especificados, existe riesgo de sesgos en la detección de regiones según el tipo de documento.
- **Riesgo de alucinación**: en detección de objetos, el equivalente es la generación de cajas falsas positivas. Con un mAP tan bajo, el riesgo de falsos positivos y falsos negativos es elevado.
- **Limitaciones de idioma**: no aplica (modelo visual), pero no se especifica la procedencia lingüística de los documentos de entrenamiento.
- **Restricciones de licencia**: Apache 2.0 permite uso comercial, pero el modelo base (Roboflow/rf-detr-large) puede tener sus propias condiciones; se recomienda revisar la licencia del modelo base.
- **Caveat para producción**: no usar este checkpoint en producción sin un reentrenamiento completo y una evaluación rigurosa sobre un conjunto de datos representativo. El nombre "smoke" sugiere que es una prueba de pipeline, no un modelo final.
- **Fecha de creación futura**: el repositorio tiene fecha de creación 2026-11-30, lo que puede indicar un error en los metadatos o un experimento planificado.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/MohammedEltoum/rfdetr-docvqa-modal-smoke-20261130-v3-agree2)
- [Modelo base Roboflow/rf-detr-large](https://huggingface.co/Roboflow/rf-detr-large)
- [Repositorio RF-DETR de Roboflow (GitHub)](https://github.com/roboflow/rf-detr) (enlace inferido, no confirmado en la información)
- [Paper DETR original (arXiv)](https://arxiv.org/abs/2005.12872) (referencia arquitectónica, no específica de este modelo)

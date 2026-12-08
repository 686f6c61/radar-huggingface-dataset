# JGame3/qwen3-vl-4b-instruct-lora-20261208-1831

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base Qwen/Qwen3-VL-4B-Instruct, un modelo multimodal de visión y lenguaje de 4.000 millones de parámetros desarrollado por el equipo Qwen de Alibaba. El adaptador ha sido publicado por el usuario JGame3 y está orientado a una tarea muy concreta: la revisión y crítica automática de gráficos estadísticos (diagramas de líneas, dispersión, sectores, barras y áreas), detectando defectos de visualización como ejes invertidos, leyendas ausentes, colores indistinguibles, escalas inconsistentes o títulos inadecuados.

El adaptador se entrenó sobre el dataset JGame3/Labeled_graph_dataset_redaktion_2, con 1.124 ejemplos de entrenamiento, 146 de validación y 2.551 de test, durante 3 épocas y 213 pasos en apenas 0,58 horas. El checkpoint publicado corresponde al paso 140, con un eval-loss de 1,4268 y una token-accuracy de 0,6752, que fue el mejor resultado observado durante el entrenamiento.

Se trata de un artefacto de nicho, no de un modelo generalista: hereda todas las capacidades del Qwen3-VL-4B-Instruct subyacente, pero su valor añadido está en la especialización para auditar visualizaciones de datos. Es relevante para equipos que necesiten automatizar controles de calidad de gráficos en redacciones, paneles de datos o pipelines editoriales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer multimodal Qwen3-VL-4B-Instruct (vision-language) |
| Parametros totales | No disponible (el adaptador pesa 0,3 GB; el modelo base tiene 4.000 millones de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base, no especificada en la model card) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible (los ejemplos de evaluación están en alemán) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Modelo base | Qwen/Qwen3-VL-4B-Instruct |
| Rango LoRA (r) / alpha / dropout | 32 / 64 / 0,05 |
| Dataset de entrenamiento | JGame3/Labeled_graph_dataset_redaktion_2 (1124 train / 146 val / 2551 test) |
| Epocas / pasos | 3,00 / 213 |
| Learning rate | 0,0002 (cosine) |
| Batch efectivo | 16 (2 × 8 acumulación × 1 GPU) |
| Precisión | bf16 |

## Arquitectura y entrenamiento

El adaptador emplea la técnica LoRA con rango 32, alpha 64 y dropout 0,05, aplicada sobre el modelo base Qwen3-VL-4B-Instruct. Este modelo base es un transformer multimodal que combina un codificador visual con un decodificador de lenguaje, aunque la model card del adaptador no detalla la arquitectura interna del base ni la composición exacta del dataset de entrenamiento más allá de su nombre y tamaño. El entrenamiento se realizó en bf16 con un learning rate de 0,0002 y un scheduler cosine, durante 3 épocas completas (213 pasos) en 0,58 horas, lo que sugiere un ajuste rápido y de bajo coste computacional sobre una única GPU.

La innovación técnica destacable no está en la arquitectura sino en la especialización: el adaptador aprende a generar críticas textuales sobre gráficos, señalando defectos de visualización. El dataset de entrenamiento parece estar etiquetado con categorías de defectos (por ejemplo, missing_source, indistinguishable_colors, inverted_axis, missing_title, inappropriate_item_order, misrepresentation, no_legend, inconsistent_tick_intervals), lo que indica un enfoque de clasificación y generación guiada. No se menciona el uso de RLHF ni DPO; el entrenamiento parece ser un fine-tuning supervisado estándar con pérdida de entropía cruzada sobre tokens.

## Capacidades

- Generación de texto descriptivo y crítico sobre imágenes de gráficos estadísticos.
- Detección de defectos de visualización: ejes invertidos, escalas inconsistentes, leyendas ausentes, colores indistinguibles, títulos inadecuados, fuentes no citadas, orden incorrecto de categorías y representación engañosa de datos.
- Razonamiento multimodal: combina la interpretación visual del gráfico con la generación de una respuesta textual en lenguaje natural.
- Capacidades heredadas del modelo base Qwen3-VL-4B-Instruct: comprensión de imágenes, respuesta a preguntas visuales, generación de texto y posible soporte de tool calling (no confirmado en la model card del adaptador).
- Capacidades multilingües: no documentadas en la model card; los ejemplos de evaluación están en alemán.
- No se documenta soporte de agentes, multi-step reasoning, thinking mode, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Control de calidad editorial de gráficos: el adaptador puede revisar automáticamente las visualizaciones de datos antes de su publicación, señalando defectos como ejes invertidos, leyendas ausentes o escalas inconsistentes, tal como se muestra en los ejemplos de evaluación con gráficos de líneas, barras, sectores, dispersión y áreas.
- Auditoría de paneles de datos (dashboards): integrado en un pipeline que capture imágenes de gráficos generados por herramientas de BI, el modelo puede generar una lista de problemas de visualización para que el equipo de datos los corrija antes de compartir el panel.
- Formación y feedback automatizado para analistas: el adaptador puede actuar como revisor didáctico, explicando por qué un gráfico es defectuoso (por ejemplo, "la y-axis está invertida" o "los colores de las categorías son demasiado similares"), lo que ayuda a mejorar las prácticas de visualización del equipo.
- Verificación de cumplimiento de guías de estilo: en organizaciones con normas de visualización (por ejemplo, citar siempre la fuente, usar escalas coherentes), el modelo puede comprobar si un gráfico cumple con esas reglas y generar un informe de incidencias.
- Procesamiento por lotes de informes y publicaciones: dado el bajo coste de entrenamiento y el tamaño del adaptador (0,3 GB), se puede desplegar en un servidor modesto para revisar cientos de gráficos extraídos de PDFs o páginas web, generando alertas sobre los que presenten defectos graves.
- Investigación en evaluación de visualizaciones: el adaptador y su dataset asociado pueden servir como línea base para estudiar la capacidad de los modelos multimodales de detectar errores de representación gráfica, comparando sus respuestas con anotaciones humanas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card proporciona métricas de entrenamiento y evaluación sobre el propio dataset:

| Metrica | Valor |
|---|---|
| Mejor eval-loss (checkpoint-140) | 1,4268 |
| Eval-loss (último paso) | 1,4797 |
| Eval token-accuracy (último paso) | 0,6724 |
| Train-loss (media) | 1,2477 |
| Train-loss (último log) | 0,9006 |

Además, se incluye una evaluación cualitativa sobre 10 imágenes del split de test con decodificación greedy (seed 42), que muestra que el modelo detecta algunos defectos correctamente (por ejemplo, colores indistinguibles o ejes invertidos) pero también genera falsos positivos y descripciones repetitivas en algunos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: el adaptador LoRA en sí ocupa 0,3 GB, pero requiere cargar el modelo base Qwen3-VL-4B-Instruct. Con cuantización de 4 bits, el modelo base puede ocupar aproximadamente 2,5-3 GB de VRAM; en bf16, alrededor de 8 GB. La VRAM total necesaria para inferencia con el adaptador fusionado o cargado dinámicamente sería similar a la del modelo base más el overhead del adaptador.
- GPU recomendadas: para bf16, una GPU con al menos 12-16 GB de VRAM (RTX 4080/4090, A10, L4). Para cuantización 4 bits, una GPU con 8 GB (RTX 3070/4060 Ti) podría ser suficiente, aunque no se confirma en la model card.
- ¿Cabe en consumer GPU? Sí, previsiblemente en GPUs de gama alta para consumidores (RTX 3090, 4090) en bf16, y en GPUs de gama media con cuantización.
- Opciones de despliegue: al ser un adaptador PEFT, se puede cargar con la librería `peft` sobre el modelo base en PyTorch. Para servir en producción, se podría fusionar el adaptador con el modelo base y desplegar con vLLM, TGI o llama.cpp (si se convierte a GGUF). No se documentan recetas específicas en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la misma categoría (adaptadores LoRA para crítica de gráficos) en la información proporcionada. El modelo base Qwen3-VL-4B-Instruct podría compararse con otros modelos multimodales de tamaño similar (por ejemplo, Llava-1.5-7B, Phi-3-Vision, etc.), pero no se han proporcionado datos de rendimiento comparativo para este adaptador. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El adaptador está especializado en una tarea muy concreta (crítica de gráficos) y su rendimiento fuera de ese dominio no está evaluado; podría degradar las capacidades generales del modelo base si se usa para otras tareas.
- Los ejemplos de evaluación muestran falsos positivos y respuestas repetitivas (por ejemplo, repetir "la descripción de la y-axis es demasiado larga" varias veces), lo que indica que el modelo puede alucinar defectos inexistentes o generar texto redundante.
- La licencia no está especificada, lo que impide conocer las restricciones de uso comercial. Se debe contactar con el autor o asumir que se heredan las restricciones del modelo base Qwen3-VL-4B-Instruct (que tiene su propia licencia, no indicada aquí).
- Los idiomas soportados no están documentados; los ejemplos están en alemán, pero no se confirma si el adaptador funciona igual de bien en castellano u otros idiomas.
- El dataset de entrenamiento es pequeño (1.124 ejemplos) y específico de un dominio (gráficos de estilo periodístico), por lo que el adaptador puede tener dificultades con otros tipos de visualizaciones (3D, interactivas, mapas, etc.).
- No se han publicado benchmarks estandarizados, por lo que no se puede comparar objetivamente con alternativas.
- El repositorio tiene 0 descargas y 0 likes, lo que sugiere que no ha sido validado por la comunidad; úsese con precaución en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/JGame3/qwen3-vl-4b-instruct-lora-20261208-1831
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/JGame3/Labeled_graph_dataset_redaktion_2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

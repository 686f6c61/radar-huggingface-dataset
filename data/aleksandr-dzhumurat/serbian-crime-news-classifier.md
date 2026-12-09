# aleksandr-dzhumurat/serbian-crime-news-classifier

## Resumen

El Serbian Crime News Classifier es un modelo de clasificación de texto binaria especializado en noticias en serbio. Desarrollado por el usuario de Hugging Face aleksandr-dzhumurat, asigna una puntuación a las etiquetas `crime` (clase 1) y `other` (clase 0) a partir del titular y el cuerpo de un artículo periodístico. Se trata de un ajuste fino (fine-tuning) del modelo base Jerteh-81, un modelo de tipo RoBERTa para serbio, al que se le ha añadido una nueva cabeza de clasificación de secuencias.

El modelo resuelve un problema concreto de triaje editorial y monitorización de medios: separar automáticamente las noticias de sucesos o criminalidad del resto del flujo informativo en lengua serbia. Con 81,3 millones de parámetros y un límite de entrada de 512 tokens, es un modelo compacto pensado para inferencia de bajo coste y alto rendimiento en producción, no para generación de texto.

Su relevancia radica en la escasez de recursos especializados para serbio y en la transparencia metodológica del autor: se documentan las particiones de entrenamiento, validación y test, el umbral de decisión elegido para una precisión objetivo de 0,80 y las métricas obtenidas en cada partición. La licencia CC BY-SA 4.0 permite uso comercial con atribución y compartir-al-igual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder) con cabeza de clasificación de secuencias |
| Parametros totales | 81.265.154 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de entrada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Serbio (sr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |
| Modelo base | jerteh/Jerteh-81 (fine-tune) |
| Pipeline | text-classification |
| Tarea | Clasificación binaria de tema (crime / other) |
| Tamano del repositorio | 0,7 GB |
| Descargas | 38 |
| Libreria | transformers |

## Arquitectura y entrenamiento

El modelo parte de Jerteh-81, un encoder de la familia RoBERTa entrenado para serbio por Mihailo Škorić y la Society for Language Resources and Technologies (Jerteh), descrito en el artículo arXiv:2402.14379. Sobre ese backbone se ha añadido una cabeza de clasificación de secuencias con dos etiquetas y se ha realizado un ajuste fino supervisado. La arquitectura es un transformer encoder estándar, sin mecanismos de atención lineal ni decodificación especulativa; el modelo no genera texto, solo produce logits de clasificación.

El entrenamiento utilizó 4.000 artículos de noticias serbias etiquetados, divididos en particiones congeladas y agrupadas por duplicados: 2.560 para entrenamiento, 640 para validación y 800 para test. Se ejecutaron cuatro épocas en una NVIDIA L40S con tasa de aprendizaje de 2e-5, tamaño de lote efectivo de 16 y semilla 42. El checkpoint exportado corresponde al paso 640 (final de la época 4), seleccionado por la mayor precisión media (average precision) en validación. Sobre la partición de validación se eligió un umbral de 0,9664509863500058 para alcanzar una precisión objetivo de 0,80; ese mismo umbral se aplicó posteriormente al test. El texto de entrada se construye concatenando el titular (truncado a 500 caracteres) y el cuerpo (truncado a 2.400 caracteres), normalizando espacios y truncando el conjunto a 512 tokens.

## Capacidades

- Clasificación binaria de tema en noticias serbias: distingue contenido de sucesos/criminalidad (`crime`) del resto (`other`).
- Puntuación probabilística mediante softmax sobre los logits, con umbral de decisión calibrado en validación.
- Procesamiento de titular y cuerpo en una sola secuencia de hasta 512 tokens.
- Manejo de texto en alfabeto cirílico y latino, según los ejemplos de la model card (widget con entradas en ambos alfabetos).
- Inferencia rápida y determinista, apta para pipelines de alto volumen.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento; es exclusivamente un clasificador.

## Casos de uso

- Triaje editorial en redacciones: el modelo permite etiquetar automáticamente el flujo de noticias entrantes y enrutar las de sucesos al equipo de tribunales y policía, reduciendo la revisión manual gracias a su precisión de 0,80 con el umbral calibrado.
- Monitorización de medios y alertas: integrado en un pipeline de scraping, permite detectar de forma continua noticias de criminalidad en medios serbios y disparar alertas o paneles de seguimiento.
- Construcción de corpus especializados: sirve para filtrar grandes volúmenes de prensa serbia y aislar el subconjunto de sucesos para investigaciones lingüísticas, criminológicas o de análisis de discurso.
- Moderación y cumplimiento editorial: ayuda a clasificar contenido sensible y a aplicar políticas de revisión distintas a las noticias de sucesos, con la advertencia de que la puntuación no establece veracidad ni culpabilidad.
- Enriquecimiento de bases de datos periodísticas: como paso previo a la indexación semántica, añade una etiqueta de tema que mejora la búsqueda y la recomendación de contenidos.
- Análisis de tendencias: agregando las puntuaciones a lo largo del tiempo se pueden medir variaciones en la cobertura de sucesos por medio, región o periodo, siempre con evaluación propia sobre cada fuente.
- Filtrado previo en sistemas de resumen o RAG: descarta o prioriza artículos antes de pasarlos a modelos generativos de mayor coste, ahorrando cómputo en la fase de generación.

## Benchmarks y rendimiento

| Particion | Average precision | Precision en umbral | Recall en umbral | F1 en umbral |
|---|---:|---:|---:|---:|
| Validación | 0,8873 | 0,8143 | 0,8261 | 0,8201 |
| Test | 0,8974 | 0,8046 | 0,8046 | 0,8046 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible; las métricas anteriores son las únicas reportadas por el autor y corresponden a su propio conjunto de datos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en fp32 (81,3 M de parámetros), alrededor de 0,17 GB en fp16 y menos de 0,1 GB en cuantización de 8 bits; el repositorio ocupa 0,7 GB por incluir pesos y tokenizador.
- GPU recomendadas: cualquier GPU moderna sirve; el autor entrenó en una NVIDIA L40S, pero para inferencia basta una T4, L4, A10, RTX 3060 o superior.
- Cabe holgadamente en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM, e incluso en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers con PyTorch, Text Embeddings Inference (el modelo está etiquetado como compatible con endpoints), y servidores de inferencia estándar de Hugging Face. No se documenta soporte GGUF ni Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles de forma oficial; por el tamaño del modelo se espera un throughput alto (cientos a miles de documentos por segundo en GPU moderna con batching), pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serbian Crime News Classifier | 81,3 M | 512 tokens | Clasificación binaria de tema en serbio | CC BY-SA 4.0 | Hugging Face |
| jerteh/Jerteh-81 (base) | 81,3 M (aprox.) | 512 tokens | Modelo de lenguaje enmascarado para serbio | No disponible en la información | Hugging Face |
| Modelos multilingües tipo XLM-R base | ~278 M | 512 tokens | Codificación multilingüe, ajustable a clasificación | MIT (según versión) | Hugging Face |

La comparación directa con alternativas especializadas en serbio no está disponible en la información proporcionada. Frente al modelo base, este checkpoint añade la cabeza de clasificación y el ajuste fino específico; frente a encoders multilingües más grandes, ofrece menor coste computacional a cambio de una cobertura lingüística limitada al serbio.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al entrenarse con 4.000 artículos de un conjunto acotado, puede heredar sesgos editoriales de las fuentes utilizadas.
- Riesgo de alucinación: no aplica en el sentido generativo, pero la puntuación no establece que una alegación sea cierta ni determina culpabilidad, como advierte explícitamente la model card.
- Limitación de contexto: la entrada se trunca a 512 tokens, de modo que artículos largos pierden información del final; el propio ejemplo trunca el titular a 500 caracteres y el cuerpo a 2.400 antes de tokenizar.
- Limitación de idioma: solo serbio; el rendimiento en croata, bosnio u otras variantes no está evaluado.
- Generalización: las métricas se midieron sobre artículos reservados del mismo experimento; otros medios, periodos y tipos de documento requieren su propia evaluación.
- Umbral dependiente del contexto: el umbral 0,9664509863500058 se calibró para una precisión objetivo de 0,80 en validación; usarlo fuera de ese dominio puede degradar precisión o recall.
- Licencia: CC BY-SA 4.0 permite uso comercial, pero exige atribución y que las obras derivadas se compartan bajo la misma licencia; hay que revisar también las condiciones del modelo base Jerteh-81.
- Madurez: solo 38 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aleksandr-dzhumurat/serbian-crime-news-classifier
- Modelo base Jerteh-81: https://huggingface.co/jerteh/Jerteh-81
- Revisión del modelo base usada en el entrenamiento: https://huggingface.co/jerteh/Jerteh-81/tree/28be70e9327eaecb5604e8b5795601f5f3549920
- Artículo de Škorić (2024): https://arxiv.org/abs/2402.14379
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

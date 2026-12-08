# 16th-research-lab-ai/actum-embedding_FT

## Resumen

Actum-embedding_FT es un modelo de embeddings de frases (sentence-transformers) desarrollado por 16th-research-lab-ai, construido sobre la arquitectura de texto de Gemma 3 (`gemma3_text`). Su propósito es generar representaciones vectoriales densas para tareas de similitud semántica, recuperación de información (retrieval) y extracción de características, según declara la model card a través de sus etiquetas de pipeline.

El modelo está especializado en un par de idiomas poco cubiertos por los embeddings comerciales habituales: azerbaiyano (az) y ruso (ru). Esto lo hace relevante para aplicaciones de búsqueda semántica y RAG en entornos lingüísticos del Cáucaso y del espacio postsoviético, donde la mayoría de los modelos multilingües rinden por debajo de su media.

Con 302.863.104 parámetros y un repositorio de 2,5 GB en formato safetensors, se sitúa en la gama media de embeddings. El acceso es restringido (gated): requiere aceptar las condiciones del modelo en Hugging Face antes de descargarlo, y la licencia es `model-terms` (términos personalizados, no una licencia open source estándar).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Gemma 3 text) adaptado a embeddings con sentence-transformers |
| Parametros totales | 302.863.104 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; compatibilidad con text-embeddings-inference) |
| Idiomas soportados | Azerbaiyano (az), ruso (ru) |
| Licencia | model-terms (términos personalizados; acceso gated) |
| Formato de pesos | safetensors |
| Dimension de embedding | No disponible |
| Tamano del repositorio | 2,5 GB |

## Arquitectura y entrenamiento

El modelo parte de la torre de texto de Gemma 3, un transformer decoder-only, y se ha reconvertido al paradigma de sentence-transformers para producir embeddings de frase. La etiqueta `gemma3_text` indica que se emplea únicamente el componente lingüístico del modelo multimodal original, sin la torre de visión. El pipeline declarado es `sentence-similarity`, con soporte para `feature-extraction` y despliegue mediante text-embeddings-inference.

No se dispone de información publicada sobre el número de tokens de entrenamiento, la composición del dataset, el uso de pares positivos/negativos (contrastive learning), ni si se aplicaron técnicas de RLHF o DPO. Tampoco se detalla la estrategia de pooling (CLS, mean pooling) ni la normalización de los vectores resultantes. El sufijo `_FT` sugiere un ajuste fino supervisado sobre una base preentrenada, pero la model card no documenta la metodología ni los hiperparámetros empleados.

## Capacidades

- Generación de embeddings de frase para similitud semántica y búsqueda vectorial.
- Recuperación de información (retrieval) en azerbaiyano y ruso.
- Extracción de características (`feature-extraction`) para pipelines de clasificación y clustering.
- Compatible con text-embeddings-inference, lo que permite servirlo como endpoint de embeddings.
- Soporte de la librería sentence-transformers para integración directa en Python.
- Capacidades multilingües limitadas al par az/ru declarado; no se documenta cobertura adicional.
- No se declara soporte de tool calling, agentes, razonamiento multi-paso, visión ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en ruso: indexar un corpus documental con los embeddings del modelo y recuperar pasajes relevantes por similitud coseno, aprovechando su especialización en ruso frente a modelos multilingües genéricos.
- RAG para asistentes en azerbaiyano: usar el modelo como recuperador en un pipeline de generación aumentada, de modo que el LLM generador reciba contexto recuperado en el idioma del usuario.
- Deduplicación y clustering de documentos: agrupar noticias, reseñas o tickets por similitud de embeddings para detectar duplicados o temas recurrentes en corpus az/ru.
- Moderación y clasificación de contenido: entrenar un clasificador ligero sobre los embeddings extraídos para etiquetar textos por categoría en entornos de habla rusa.
- Sistemas de recomendación basados en contenido: representar ítems (artículos, productos, publicaciones) como vectores y calcular recomendaciones por cercanía semántica.
- Búsqueda en bases de conocimiento internas: desplegar el modelo con text-embeddings-inference y conectar la API de embeddings a un motor vectorial (Qdrant, Milvus, pgvector) para búsqueda empresarial en ruso y azerbaiyano.
- Evaluación de paráfrasis y similitud textual: calcular puntuaciones de similitud entre pares de frases para tareas de control de calidad de traducciones o detección de reformulaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: aproximadamente 0,6 GB para los pesos (302,8 M de parámetros), más overhead de activaciones y batch; en la práctica, 1-2 GB según el tamaño de lote y la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100, H100 o L40S para despliegues de alto throughput con text-embeddings-inference.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares; también puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: text-embeddings-inference (soporte declarado en las etiquetas), sentence-transformers en Python, y exportación a otros runtimes si se convierte el formato.
- Latencia y throughput: no disponibles; dependen del hardware, del tamaño de lote y de la longitud de las secuencias.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| actum-embedding_FT | 302,8 M | No disponible | az, ru | model-terms | Gated |
| Multilingual E5 (base/large) | 278 M / 560 M | 512 tokens | ~100 idiomas | MIT | Abierto |
| BGE-M3 | 568 M | 8192 tokens | ~100 idiomas | MIT | Abierto |
| LaBSE | 471 M | 256 tokens | ~109 idiomas | Apache 2.0 | Abierto |

La ventaja diferencial de actum-embedding_FT es su especialización declarada en azerbaiyano y ruso, frente a alternativas multilingües de propósito general. Como contrapartida, su licencia personalizada y el acceso restringido complican la adopción en producción, y no hay benchmarks publicados que permitan verificar su rendimiento frente a E5, BGE-M3 o LaBSE.

## Limitaciones y advertencias

- Acceso restringido: es necesario aceptar los términos en Hugging Face antes de descargar los pesos, lo que puede bloquear automatizaciones y despliegues en CI/CD.
- Licencia `model-terms` no estándar: es imprescindible revisar las condiciones antes de un uso comercial; no se garantiza permiso de uso comercial ni de redistribución.
- Cobertura lingüística limitada a azerbaiyano y ruso; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad en tareas de retrieval o similitud, lo que obliga a evaluar el modelo en el dominio propio antes de adoptarlo.
- Riesgo de sesgos: al derivar de Gemma 3, puede heredar sesgos presentes en los datos de preentrenamiento de la base, no documentados en esta ficha.
- Riesgo de alucinación no aplica en el sentido generativo (no genera texto), pero sí puede producir embeddings poco discriminativos en dominios alejados de su entrenamiento.
- Longitud de contexto y dimensión de embedding no documentadas: dificulta el dimensionado de índices vectoriales y la planificación de pipelines.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni señales de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/16th-research-lab-ai/actum-embedding_FT
- Documentación de sentence-transformers: https://www.sbert.net/
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
- Familia Gemma 3 (modelo base): https://huggingface.co/google/gemma-3-4b-it

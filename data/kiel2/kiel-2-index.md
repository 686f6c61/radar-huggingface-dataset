# kiel2/Kiel-2-Index

## Resumen

Kiel-2-Index es un modelo de embeddings densos para recuperación de información y similitud semántica, publicado por el usuario kiel2 en Hugging Face. Se trata de un fine-tuning de BAAI/bge-large-en-v1.5, un transformer BERT de 335.141.888 parámetros que proyecta frases y párrafos en un espacio vectorial de 1024 dimensiones, optimizado para tareas de retrieval empresarial y de dominio general.

El modelo se distribuye como pipeline de sentence-transformers con arquitectura BertModel, pooling CLS y normalización L2, con una longitud máxima de secuencia de 512 tokens y función de similitud coseno. Está etiquetado como "kiel-branded" y compatible con text-embeddings-inference y endpoints, lo que facilita su despliegue en infraestructura de búsqueda vectorial.

Su relevancia radica en ofrecer un encoder de recuperación de alto rendimiento con licencia Apache 2.0 y pesos en safetensors, reutilizable en pipelines RAG, búsqueda semántica y clustering. No obstante, la información pública disponible es escasa: no hay datos de benchmarks ni de composición del entrenamiento.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer BERT (BertModel) con pooling CLS y normalización |
| Parámetros totales | 335.141.888 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponibles (modelo base en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimensión de salida | 1024 |
| Función de similitud | Coseno |
| Librería | sentence-transformers |
| Modelo base | BAAI/bge-large-en-v1.5 |
| Tamaño del repositorio | 2,7 GB |

## Arquitectura y entrenamiento

Kiel-2-Index sigue la arquitectura clásica de Sentence-BERT: un backbone BertModel que extrae el last_hidden_state, seguido de una capa de pooling en modo CLS con prompt incluido y una capa de normalización. El resultado es un vector denso de 1024 dimensiones por texto de entrada, comparable mediante similitud coseno.

El modelo parte de BAAI/bge-large-en-v1.5, un encoder en inglés de la familia BGE (BAAI General Embedding) entrenado con objetivos de recuperación contrastiva. No se ha publicado información sobre el conjunto de datos de fine-tuning, el número de tokens de entrenamiento, la composición del corpus ni si se emplearon técnicas de RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la configuración estándar de sentence-transformers.

## Capacidades

- Generación de embeddings densos de 1024 dimensiones para frases y párrafos de hasta 512 tokens.
- Similitud semántica y recuperación de información (retrieval) mediante similitud coseno.
- Extracción de características (feature-extraction) a nivel de secuencia.
- Soporte de integración con sentence-transformers, text-embeddings-inference y endpoints compatibles.
- Capacidades multilingües: no disponibles; el modelo base es en inglés.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda semántica en bases de conocimiento: el modelo indexa documentos y consultas en un espacio de 1024 dimensiones, permitiendo recuperar los fragmentos más relevantes por similitud coseno en corpus de hasta 512 tokens por pasaje.
- Pipelines RAG (retrieval-augmented generation): actúa como recuperador denso que alimenta a un LLM generativo con los pasajes más cercanos a la consulta del usuario, gracias a su compatibilidad con text-embeddings-inference.
- Deduplicación y clustering de documentos: al normalizar los embeddings, se pueden agrupar noticias, tickets o registros similares mediante umbrales de coseno, útil en limpieza de corpus.
- Sistemas de recomendación basados en contenido: compara descripciones de productos o artículos con el perfil del usuario para sugerir elementos afines.
- Moderación y clasificación de similitud: detecta mensajes duplicados o casi duplicados en foros y sistemas de soporte, como ilustra el widget de la model card con pares de frases periodísticas.
- Motor de búsqueda interna empresarial: indexa documentación corporativa en inglés y responde consultas en lenguaje natural recuperando los pasajes más similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,3 GB solo para pesos (335 M de parámetros), más overhead de activaciones y batch; en FP16/BF16 se reduce a unos 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para batches pequeños; A100, H100 o RTX 4090 para alto throughput.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con 6-8 GB o más.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference (TEI), endpoints de Hugging Face; no se documenta soporte explícito de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Dimensión | Licencia | Notas |
|---|---|---|---|---|---|
| Kiel-2-Index | 335 M | 512 tokens | 1024 | Apache 2.0 | Fine-tuning de bge-large-en-v1.5 |
| BAAI/bge-large-en-v1.5 | 335 M | 512 tokens | 1024 | MIT (según el modelo base) | Modelo base original, ampliamente evaluado |
| BAAI/bge-base-en-v1.5 | 109 M | 512 tokens | 768 | MIT (según el modelo base) | Versión más ligera de la familia BGE |
| intfloat/e5-large-v2 | 335 M | 512 tokens | 1024 | MIT | Embedder alternativo en inglés con buen rendimiento en MTEB |

La comparativa se basa en datos públicos de los modelos citados; no hay benchmarks publicados de Kiel-2-Index que permitan cuantificar su mejora o degradación frente al modelo base.

## Limitaciones y advertencias

- No se han publicado benchmarks ni evaluación independiente; el rendimiento real frente a bge-large-en-v1.5 es desconocido.
- El modelo base es en inglés, por lo que el soporte multilingüe es limitado o inexistente.
- Longitud máxima de 512 tokens: los documentos más largos deben fragmentarse antes de la indexación.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de recuperación irrelevante en dominios muy alejados del corpus de entrenamiento.
- Sesgos conocidos: no disponibles; hereda los sesgos del corpus de entrenamiento del modelo base.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base BAAI/bge-large-en-v1.5.
- El modelo tiene 34 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación comunitaria; no se recomienda para producción sin evaluación propia.
- No se documentan tipos de cuantización ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Index
- Modelo base: https://huggingface.co/BAAI/bge-large-en-v1.5
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio Sentence Transformers: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084

# kiel2/Kiel-2-Poly

## Resumen

Kiel-2-Poly es un modelo de embeddings de texto multilingüe publicado por el usuario kiel2 en Hugging Face. Se trata de un ajuste (finetune) del modelo base `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, orientado a tareas de similitud semántica entre frases, recuperación de información y agrupamiento (clustering) en varios idiomas.

El modelo proyecta frases y párrafos a un espacio vectorial denso de 768 dimensiones, utilizando similitud coseno como función de comparación. Su arquitectura subyacente es XLM-RoBERTa (MPNet en el modelo base), con una capa de pooling de media sobre la última capa oculta. La longitud máxima de secuencia es de 128 tokens, lo que lo limita a fragmentos cortos y no a documentos extensos.

Es relevante porque los modelos de embeddings multilingües de este tipo son la base de sistemas de búsqueda semántica, RAG y deduplicación de textos en entornos con múltiples idiomas. Sin embargo, el repositorio presenta muy poca actividad (5 descargas, 0 likes) y no incluye información sobre licencia ni sobre los idiomas concretos soportados, lo que limita su evaluación para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con pooling de media |
| Parametros totales | 278.043.648 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | no disponibles (el modelo base es multilingüe, pero el autor no detalla la cobertura) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 |
| Funcion de similitud | similitud coseno |
| Libreria | sentence-transformers |
| Tamano del repositorio | 1.1 GB |

## Arquitectura y entrenamiento

Kiel-2-Poly se construye sobre `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, un modelo basado en XLM-RoBERTa con arquitectura de encoder transformer. La configuración completa que documenta el autor es un `SentenceTransformer` compuesto por un módulo `Transformer` con arquitectura `XLMRobertaModel` (tarea `feature-extraction`, salida `last_hidden_state`) seguido de un módulo `Pooling` con `embedding_dimension` de 768, `pooling_mode` de media e `include_prompt` activado.

No se dispone de información sobre el proceso de entrenamiento específico del finetune: no se indican el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de aprendizaje contrastivo, RLHF o DPO. El autor tampoco documenta innovaciones técnicas adicionales más allá de la herencia del modelo base. La model card incluye únicamente la referencia al paper original de Sentence-BERT (Reimers y Gurevych, EMNLP 2019) como cita metodológica.

## Capacidades

- Generación de embeddings densos de 768 dimensiones para frases y párrafos cortos (hasta 128 tokens).
- Similitud semántica entre frases mediante similitud coseno.
- Recuperación de información semántica (semantic search) y ranking de candidatos.
- Agrupamiento (clustering) de textos por similitud semántica.
- Capacidad multilingüe heredada del modelo base, aunque el autor no especifica los idiomas cubiertos.
- Extracción de características (`feature-extraction`) mediante la API de sentence-transformers.
- Compatible con `text-embeddings-inference` y con endpoints compatibles del Hub.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades de visión o audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en bases documentales multilingües: el modelo genera vectores de 768 dimensiones para consultas y fragmentos, permitiendo recuperar pasajes relevantes por similitud coseno en un índice vectorial (FAISS, Qdrant, pgvector). Adecuado para fragmentos de hasta 128 tokens.
- Deduplicación y agrupamiento de contenidos: agrupar noticias, tickets o reseñas semánticamente equivalentes en distintos idiomas mediante clustering sobre los embeddings generados.
- Componente de recuperación en pipelines RAG: indexar fragmentos cortos de documentación y recuperar los más cercanos a la pregunta del usuario antes de pasarlos a un LLM generador.
- Clasificación de textos por similitud con prototipos: asignar categorías comparando el embedding de cada texto con embeddings de referencia de cada clase, sin necesidad de entrenar un clasificador supervisado.
- Detección de paráfrasis y similitud entre frases: comparar pares de frases para identificar reformulaciones, útil en control de calidad de traducciones o en moderación de contenido duplicado.
- Sistemas de recomendación basados en contenido: representar ítems textuales (descripciones de productos, artículos) como vectores y recomendar los más similares al historial del usuario.
- Filtrado semántico en pipelines de datos: descartar documentos casi duplicados antes de entrenar otros modelos, reduciendo redundancia en el corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,1 GB para los 278 millones de parámetros, más overhead de activaciones.
- En fp16/bf16: aproximadamente 0,56 GB de pesos, más overhead; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para GPUs de gama alta.
- Cabe en GPU consumer (incluso en GPUs de gama baja) y puede ejecutarse en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (Python), `text-embeddings-inference` (mencionado en los tags del Hub), y endpoints compatibles del Hub. No se documenta soporte explícito de llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kiel-2-Poly | 278M | 128 tokens | 768 | no disponible | Hugging Face (kiel2/Kiel-2-Poly) |
| paraphrase-multilingual-mpnet-base-v2 | ~278M | 128 tokens | 768 | Apache 2.0 (modelo base de sentence-transformers) | Hugging Face (sentence-transformers) |
| multilingual-e5-base | ~278M | 512 tokens | 768 | MIT | Hugging Face (intfloat) |
| LaBSE | ~471M | 256 tokens | 768 | Apache 2.0 | Hugging Face (sentence-transformers) |

Kiel-2-Poly comparte arquitectura y dimensión de embedding con su modelo base, pero no documenta mejoras medibles ni licencia. Frente a `multilingual-e5-base` ofrece menos contexto (128 frente a 512 tokens) y carece de benchmarks publicados. Frente a LaBSE tiene menos parámetros y menor contexto. La ausencia de licencia y de evaluaciones lo sitúa por detrás de las alternativas establecidas para uso en producción.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- Idiomas soportados no documentados: aunque el modelo base es multilingüe, el autor no especifica la cobertura real del finetune.
- Longitud máxima de 128 tokens: inadecuado para documentos largos; requiere fragmentación previa.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente al modelo base ni frente a alternativas.
- Actividad muy baja en el Hub (5 descargas, 0 likes): no hay señales de mantenimiento, soporte ni validación por la comunidad.
- Riesgo de alucinación no aplica directamente (no es un modelo generativo), pero sí existe riesgo de recuperar fragmentos semánticamente cercanos pero incorrectos en tareas de búsqueda.
- Sesgos conocidos: no disponibles; se heredan los del modelo base XLM-RoBERTa/MPNet, no documentados por el autor.
- Al ser un finetune sin documentación del proceso, no se puede verificar qué datos se usaron ni si hubo contaminación o sobreajuste a dominios concretos.

## Enlaces

- Hugging Face: https://huggingface.co/kiel2/Kiel-2-Poly
- Modelo base: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Paper Sentence-BERT: https://arxiv.org/abs/1908.10084

# mahiyama/Sazanami-Embed-310m

## Resumen

Sazanami-Embed-310m es un modelo de recuperación densa (bi-encoder) en japonés desarrollado por el usuario mahiyama, inicializado a partir de `sbintuitions/modernbert-ja-310m`. Su función es codificar consultas y documentos en un único vector de 768 dimensiones por texto, de modo que la relevancia se calcula mediante similitud coseno. Está diseñado específicamente para tareas de búsqueda de información y similitud semántica en japonés, no como modelo generativo.

El modelo se presenta como la variante de un solo vector de una familia de cuatro modelos entrenados con la misma inicialización, datos y función de pérdida: Sazanami-ColBERT-310m, Sazanami-AGC-310m, Sazanami-MetaEmbed-310m y este Sazanami-Embed-310m. La diferencia entre ellos es únicamente cuántos vectores representan cada documento, lo que permite comparar representaciones multi-vector y single-vector sin alterar otras condiciones experimentales.

Con unos 315 millones de parámetros, una ventana de entrada de hasta 8.192 tokens y licencia MIT, es relevante para quienes necesitan un recuperador japonés ligero, con almacenamiento mínimo (un vector por documento) y compatible con el ecosistema sentence-transformers y text-embeddings-inference. El modelo lleva prefijos internos para consulta y documento, por lo que no deben añadirse manualmente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (ModernBERT-Ja) con mean pooling, sin capa de proyección adicional |
| Parametros totales | 314.611.968 (unos 315M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (entrenamiento realizado con 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantización estándar del ecosistema, sin valores publicados) |
| Idiomas soportados | japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimension de embedding | 768 |
| Vectores por documento | 1 |
| Funcion de scoring | Similitud coseno |
| Tokenizador | SentencePiece (vocabulario de ModernBERT-Ja) |
| Prefijos | `検索クエリ: ` para consultas y `検索文書: ` para documentos (almacenados en el modelo) |
| Framework principal | sentence-transformers |
| Precision mixta en entrenamiento | bf16 |
| Modelo base | sbintuitions/modernbert-ja-310m |

## Arquitectura y entrenamiento

El modelo parte de `sbintuitions/modernbert-ja-310m`, un transformer ModernBERT en japonés que solo ha pasado por preentrenamiento de modelado de lenguaje enmascarado y no fue entrenado para recuperación. Sobre esa base se añade únicamente mean pooling (incluyendo los tokens de prefijo), sin capa de proyección adicional. Cada consulta y cada documento se codifican en un vector de 768 dimensiones y se comparan por similitud coseno. El entrenamiento se realizó en bf16 con una longitud de 512 tokens, aunque el modelo almacena una longitud máxima de entrada de 8.192 tokens.

Los datos de entrenamiento suman 379.029 ejemplos en dos formatos: n-tuples (una consulta con un positivo y cinco negativos) y pares (consulta con positivo). Las fuentes incluyen auto-wiki-qa (100.000), mqa-ja (100.000), mmarco-ja (50.000), civicqa-ja no público (43.382 en n-tuples y 28.653 en pares), quiz-no-mori (13.422), quiz-works (12.502), amagasaki-qna (11.069 en n-tuples y 7.323 en pares), miracl-retrieval (4.603), mrtydi (3.602), anlp-meeting-retrieval en variantes title-abs (1.926) y title-intro (1.952), y kosodate-faq-pairs-ja (595). No se menciona en la información disponible el uso de RLHF o DPO; el entrenamiento es de tipo contrastivo con negativos.

La innovación destacable es el diseño controlado de la familia Sazanami: los cuatro modelos comparten inicialización, datos y pérdida, y solo difieren en el número de vectores por documento, lo que facilita comparaciones rigurosas entre recuperación single-vector y multi-vector.

## Capacidades

- Recuperación densa de información en japonés: codifica consultas y documentos en vectores comparables por similitud coseno.
- Búsqueda semántica de un solo vector por documento, con coste de almacenamiento y cómputo mínimo.
- Codificación de consultas y documentos mediante `encode_query` y `encode_document`, con prefijos gestionados internamente por el modelo.
- Manejo de entradas de hasta 8.192 tokens, útil para documentos largos.
- Similitud semántica entre frases y textos en japonés (pipeline sentence-similarity).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No dispone de generación de texto, razonamiento generativo, código, matemáticas, visión ni audio: es un modelo de embeddings.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso.
- Capacidad multilingüe limitada al japonés.

## Casos de uso

- Búsqueda en bases de conocimiento corporativas en japonés: indexar documentos internos como vectores de 768 dimensiones y recuperar los más relevantes ante consultas de empleados, con almacenamiento reducido al ser un vector por documento.
- Atención al cliente y FAQ automatizadas: emparejar preguntas de usuarios con respuestas de catálogos de preguntas frecuentes (el entrenamiento incluye datos de FAQ municipales y de servicios públicos), devolviendo la respuesta más similar.
- RAG (generación aumentada por recuperación) sobre documentación japonesa: usar el modelo como recuperador en un pipeline que alimente a un LLM generativo, aprovechando su ventana de 8.192 tokens para fragmentos largos.
- Búsqueda en portales de administración pública: recuperar trámites, procedimientos y normativa municipal a partir de consultas en lenguaje natural, un dominio presente en los datos de entrenamiento (amagasaki-qna, civicqa-ja).
- Deduplicación y agrupación semántica de contenidos: calcular similitud entre artículos, preguntas o registros para detectar duplicados o agrupar temáticamente.
- Motor de búsqueda para aplicaciones móviles o de bajo recursos: al necesitar solo un vector por documento, el índice es pequeño y la latencia de similitud es baja, adecuado para despliegues con presupuesto de almacenamiento limitado.
- Evaluación comparativa de estrategias de recuperación: al compartir condiciones con las variantes ColBERT, AGC y MetaEmbed, sirve como referencia single-vector en experimentos de ablación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 315M parámetros, en fp32 ocupa aproximadamente 1,3 GB; en bf16/fp16 alrededor de 0,7 GB; en cuantizaciones de 8 bits, del orden de 0,4 GB (estimación a partir del tamaño de parámetros; no publicada por el autor).
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp32; A100, H100, L4, T4 o RTX 4090/3090 son más que suficientes para lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, incluso con lotes amplios.
- Opciones de despliegue: sentence-transformers (referencia), text-embeddings-inference, endpoints compatibles; también es posible exportarlo a otros runtimes de embeddings, aunque no se documenta explícitamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Vectores por documento | Parámetros | Contexto | Licencia | Uso recomendado |
|---|---|---|---|---|---|
| Sazanami-Embed-310m | 1 (768 dim.) | unos 315M | 8.192 tokens | MIT | Minimizar almacenamiento y coste de cómputo |
| Sazanami-ColBERT-310m | Igual al número de tokens no padding | no disponible | no disponible | no disponible | Máxima precisión en documentos largos con muchos candidatos |
| Sazanami-AGC-310m | Hasta 32 | no disponible | no disponible | no disponible | Reducir tamaño de almacenamiento manteniendo multi-vector |
| Sazanami-MetaEmbed-310m | Hasta 64 (reducible) | no disponible | no disponible | no disponible | Cálculo de similitud más rápido |

Los cuatro modelos comparten inicialización (`sbintuitions/modernbert-ja-310m`), datos y pérdida, por lo que la comparación entre ellos es directa en términos de representación. No se dispone de datos de benchmarks ni de parámetros exactos de las otras tres variantes en la información proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente japonés: no soporta otros idiomas de forma fiable.
- Es un modelo de embeddings, no generativo: no produce texto, código ni respuestas; solo representaciones vectoriales.
- No se han publicado resultados de benchmarks, por lo que su rendimiento real frente a alternativas no está cuantificado en la información disponible.
- Los prefijos de consulta y documento están almacenados en el modelo; añadirlos manualmente al texto puede degradar los resultados.
- El entrenamiento se realizó con 512 tokens aunque el modelo admite 8.192; el comportamiento en entradas mucho más largas que las vistas en entrenamiento no está documentado.
- Riesgo de sesgos derivado de los datos de entrenamiento (FAQ municipales, Wikipedia, conjuntos de preguntas y respuestas), que pueden infrarrepresentar dominios especializados.
- Riesgo de alucinación no aplica directamente al no generar texto, pero la recuperación puede devolver documentos poco relevantes si la consulta queda fuera de la distribución de entrenamiento.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los conjuntos de datos de entrenamiento si se redistribuye el modelo en productos derivados.
- El conjunto civicqa-ja no es público, lo que limita la reproducibilidad completa del entrenamiento.
- Descargas y adopción muy bajas en el momento de la ficha (95 descargas, 0 likes), lo que implica poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mahiyama/Sazanami-Embed-310m
- README en japonés: https://huggingface.co/mahiyama/Sazanami-Embed-310m/blob/main/README_ja.md
- Modelo base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Sazanami-ColBERT-310m: https://huggingface.co/mahiyama/Sazanami-ColBERT-310m
- Sazanami-AGC-310m: https://huggingface.co/mahiyama/Sazanami-AGC-310m
- Sazanami-MetaEmbed-310m: https://huggingface.co/mahiyama/Sazanami-MetaEmbed-310m
- Dataset auto-wiki-qa: https://huggingface.co/datasets/mahiyama/auto-wiki-qa
- Dataset mqa-ja: https://huggingface.co/datasets/mahiyama/mqa-ja
- Dataset mmarco-ja: https://huggingface.co/datasets/mahiyama/mmarco-ja
- Dataset miracl-retrieval: https://huggingface.co/datasets/mahiyama/miracl-retrieval
- Dataset mrtydi: https://huggingface.co/datasets/mahiyama/mrtydi
- Dataset amagasaki-qna: https://huggingface.co/datasets/mahiyama/amagasaki-qna
- Dataset quiz-works: https://huggingface.co/datasets/mahiyama/quiz-works
- Dataset quiz-no-mori: https://huggingface.co/datasets/mahiyama/quiz-no-mori
- Dataset anlp-meeting-retrieval: https://huggingface.co/datasets/mahiyama/anlp-meeting-retrieval
- Dataset kosodate-faq-pairs-ja: https://huggingface.co/datasets/mahiyama/kosodate-faq-pairs-ja
- Documentación de SentenceTransformer: https://sbert.net/docs/package_reference/sentence_transformer/model.html

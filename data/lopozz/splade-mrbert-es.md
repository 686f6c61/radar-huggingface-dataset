# lopozz/splade-MrBERT-es

## Resumen

splade-MrBERT-es es un codificador disperso (sparse encoder) asimétrico de tipo SPLADE, publicado por el usuario lopozz y afinado a partir del modelo base BSC-LT/MrBERT-es. Su función es transformar consultas y documentos en vectores dispersos de 51.200 dimensiones mediante una arquitectura "inference-free": la consulta se representa con un `SparseStaticEmbedding` entrenado (sin pasar por el transformer), mientras que los documentos sí atraviesan el encoder transformer con pooling SPLADE (max + ReLU). La similitud se calcula por producto escalar.

El modelo está pensado para recuperación de información dispersa y búsqueda semántica, un nicho donde combina la eficiencia de los índices invertidos clásicos (vectores muy dispersos, con ~8,6 dimensiones activas por consulta y ~218 por documento) con la calidad semántica de un transformer. Se entrenó sobre el dataset `unicamp-dl/mmarco` (528.161 ejemplos) con las pérdidas `SpladeLoss`, `SparseMultipleNegativesRankingLoss` y `FlopsLoss`.

Es relevante porque reduce drásticamente el coste de codificar consultas en producción (al no ejecutar el transformer en el lado de la query) manteniendo un rendimiento sólido en recuperación: nDCG@10 de 0,820 y Recall@10 de 0,917 sobre mmarco según los datos declarados por el autor. Existe una inconsistencia de etiquetado de idioma en la model card (declara `it` pero el modelo base y los ejemplos son en español), que conviene tener en cuenta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | SparseEncoder asimétrico inference-free: Router con ruta `query` (SparseStaticEmbedding, dim 51.200) y ruta `document` (transformer ModernBertForMaskedLM + SpladePooling max/ReLU) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | `it` declarado en la model card (el modelo base es español, BSC-LT/MrBERT-es; los ejemplos de la card están en español) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería sentence-transformers) |

## Arquitectura y entrenamiento

El modelo sigue el patrón de SPLADE asimétrico "inference-free" implementado en sentence-transformers. Un `Router` separa las entradas en dos sub-módulos: las consultas pasan por un `SparseStaticEmbedding` de 51.200 dimensiones congelable/entrenable que mapea tokens directamente a pesos dispersos, sin ejecutar el transformer; los documentos pasan por el transformer `ModernBertForMaskedLM` (heredado de BSC-LT/MrBERT-es) y después por una capa `SpladePooling` con estrategia `max` y activación ReLU sobre las 51.200 dimensiones del vocabulario extendido. La similitud entre consulta y documento es el producto escalar de ambos vectores dispersos.

El entrenamiento se realizó con la librería sentence-transformers sobre `unicamp-dl/mmarco` (528.161 pares), combinando `SpladeLoss`, `SparseMultipleNegativesRankingLoss` (contraste con negativos en batch) y `FlopsLoss`, que penaliza el número de dimensiones activas para mantener la dispersión. El resultado declarado es una media de ~8,56 dimensiones activas por consulta (ratio de dispersión 0,99983) y ~218 por documento (ratio 0,99574), con un coste medio de FLOPs de ~1,057. No se especifica en la información disponible el número de tokens de entrenamiento ni si hubo fases de RLHF o DPO (no aplica habitualmente a este tipo de encoder).

## Capacidades

- Codificación de texto en vectores dispersos de 51.200 dimensiones para recuperación de información y búsqueda semántica.
- Recuperación asimétrica consulta-documento con producto escalar.
- Modo inference-free para consultas: codificación de queries sin coste de transformer.
- Soporte de secuencias largas de hasta 8.192 tokens por documento.
- Integración nativa con la librería sentence-transformers (`SparseEncoder`) y con el ecosistema de índices invertidos dispersos.
- Capacidad multilingüe: no disponible (la card declara únicamente `it`, aunque el modelo base es español).
- Tool calling, agentes, razonamiento multi-paso, visión, audio o modo thinking: no disponibles; es un modelo de extracción de características, no generativo.

## Casos de uso

- Búsqueda semántica en producción con baja latencia: al usar `SparseStaticEmbedding` para las consultas, el coste de codificar la query es prácticamente nulo; el transformer solo se ejecuta al indexar documentos, lo que reduce la latencia percibida por el usuario y el coste de CPU/GPU en el camino crítico.
- Recuperación híbrida léxico-semántica: los vectores dispersos son compatibles con índices invertidos tipo Lucene/OpenSearch/Elasticsearch, permitiendo combinar las ventajas de BM25 con expansión semántica de términos (SPLADE) en un único índice.
- Indexación de documentación técnica o corpus largos: con 8.192 tokens de contexto por documento, puede codificar artículos extensos, informes o páginas completas sin troceado agresivo, manteniendo coherencia semántica en la representación.
- Sistemas de preguntas y respuestas sobre corpus (RAG): como primera etapa de recuperación sobre una base documental, alimentando después un modelo generativo con los pasajes recuperados; la dispersión extrema (~218 dimensiones activas por documento) reduce el almacenamiento del índice frente a embeddings densos.
- Búsqueda en catálogos y bases de conocimiento internas: la combinación de expansión de términos y bajo coste de consulta encaja en escenarios con millones de documentos y consultas frecuentes, donde el presupuesto de inferencia por query es limitado.
- Filtrado y deduplicación semántica de grandes colecciones: la codificación de documentos en vectores dispersos permite calcular similitudes por producto escalar de forma eficiente para agrupar o descartar contenidos redundantes antes de etapas posteriores.
- Evaluación y prototipado de pipelines de recuperación: al integrarse con sentence-transformers, se puede comparar frente a recuperadores densos o léxicos con métricas estándar (nDCG@10, MRR@10, Recall@10) antes de desplegar.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados), tarea de recuperación de información dispersa sobre el dataset `mmarco`:

| Métrica | Valor |
|---|---|
| Dot Accuracy@10 | 0,9215 |
| Dot Precision@10 | 0,0975 |
| Dot Recall@10 | 0,9168 |
| Dot nDCG@10 | 0,8199 |
| Dot MRR@10 | 0,7921 |
| Dot MAP@10 | 0,7861 |
| Query Active Dims | 8,561 |
| Query Sparsity Ratio | 0,99983 |
| Corpus Active Dims | 218,22 |
| Corpus Sparsity Ratio | 0,99574 |
| Avg FLOPs | 1,0567 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en la misma tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 0,6 GB en safetensors, por lo que la inferencia en precisión nativa (fp32/bf16) debería caber con holgura en GPUs consumer de 8-16 GB, aunque no se confirma el dato.
- GPU recomendadas: no disponible. Por tamaño del repo, cualquier GPU con al menos ~2-4 GB de VRAM libre debería ser suficiente para el transformer de documentos; la ruta de consulta (`SparseStaticEmbedding`) es esencialmente una tabla de búsqueda y puede ejecutarse en CPU.
- Cabe en GPU consumer: previsiblemente sí (RTX 3060, RTX 4090, etc.), dado el tamaño del repo, aunque no hay confirmación en la información disponible.
- Opciones de despliegue: sentence-transformers (librería oficial), con exportación a formatos compatibles con el ecosistema (no se detallan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder disperso de este tipo).
- Latencia y throughput estimados: no disponibles. La arquitectura inference-free implica que la codificación de consultas evita el transformer, lo que reduce la latencia en el lado de query, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| splade-MrBERT-es (este modelo) | SPLADE asimétrico inference-free | 8.192 tokens | Apache 2.0 | Hugging Face (lopozz) |
| BSC-LT/MrBERT-es (modelo base) | Encoder transformer español (masked LM) | no disponible | no disponible | Hugging Face (BSC-LT) |
| SPLADE estándar (p. ej. naver/splade-cocondenser-ensembledistil) | SPLADE simétrico | 512 tokens típicamente | no disponible | Hugging Face |
| Recuperadores léxicos BM25 | Léxico clásico | sin límite de tokens | según implementación | Elasticsearch/Lucene |

No se dispone de datos comparativos de rendimiento frente a estos modelos en la información proporcionada; la comparativa se limita a características estructurales.

## Limitaciones y advertencias

- Inconsistencia de idioma: la model card declara `it` (italiano) en el campo `language` y en los tags, pero el modelo base es BSC-LT/MrBERT-es (español) y los ejemplos de la card están en español. Conviene verificar el idioma real antes de usarlo en producción.
- Riesgo de alucinación: no aplica en el sentido generativo (no produce texto), pero la expansión de términos de SPLADE puede introducir términos espurios en la representación que degraden la precisión en dominios muy específicos.
- Precisión@10 baja (0,0975) según los datos declarados: es coherente con recuperación dispersa de alta recall, pero implica que las primeras posiciones contienen muchos resultados no relevantes; para aplicaciones que dependen de precisión alta en el top-k, puede requerir re-ranking posterior.
- Sesgos: no hay información sobre sesgos del modelo base ni del dataset de entrenamiento (`unicamp-dl/mmarco`), que proviene de MS MARCO traducido y puede heredar sesgos de dominio web.
- Limitaciones de contexto: 8.192 tokens por documento; documentos más largos requerirán troceado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base BSC-LT/MrBERT-es, no detallada en la información disponible.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta y fue creado en noviembre de 2026; es un modelo reciente y poco validado por la comunidad.
- Los benchmarks declarados están marcados como no verificados (`verified: false`) y proceden del propio autor.
- No se especifican tipos de cuantización ni requisitos de hardware, lo que dificulta planificar el despliegue sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lopozz/splade-MrBERT-es
- Modelo base: https://huggingface.co/BSC-LT/MrBERT-es
- Documentación de Sparse Encoder (sentence-transformers): https://www.sbert.net/docs/sparse_encoder/usage/usage.html
- Documentación de Sentence Transformers: https://sbert.net
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Sparse Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=sparse-encoder
- Dataset mmarco: https://huggingface.co/datasets/unicamp-dl/mmarco
- Artículos referenciados en los tags: arxiv:2108.13897, arxiv:1908.10084, arxiv:2205.04733, arxiv:1807.03748, arxiv:2004.05665

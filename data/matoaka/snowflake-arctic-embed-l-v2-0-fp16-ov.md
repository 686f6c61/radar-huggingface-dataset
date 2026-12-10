# matoaka/snowflake-arctic-embed-l-v2.0-fp16-ov

## Resumen

Snowflake Arctic Embed L v2.0 es un modelo de embeddings de texto desarrollado por Snowflake Inc., disenado para tareas de recuperacion semantica (retrieval) y similitud de frases. Esta ficha concreta, publicada por el usuario matoaka, es una conversion de formato a OpenVINO IR con pesos en fp16 del modelo original, pensada para ejecucion en hardware Intel (CPU y GPU Arc) sin dependencias de Python en tiempo de inferencia. El modelo resuelve el problema de generar representaciones vectoriales densas de documentos y consultas para busqueda semantica, RAG y clustering.

Arquitectonicamente se basa en XLM-RoBERTa large, con 568 millones de parametros y vectores de 1024 dimensiones. Soporta entradas de hasta 8192 tokens, aunque el autor de esta conversion lo ejecuta a 512 tokens. Usa pooling CLS y normalizacion de vectores, y requiere el prefijo `query: ` en las consultas de busqueda (no en los documentos).

La relevancia de esta ficha radica en que ofrece una via de despliegue en produccion sobre infraestructura Intel on-premise, con verificacion empirica de que la cuantizacion a fp16 en OpenVINO preserva la calidad del modelo original (similitud coseno minima de 1.00000 para consultas y 0.99996 para pasajes). El autor lo mantiene para busqueda semantica sobre documentos de oficina en indonesio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (transformer encoder) |
| Parametros totales | 568 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8192 tokens (el autor lo ejecuta a 512) |
| Tipos de cuantizacion | fp16 (OpenVINO IR) |
| Idiomas soportados | multilingue (etiquetas: multilingual, indonesian); lista completa no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | OpenVINO IR (fp16); tokenizer convertido con openvino-tokenizers |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en XLM-RoBERTa large, con 568 millones de parametros y una dimension de embedding de 1024. Genera representaciones mediante pooling CLS y normalizacion L2, lo que permite usar similitud coseno directamente como metrica de recuperacion. La ventana de contexto nativa alcanza los 8192 tokens, aunque el autor de esta conversion la limita a 512 para su caso de uso.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO del modelo original. Esta ficha es una conversion de formato: se exporto a OpenVINO IR con pesos fp16 mediante `optimum-cli export openvino --task feature-extraction --weight-format fp16`, y el tokenizer se convirtio con openvino-tokenizers para permitir ejecucion en OpenVINO GenAI sin dependencias de Python. Las herramientas empleadas fueron Python 3.12, optimum-intel 2.4.0, optimum 2.3.1, transformers 5.15.1, torch 2.15.0+cpu, openvino 2026.4.1 y openvino-tokenizers 2026.4.1.0.

## Capacidades

- Generacion de embeddings de texto para recuperacion semantica densa (dense retrieval).
- Similitud de frases y documentos mediante vectores normalizados de 1024 dimensiones.
- Extraccion de caracteristicas (feature-extraction) para pipelines de RAG.
- Soporte multilingue, con enfasis declarado en indonesio e ingles sobre documentos en indonesio.
- Manejo de entradas largas de hasta 8192 tokens (configurado a 512 en esta conversion).
- Instruccion de consulta mediante prefijo `query: ` para diferenciar consultas de documentos.
- Ejecucion en OpenVINO GenAI sobre CPU y GPU Intel sin dependencias de Python en inferencia.
- No soporta tool calling, agentes ni generacion de texto: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica sobre documentos de oficina en indonesio: el autor lo mantiene precisamente para este escenario, con recuperacion sobre normativa y tablas de datos gubernamentales; el contexto de 512 tokens cubre pasajes de hasta 445 tokens observados en su evaluacion.
- Pipeline RAG on-premise: al ejecutarse en OpenVINO sobre CPU o GPU Intel sin Python en inferencia, encaja en entornos con requisitos de privacidad y sin acceso a la nube.
- Recuperacion bilingue indonesio-ingles: permite consultas en ingles sobre documentos en indonesio, con recall@5 del 81 % en la evaluacion del autor.
- Reordenacion combinada con reranker: combinado con bge-reranker-v2-m3 sobre el top 20 denso mas el top 10 de BM25, el autor alcanza recall@5 de 95, 82 y 92 en sus tres conjuntos de preguntas.
- Clustering y deduplicacion de documentos: los vectores normalizados permiten agrupar pasajes similares por similitud coseno.
- Clasificacion y similitud de frases: uso como extractor de caracteristicas en tareas downstream que requieran representaciones densas multilingues.
- Despliegue en hardware Intel consumer o de servidor: la version fp16 en OpenVINO IR reduce requisitos frente al modelo original en fp32.

## Benchmarks y rendimiento

El autor publica una evaluacion propia sobre 604 pasajes de normativa indonesia y tablas de datos gubernamentales, con tres conjuntos de preguntas (100 con el mismo enunciado, 82 reformuladas en indonesio, 74 en ingles sobre documentos en indonesio). Metrica: recall en el top 5 (%), solo recuperacion densa.

| Modelo | Mismo enunciado | Reformuladas (ID) | Ingles a ID |
|---|---|---|---|
| snowflake-arctic-embed-l-v2.0 | 79 | 79 | 81 |
| bge-m3 | 82 | 73 | 80 |
| Qwen3-Embedding-4B | 73 | 73 | 80 |
| Qwen3-Embedding-0.6B | 75 | 66 | 76 |

Con reranking (bge-reranker-v2-m3 sobre top 20 denso mas top 10 de BM25), arctic alcanza 95, 82 y 92 respectivamente. El autor advierte que son resultados sobre sus propios documentos y no un benchmark general. Para los benchmarks publicados del modelo original, remite a la model card de Snowflake.

## Requisitos de hardware

- VRAM/RAM estimada: el repositorio ocupa 1.2 GB en fp16, por lo que la inferencia cabe holgadamente en memoria de GPU consumer y en CPU.
- GPU recomendadas: GPU Intel Arc (verificado por el autor); el modelo original puede ejecutarse en cualquier GPU compatible con OpenVINO o con sentence-transformers.
- Cabe en GPU consumer: si, dado el tamano de 1.2 GB en fp16.
- Opciones de despliegue: OpenVINO GenAI (TextEmbeddingPipeline) sobre CPU o GPU; el modelo original es compatible con sentence-transformers, transformers y otros runners de embeddings.
- Latencia y throughput: no disponibles en la informacion proporcionada; el autor solo verifica equivalencia de resultados en GPU Arc, no cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recall@5 (evaluacion del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| snowflake-arctic-embed-l-v2.0 (esta conversion) | 568 M | 8192 (512 en uso) | 79 / 79 / 81 | Apache-2.0 | Hugging Face, OpenVINO IR |
| bge-m3 | no disponible | no disponible | 82 / 73 / 80 | no disponible | Hugging Face |
| Qwen3-Embedding-4B | 4 B | no disponible | 73 / 73 / 80 | no disponible | Hugging Face |
| Qwen3-Embedding-0.6B | 0.6 B | no disponible | 75 / 66 / 76 | no disponible | Hugging Face |

Los datos de parametros, contexto y licencia de los modelos alternativos no estan en la informacion proporcionada; solo se dispone de sus resultados en la evaluacion del autor. Arctic destaca en consultas reformuladas y en consultas en ingles sobre documentos en indonesio, mientras que bge-m3 lidera en consultas con el mismo enunciado.

## Limitaciones y advertencias

- La evaluacion de rendimiento es del autor sobre sus propios documentos (604 pasajes de normativa indonesia); no es un benchmark general y no debe extrapolarse a otros dominios.
- El modelo es exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- La ventana de contexto nativa es de 8192 tokens, pero esta conversion se ejecuta a 512; pasajes mas largos requeriran troceado.
- Requiere el prefijo `query: ` en las consultas y ninguno en los documentos; omitirlo degrada la recuperacion.
- El soporte multilingue esta declarado de forma generica; la validacion empirica se limita a indonesio e ingles.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un modelo de recuperacion, los errores se manifiestan como recuperaciones irrelevantes, no como texto inventado.
- Licencia Apache-2.0 permite uso comercial, pero se debe citar el trabajo original de Snowflake en investigacion.
- La conversion OpenVINO esta vinculada a versiones concretas de openvino, optimum-intel y transformers; cambios de version pueden requerir reexportacion.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria independiente.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/matoaka/snowflake-arctic-embed-l-v2.0-fp16-ov
- Modelo original: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- Revision del modelo base: `ac6544c8a46e00af67e330e85a9028c66b8cfd9a`
- Model card original (para benchmarks publicados y cita): https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0

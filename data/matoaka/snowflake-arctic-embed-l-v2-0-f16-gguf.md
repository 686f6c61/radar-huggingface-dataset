# matoaka/snowflake-arctic-embed-l-v2.0-f16-gguf

## Resumen

Snowflake Arctic Embed L v2.0 es un modelo de embeddings de texto orientado a recuperación semántica (retrieval), desarrollado originalmente por Snowflake Inc. Esta ficha concreta, publicada por el usuario matoaka, es una conversión a formato GGUF con pesos en f16 del modelo original, pensada para ejecutarse en llama.cpp sin dependencias de Python. El modelo base es un XLM-RoBERTa large de 568 millones de parámetros que genera vectores de 1024 dimensiones.

El problema que resuelve es la búsqueda semántica multilingüe sobre documentos largos: admite entradas de hasta 8192 tokens (aunque el autor de la conversión lo opera a 512) y emplea pooling CLS con vectores normalizados. La conversión está orientada explícitamente a búsqueda semántica on-premise sobre documentos de oficina en indonesio, aunque el modelo base es multilingüe.

La relevancia de esta ficha es acotada: se trata de un artefacto de conversión de formato, no de un modelo nuevo. Su interés práctico reside en que permite desplegar el modelo original en llama-server con soporte CUDA y sin cadena de dependencias Python, con una fidelidad numérica verificada por el autor (similitud coseno mínima de 0,99996 en consultas y 0,99993 en pasajes frente al original en fp32).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa large (encoder transformer) |
| Parametros totales | 566.703.104 (568M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | hasta 8192 tokens; operado a 512 por el autor |
| Tipos de cuantizacion | f16 (unico publicado en este repo) |
| Idiomas soportados | multilingue (modelo base); el autor lo evalua en indonesio e ingles |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (repo de 1,2 GB) |

## Arquitectura y entrenamiento

El modelo base es un encoder XLM-RoBERTa large con 568M de parámetros que produce embeddings de 1024 dimensiones mediante pooling CLS y normalización de vectores. No es un modelo generativo ni un modelo de razonamiento: su única salida es un vector denso por entrada. La información disponible no detalla la composición del dataset de entrenamiento del modelo original ni si se emplearon técnicas de RLHF o DPO (no aplicables a un encoder de recuperación); esos datos deben consultarse en la model card de Snowflake.

La innovación de esta ficha concreta es puramente de empaquetado: la conversión se realizó con el conversor propio de llama.cpp (etiqueta b13145, commit efa8709c5421c9c9303aeab8e3a30efa5534c118) usando `--outtype f16`, con Python 3.12, torch 2.11.0+cpu, transformers 4.57.6 y sentencepiece 0.2.0. El autor verificó que los token ids generados por el tokenizador de llama.cpp coinciden con los del tokenizador original en las 84 entradas de prueba, y que las similitudes coseno entre embeddings del original (fp32, CPU, sentence-transformers 6.3.0) y de esta copia (llama-server, CUDA) son de 0,99996 para consultas y 0,99993 para pasajes.

## Capacidades

- Generación de embeddings de texto de 1024 dimensiones para similitud semántica y recuperación densa.
- Búsqueda multilingüe, con evaluación específica en indonesio e inglés sobre documentos en indonesio.
- Manejo de entradas largas de hasta 8192 tokens (operado a 512 en la configuración del autor).
- Prefijo de instrucción asimétrico: `query: ` antes de las consultas y nada antes de los documentos.
- Pooling CLS con vectores normalizados, lo que permite usar similitud coseno directamente.
- Compatible con el endpoint `/v1/embeddings` de llama-server.
- No soporta generación de texto, tool calling, agentes, visión ni audio.

## Casos de uso

- Búsqueda semántica on-premise sobre documentación interna: el modelo indexa pasajes y recupera los más relevantes para una consulta, sin salida a servicios externos, gracias a su despliegue en llama-server con CUDA.
- Recuperación sobre normativa y tablas gubernamentales: el autor lo validó sobre 604 pasajes de regulaciones indonesias y tablas de datos oficiales, un escenario realista para administraciones públicas.
- Sistemas RAG (retrieval-augmented generation): como recuperador denso previo a un LLM generador, aprovechando sus 1024 dimensiones y su ventana de hasta 8192 tokens para pasajes largos.
- Búsqueda multilingüe cross-lingual: consultas en inglés sobre corpus en indonesio, con un recall@5 del 81 % en la evaluación del autor.
- Deduplicación y clustering de documentos: los embeddings normalizados permiten agrupar pasajes similares mediante similitud coseno.
- Filtrado previo en pipelines de atención al cliente o mesa de ayuda: recuperar artículos de base de conocimiento relevantes antes de responder, con la opción de encadenar un reranker (el autor reporta mejoras hasta 95/82/92 con bge-reranker-v2-m3 sobre top-20 denso más top-10 BM25).

## Benchmarks y rendimiento

El autor publica una evaluación propia sobre 604 pasajes de regulaciones y tablas de datos indonesias, con tres conjuntos de preguntas. Métrica: recall en el top 5 (%), solo recuperación densa.

| Modelo | Misma formulación | Reformuladas (ID) | Inglés → ID |
|---|---|---|---|
| snowflake-arctic-embed-l-v2.0 | 79 | **79** | **81** |
| bge-m3 | **82** | 73 | 80 |
| Qwen3-Embedding-4B | 73 | 73 | 80 |
| Qwen3-Embedding-0.6B | 75 | 66 | 76 |

Con bge-reranker-v2-m3 sobre el top-20 denso más el top-10 de BM25, arctic alcanza 95, 82 y 92 en las tres columnas. El autor advierte que son resultados sobre sus propios documentos y no un benchmark general; para los benchmarks publicados del modelo original debe consultarse la model card de Snowflake.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB para los pesos f16, más overhead de contexto; con 512 tokens de entrada el consumo adicional es reducido.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el autor lo probó con CUDA en llama-server.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en CPU.
- Opciones de despliegue: llama.cpp / llama-server (probado), con endpoint `/v1/embeddings`; también es posible usar el modelo original con sentence-transformers.
- Latencia y throughput: no disponibles de forma numérica en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Recall@5 (evaluación del autor) | Licencia | Formato |
|---|---|---|---|---|---|
| snowflake-arctic-embed-l-v2.0 (esta ficha, GGUF f16) | 568M | 8192 (operado a 512) | 79 / 79 / 81 | apache-2.0 | GGUF |
| bge-m3 | no disponible | no disponible | 82 / 73 / 80 | no disponible | no disponible |
| Qwen3-Embedding-4B | 4B | no disponible | 73 / 73 / 80 | no disponible | no disponible |
| Qwen3-Embedding-0.6B | 0.6B | no disponible | 75 / 66 / 76 | no disponible | no disponible |

Los datos de parámetros, contexto y licencia de los modelos comparados no están en la información proporcionada; solo se dispone de sus resultados en la evaluación del autor.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Los benchmarks publicados son una evaluación propia del autor sobre 604 pasajes de un dominio concreto (regulaciones indonesias); no deben generalizarse a otros dominios ni idiomas.
- El autor opera el modelo a 512 tokens pese a que admite 8192; el rendimiento a contextos largos no está validado en esta ficha.
- Requiere el prefijo `query: ` en las consultas; omitirlo degrada la calidad de la recuperación.
- Solo se publica cuantización f16; no hay versiones Q4, Q8 ni otras en este repo.
- Riesgo de sesgos y alucinación: como recuperador, puede devolver pasajes irrelevantes; no genera contenido, por lo que el riesgo de alucinación recae en el modelo generador que consuma los resultados.
- Licencia apache-2.0, permisiva para uso comercial; el autor pide citar el trabajo original de Snowflake en investigación.
- Repo con 0 descargas y 0 likes en el momento de la consulta: madurez y soporte comunitario muy limitados.

## Enlaces

- Repositorio Hugging Face de esta ficha: https://huggingface.co/matoaka/snowflake-arctic-embed-l-v2.0-f16-gguf
- Modelo base original: https://huggingface.co/Snowflake/snowflake-arctic-embed-l-v2.0
- llama.cpp (herramienta de conversión y servidor): no disponible en la información proporcionada
- Paper o blog del modelo original: no disponible en la información proporcionada

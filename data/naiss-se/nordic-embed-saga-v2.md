# naiss-se/nordic-embed-saga-v2

## Resumen

`naiss-se/nordic-embed-saga-v2` es un modelo de embeddings de texto de tipo bi-encoder (404M de parámetros) orientado a las tres lenguas escandinavas continentales (sueco, danés y noruego) con soporte adicional de inglés. Lo desarrolla NAISS (National Academic Infrastructure for Supercomputing in Sweden) y se construye mediante fusión en el espacio de pesos a partir de `naiss-se/sv-embed-saga-v2` (50 %), `nordic-embed-saga-v1` (35 %) y `nordic-embed-saga-v2` (15 %), todos ellos derivados a su vez del modelo base `SagaEmbed/saga-embed_v1` de Niclas Hertzberg.

Resuelve la búsqueda semántica y la similitud de frases en idiomas nórdicos, un nicho tradicionalmente mal cubierto por los modelos de embeddings dominantes, que están muy optimizados para inglés. Su relevancia radica en que combina un tamaño compacto (404M) con una licencia permisiva (Apache 2.0) y datos de entrenamiento íntegramente abiertos o sintéticos, lo que facilita su despliegue en producción y su uso en entornos académicos o públicos.

Arquitectura ModernBERT con embeddings Matryoshka (truncables a dimensiones menores), pipeline `sentence-similarity`, pesos en `safetensors` y compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (bi-encoder, sentence-transformers) con embeddings Matryoshka |
| Parametros totales | 394.781.696 (≈404M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (pesos publicados en `safetensors`, presumiblemente bf16/fp32) |
| Idiomas soportados | Sueco (sv), danes (da), noruego (no), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.6 GB |
| Dimension de embedding | No disponible (Matryoshka, truncable) |
| Modelo base | SagaEmbed/saga-embed_v1 |
| Libreria | sentence-transformers |

## Arquitectura y entrenamiento

El modelo es un bi-encoder basado en ModernBERT con representaciones Matryoshka, lo que permite truncar la dimensión del vector de embedding a costa de algo de rendimiento para reducir coste de almacenamiento e indexación. Se obtiene por fusión en el espacio de pesos de tres checkpoints: 50 % `naiss-se/sv-embed-saga-v2`, 35 % `nordic-embed-saga-v1` y 15 % `nordic-embed-saga-v2`. El entrenamiento se ejecutó en el superordenador Berzelius (Linköping University, financiado por KAW y operado por NAISS) sobre GPUs Hopper.

Los datos de entrenamiento son íntegramente abiertos: `danish-foundation-models/swedish-dynaword` (CC0) para pasajes semilla suecos y generación de tripletas sintéticas con control de calidad ISO 2859-1, `liu-nlp/swedish-idioms` (Apache 2.0) para alineamiento idiomático, `DDSC/nordic-embedding-training-data` (tripletas sintéticas de modelos abiertos) y tripletas sintéticas adicionales en danés y noruego (CC0). Se excluyeron libros y archivos de prensa con derechos de autor, sentencias judiciales suecas, decisiones del JO, datos personales y todos los conjuntos de evaluación MTEB/EuroEval, con decontaminación por hash exacto y 13-gramas antes del entrenamiento. No se documenta el número total de tokens ni si hubo fases de RLHF/DPO, algo poco habitual en modelos de embeddings.

## Capacidades

- Generación de embeddings de frases y pasajes para similitud semántica y recuperación (retrieval).
- Búsqueda semántica multilingüe en sueco, danés, noruego e inglés, incluyendo consultas cruzadas entre estas lenguas.
- Representaciones Matryoshka: permite truncar la dimensión del embedding para ajustar el equilibrio entre precisión y coste de almacenamiento.
- Alineamiento de expresiones idiomáticas en sueco (gracias al dataset `swedish-idioms`).
- Normalización de embeddings para similitud coseno (`normalize_embeddings=True`).
- Compatibilidad con `text-embeddings-inference` y endpoints de Hugging Face.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento explícito: es exclusivamente un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en sitios y catálogos nórdicos: indexar documentos en sueco, danés o noruego y recuperar los más relevantes para una consulta en cualquiera de esos idiomas, aprovechando el alineamiento pan-nórdico del modelo.
- RAG sobre documentación pública nórdica: generar embeddings de fragmentos para un sistema de recuperación aumentada en administraciones o archivos abiertos en lenguas escandinavas, con la ventaja de una licencia Apache 2.0 y datos de entrenamiento sin derechos de autor.
- Deduplicación y clustering de contenidos: agrupar noticias, tickets o registros en danés y noruego que describen el mismo asunto, usando similitud coseno sobre los embeddings normalizados.
- Sistemas de recomendación basados en texto: calcular similitud entre descripciones de productos o artículos en sueco y noruego para sugerir elementos relacionados.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas descriptivas y asignar documentos a la etiqueta más cercana, útil en moderación o triaje de correo en idiomas nórdicos.
- Evaluación de calidad de traducción o paráfrasis: medir la similitud semántica entre una frase original y su traducción o reformulación en otro idioma nórdico.
- Búsqueda en corpus jurídicos o administrativos abiertos: aunque el modelo excluye sentencias judiciales suecas del entrenamiento, puede aplicarse a corpus propios con licencia adecuada para recuperación de normativa o expedientes públicos.

## Benchmarks y rendimiento

Evaluación interna en `bf16` sobre NVIDIA H200 con `mteb 2.28.6`, usando la suite sueca propia NAISS-SweEmbed v1 (10 tareas, propuesta `MTEB(swe, v1)`) y las 8 tareas danesas y 13 noruegas de `MTEB(Scandinavian, v1)`.

| Modelo (404M) | Pan-Nordic Macro | Sueco (10 tareas) | Danes (8 tareas) | Noruego (13 tareas) |
|---|---|---|---|---|
| `naiss-se/nordic-embed-saga-v2` | 70.51 (+0.53) | 81.83 (+0.56) | 67.65 (+0.72) | 62.05 (+0.31) |
| `naiss-se/sv-embed-saga-v2` | 70.34 (+0.36) | 81.62 (+0.35) | 67.54 (+0.61) | 61.85 (+0.11) |
| `SagaEmbed/saga-embed_v1` (base) | 69.98 | 81.27 | 66.93 | 61.74 |

Las cifras entre paréntesis indican la mejora respecto al modelo base. La evaluación es interna del autor y la suite sueca está pendiente de fusión upstream (`mteb#6144`), por lo que conviene tratarlas como referencia provisional.

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 0.8-1.6 GB en bf16/fp16 para 404M de parámetros; aproximadamente 0.4-0.8 GB en cuantización int8 y 0.2-0.4 GB en int4 (estimación orientativa, no publicada por el autor).
- GPU recomendadas: cualquier GPU con ≥2 GB de VRAM es suficiente; en producción se usan H200/H100/A100 para alto throughput por lotes. El autor evaluó en NVIDIA H200.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para cargas moderadas.
- Opciones de despliegue: `sentence-transformers` (biblioteca nativa), `text-embeddings-inference` (compatibilidad declarada en tags), endpoints de Hugging Face, y exportación a ONNX mediante los mecanismos estándar de sentence-transformers.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Rendimiento nórdico |
|---|---|---|---|---|---|
| `naiss-se/nordic-embed-saga-v2` | ≈404M | No disponible | Apache 2.0 | Embeddings pan-nórdicos (sv/da/no/en) | 70.51 macro pan-nórdico (evaluación interna) |
| `SagaEmbed/saga-embed_v1` | ≈404M | No disponible | Apache 2.0 | Embeddings Matryoshka (base) | 69.98 macro pan-nórdico (evaluación interna) |
| `naiss-se/sv-embed-saga-v2` | ≈404M | No disponible | Apache 2.0 | Embeddings focalizados en sueco | 70.34 macro pan-nórdico (evaluación interna) |
| `naiss-se/nordic-saga-large` | 4.0B | No disponible | Apache 2.0 | Embeddings nórdicos de mayor tamaño (base Qwen3-Embedding-4B) | No disponible en la informacion proporcionada |

No se dispone de comparación directa con modelos de embeddings multilingües generalistas (por ejemplo, familia E5 o BGE-M3) en la información proporcionada.

## Limitaciones y advertencias

- Cobertura lingüística limitada a sueco, danés, noruego e inglés; el rendimiento en finlandés, islandés u otras lenguas nórdicas no está documentado.
- Riesgo de alucinación reducido en comparación con modelos generativos, pero los embeddings pueden producir similitudes engañosas en textos muy cortos, ambiguos o con jerga no representada en los datos de entrenamiento.
- Los benchmarks son internos del autor y la suite sueca (NAISS-SweEmbed v1) no está aún integrada en MTEB upstream; las cifras no son directamente comparables con evaluaciones públicas de terceros.
- La fusión en espacio de pesos puede introducir degradaciones sutiles en dominios especializados (medicina, derecho, tecnología) no presentes en los datasets de entrenamiento.
- Aunque la licencia es Apache 2.0 y los datos son abiertos, el modelo base `saga-embed_v1` proviene de un tercero (Niclas Hertzberg), por lo que conviene conservar las atribuciones exigidas por la licencia.
- Excluye explícitamente sentencias judiciales suecas y decisiones del JO de los datos de entrenamiento, lo que puede reducir su rendimiento en dominios jurídicos o administrativos específicos.
- El tamaño del repositorio (1.6 GB) es mayor que el de los pesos puros (≈0.8 GB en bf16), lo que sugiere la presencia de checkpoints o artefactos adicionales; conviene verificar qué se descarga realmente.
- No se documenta la longitud máxima de contexto, dato crítico para decidir el tamaño de los fragmentos en pipelines de RAG.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/nordic-embed-saga-v2
- Modelo base: https://huggingface.co/SagaEmbed/saga-embed_v1
- Variante focalizada en sueco: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Variante grande (4.0B): https://huggingface.co/naiss-se/nordic-saga-large
- Variante global (27B): https://huggingface.co/naiss-se/global-saga
- Perfil del autor del modelo base: https://huggingface.co/nicher92
- Dataset `danish-foundation-models/swedish-dynaword`: https://huggingface.co/datasets/danish-foundation-models/swedish-dynaword
- Dataset `liu-nlp/swedish-idioms`: https://huggingface.co/datasets/liu-nlp/swedish-idioms
- Dataset `DDSC/nordic-embedding-training-data`: https://huggingface.co/datasets/DDSC/nordic-embedding-training-data
- Pull request de MTEB para la suite sueca: `mteb#6144` (referenciado en la model card, sin URL directa proporcionada)

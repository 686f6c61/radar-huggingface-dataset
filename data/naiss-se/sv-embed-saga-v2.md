# naiss-se/sv-embed-saga-v2

## Resumen

`naiss-se/sv-embed-saga-v2` es un modelo de embeddings de texto compacto especializado en sueco y lenguas escandinavas, desarrollado por Birger Moëll para la National Academic Infrastructure for Supercomputing in Sweden (NAISS) y publicado bajo el espacio de nombres `naiss-se`. Parte del modelo `SagaEmbed/saga-embed_v1` de Niclas Hertzberg y lo mejora mediante datos sinteticos con control de calidad, entrenamiento Matryoshka con prompt-dropout y fusion de pesos en el espacio de parametros. Con 394,8 millones de parametros reales (404,22M segun la model card) y una dimension nativa de 1024, se posiciona como la base semantica de la pila de IA sueca de NAISS.

El modelo resuelve el problema de la recuperacion semantica soberana en sueco: permite construir sistemas RAG, busqueda empresarial, clustering y enrutamiento de decisiones sin exportar documentos sensibles a APIs externas. Su soporte de Matryoshka Representation Learning (MRL) permite truncar los embeddings a 512, 256, 128 o 64 dimensiones con perdida controlada de rendimiento, lo que reduce drasticamente los requisitos de almacenamiento en indices vectoriales a gran escala.

Es relevante ahora porque encabeza la tabla agregada de MTEB sueco (63,71 en la media de 6 tareas) por delante de modelos mucho mayores como `Qwen/Qwen3-Embedding-8B` (7.567M parametros, 57,99) o `BAAI/bge-m3` (568M, 57,96), demostrando que un encoder pequeno entrenado con datos especificos de dominio puede superar a modelos multilingues genericos en su idioma objetivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 394.781.696 (safetensors); 404,22M segun model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bf16 (evaluado); fp16 (mencionado para indices); no se detallan otras |
| Idiomas soportados | sv, da, no, en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Dimension de embedding | 1024 nativa; truncable a 512/256/128/64 (MRL) |
| Tamano del repo | 1,6 GB |
| Libreria | sentence-transformers |
| Pipeline | sentence-similarity |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en ModernBERT con 394,8M de parametros y una dimension de salida de 1024. Incorpora Matryoshka Representation Learning, lo que permite truncar los vectores de embedding a 512, 256, 128 o 64 dimensiones manteniendo la coherencia semantica; esta propiedad se explota en la model card para indexar 44.000 casos historicos de agencias en solo 43 MB en fp16 a 512 dimensiones. El entrenamiento parte de `SagaEmbed/saga-embed_v1` y aplica una fusion en el espacio de pesos (weight-space merging) junto con un regimen de prompt-dropout especifico para Matryoshka.

Los datos de entrenamiento consisten en 214.150 tripletas suecas de retrieval, cross-lingual, STS y clustering que pasaron un control de calidad ISO 2859-1, decontaminadas contra MTEB Swedish y EuroEval, excluyendo estrictamente los conjuntos `JO`, `COURTS` y datos con PII. A esto se anaden 250.000 ejemplos del dataset `DDSC/nordic-embedding-training-data`. La model card menciona un articulo tecnico completo en `paper/paper.pdf` que describe la metodologia de datos sinteticos con control de calidad, el entrenamiento Matryoshka con prompt-dropout y la fusion de pesos. No se detalla el numero total de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a encoders de embeddings).

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica y recuperacion densa.
- Recuperacion bilingue y cross-lingual entre sueco, danes, noruego e ingles.
- Truncamiento Matryoshka a 512, 256, 128 y 64 dimensiones para indices de bajo coste.
- Clustering y deduplicacion de corpus suecos (23,79 en SwednClustering).
- Deteccion de out-of-distribution (OOD) para gating de seguridad antes de invocar un LLM.
- Recuperacion de precedentes (kNN) sobre casos administrativos historicos.
- Mineria de negativos duros de contraste minimo para post-entrenamiento.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles.
- No soporta tool calling ni generacion de texto: es exclusivamente un encoder de embeddings.

## Casos de uso

- RAG soberano en sueco: indexar documentacion municipal, academica o sanitaria con el encoder de 404M y recuperar pasajes relevantes sin enviar documentos sensibles a APIs externas; los 1024 dimensiones nativas ofrecen buena granularidad semantica.
- Busqueda empresarial en agencias publicas: usar el modelo como retriever principal en un pipeline de busqueda sobre corpus administrativos suecos, aprovechando sus puntuaciones de 85,56 en SweFaqRetrieval y 86,14 en SwednRetrieval.
- Enrutamiento de decisiones Tier-0: resolver en menos de 10 ms mas de la mitad de las decisiones administrativas de alta confianza antes de invocar un LLM en una cascada de tres niveles, reduciendo coste y latencia.
- Recuperacion de precedentes (Praxis-kNN): indexar 44.000 casos historicos en 43 MB (fp16, 512 dimensiones) y realizar votacion kNN en menos de 2 ms para recuperar precedentes en el tribunal de apelacion sueco ÖNH (71,6 % de acierto, primer puesto entre 21 modelos).
- Fusion de decisiones: combinar las probabilidades de precedentes con el modelo `sv-decision-qwen35-4b` para alcanzar 94,69 en SwedishDecisionBench v1 con ECE de 0,0070.
- Clustering y deduplicacion de corpus: agrupar grandes volumenes de texto sueco para limpieza de datasets, deteccion de duplicados o analisis tematico, con la opcion de usar dimensiones truncadas para acelerar el proceso.
- Gating OOD: clasificar entradas fuera de distribucion antes de pasarlas a un LLM, evitando respuestas no fundamentadas en produccion.
- Busqueda cross-lingual nordica: consultar en danes o noruego sobre un corpus en sueco (o viceversa) gracias al entrenamiento multilingue sv/da/no/en.

## Benchmarks y rendimiento

Evaluacion identica en NVIDIA H200 (bf16) con `mteb>=1.36`. Ranking por media agregada de 6 tareas suecas (SweFaqRetrieval, SwednRetrieval, SwednClustering, SwednClusteringP2P, SwedishSentimentClassification, DalajClassification).

| Modelo | Parametros | Agregado sueco | SweFaq | SwednRet | SwednClust | SwednClustP2P | Sentiment | Dalaj | STS (EN) | Bornholm (DA) | NorCourts (NO) |
|---|---|---|---|---|---|---|---|---|---|---|---|
| `naiss-se/sv-embed-saga-v2` | 404,22M | **63,71** | **85,56** | **86,14** | **23,79** | 40,83 | **95,9** | 50,03 | 83,13 | 37,73 | 94,23 |
| `SagaEmbed/saga-embed_v1` | 404M | 62,98 | 85,41 | 84,30 | 18,34 | 44,27 | 95,60 | 49,94 | 82,62 | 34,98 | 94,23 |
| `intfloat/multilingual-e5-large-instruct` | 560M | 58,63 | 69,45 | 77,21 | 18,32 | 41,37 | 95,36 | 50,07 | 85,70 | 45,93 | 92,54 |
| `Qwen/Qwen3-Embedding-8B` | 7.567M | 57,99 | 77,54 | 81,75 | 16,10 | 31,34 | 91,25 | 49,94 | **88,46** | **58,84** | 94,01 |
| `BAAI/bge-m3` | 568M | 57,96 | 76,58 | 80,99 | 15,82 | 28,64 | 95,71 | 50,00 | 84,84 | 44,05 | **94,44** |
| `google/embeddinggemma-300m` | 308M | 57,40 | 71,50 | 71,54 | 16,98 | 41,69 | 92,84 | 49,82 | 88,18 | 34,63 | 90,79 |
| `KBLab/sentence-bert-swedish-cased` | 125M | 56,06 | 73,32 | 70,68 | 18,45 | 36,57 | 87,39 | 49,98 | 82,68 | 14,32 | 72,47 |
| `microsoft/harrier-oss-v1-0.6b` | 596M | 55,40 | 66,45 | 61,36 | 18,67 | **45,07** | 90,80 | 50,03 | 82,53 | 39,69 | 92,47 |
| `Snowflake/snowflake-arctic-embed-l-v2.0` | 568M | 54,49 | 78,46 | 80,37 | 11,05 | 22,95 | 84,01 | 50,07 | 79,22 | 42,06 | 92,54 |
| `Qwen/Qwen3-Embedding-0.6B` | 596M | 52,80 | 67,23 | 68,79 | 14,85 | 31,62 | 84,14 | 50,17 | 84,63 | 53,65 | 92,03 |
| `KBLab/bert-base-swedish-cased` | 125M | 38,88 | 33,98 | 25,28 | 11,25 | 25,29 | 85,58 | **51,89** | no disp. | no disp. | no disp. |

Datos adicionales reportados en la model card: votacion kNN de precedentes en ÖNH del 71,6 % (primer puesto entre 21 modelos) y 94,69 SDB con 0,0070 ECE y 86,11 % Macro-F1 al fusionar con `sv-decision-qwen35-4b`.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 0,8 GB para los pesos (404M parametros a 2 bytes); en fp32 unos 1,6 GB. La huella real depende del tamano de batch y de la longitud de secuencia.
- Cabe holgadamente en cualquier GPU consumer: RTX 3060 12 GB, RTX 4060 Ti, RTX 4090, asi como en GPUs de portatil con 4-8 GB. La model card indica que el entrenamiento se realizo en un MacBook Pro M5.
- GPUs de datacenter recomendadas para produccion de alto throughput: A100, H100, H200 (la evaluacion de benchmarks se hizo en H200 en bf16).
- Despliegue: sentence-transformers, Text Embeddings Inference (TEI), vLLM (soporte de embedding), llama.cpp (si se generan pesos GGUF, no confirmado en la informacion), Ollama (no confirmado).
- Almacenamiento de indices: 44.000 casos en 43 MB con 512 dimensiones en fp16 (unos 976 bytes por vector, coherente con 512 x 2 bytes mas metadatos).
- Latencia: la model card reporta menos de 10 ms para enrutamiento Tier-0 y menos de 2 ms para votacion kNN de precedentes; el throughput agregado no se detalla.

## Comparativa con modelos similares

| Criterio | `sv-embed-saga-v2` | `SagaEmbed/saga-embed_v1` | `BAAI/bge-m3` | `Qwen3-Embedding-8B` |
|---|---|---|---|---|
| Parametros | 404,22M | 404M | 568M | 7.567M |
| Dimension nativa | 1024 (MRL a 64) | no disponible | 1024 | no disponible |
| Contexto | no disponible | no disponible | 8.192 tokens | 32.768 tokens (segun documentacion publica de Qwen) |
| Agregado sueco (6 tareas) | **63,71** | 62,98 | 57,96 | 57,99 |
| Idiomas | sv, da, no, en | sv (principalmente) | multilingue (100+) | multilingue (100+) |
| Licencia | no disponible | no disponible | MIT (segun repo publico) | Apache 2.0 (segun repo publico) |
| Formato | safetensors | safetensors | safetensors, GGUF | safetensors, GGUF |
| Disponibilidad | Hugging Face | Hugging Face | Hugging Face | Hugging Face |

El modelo supera a `bge-m3` y a `Qwen3-Embedding-8B` en la media agregada sueca pese a ser 14 veces menor que el segundo, aunque queda por detras en Bornholm (danes) y en STS en ingles, donde los modelos multilingues genericos mantienen ventaja. Frente a `saga-embed_v1`, la mejora se concentra en SwednClustering (23,79 frente a 18,34) y SwednRetrieval (86,14 frente a 84,30), con un ligero retroceso en SwednClusteringP2P (40,83 frente a 44,27).

## Limitaciones y advertencias

- La licencia no esta disponible en la informacion proporcionada; es imprescindible verificar las condiciones de uso comercial antes de desplegarlo en produccion.
- El rendimiento en danes (Bornholm 37,73) y noruego (NorCourts 94,23) es inferior al de modelos multilingues especializados; para corpus daneses `bge-m3` (45,93) o `Qwen3-Embedding-8B` (58,84) son mejores opciones.
- En tareas de clustering P2P el modelo queda por detras de `saga-embed_v1` y de `microsoft/harrier-oss-v1-0.6b`; conviene validar en el dominio concreto antes de sustituir el modelo anterior.
- La longitud de contexto no se especifica en la model card; asumir 512 tokens por defecto en ModernBERT puede ser arriesgado para documentos largos.
- Riesgo de alucinacion no aplicable directamente (es un encoder, no genera texto), pero los embeddings pueden producir similitudes espurias en dominios muy alejados del entrenamiento (juridico-administrativo sueco).
- El entrenamiento excluye explicitamente los conjuntos `JO`, `COURTS` y datos con PII, lo que puede limitar el rendimiento en dominios legales especificos si el corpus de produccion se solapa con esas fuentes.
- La decontaminacion contra MTEB Swedish y EuroEval reduce el riesgo de sobreajuste a benchmarks, pero no lo elimina; los resultados de la tabla deben interpretarse como medicion en distribucion similar al entrenamiento.
- El modelo esta optimizado para sueco; el soporte de ingles es funcional (STS 83,13) pero no compite con encoders nativos en ingles.
- No se han publicado datos sobre sesgos demograficos o geograficos; se recomienda auditar el corpus de indexacion antes de desplegar en atencion al ciudadano.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/naiss-se/sv-embed-saga-v2
- Modelo base: https://huggingface.co/SagaEmbed/saga-embed_v1
- Articulo tecnico (PDF en el repo): `paper/paper.pdf`
- Modelo de decision relacionado: https://huggingface.co/naiss-se/sv-decision-qwen35-4b
- Modelo de decision relacionado: https://huggingface.co/naiss-se/sv-decision-gemma4-31b
- Benchmark relacionado: https://huggingface.co/datasets/naiss-se/swedish-decision-bench-v1
- Dataset de entrenamiento nordico: `DDSC/nordic-embedding-training-data`
- Perfil del autor del modelo base: https://huggingface.co/nicher92
- Contacto: birger@naiss.se; niclas.hertzberg@ai.se

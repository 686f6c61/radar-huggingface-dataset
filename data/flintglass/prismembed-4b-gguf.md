# flintglass/PrismEmbed-4B-GGUF

## Resumen

PrismEmbed-4B-GGUF es la distribucion en formato GGUF del modelo de embeddings PrismEmbed-4B, desarrollado por flintglass. Se trata de un modelo de representacion densa (feature extraction) de 4.021 millones de parametros, disenado especificamente para tareas de recuperacion de informacion y generacion aumentada por recuperacion (RAG), con una ventana de contexto de 32K tokens y soporte para mas de 100 idiomas.

La relevancia de este modelo reside en tres factores. Primero, emplea embeddings Matryoshka (MRL), lo que permite truncar las representaciones a dimensiones menores sin reentrenar; segun la model card, la variante de 512 dimensiones alcanza un 63,44% de NDCG@10, superando al modelo base completo de 2560 dimensiones. Segundo, el autor declara que los datos de entrenamiento estan libres de MS MARCO, lo que elimina una fuente habitual de problemas de licencia en modelos de retrieval comerciales. Tercero, su rendimiento declarado en el benchmark All-7 (65,18% NDCG@10) supera en 8,28 puntos a BAAI/bge-m3.

Esta version GGUF esta pensada para despliegue en CPU, portatiles y GPUs de consumo mediante llama.cpp u Ollama, con cuantizaciones que van desde 2,4 GB (Q4_K_M) hasta 7,5 GB (F16), lo que facilita su integracion en pipelines de indexacion y busqueda semantica sin infraestructura dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags de la model card) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (32K) |
| Tipos de cuantizacion | Q4_K_M, Q8_0, F16 |
| Idiomas soportados | en, multilingual (100+ idiomas segun la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 14,8 GB con las tres cuantizaciones) |
| Dimension de embedding | 2560 dimensiones completas; truncable via MRL (512d verificado) |
| Pooling | last (configurado en el ejemplo de llama-server) |
| Modelo base | flintglass/PrismEmbed-4B |

## Arquitectura y entrenamiento

La model card identifica el modelo como derivado de la familia Qwen3 (tag `qwen3`) y lo enmarca como un modelo de embeddings densos con soporte Matryoshka. No se detalla en la informacion disponible el numero exacto de capas, cabezas de atencion ni la composicion completa del dataset de entrenamiento. Si se explicita que el entrenamiento se realizo sin datos de MS MARCO (Zero MS MARCO), lo que el autor presenta como garantia de seguridad comercial al evitar una fuente con restricciones de uso.

La innovacion principal es la combinacion de contexto largo (32K) con embeddings Matryoshka: el modelo produce vectores de 2560 dimensiones que pueden truncarse a 512 dimensiones conservando calidad competitiva, lo que reduce el coste de almacenamiento y acelera la busqueda por similitud coseno en indices vectoriales. No se han publicado en la informacion disponible detalles sobre el uso de RLHF, DPO ni sobre tecnicas de decodificacion especulativa (irrelevantes en un modelo de extraccion de caracteristicas).

## Capacidades

- Generacion de embeddings densos para busqueda semantica y recuperacion de documentos.
- Embeddings Matryoshka: truncado a 512 dimensiones con rendimiento declarado de 63,44% NDCG@10.
- Contexto largo de 32K tokens, apto para documentos extensos y recuperacion de pasajes largos.
- Soporte multilingue declarado de mas de 100 idiomas.
- Optimizado para RAG: indexacion y recuperacion en pipelines de generacion aumentada.
- Compatible con llama.cpp (modo `--embedding`) y Ollama.
- Compatible con endpoints (tag `endpoints_compatible`), lo que permite servirlo como API.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso por si mismo; su funcion es producir representaciones vectoriales.

## Casos de uso

- Indexacion RAG en portatiles: con la cuantizacion Q4_K_M (2,4 GB) el modelo cabe en equipos con 4 GB de VRAM o incluso en CPU, permitiendo construir indices vectoriales locales sobre documentacion propia sin GPU dedicada.
- Busqueda semantica multilingue: al declarar soporte de 100+ idiomas, puede indexar y recuperar documentos en varios idiomas dentro de un mismo indice, util para bases de conocimiento corporativas internacionales.
- Recuperacion sobre documentos largos: con 32K tokens de contexto puede embeber pasajes extensos o documentos completos, reduciendo la fragmentacion agresiva que exigen modelos de 512 tokens.
- Reduccion de costes de almacenamiento vectorial: gracias a MRL, se pueden generar embeddings de 512 dimensiones en lugar de 2560, reduciendo el tamano del indice aproximadamente un 80% con una perdida de calidad declarada moderada.
- Servicio de embeddings autoalojado: desplegado con `llama-server --embedding --pooling last`, expone un endpoint HTTP compatible con clientes de OpenAI, util para equipos que no quieren depender de APIs externas.
- Prototipado rapido con Ollama: `ollama run hf.co/flintglass/PrismEmbed-4B-GGUF:Q8_0` permite levantar el modelo en minutos para validar la calidad de recuperacion antes de invertir en infraestructura.
- Filtrado y deduplicacion de corpus: los embeddings permiten agrupar documentos similares y eliminar duplicados en pipelines de preparacion de datos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card y comparan el modelo base (no la version GGUF, aunque las cuantizaciones Q8_0 se describen como practicamente sin perdida):

| Benchmark | PrismEmbed-4B (base) | Referencia |
|---|---|---|
| All-7 NDCG@10 | 65,18% | +2,09 pts sobre Base 4B; +8,28 pts sobre BAAI/bge-m3 |
| LongDoc-8K | 85,98% | +15,96 pts sobre la referencia indicada |
| MRL 512d NDCG@10 | 63,44% | supera al modelo Base completo de 2560d |

No se han publicado en la informacion disponible resultados desglosados por benchmark individual (BEIR, MTEB u otros) ni cifras de latencia o throughput.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~2,4 GB; Q8_0 ~4,0 GB; F16 ~7,5 GB (tamanos de fichero; la VRAM real anade overhead del runtime).
- GPU de consumo: cualquier GPU con 4 GB o mas de VRAM puede ejecutar Q4_K_M; Q8_0 encaja en GPUs de 6-8 GB (RTX 3060, RTX 4060, RTX 2070); F16 requiere 8-10 GB (RTX 3080, RTX 4070).
- GPU de datacenter: A100, H100 y L40S ejecutan F16 sin problema; utiles para indexacion masiva por lotes.
- CPU: Q4_K_M y Q8_0 son viables en CPU con llama.cpp, adecuados para indexacion por lotes en servidores sin GPU.
- Despliegue: llama.cpp (`llama-server --embedding --pooling last`), Ollama, o cualquier runtime compatible con GGUF y pooling configurable.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-7 NDCG@10 | Licencia | Formato GGUF |
|---|---|---|---|---|---|
| PrismEmbed-4B | 4,02B | 32K | 65,18% | Apache 2.0 | Si |
| BAAI/bge-m3 | no disponible | 8K | 56,90% (derivado: 65,18 - 8,28) | MIT | Si |
| Base 4B (referencia de la model card) | no disponible | no disponible | 63,09% (derivado: 65,18 - 2,09) | no disponible | no disponible |

La comparativa se limita a las referencias citadas en la model card; no se dispone de datos de otros modelos de embeddings de 4B para una comparacion independiente.

## Limitaciones y advertencias

- Los benchmarks declarados provienen del propio autor del modelo; no se han verificado de forma independiente en la informacion disponible.
- La model card no detalla la composicion del dataset de entrenamiento, por lo que no se puede evaluar el riesgo de sesgos de dominio o idioma.
- El soporte de 100+ idiomas es una afirmacion del autor sin desglose por idioma; el rendimiento en idiomas distintos del ingles puede ser inferior.
- Al ser un modelo de embeddings, no genera texto ni razona: no debe usarse para tareas generativas, tool calling o agentes.
- Aunque la licencia es Apache 2.0 y el autor declara ausencia de MS MARCO, conviene auditar la procedencia de los datos antes de un uso comercial regulado.
- Las cuantizaciones Q4_K_M pueden degradar ligeramente la calidad de los embeddings; para produccion se recomienda Q8_0 o F16.
- El pooling debe configurarse como `last`; un pooling incorrecto en llama.cpp produce embeddings de baja calidad.
- El modelo tiene 0 likes y 471 descargas en el momento de la consulta, lo que indica adopcion temprana y poca validacion comunitaria.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/flintglass/PrismEmbed-4B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismEmbed-4B
- BAAI/bge-m3 (referencia comparativa): https://huggingface.co/BAAI/bge-m3
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Ollama: https://ollama.com

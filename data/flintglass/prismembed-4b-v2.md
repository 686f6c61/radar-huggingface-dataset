# flintglass/PrismEmbed-4B-v2

## Resumen

PrismEmbed-4B-v2 es un modelo de embeddings densos de 4.021 millones de parametros (4B) desarrollado por flintglass, un fine-tune del modelo base Qwen/Qwen3-Embedding-4B. Su proposito es generar representaciones vectoriales de alta calidad para recuperacion de informacion (retrieval), generacion aumentada por recuperacion (RAG) y busqueda semantica multilingue, con un enfasis explicito en el rendimiento sobre negativos dificiles de tipo empresarial y en un contexto largo de hasta 32K tokens.

La version v2 introduce dos cambios clave respecto a la v1: un entrenamiento reforzado con el corpus propio PrismRetrieve-Hard-Corpus y destilacion listwise KL desde el reranker Qwen/Qwen3-Reranker-4B, ademas de un "souping" WiSE-FT con alpha=0.35. El resultado es una mejora de +7,25 puntos en Top-1 sobre el conjunto de evaluacion OOD PrismRetrieve-Hard respecto a la v1, alcanzando un 99,87% de acierto Top-1 y un MRR@4 de 0,9994.

El modelo destaca por su soporte Matryoshka (MRL), que permite truncar el vector de 2560 dimensiones hasta 128 dimensiones con una perdida de rendimiento moderada, y por su licencia Apache-2.0 con la garantia de no haber usado datos de MS MARCO ni conjuntos no comerciales. Esta pensado para despliegues en produccion donde la trazabilidad de la licencia y el rendimiento en dominios especializados son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-Embedding-4B) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32K tokens (segun model card) |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M (via GGUF); bfloat16 en safetensors |
| Idiomas soportados | en, multilingual (100+ idiomas segun model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Dimension de embedding | 2560 (Matryoshka: 2560/1024/512/256/128) |
| Funcion de similitud | coseno (normalize_embeddings=True) |
| Modelo base | Qwen/Qwen3-Embedding-4B |
| Tamano del repo | 8.1 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-Embedding-4B, un transformer decoder-only adaptado a tareas de embedding, y se entrena como sentence-transformer para producir representaciones normalizadas. La innovacion principal de la v2 reside en el pipeline de entrenamiento: se utiliza el corpus propietario PrismRetrieve-Hard-Corpus, compuesto por grupos de retrieval de contexto largo con licencias permisivas, y se aplica destilacion listwise por divergencia KL desde el reranker Qwen/Qwen3-Reranker-4B. Esto permite transferir la capacidad de ordenacion fina del reranker al espacio de embeddings densos.

Adicionalmente se aplica WiSE-FT (Weight-Space Ensembling of Fine-Tuned models) con alpha=0.35, una tecnica que interpola los pesos del modelo fine-tuneado con los del modelo base para preservar capacidades generales y reducir el olvido catastrofico. El modelo incorpora prefijos de instruccion para consultas (formato "Instruct: ... Query: ..."), lo que permite adaptar el comportamiento del encoder a distintas tareas de retrieval sin reentrenamiento.

## Capacidades

- Generacion de embeddings densos para retrieval y busqueda semantica.
- Soporte Matryoshka (MRL): truncamiento del vector de 2560d a 1024d, 512d, 256d y 128d con rendimiento decreciente controlado.
- Contexto largo de hasta 32K tokens, adecuado para documentos extensos y grupos de retrieval multi-documento.
- Multilingue: evaluado en Mr.TyDi (11 idiomas) con un 96,84% de NDCG@10.
- Soporte de prefijos de instruccion para adaptar consultas a dominios especificos.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No incluye tool calling, agentes ni capacidades generativas: es exclusivamente un modelo de extraccion de caracteristicas (feature-extraction).

## Casos de uso

- RAG empresarial sobre documentacion interna: el modelo puede indexar manuales, politicas y bases de conocimiento de hasta 32K tokens por fragmento, y recuperar pasajes relevantes con alta precision gracias a su entrenamiento en negativos dificiles. Su licencia Apache-2.0 permite desplegarlo en entornos corporativos sin restricciones.
- Busqueda semantica multilingue: con soporte para 100+ idiomas y un 96,84% en Mr.TyDi, es adecuado para catalogos o bases documentales en varios idiomas donde se necesita una unica representacion vectorial.
- Deduplicacion y clustering de documentos: los embeddings truncados a 256d o 128d permiten agrupar documentos similares con un coste de almacenamiento reducido, manteniendo un 99,62% de Top-1 en la evaluacion OOD.
- Filtrado de candidatos en pipelines de reranking: al generar embeddings de alta calidad, puede actuar como primera etapa de recuperacion antes de un reranker como Qwen3-Reranker-4B, reduciendo el coste computacional del pipeline.
- Atencion al cliente automatizada con recuperacion de FAQ: el modelo permite recuperar respuestas predefinidas a partir de consultas de usuario, con la ventaja de que el prefijo de instruccion puede adaptarse al dominio de soporte.
- Moderacion de contenido y deteccion de duplicados en plataformas: la representacion densa permite comparar textos nuevos contra una base de casos conocidos con similitud coseno, usando la version cuantizada Q4_K_M para despliegues de bajo coste.
- Investigacion academica en recuperacion de informacion: al ser Apache-2.0 y no usar MS MARCO, es reproducible y auditable para experimentos de retrieval y evaluacion de sesgos.

## Benchmarks y rendimiento

Resultados de retrieval con negativos dificiles (PrismRetrieve-Hard, 800 grupos, Top-1 / MRR@4):

| Modelo | 2560d Top-1 / MRR@4 | 1024d Top-1 | 512d Top-1 | 256d Top-1 |
|---|---:|---:|---:|---:|
| Qwen/Qwen3-Embedding-4B (base) | 81,63% / 0,9067 | 80,87% | 82,25% | 79,12% |
| PrismEmbed-4B (v1) | 92,62% / 0,9625 | 93,00% | 92,87% | 90,87% |
| PrismEmbed-4B-v2 | 99,87% / 0,9994 | 99,75% | 99,62% | 99,62% |

Resultados zero-shot en 7 benchmarks (NDCG@10 %):

| Modelo | Dim | SciFact | NFCorpus | FiQA | ArguAna | TREC-COVID | BEIR-5 Avg | Mr.TyDi (11L) | LongDoc-8K | All-7 Avg |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-m3 | 1024 | 63,36 | 31,34 | 40,31 | 48,03 | 55,28 | 47,66 | 93,78 | 66,22 | 56,90 |
| PrismEmbed-4B (v1) | 2560 | 74,54 | 37,55 | 39,67 | 46,66 | 74,93 | 54,67 | 96,96 | 85,98 | 65,18 |
| PrismEmbed-4B-v2 | 2560 | 73,18 | 37,34 | 40,15 | 48,11 | 75,04 | 54,76 | 96,84 | 84,96 | 65,09 |

Curva de truncamiento Matryoshka (All-7 Avg NDCG@10 %):

| 2560d | 1024d | 512d | 256d | 128d |
|---:|---:|---:|---:|---:|
| 65,09% | 64,58% | 63,29% | 61,08% | 57,54% |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 8-9 GB para los pesos (4B parametros a 2 bytes), mas overhead de activaciones y contexto; se recomienda 12-16 GB para contexto largo.
- VRAM en cuantizacion Q8_0: aproximadamente 4,5-5 GB; en Q4_K_M: aproximadamente 2,5-3 GB.
- GPU recomendadas: A100 40GB o H100 para despliegues de alto throughput con contexto de 32K; RTX 4090 (24 GB) para inferencia en bfloat16 con margen; RTX 3090/4080 (16-24 GB) para cuantizaciones.
- Cabe en GPU de consumo: si, en RTX 4090 en bfloat16 y en GPUs de 8-12 GB con cuantizacion Q4_K_M o Q8_0.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, llama.cpp (via GGUF), Ollama (si se publica el manifiesto), vLLM (soporte de embedding pendiente de verificar).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | All-7 Avg | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| PrismEmbed-4B-v2 | 4B | 32K | 2560 (MRL) | 65,09% | Apache-2.0 | Hugging Face |
| Qwen/Qwen3-Embedding-4B | 4B | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face |
| BAAI/bge-m3 | ~568M | 8K | 1024 | 56,90% | MIT | Hugging Face |
| Qwen/Qwen3-Embedding-8B | 8B | no disponible | 4096 | 62,80% (segun model card) | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto, no soporta tool calling ni razonamiento multi-paso.
- El rendimiento en benchmarks zero-shot es moderado en algunos conjuntos (NFCorpus 37,34%, FiQA 40,15%), lo que sugiere que el modelo esta optimizado para dominios con negativos dificiles y puede no ser el mejor en retrieval generalista.
- Los resultados de PrismRetrieve-Hard son sobre un conjunto OOD propio del mismo autor, lo que introduce un posible sesgo de evaluacion; no hay validacion independiente en la informacion disponible.
- Riesgo de alucinacion no aplica directamente (no genera texto), pero puede recuperar pasajes irrelevantes si el corpus de indexacion es ruidoso.
- El contexto de 32K debe verificarse en la practica: la model card no detalla la curva de rendimiento a longitudes intermedias.
- La licencia Apache-2.0 permite uso comercial, pero el corpus de entrenamiento PrismRetrieve-Hard-Corpus es propietario y no se publica, lo que limita la reproducibilidad completa.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia de adopcion en produccion.
- La cuantizacion GGUF puede degradar la calidad de los embeddings; se recomienda validar la version Q4_K_M en el dominio concreto antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/flintglass/PrismEmbed-4B-v2
- GGUF: https://huggingface.co/flintglass/PrismEmbed-4B-v2-GGUF
- Version 0.6B: https://huggingface.co/flintglass/PrismEmbed-0.6B-v2
- Version 8B: https://huggingface.co/flintglass/PrismEmbed-8B-v2
- Coleccion Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Reranker usado para destilacion: https://huggingface.co/Qwen/Qwen3-Reranker-4B

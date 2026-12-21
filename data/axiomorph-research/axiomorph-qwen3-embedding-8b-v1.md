# axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1

## Resumen

Axiomorph-Qwen3-Embedding-8B-v1 es un modelo de generacion de embeddings de texto desarrollado por Axiomorph Research como derivado directo de Qwen/Qwen3-Embedding-8B. Mantiene intacta la arquitectura, el recuento de parametros (7,57 mil millones), el tokenizador y la interfaz de SentenceTransformer del modelo base, y se distribuye bajo licencia Apache-2.0. Su proposito es servir como modelo de recuperacion densa y extraccion de caracteristicas para tareas de busqueda semantica, clasificacion, agrupamiento y reranking.

El modelo genera embeddings de 4.096 dimensiones con truncamiento Matryoshka hasta 256 dimensiones y soporta una ventana de contexto de 32.768 tokens. Se publica en formato safetensors en bfloat16 con un tamano de repositorio de 15,1 GB. La relevancia de esta variante radica en que ofrece una evaluacion completa y verificable sobre las 41 tareas oficiales de MTEB(eng, v2) con la version 2.28.6 de la libreria mteb, algo poco habitual en derivados comunitarios, junto con una comparativa emparejada frente al modelo base en el mismo entorno.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-Embedding-8B) |
| Parametros totales | 7.567.295.488 (7,57B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | BF16/FP16 (~15,1 GB), INT8 (~7,6 GB), 4-bit (~3,8 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen/Qwen3-Embedding-8B, con 7,57 mil millones de parametros y una cabeza de proyeccion que produce embeddings de 4.096 dimensiones. Incorpora truncamiento Matryoshka, lo que permite reducir la dimensionalidad de salida hasta 256 dimensiones sin reentrenar, facilitando el almacenamiento y la busqueda vectorial a gran escala. La interfaz es la de SentenceTransformer, con `trust_remote_code=False` y soporte de prompts de instruccion para consultas de recuperacion.

El autor declara que el modelo conserva los conjuntos de datos de entrenamiento upstream del modelo base (T2Retrieval, DuRetrieval, MMarcoReranking, CMedQAv2-reranking, NQ, MSMARCO, HotpotQA, FEVER, MrTidyRetrieval, MIRACLRetrieval y CodeSearchNet) y que no se utilizaron particiones de evaluacion de MTEB durante el postprocesado. No se detalla en la informacion disponible el volumen total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto de 4.096 dimensiones con truncamiento Matryoshka hasta 256 dimensiones.
- Recuperacion densa (retrieval) de pasajes relevantes para consultas, con prompts de instruccion especificos.
- Clasificacion de texto y agrupamiento (clustering) semantico.
- Reranking de pares consulta-documento y deteccion de duplicados.
- Similitud semantica textual (STS) y evaluacion de resumenes.
- Soporte de contexto largo de hasta 32.768 tokens.
- Integracion con sentence-transformers y text-embeddings-inference.
- Compatibilidad con endpoints de inferencia (etiqueta endpoints_compatible).
- No dispone de capacidades generativas, de vision, audio ni de tool calling, al ser un modelo exclusivamente de extraccion de caracteristicas.

## Casos de uso

- Busqueda semantica en produccion: el modelo indexa documentos y genera embeddings de consulta normalizados para recuperacion por similitud coseno, aprovechando la ventana de 32.768 tokens para indexar pasajes largos sin troceado agresivo.
- Sistemas RAG (generacion aumentada por recuperacion): se usa como recuperador denso que alimenta a un LLM generativo, con prompts de instruccion que mejoran la precision de recuperacion en dominios tecnicos.
- Clasificacion de textos a gran escala: los embeddings se pasan a un clasificador ligero para categorizar tickets, correos o articulos, con la opcion de truncar a 256 dimensiones para reducir coste de almacenamiento.
- Deduplicacion y deteccion de contenido duplicado: la tarea PairCls con puntuacion de 88,05 en MTEB(eng, v2) lo hace adecuado para detectar preguntas o documentos duplicados en foros y bases de conocimiento.
- Reranking en pipelines de busqueda: se emplea como segunda etapa de ordenacion de resultados candidatos, comparando la similitud entre consulta y pasaje.
- Agrupamiento de documentos para analisis exploratorio: permite agrupar noticias, reseñas o informes por tematica usando embeddings truncados a dimensiones menores para acelerar el clustering.
- Recuperacion de codigo: los datos de entrenamiento incluyen CodeSearchNet, por lo que puede emplearse para busqueda semantica sobre repositorios de codigo.

## Benchmarks y rendimiento

Evaluacion oficial sobre las 41/41 tareas de MTEB(eng, v2) con mteb 2.28.6, bfloat16 y contexto de 32.768 tokens:

| Metrica | Valor |
|---|---|
| Mean (Task) | 74,61 |
| Mean (Type) | 68,40 |
| Classification | 90,39 |
| Clustering | 58,16 |
| PairCls | 88,05 |
| Reranking | 50,82 |
| Retrieval | 67,14 |
| STS | 88,66 |
| Summarization | 35,59 |

Comparativa emparejada en el mismo entorno (mteb 2.28.6) sobre 6 tareas representativas de MTEB(eng, v2):

| Modelo (mteb 2.28.6, emparejado) | Mean (6-Cat) | Classification | Clustering | PairCls | Reranking | STS | Summarization |
|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3-Embedding-8B (base) | 74,23 | 87,17 | 63,11 | 97,49 | 68,96 | 93,54 | 35,10 |
| Axiomorph-Qwen3-Embedding-8B-v1 | 74,37 (+0,14) | 87,21 | 63,54 (+0,43) | 97,60 | 68,89 | 93,50 | 35,47 (+0,37) |

## Requisitos de hardware

- VRAM estimada para inferencia: ~15,1 GB en BF16/FP16, ~7,6 GB en INT8 y ~3,8 GB en 4-bit, segun el autor (el consumo real depende del tamano de lote y de la longitud de secuencia activa, hasta 32.768 tokens).
- GPU recomendadas: GPUs de 24 GB o mas para BF16 (por ejemplo, RTX 4090, A10G, L4 de 24 GB, A100, H100); escritorios con memoria unificada de 24-32 GB para BF16/INT8.
- Cabe en GPU consumer: si, en GPUs de 8-16 GB cuando se sirven pesos cuantizados (INT8 o 4-bit), y en RTX 4090 de 24 GB en BF16.
- Opciones de despliegue: sentence-transformers (libreria nativa), text-embeddings-inference, y endpoints compatibles; requiere transformers >= 4.51.0 y sentence-transformers >= 4.0.0.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones | Licencia | Rendimiento MTEB(eng, v2) |
|---|---:|---:|---:|---|---|
| Axiomorph-Qwen3-Embedding-8B-v1 | 7,57B | 32.768 | 4.096 (Matryoshka a 256) | Apache-2.0 | Mean (Task) 74,61 |
| Qwen/Qwen3-Embedding-8B (base) | 7,57B | 32.768 | 4.096 (Matryoshka a 256) | Apache-2.0 | Mean (6-Cat) 74,23 en comparativa emparejada; resultado completo en versiones previas de mteb no disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparativa directa disponible en la informacion proporcionada es la del modelo base Qwen/Qwen3-Embedding-8B en el mismo entorno de evaluacion. No se han proporcionado datos de otros modelos de embeddings comparables.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al heredar los datos de entrenamiento del modelo base, los sesgos de este se trasladan.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes erroneas en dominios fuera de la distribucion de entrenamiento.
- Limitaciones de contexto o idioma: el contexto maximo es de 32.768 tokens; los idiomas soportados no estan documentados en la ficha, aunque los datos de entrenamiento incluyen MIRACLRetrieval (multilingue).
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia.
- Caveats para produccion: el modelo tiene 0 descargas y 1 like en el Hub, por lo que su adopcion y validacion comunitaria son minimas; las mejoras frente al modelo base son marginales (+0,14 en la media de 6 categorias), por lo que conviene validar en el dominio concreto antes de sustituir al base. La evaluacion se limita a MTEB(eng, v2) en ingles; no hay datos de rendimiento en otros idiomas ni en tareas fuera de MTEB.

## Enlaces

- Hugging Face: https://huggingface.co/axiomorph-research/Axiomorph-Qwen3-Embedding-8B-v1
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Perfil del autor: https://huggingface.co/axiomorph-research
- Contacto: feedback@axiomorph-research.org
- Bluesky: https://bsky.app/profile/axiomorph-research.bsky.social

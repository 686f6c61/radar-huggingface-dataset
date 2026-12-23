# igot-ai/ktnn-embed-4b

## Resumen

ktnn-embed-4b es un modelo de embeddings de texto para recuperacion de informacion (retrieval) y similitud semantica, desarrollado por igot-ai como un fine-tuning de Qwen/Qwen3-Embedding-4B. El modelo esta especializado en vietnamita (codigo de idioma `vi`) y soporta representaciones de dimension variable mediante tecnicas Matryoshka, lo que permite truncar los vectores de embedding sin reentrenar el modelo.

Con 4.021.774.336 parametros, el modelo se distribuye en formato safetensors a traves de la libreria sentence-transformers y es compatible con text-embeddings-inference y endpoints de inferencia. Su publicacion es reciente (diciembre de 2026) y el acceso esta restringido (gated), requiriendo aceptar condiciones en Hugging Face. La relevancia actual radica en que cubre una carencia habitual: modelos de embeddings de alta calidad para vietnamita con evaluacion publicada sobre un dataset propio de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3 (modelo base Qwen/Qwen3-Embedding-4B) |
| Parametros totales | 4.021.774.336 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-4B, un transformer encoder-decoder de la familia Qwen3 adaptado para tareas de embedding. Sobre esa base, igot-ai ha realizado un fine-tuning especifico para vietnamita y recuperacion de informacion, entrenado con el dataset propio igot-ai/ktnn-embed-data segun los metadatos del Hub.

La innovacion tecnica destacable es el soporte Matryoshka: los embeddings pueden truncarse a dimensiones menores (por ejemplo, 768) manteniendo un rendimiento cercano al de la dimension completa (2560), segun los resultados declarados por el autor. El modelo tambien admite el uso de instrucciones en la codificacion (instruction vs. no instruction), lo que permite ajustar el comportamiento del embedding segun la tarea. No se han publicado detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (pipeline sentence-similarity).
- Recuperacion de informacion (text-retrieval) con metricas publicadas sobre el dataset golden1k.
- Representaciones de dimension variable mediante Matryoshka (768 y 2560 dimensiones evaluadas).
- Codificacion con y sin instrucciones (instruction / no instruction).
- Especializacion en vietnamita; no se declaran capacidades multilingues adicionales.
- Compatibilidad con text-embeddings-inference y endpoints de inferencia.
- No se declaran capacidades de tool calling, agentes, vision, audio ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en vietnamita: indexar un corpus de documentos en vietnamita y recuperar los mas relevantes ante consultas en lenguaje natural, usando los embeddings de 2560 dimensiones para maxima precision.
- Sistemas RAG (retrieval-augmented generation): servir como componente de recuperacion en pipelines RAG para aplicaciones en vietnamita, aprovechando la compatibilidad con text-embeddings-inference y endpoints.
- Deduplicacion y agrupamiento de documentos: calcular similitud entre textos vietnamitas para detectar duplicados o agrupar contenido tematicamente relacionado.
- Busqueda en bases de conocimiento internas: desplegar el modelo para recuperar articulos, tickets o documentacion en vietnamita con latencia controlada mediante dimensiones reducidas (768).
- Filtrado y ranking de candidatos: usar el modelo como re-ranker o primera etapa de recuperacion en motores de busqueda hibridos (lexico + denso).
- Clasificacion y moderacion de contenido: generar embeddings de textos vietnamitas para alimentar clasificadores downstream (spam, toxicidad, categorizacion).

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el dataset igot-ai/ktnn-embed-data:

| Dataset | Dimensiones / instruccion | nDCG@10 | MRR@10 | Recall@10 |
|---|---|---|---|---|
| golden1k | 768 dims, sin instruccion | 0.8431 | 0.8178 | 0.9408 |
| golden1k | 2560 dims, con instruccion | 0.8441 | 0.8191 | 0.9422 |
| golden1k_big | 768 dims, sin instruccion | 0.7272 | 0.6985 | 0.8395 |
| golden1k_big | 2560 dims, con instruccion | 0.7416 | 0.7142 | 0.8543 |

Los datos muestran que la diferencia entre 768 y 2560 dimensiones es pequena (0.001 en nDCG@10 en golden1k), lo que respalda el uso de dimensiones reducidas para ahorrar memoria y latencia. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 4.021.774.336 parametros en precision completa (fp32) se requeririan aproximadamente 16 GB; en fp16/bf16 alrededor de 8 GB; en cuantizacion de 8 bits unos 4 GB. Los tipos de cuantizacion soportados no estan documentados.
- GPU recomendadas: no disponible (no se especifican GPU concretas).
- Cabe en GPU consumer: si, en tarjetas con 8-16 GB de VRAM (por ejemplo, RTX 4070/4080/4090) en fp16 o cuantizado.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints de Hugging Face (compatibilidad declarada en los tags).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ktnn-embed-4b | 4.021.774.336 | no disponible | nDCG@10 0.8431 (golden1k, 768 dims) | no disponible | gated en Hugging Face |
| Qwen/Qwen3-Embedding-4B | no disponible en la informacion | no disponible | no disponible | no disponible | Hugging Face |
| Alternativas de embeddings en vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

El unico comparable identificable es el modelo base Qwen/Qwen3-Embedding-4B, del que no se dispone de datos de rendimiento en la informacion proporcionada. No se dispone de comparativas con otros modelos de embeddings especializados en vietnamita.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; es necesario consultar los terminos antes de desplegar en produccion.
- Especializado en vietnamita: el rendimiento en otros idiomas no esta documentado y no se declara soporte multilingue.
- Resultados de benchmarks declarados por el autor y marcados como no verificados (`verified: false`).
- Evaluacion realizada sobre un dataset propio (igot-ai/ktnn-embed-data), lo que limita la comparabilidad con modelos evaluados en benchmarks publicos.
- Riesgo de sesgos y alucinacion: no hay informacion disponible sobre sesgos conocidos ni sobre el comportamiento en dominios fuera del dataset de entrenamiento.
- Longitud de contexto no documentada: no se puede garantizar el comportamiento con documentos largos.
- Numero de descargas muy bajo (5) y 0 likes: ecosistema de uso limitado y poca validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/igot-ai/ktnn-embed-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/igot-ai/ktnn-embed-data

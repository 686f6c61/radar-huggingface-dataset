# bharatgenai/Param2-Embedding-1.4B

## Resumen

Param2-Embedding-1.4B es un modelo de embeddings de BharathGen AI (India) disenado para tareas de recuperacion y busqueda semantica (retrieval), con soporte nativo para 22 idiomas, en su mayoria indios, ademas de ingles. Con 1.420.918.784 parametros (aproximadamente 1,4B), se posiciona como un encoder de tamano medio que prioriza cobertura linguistica indic frente a modelos multilingues occidentales, que suelen rendir peor en idiomas como hindi, tamil, telugu, bengali o urdu.

El modelo se publica bajo licencia Apache 2.0, con acceso restringido (gated) que exige aceptar las condiciones en Hugging Face, y se distribuye en formato safetensors con codigo personalizado (`custom_code`) y compatibilidad con vLLM. Su pipeline declarado es `feature-extraction`, es decir, produce representaciones vectoriales para embeddings, no generacion de texto.

Su relevancia actual radica en la creciente demanda de sistemas RAG y busqueda semantica en lenguas indias, un nicho donde los modelos de embeddings genericos (basados mayoritariamente en datos en ingles) presentan brechas de rendimiento notables. La inclusion de la etiqueta `mteb` sugiere evaluacion en el benchmark MTEB, aunque no se han publicado resultados numericos en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings, probablemente encoder transformer; no se detalla en la informacion disponible) |
| Parametros totales | 1.420.918.784 (~1,4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, hi, as, bn, brx, doi, gu, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur (22 idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 6,0 GB) |

## Arquitectura y entrenamiento

No se ha proporcionado informacion detallada sobre la arquitectura interna (tipo de encoder, numero de capas, dimensiones de embedding, mecanismo de atencion) ni sobre el proceso de entrenamiento (numero de tokens, composicion del corpus, uso de contrastive learning, datos de pares query-documento, tecnicas de RLHF o DPO). La etiqueta `custom_code` indica que el modelo requiere codigo personalizado para su carga, lo que suele implicar una implementacion de atencion o pooling no estandar.

El modelo esta etiquetado con `mteb`, lo que indica que ha sido evaluado o es compatible con el Massive Text Embedding Benchmark, el estandar de facto para medir calidad de embeddings en tareas de retrieval, clasificacion, clustering y similitud semantica. La libreria declarada es vLLM, lo que sugiere soporte para despliegue de alto rendimiento en produccion. No se dispone de informacion sobre innovaciones tecnicas especificas (pooling, decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion (retrieval) y busqueda semantica.
- Soporte multilingue en 22 idiomas, con enfasis en lenguas indias: hindi, asamés, bengali, bodo, dogri, gujarati, kannada, kashmiri, konkani, maithili, malayalam, manipuri, marati, nepali, oriya, punjabi, sanscrito, santali, sindhi, tamil, telugu y urdu, ademas de ingles.
- Compatible con pipelines de feature-extraction para RAG, deduplicacion, clustering y clasificacion zero-shot mediante similitud coseno.
- Soporte de despliegue via vLLM (alto rendimiento) y, presumiblemente, via librerias estandar de transformers con `custom_code`.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica multilingue en India: indexar documentos en hindi, tamil o bengali y recuperar por similitud semantica con consultas en ingles o en la misma lengua, aprovechando la cobertura de 22 idiomas.
- Sistemas RAG para atencion al cliente: generar embeddings de base de conocimiento en lenguas indias para que un LLM posterior responda consultas con contexto recuperado, reduciendo la brecha de rendimiento frente a embeddings solo en ingles.
- Deduplicacion y clustering de corpus indic: agrupar noticias, articulos o tickets de soporte en varios idiomas por similitud semantica para analisis de temas o eliminacion de duplicados.
- Clasificacion zero-shot de documentos: usar similitud coseno entre embeddings de texto y embeddings de etiquetas para clasificar documentos sin entrenamiento supervisado.
- Busqueda federada en e-commerce y marketplaces indios: recuperar productos por descripcion en la lengua del usuario, con independencia del idioma del catalogo.
- Moderacion y deteccion de contenido similar: comparar embeddings de mensajes para detectar spam o contenido duplicado en plataformas con usuarios multilingues.
- Evaluacion de calidad de traduccion: medir similitud semantica entre original y traduccion mediante embeddings para control de calidad automatico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo incluye la etiqueta `mteb`, lo que indica evaluacion en el Massive Text Embedding Benchmark, pero no se proporcionan puntuaciones numericas (MTEB, MIRACL, etc.) en los metadatos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 2,8-3,0 GB solo para pesos (1,4B parametros x 2 bytes), mas overhead de activaciones y KV cache segun longitud de secuencia.
- VRAM estimada en cuantizacion 8-bit: ~1,5 GB; en 4-bit: ~0,8-1,0 GB (estimaciones teoricas, no confirmadas por el autor).
- GPU recomendadas para produccion: A100, H100, L40S o A10G para despliegue con vLLM y alto throughput.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) e incluso GPUs de 8-12 GB con cuantizacion.
- Opciones de despliegue: vLLM (libreria declarada), transformers con `custom_code`, y presumiblemente llama.cpp/Ollama si se generan conversiones GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Param2-Embedding-1.4B | ~1,4B | no disponible | 22 (enfasis indic) | Apache 2.0 | Gated en HF |
| BGE-M3 | ~568M | 8.192 tokens | 100+ | MIT | Abierto en HF |
| Multilingual-E5-large | ~560M | 512 tokens | 100 | MIT | Abierto en HF |
| LaBSE | ~471M | 512 tokens | 109 | Apache 2.0 | Abierto en HF |

Param2-Embedding-1.4B es aproximadamente 2,5 veces mayor que BGE-M3 o Multilingual-E5-large, lo que implica mayor coste de inferencia pero potencialmente mejor representacion en lenguas indias de bajos recursos. BGE-M3 ofrece contexto de 8.192 tokens y cobertura de 100+ idiomas, mientras que Param2 prioriza profundidad en 22 idiomas. La licencia Apache 2.0 es permisiva para uso comercial, aunque el acceso gated anade una friccion operativa. No se dispone de comparativas de rendimiento numericas.

## Limitaciones y advertencias

- Acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de descargar, lo que puede complicar pipelines automatizados y CI/CD.
- Requiere `custom_code`: la carga no es estandar y puede fallar con versiones nuevas de transformers; conviene fijar versiones.
- No se han publicado resultados de benchmarks, por lo que no hay evidencia publica cuantitativa de su calidad frente a alternativas consolidadas como BGE-M3 o Multilingual-E5.
- Cobertura linguistica limitada a 22 idiomas: no cubre la mayoria de lenguas europeas ni asiaticas fuera del ambito indic e ingles.
- Longitud de contexto desconocida: no se puede garantizar el rendimiento en documentos largos sin verificar experimentalmente.
- Riesgo de sesgos derivados del corpus de entrenamiento (no documentado): posible infrarrepresentacion de variedades dialectales o de genero.
- Al ser un modelo de embeddings, no genera texto: no debe usarse para tareas generativas.
- En produccion, la calidad de retrieval depende criticamente del pooling y la normalizacion de embeddings; verificar la implementacion de `custom_code` antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Param2-Embedding-1.4B
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion disponible.

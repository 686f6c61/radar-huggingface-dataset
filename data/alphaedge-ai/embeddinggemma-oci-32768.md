# alphaedge-ai/embeddinggemma-oci-32768

## Resumen

embeddinggemma-oci-32768 es un modelo de embeddings de texto derivado de google/embeddinggemma-300m, desarrollado por alphaedge-ai y especializado en la lengua occitana (código ISO 639-1: oc). Se trata de una versión recortada (trimmed) del modelo original en la que se ha reducido el vocabulario de 262.144 a 32.768 tokens mediante la técnica de trimming, lo que disminuye el número de parámetros en un 57,27% (de 307,58 millones a 131,42 millones) y el tamaño del repositorio hasta 0,5 GB.

El modelo conserva la arquitectura gemma3_text del original y está orientado a tareas de similitud semántica y recuperación de información (pipeline sentence-similarity). Su relevancia radica en que ofrece una alternativa ligera y específica para occitano, un idioma con pocos recursos, manteniendo la compatibilidad con el ecosistema sentence-transformers y con Text Embeddings Inference (TEI).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer, derivada de google/embeddinggemma-300m) |
| Parametros totales | 126.702.336 (metadatos Hub); 131.420.928 segun la model card del autor |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | occitano (oc) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se basa en la arquitectura gemma3_text de google/embeddinggemma-300m, un transformer dedicado a la generacion de representaciones vectoriales de texto. La innovacion principal de esta version es la reduccion del vocabulario de 262.144 a 32.768 tokens mediante trimming, una técnica que elimina los tokens menos relevantes para un idioma concreto y reajusta las matrices de embeddings. Esta reduccion del 87,50% en el tamaño del vocabulario se traduce en una disminucion del 57,27% en el numero total de parametros.

El proceso de seleccion de tokens se realizo sobre 70.426 textos del dataset lbourdois/fineweb-2-trimming, orientado al occitano. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion completa del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de embeddings de texto para tareas de similitud semantica y recuperacion de informacion.
- Codificacion diferenciada de consultas y documentos mediante los metodos encode_query y encode_document de sentence-transformers.
- Calculo de similitudes entre consultas y documentos para ranking.
- Soporte multilingue limitado al occitano (idioma declarado en la model card).
- Compatibilidad con Text Embeddings Inference (TEI) y con endpoints compatibles.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni agentes.

## Casos de uso

- Busqueda semantica en corpus en occitano: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes mediante similitud coseno, aprovechando su especializacion en la lengua occitana.
- Sistemas de recomendacion de contenido en occitano: permite calcular similitudes entre articulos, noticias o documentos para sugerir contenido relacionado dentro de un corpus limitado a este idioma.
- Deduplicacion y agrupacion de documentos: los embeddings permiten detectar textos duplicados o casi duplicados en colecciones en occitano, util en tareas de curaduria de datos.
- Clasificacion de textos por similitud: asignar categorias a documentos comparando sus embeddings con prototipos de cada clase, sin necesidad de entrenar un clasificador supervisado.
- Recuperacion aumentada (RAG) para asistentes en occitano: indexar una base de conocimiento en occitano y recuperar fragmentos relevantes para alimentar un modelo generativo, con un modelo de embeddings ligero (0,5 GB) facil de desplegar.
- Analisis de similitud entre variantes dialectales o textos historicos: comparar representaciones de textos en occitano para estudiar proximidad lexica o tematica.
- Despliegue en entornos con recursos limitados: al reducirse el tamaño a 131 millones de parametros, el modelo puede ejecutarse en CPU o en GPUs de gama baja para servicios de embeddings a pequeña escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 126,7 millones de parametros en safetensors (aproximadamente 0,5 GB en fp32), la inferencia en fp16 requeriria del orden de 0,25-0,5 GB de VRAM mas el overhead de activaciones.
- GPU recomendadas: no disponible; por tamano, el modelo es apto para GPUs consumer como RTX 3060, RTX 4090 o incluso ejecucion en CPU.
- Cabe en GPU consumer: si, por su tamano reducido (0,5 GB de repositorio).
- Opciones de despliegue: sentence-transformers, Text Embeddings Inference (TEI), endpoints compatibles; no se mencionan vLLM, llama.cpp ni Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-oci-32768 | 126,7 M (Hub) / 131,4 M (card) | no disponible | occitano | gemma | Hugging Face |
| google/embeddinggemma-300m | 307,6 M | no disponible | multilingue (segun modelo base) | gemma | Hugging Face |
| Otros modelos de embeddings para lenguas minoritarias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo esta especializado exclusivamente en occitano; su rendimiento en otros idiomas no esta documentado y probablemente sea degradado tras el trimming del vocabulario.
- La reduccion de vocabulario puede afectar a la cobertura de tokens poco frecuentes en occitano, con riesgo de peor representacion en textos con vocabulario especializado o dialectal.
- Riesgo de alucinacion no aplica directamente a un modelo de embeddings, pero la similitud semantica puede producir recuperaciones erroneas en corpus ruidosos.
- La licencia Gemma Terms of Use impone restricciones de uso comercial y requiere aceptar dichos terminos; el modelo no esta afiliado ni respaldado por Google.
- No se dispone de informacion sobre la longitud de contexto soportada, lo que limita la planificacion de tareas con documentos largos.
- El modelo tiene 27 descargas y 0 likes en el Hub, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se han publicado benchmarks que permitan verificar la calidad de los embeddings frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-oci-32768
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

# luxfi/zen-reranker-4B

## Resumen
`luxfi/zen-reranker-4B` es una edicion derivada del modelo `zenlm/zen-reranker-4B`, publicado por Zen LM (desarrollado junto a Hanzo AI y Zoo Labs Foundation). Se trata de un cross-encoder de 4.021 millones de parametros orientado a reranking de alta precision en pipelines de recuperacion y RAG, con pipeline declarado de clasificacion de texto. La edicion "Lux Network" se distribuye para nodos L0/L1 de Lux Network con atestacion post-cuantica e inferencia verificable on-chain.

El modelo llega bajo licencia Apache-2.0, con pesos en safetensors (repo de 8,1 GB) y compatibilidad con `transformers` y Text Embeddings Inference. Su relevancia actual radica en que proporciona una pieza de reranking abierta y desplegable en infraestructura propia, algo critico en pipelines RAG donde la segunda etapa de reordenacion determina la precision final del contexto recuperado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia qwen3, derivado de zenlm/zen-reranker-4B, cross-encoder) |
| Parametros totales | 4.021.784.576 (~4,02 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo es un cross-encoder de arquitectura transformer de la familia qwen3, afinado a partir del checkpoints canonico `zenlm/zen-reranker-4B` (relacion `finetune`). Al ser un cross-encoder, procesa conjuntamente consulta y documento para emitir una puntuacion de relevancia, a diferencia de los bi-encoders que generan embeddings independientes.

Los detalles de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO u otras tecnicas de alineacion) no estan disponibles en la model card. El autor la clasifica con `pipeline_tag: text-classification`, lo que es coherente con una salida de puntuacion de relevancia, aunque los tags tambien listan `text-generation`, lo que sugiere ambiguedad en la documentacion del pipeline.

## Capacidades
- Reranking de pares consulta-documento para scoring de relevancia en recuperacion.
- Integracion en pipelines RAG como etapa de segunda fase tras un retriever inicial.
- Clasificacion de texto binaria o por puntuacion de relevancia.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con `transformers` y Text Embeddings Inference (tag `text-embeddings-inference`).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de generacion de texto no confirmadas pese al tag `text-generation`; la model card la describe como cross-encoder.
- Soporte de tool calling, agentes y modo thinking: no disponible en la informacion proporcionada.

## Casos de uso
- Reranking en pipelines RAG: tras recuperar un conjunto de candidatos con un retriever vectorial o BM25, el modelo puntua cada par consulta-chunk para reordenarlos y seleccionar los mas relevantes antes de pasarlos al LLM generador.
- Motores de busqueda empresarial: reordenar resultados de busqueda interna con un cross-encoder de 4B parametros mejora la precision en consultas largas o ambiguas frente a metodos lexicos.
- Filtrado de contexto en asistentes sobre documentacion: reducir ruido en el contexto inyectado al modelo generativo, disminuyendo alucinaciones derivadas de pasajes irrelevantes.
- Evaluacion de calidad de recuperacion en investigacion: usar el score del modelo como metrica automatica de relevancia para comparar configuraciones de chunking o retriever.
- Moderacion de contenido relevante en plataformas de soporte: puntuar la pertinencia de respuestas candidatas o articulos de base de conocimiento frente a la incidencia del usuario.
- Despliegue en nodos con atestacion y verificabilidad on-chain: la edicion Lux Network esta orientada a entornos donde se requiere trazabilidad de la inferencia, como workers de inferencia en infraestructura distribuida de Lux Network.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones (estimacion para 4,02 B parametros; los datos noconstan en la informacion disponible).
- En cuantizacion de 8 bits: en torno a 4-5 GB de pesos; en 4 bits: en torno a 2-3 GB (estimaciones teoricas, cuantizaciones no documentadas por el autor).
- GPU recomendadas: A100 o H100 para despliegue de alta concurrencia; L40S o RTX 6000 para entornos intermedios.
- GPU de consumo: cabe en RTX 4090 (24 GB) sin problema en bf16 y en GPUs con 8-12 GB si se cuantiza.
- Opciones de despliegue: `transformers`, Text Embeddings Inference (tag oficial), vLLM no esta confirmado para este pipeline de clasificacion, llama.cpp/Ollama sin soporte documentado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| luxfi/zen-reranker-4B | ~4,02 B | No disponible | en, zh | Apache-2.0 | Hugging Face |
| zenlm/zen-reranker-4B | No disponible | No disponible | No disponible | No disponible | Hugging Face (modelo base) |
| bge-reranker-v2-m3 | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |
| mxbai-rerank-large-v1 | No disponible en la informacion proporcionada | No disponible | No disponible | No disponible | No disponible |

Solo se confirma el modelo base `zenlm/zen-reranker-4B` como referencia directa; no se han proporcionado datos de otros rerankers comparables en la informacion disponible.

## Limitaciones y advertencias
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado ni garantizado.
- Es un cross-encoder de 4 B, por lo que cada par consulta-documento requiere una pasada completa: el coste de reranking escala linealmente con el numero de candidatos.
- La documentacion presenta ambiguedad entre `text-classification` y `text-generation` en los tags; verificar el uso real de la cabeza de salida antes de integrar en produccion.
- Ausencia total de benchmarks publicados: no hay evidencia numerica de calidad frente a alternativas.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` y `LICENSE` en el repositorio por condiciones de atribucion.
- Repo de 8,1 GB para pesos de ~4 B: el almacenamiento y la descarga son considerablemente mayores que en versiones cuantizadas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.
- La edicion Lux Network introduce requisitos adicionales de nodo y atestacion post-cuantica; en entornos sin esa infraestructura debe considerarse el uso del modelo base canonico.

## Enlaces
- Hugging Face: https://huggingface.co/luxfi/zen-reranker-4B
- Modelo base canonico: https://huggingface.co/zenlm/zen-reranker-4B
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Sitio Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Lux Network: https://lux.network
- Archivos del repositorio: https://huggingface.co/zenlm/zen-reranker-4B/tree/main

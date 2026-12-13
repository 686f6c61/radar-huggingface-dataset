# JJHou1/ConTra-2B

## Resumen

ConTra-2B es un modelo generador de prefijos contextuales para pipelines de recuperación aumentada por generación (RAG), desarrollado por Jiajun Hou y Jingbang Chen (CUHK-Shenzhen y SLAI). Se construye sobre Qwen3.5-2B mediante post-entrenamiento con aprendizaje por refuerzo y su tarea es escribir un prefijo corto de contexto para cada fragmento (chunk) de un documento, de forma que ese fragmento siga siendo comprensible y recuperable cuando se saca de su documento original.

Su innovación principal es que el mismo prefijo generado en el momento de la indexación acompaña al chunk tanto en la fase de recuperación por embeddings como en la de reranking, evitando pipelines duplicados y manteniendo coherencia semántica entre ambas etapas. El modelo está pensado para usarse una sola vez por chunk durante la construcción del índice, no como generador conversacional.

Con 2.213.241.664 parámetros y una ventana de contexto recomendada de unos 16K tokens, ConTra-2B es la variante intermedia de una familia que también incluye ConTra-0.8B y ConTra-4B. Según la model card, es la versión con mayor puntuación media de reranking de esta release, con un nDCG@10 de 0,8525 en ConTEB y 0,6692 en RecoBench.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-2B), post-entrenado con RL |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ~16K tokens recomendados para la ventana de contextualizacion |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repo | 4.4 GB |
| Modelo base | Qwen/Qwen3.5-2B |
| Pipeline | text-generation |
| Libreria | transformers |

## Arquitectura y entrenamiento

ConTra-2B es un transformer decoder-only derivado de Qwen3.5-2B. El autor lo describe como un generador Qwen3.5 post-entrenado con aprendizaje por refuerzo para producir prefijos contextuales. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni la variante concreta de RL empleada (RLHF, DPO, GRPO u otra).

El flujo de uso es el siguiente: se recibe un documento troceado en chunks etiquetados con un indice, se marca un chunk objetivo y el modelo genera un prefijo conciso que aporta solo la informacion necesaria para que ese chunk sea comprensible fuera de su documento. Si el chunk no necesita contexto adicional, el modelo emite el token especial `<NO_CONTEXT>`. El prefijo generado se antepone al chunk y el texto aumentado se reutiliza tanto para el embedding como para el reranking. La model card recomienda usar el documento completo cuando quepa en la ventana y, si no, chunks completos cercanos en su orden original, marcando aparte el chunk objetivo. El ejemplo de codigo usa `AutoModelForImageTextToText` con `enable_thinking=False`, lo que sugiere que la familia Qwen3.5 subyacente expone capacidades multimodales, aunque la tarea de ConTra-2B es puramente textual.

## Capacidades

- Generacion de prefijos contextuales para chunks de documentos orientados a RAG.
- Deteccion de chunks que no requieren contexto adicional mediante `<NO_CONTEXT>`.
- Procesamiento de documentos largos troceados con marcado explicito de chunks (`<CHUNK index="...">`).
- Salida determinista recomendada (`do_sample=False`) para indexacion reproducible.
- Integracion directa con pipelines de embeddings y reranking (el prefijo viaja con el chunk).
- Soporte de plantilla de chat (`apply_chat_template`) con rol de sistema y usuario.
- Capacidad de desactivar modo thinking mediante `enable_thinking=False`.
- Idioma: solo ingles segun los metadatos del modelo.

## Casos de uso

- Construccion de indices RAG sobre documentacion tecnica: durante la indexacion, ConTra-2B genera un prefijo por chunk que se antepone al texto antes de calcular embeddings, de modo que fragmentos como "It will be open from 10 a.m. to 6 p.m." conserven la referencia a la biblioteca y sigan siendo recuperables.
- Busqueda semantica en bases de conocimiento corporativas: el prefijo generado en indexacion se reutiliza en la fase de recuperacion y en la de reranking, evitando discrepancias entre ambas etapas y reduciendo la infraestructura necesaria.
- Reranking coherente con el embedding: al usar el mismo texto aumentado en ambas fases, se elimina el coste de mantener dos representaciones distintas del mismo chunk, algo util en pipelines con Qwen3-Reranker-4B u otros rerankers.
- Procesamiento por lotes de corpus documentales: el modelo esta disenado para invocarse una vez por chunk en el momento de la indexacion, lo que encaja en trabajos batch nocturnos o pipelines de ingesta programados.
- Chunking de articulos y normativa con referencias cruzadas: documentos donde pronombres y elipsis dependen del contexto previo se benefician de prefijos que resuelven la referencia antes de la recuperacion.
- Evaluacion comparativa de pipelines RAG: sirve como componente de referencia para medir la mejora de nDCG@10 al introducir contextualizacion previa en recuperacion y reranking, usando ConTEB o RecoBench como conjuntos de evaluacion.
- Despliegue en entornos con GPU de gama media: con 2,2B parametros, puede ejecutarse en GPUs consumer para tareas de indexacion sin necesidad de infraestructura de gran escala.

## Benchmarks y rendimiento

Resultados reportados en la model card: nDCG@10 macro-promediado tras reranking top-15 con Qwen3-Reranker-4B.

| Metodo | ConTEB | RecoBench |
|---|---:|---:|
| Qwen3-Embedding-4B, texto original | 0,6483 | 0,6373 |
| InSeNT | 0,6381 | 0,5291 |
| PPLX-context-0.6B | 0,7110 | 0,6083 |
| PPLX-context-4B | 0,7310 | 0,6542 |
| Voyage-context-3 | 0,7292 | 0,6636 |
| Voyage-context-4 | 0,7300 | 0,6608 |
| Qwen3.5-0.8B | 0,6531 | 0,6384 |
| Qwen3.5-2B | 0,7585 | 0,6456 |
| Qwen3.5-4B | 0,8110 | 0,6553 |
| Qwen3.5-9B | 0,8279 | 0,6632 |
| ConTra-0.8B | 0,7346 | 0,6471 |
| ConTra-2B | 0,8525 | 0,6692 |
| ConTra-4B | 0,8465 | 0,6669 |

ConTEB promedia ocho tareas; RecoBench promedia cinco colecciones de aplicacion y tres condiciones de contexto NanoBEIR. Los encoders contextuales suministran chunks originales al reranker, mientras que los pipelines basados en prefijos suministran el prefijo y el chunk original.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para ventanas moderadas.
- Cuantizacion a 8 bits: alrededor de 2,3 GB de pesos; a 4 bits, alrededor de 1,2 GB, aunque el autor no publica variantes cuantizadas oficiales.
- GPU recomendadas: A100, H100 o L40S para indexacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para uso en produccion pequena.
- Cabe en GPUs consumer: si, en tarjetas con 8 GB o mas de VRAM en bfloat16; en 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (referencia oficial), vLLM y TGI para servir a escala, llama.cpp/Ollama solo si se generan pesos GGUF (no publicados en el repo).
- Latencia y throughput: no disponibles en la informacion proporcionada; dependen del hardware y de la longitud del documento de entrada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ConTEB | RecoBench | Licencia |
|---|---:|---|---:|---:|---|
| ConTra-2B | 2,21B | ~16K (recomendado) | 0,8525 | 0,6692 | no disponible |
| ConTra-0.8B | ~0,8B | ~16K (recomendado) | 0,7346 | 0,6471 | no disponible |
| ConTra-4B | ~4B | ~16K (recomendado) | 0,8465 | 0,6669 | no disponible |
| PPLX-context-4B | ~4B | no disponible | 0,7310 | 0,6542 | no disponible |
| Voyage-context-4 | no disponible | no disponible | 0,7300 | 0,6608 | propietaria |

ConTra-2B supera en ConTEB a ConTra-4B (0,8525 frente a 0,8465) y a todas las alternativas contextuales listadas, y se situa por delante en RecoBench salvo ligeras diferencias con Voyage-context-3 (0,6636) y Voyage-context-4 (0,6608), que quedan por debajo. Frente a Qwen3.5-2B sin post-entrenamiento, la mejora en ConTEB es de casi diez puntos (0,8525 frente a 0,7585).

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- Solo idioma ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: el modelo puede introducir informacion no soportada por el documento; la model card pide explicitamente no hacerlo, pero no hay garantia mecanica.
- El prefijo se genera una vez por chunk; si el documento cambia, hay que regenerar el indice completo.
- Ventana de contexto recomendada de ~16K tokens: documentos mas largos requieren estrategias de troceado con chunks vecinos, lo que puede degradar la calidad del prefijo.
- El modelo no es un generador conversacional: usarlo fuera de la tarea de contextualizacion puede producir salidas irrelevantes.
- Requiere respetar el formato exacto de prompt (system prompt, etiquetas `<DOCUMENT>`, `<TARGET_CHUNK>`, `<CHUNK index="...">`) para obtener resultados comparables a los benchmarks.
- Dependencia del reranker: los resultados reportados usan Qwen3-Reranker-4B; con otro reranker el orden relativo puede variar.
- Solo 1 like y 300 descargas en el momento de la consulta: ecosistema pequeno, poca validacion independiente.
- El identificador de arquitectura `qwen3_5` y el uso de `AutoModelForImageTextToText` sugieren herencia multimodal del modelo base, pero ConTra-2B no documenta capacidades de vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJHou1/ConTra-2B
- Variante 0.8B: https://huggingface.co/JJHou1/ConTra-0.8B
- Variante 4B: https://huggingface.co/JJHou1/ConTra-4B
- Dataset RecoBench: https://huggingface.co/datasets/JJHou1/RecoBench
- Paper (arXiv): https://arxiv.org/abs/2611.34366
- Repositorio GitHub: https://github.com/SStan1/ConTra-Context-That-Travels
- Pagina del proyecto: https://sstan1.github.io/ConTra-Context-That-Travels/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

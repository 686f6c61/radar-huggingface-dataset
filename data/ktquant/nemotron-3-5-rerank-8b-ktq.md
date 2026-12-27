# ktquant/nemotron-3.5-rerank-8b-ktq

## Resumen

Nemotron 3.5 Rerank 8B (KTQ-v1) es una cuantizacion del modelo de reranking multimodo nvidia/Nemotron-3.5-Rerank-8B-BF16, publicada por KTQuant. El modelo original, desarrollado por NVIDIA, resuelve la tarea de reranking de pasajes: dado un conjunto de documentos candidatos y una consulta, asigna puntuaciones de relevancia para reordenarlos. Este checkpoint cuantizado reduce el peso en memoria de 15,62 GiB (BF16) a 6,02-7,42 GiB segun el nivel de cuantizacion, manteniendo una correlacion de Pearson de 0,999859 a 0,999940 frente al modelo sin cuantizar.

La relevancia de esta version reside en que permite ejecutar el reranker en una unica GPU AMD Radeon AI PRO R9700 (gfx1201), inclusive coexistiendo con otros modelos de la misma familia (Embed 8B y Decision 8B) en la misma tarjeta gracias al tier m488. La cuantizacion KTQ-v1 (Knapsack Trellis Quant) utiliza codebooks trellis hibridos cub + mad con una asignacion de 0,125 bits por capa, manteniendo en BF16 los embeddings, la capa de scoring, las normalizaciones y la torre de vision Pixtral completa de 24 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer del modelo base; soporta torre de vision Pixtral de 24 capas (multimodal), segun la model card |
| Parametros totales | 8B (indicado por el nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 32.768 tokens configurados (se verifica contexto largo de 24K con YaRN) |
| Tipos de cuantizacion | KTQ-v1 (Knapsack Trellis Quant) en tres tiers: m650, m600 y m488; BF16 en componentes clave |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (license: other) |
| Formato de pesos | .rad (formato de Radiance); no se distribuyen pesos en safetensors ni GGUF |

## Arquitectura y entrenamiento

La model card no describe el procedimiento de entrenamiento del modelo base. El checkpoint es una cuantizacion post-entrenamiento del modelo nvidia/Nemotron-3.5-Rerank-8B-BF16 aplicada por KTQuant con KTQ-v1. La cuantizacion utiliza codebooks trellis hibridos cub + mad con una asignacion de 0,125 bits por capa. Se mantienen en BF16 los tensores embed_tokens, score.weight, las normalizaciones, la torre de vision Pixtral completa (24 capas) y el chat_template.jinja.

El modelo base es multimodal: incorpora soporte de reranking de imagenes mediante la torre de vision Pixtral. La cuantizacion verifica que el reranking de imagenes y el contexto largo de 24K con YaRN funcionan sin errores en tiempo de ejecucion.

## Capacidades

- Reranking de texto: asigna puntuaciones de relevancia a pasajes candidatos dada una consulta, salida compatible con pipeline text-ranking.
- Reranking multimodal: soporte de imagenes mediante la torre de vision Pixtral de 24 capas.
- Contexto largo: validado a 24K tokens con YaRN; max-model-len configurable hasta 32.768.
- No se indica en la informacion disponible soporte de tool calling, function calling ni modo de razonamiento explicito.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda de documentos con reordenacion fina: tras una recuperacion inicial (BM25 o embeddings), el modelo reordena los candidatos para mejorar el nDCG@5 en un buscador interno; su ventana de 32K permite incluir pasajes largos.
- Reranking de resultados web en pipelines RAG: ordena fragmentos recuperados antes de pasarlos a un LLM generador, reduciendo ruido en el contexto de generacion.
- Búsqueda visual: reranking de imagenes candidatas frente a una consulta textual o multimodal, aprovechando la torre Pixtral.
- Sistemas de recomendacion de contenido textual: ordenar noticias o articulos por relevancia frente al perfil del usuario.
- Atencion al cliente asistida por recuperacion: priorizar articulos de conocimiento y respuestas candidatas antes de generar la respuesta final.
- Co-despliegue en una sola GPU: el tier m488 (6,02 GiB) permite ejecutar reranker, embedding y modelo de decision en la misma tarjeta Radeon AI PRO R9700, adecuado para entornos de inferencia con presupuesto de VRAM limitado.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en 1x AMD Radeon AI PRO R9700 (gfx1201, TP1) frente a BF16 con RADIANCE_KTQ_PREFILL=i8g128:

| Tier | Archivo | Tamano | Pearson vs BF16 | Top-1 Match | Prefill (1x R9700) |
|---|---|---:|---:|---:|---:|
| BF16 | Referencia | 15,62 GiB | 1,000000 | 100,0% | - |
| m650 | nemotron-3.5-rerank-8b-ktq-v1-m650.rad | 7,42 GiB | 0,999940 | 100,0% | 7.613 tok/s |
| m600 | nemotron-3.5-rerank-8b-ktq-v1-m600.rad | 6,99 GiB | 0,999922 | 100,0% | 7.642 tok/s |
| m488 | nemotron-3.5-rerank-8b-ktq-v1-m488.rad | 6,02 GiB | 0,999859 | 100,0% | 7.734 tok/s |

El delta de nDCG@5 es de 0,0000 en los tres tiers. Todos los tiers pasan las pruebas de reranking de imagenes con Pixtral y de contexto largo 24K con YaRN. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: dependeria del tier; pesos de 6,02 GiB (m488), 6,99 GiB (m600) y 7,42 GiB (m650), mas el overhead de activaciones y buffers. La model card no desglosa el pico total de VRAM.
- GPU verificada: 1x AMD Radeon AI PRO R9700 (gfx1201), con TP1. En texto del autor tambien se menciona arquitectura rdna4.
- GPU consumer: no se confirma compatibilidad con GPUs consumer en la informacion disponible; el plugin radiance-ktq esta orientado a RDNA4.
- Despliegue: exclusivamente mediante Radiance 2.13.0+ con los plugins radiance-ktq (r0.7.9+) y variable RADIANCE_KTQ_PREFILL=i8g128. No hay soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Throughput de prefill: 7.613-7.734 tok/s en 1x R9700 segun el tier.
- Reduccion de VRAM: para cargas solo de texto, la model card recomienda embedding-placement: ram y vision-tower-placement: ram.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ktquant/nemotron-3.5-rerank-8b-ktq (m650) | 8B | 32K configurable | .rad | openmdw-1.1 | 7,42 GiB, Pearson 0,999940 vs BF16 |
| ktquant/nemotron-3.5-rerank-8b-ktq (m488) | 8B | 32K configurable | .rad | openmdw-1.1 | 6,02 GiB, Pearson 0,999859 vs BF16 |
| nvidia/Nemotron-3.5-Rerank-8B-BF16 | 8B | no disponible | BF16 | no disponible | 15,62 GiB, referencia sin cuantizar |

No se dispone en la informacion proporcionada de otros rerankers comparables (por ejemplo, de la familia BGE o Cohere Rerank); sus datos figuran como no disponibles.

## Limitaciones y advertencias

- La licencia openmdw-1.1 es distinta de una licencia de codigo abierto estandar; conviene revisar sus terminos en openmdw.ai/license/1-1/ antes de uso comercial.
- La cuantizacion solo es ejecutable con Radiance 2.13.0+ y radiance-ktq r0.7.9+; no hay soporte documentado para herramientas habituales (vLLM, llama.cpp, TGI), lo que supone dependencia de ese stack.
- El hardware verificado se limita a AMD Radeon AI PRO R9700 (gfx1201); el comportamiento en otras GPU, incluidas CUDA, es no disponible.
- No se publican resultados de benchmarks estandar, solo metricas de fidelidad frente al BF16 (Pearson, Top-1 Match, delta nDCG@5).
- El modelo es un reranker: no genera texto ni responde preguntas; su salida son puntuaciones de relevancia.
- Riesgo de alucinacion: no aplica de forma directa al ser reranker, pero la cuantizacion introduce una pequena deriva de puntuacion (Pearson 0,999859-0,999940), que podria afectar a ordenaciones con empates cercanos.
- Idiomas soportados no declarados: no se puede asumir rendimiento equivalente fuera del ingles o de los idiomas entrenados en el modelo base.
- Las etiquetas del README describen KTs como "multimodal-reranking"; la evaluacion multimodal se ha realizado con imagenes sobre Pixtral, pero el alcance exacto de modalidades no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ktquant/nemotron-3.5-rerank-8b-ktq
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Radiance: https://git.stilldeadco.de/radiance/radiance-ro
- Plugin radiance-ktq: https://git.stilldeadco.de/ktquant/radiance-ktq

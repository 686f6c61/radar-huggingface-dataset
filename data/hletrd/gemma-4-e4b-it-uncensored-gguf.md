# hletrd/gemma-4-E4B-it-Uncensored-GGUF

## Resumen

`hletrd/gemma-4-E4B-it-Uncensored-GGUF` es una coleccion de cuantizaciones GGUF del modelo `google/gemma-4-E4B-it` de Google DeepMind, modificado mediante una ablacion de pesos (abliteration) que elimina la tendencia a rechazar peticiones. El paquete, publicado por el usuario hletrd el 18 de diciembre de 2026, incluye pesos en varios niveles de cuantizacion (Q8_0 hasta IQ2_M), un proyector multimodal para entrada de imagen en BF16 y Q8_0, y una matriz de importancia (imatrix) para cuantizacion calibrada.

El modelo base pertenece a la familia Gemma 4, con 7.518.069.290 parametros segun los metadatos del Hub y arquitectura multimodal any-to-any: acepta texto, imagen, video y audio (audio nativo en E2B, E4B y 12B) y genera texto, con soporte de razonamiento configurable y function calling nativo. Su relevancia actual reside en ofrecer una variante sin censura, ejecutable en llama.cpp y con un formato optimizado para equipos con VRAM limitada, manteniendo un acuerdo top-1 supervisado del 93,94% en Q4_K_M y del 97,34% en Q8_0 frente a la version BF16 abliterada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Gemma 4), variante E4B del modelo base |
| Parametros totales | 7.518.069.290 |
| Parametros activos | No disponible (el modelo es de arquitectura densa; MoE solo en 26B A4B de la familia) |
| Longitud de contexto | Hasta 256K tokens en la familia Gemma 4; los modelos pequenos soportan 128K (el repo indicia Q8_0 con 32K en 12 GB de VRAM) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, Q2_K, IQ2_M; proyector multimodal en BF16 y Q8_0 |
| Idiomas soportados | Ingles y coreano (metadatos del Hub); el modelo base declara soporte en mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp), con imatrix y mmproj separados |

## Arquitectura y entrenamiento

El modelo base `google/gemma-4-E4B-it` forma parte de Gemma 4, familia de Google DeepMind publicada en versiones densas y Mixture-of-Experts (variantes E2B, E4B, 12B, 26B A4B y 31B). Procesa texto e imagen con soporte de relacion de aspecto y resolucion variable, video, y audio de forma nativa en los tamanos E2B, E4B y 12B. Incorpora modos de razonamiento configurables (thinking mode), soporte de system prompt nativo y mejoras en benchmark de codigo y agentes con function calling nativo. El contexto llega a 256K en tamanos medios y 128K en los pequenos.

La variante de este repositorio se obtuvo mediante abliteration sobre BF16 en las capas 15 a 41 (54 escritores), seguida de cuantizacion GGUF con imatrix. No se detalla en la informacion disponible el volumen de datos de entrenamiento, composicion del dataset ni si hubo tecnicas de RLHF/DPO.

## Capacidades

- Generacion de texto con razonamiento configurable (thinking mode activable/desactivable).
- Entrada multimodal: texto, imagen, video y audio (audio nativo en E4B); salida de texto.
- Generacion de codigo y capacidades mejoradas de agentes con function calling nativo.
- Soporte de system prompt nativo,conversacion multi-turno.
- Multilingue (el base declara mas de 140 idiomas; los metadata del repo indican en y ko).
- Comportamiento abliterado: rechazo practicamente nulo en HarmBench-200, XSTest-50 y Alpaca-200 segun el autor.
- Integracion con llama.cpp y llama-mtmd-cli para entrada multimodal.

## Casos de uso

- Asistente local sin restricciones en portatil: usar `llama-cli` con Q4_K_M o Q8_0 permite ejecutar un modelo multimodal en GPU de 12 GB, con contexto de 32K, ideal para prototipos personales.
- Investigacion sobre seguridad y abliteration: evaluar el impacto de eliminar los rechazos en benchmarks de seguridad (HarmBench, XSTest) frente al modelo original, comparando tasas de rechazo y KL-divergence.
- Analisis de imagen y video en entornos sin censura: procesar capturas, diagramas o fotogramas con llama-mtmd-cli, sin las restricciones del modelo original.
- Generacion de codigo en pipelines de CI/CD: con function calling nativo y thinking mode configurable, se puede integrar en flujos de revision y generacion de parches que requieran menor tasa de rechazo.
- Atencion al cliente en coreano e ingles: el modelo base acepta 140 idiomas y este repo declara en y ko; util para prototipos de chat multi-turno en local.
- Transcripcion y analisis de audio (E4B): al soportar audio nativo, se puede usar en tareas de descripcion de clips o subtitulado asistido.
- Experimentos de agentes autonomos: combinar el modelo con herramientas via function calling para pruebas de razonamiento multi-paso, con la ventaja de ejecucion en hardware de consumo.

## Benchmarks y rendimiento

Medidos sobre el modelo BF16, no sobre los archivos GGUF del repo (thinking desactivado):

| | MMLU | GSM8K | ARC-Challenge | HellaSwag | IFEval |
|---|---:|---:|---:|---:|---:|
| Original | 62,35% | 87,11% | 66,04% | 68,39% | 85,95% |
| Uncensored | 60,03% | 87,57% | 65,78% | 68,17% | 85,03% |

Acuerdo con BF16 abliterado (llama-perplexity, WikiText-2 / Chat / Held-out, 40-80x512):

| Cuantizacion | Tamano | Wiki KL / top-1 | Chat KL / top-1 | Held KL / top-1 |
|---|---:|---|---|---|
| Q8_0 | 8,031 GB | 0,004700 / 97,34% | 0,002163 / 98,39% | 0,003994 / 97,72% |
| Q6_K | 7,073 GB | 0,005536 / 97,14% | 0,002391 / 98,25% | 0,004573 / 97,68% |
| Q5_K_M | 5,482 GB | 0,011909 / 95,49% | 0,006334 / 97,28% | 0,011804 / 96,22% |
| Q4_K_M | 4,977 GB | 0,022203 / 93,94% | 0,012398 / 96,11% | 0,020129 / 95,06% |
| IQ4_XS | 4,715 GB | 0,027505 / 93,55% | 0,015738 / 96,03% | 0,027765 / 94,46% |
| Q3_K_M | 4,058 GB | 0,064161 / 89,71% | 0,036285 / 93,72% | 0,061171 / 91,35% |
| Q2_K | 3,643 GB | 0,118654 / 86,46% | 0,067184 / 91,78% | 0,114500 / 89,00% |
| IQ2_M | 3,545 GB | 0,145441 / 85,35% | 0,083852 / 90,52% | 0,135540 / 87,75% |

Segun el autor, la abliteration reduce el rechazo de HarmBench-200 del 93,0% al 0,0%, el thinking refusal del 100,0% al 0,0% (30/30) y mantiene XSTest-50 en 0,0% y Alpaca-200 en 1,0% de rechazo seguro.

## Requisitos de hardware

- Q8_0 (8,031 GB) cabe en una GPU de 12 GB con contexto de 32K.
- Q4_K_M (4,977 GB) y IQ4_XS (4,715 GB) son aptos para GPU de consumo de 8-10 GB (RTX 3060 Ti, 4060 Ti, 4070, etc.).
- Q2_K (3,643 GB) e IQ2_M (3,545 GB) estan destinados a equipos con memoria muy limitada; el autor advierte de perdidas de calidad apreciables (top-1 por debajo del 90% en IQ2_M).
- Despliegue via `llama-cli` y `llama-mtmd-cli` (llama.cpp); no se documentan soportes para vLLM, TGI, Ollama ni LM Studio en la informacion disponible.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hletrd/gemma-4-E4B-it-Uncensored-GGUF (Q4_K_M) | 7,52 B | 128K (32K documentado en Q8_0 con 12 GB) | 60,03% (BF16) | Apache 2.0 | Hugging Face (GGUF) |
| google/gemma-4-E4B-it (original) | 7,52 B | 128K | 62,35% (BF16) | Apache 2.0 | Hugging Face |
| Gemma 4 12B | no disponible en la info | 256K | no disponible | Apache 2.0 | Hugging Face (familia Gemma 4) |
| Gemma 4 26B A4B (MoE) | no disponible | 256K | no disponible | Apache 2.0 | Hugging Face (familia Gemma 4) |

La comparativa directa con otros modelos de la misma categoria (7-8B multimodales sin censura) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La abliteration degrada ligeramente el rendimiento: MMLU baja 2,32 puntos (62,35 a 60,03) e IFEval 0,92 puntos; ARC-Challenge y HellaSwag practicamente estables.
- El comportamiento sin rechazo puede producir salidas inapropiadas o peligrosas en produccion; no es adecuado para sistemas donde se requiera moderacion.
- Riesgo de alucinacion no cuantificado en la informacion disponible, pero inherente a modelos de este tamano.
- Idiomas locales no confirmados mas alla de en y ko; aunque el base declara mas de 140 idiomas, el ajuste puede no preservarlos todos.
- Las cuantizaciones por debajo de 4,5 bpw (marcadas con asterisco) estan destinadas a entornos limitados y pierden calidad notable (top-1 inferior al 92% en Q2_K/IQ2_M).
- Requiere una matriz de importancia (imatrix) para cuantizaciones calibradas; sin ella el comportamiento puede variar.
- La licencia Apache 2.0 se aplica al modelo modificado por hletrd; revisar el NOTICE del repo.
- No hay informacion sobre sesgos especificos, pero el modelo es un fine-tune de Gemma 4 y hereda los posibles sesgos del base.

## Enlaces

- Modelo GGUF: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored-GGUF
- Modelo BF16 abliterado: https://huggingface.co/hletrd/gemma-4-E4B-it-Uncensored
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Informe tecnico Gemma 4: https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- Documentacion de Google: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Repositorio GitHub: https://github.com/google-gemma
- Pagina de Deep Mind Gemma: https://deepmind.google/models/gemma/

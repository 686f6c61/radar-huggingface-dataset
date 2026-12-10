# Grawnch/Inkling-2-Mini-Weave

## Resumen

Inkling-2-Mini-Weave es una compilación optimizada y cuantizada del modelo multimodal `thinkingmachines/Inkling-2-Mini`, publicada por el usuario Grawnch. No se trata de un modelo entrenado desde cero, sino de un checkpoint adaptado para ejecutarse mediante el runtime propietario Weave Universal Runtime (`wv_runtime`), con kernels SASS precompilados para arquitecturas NVIDIA Blackwell (`sm_120` y `sm_120a`). El objetivo es habilitar inferencia multimodal (imagen + texto a texto) en GPUs de consumo con 16 GB de VRAM e incluso con streaming CPU-GPU en configuraciones de 8 GB.

El modelo emplea una arquitectura de mezcla de expertos (MoE) con decodificación especulativa integrada y una torre de visión en BF16. Según la model card, el checkpoint ocupa 10,12 GB en disco y permite ejecutar contextos de hasta 1.048.576 tokens, aunque el rendimiento práctico se documenta principalmente entre 32K y 128K. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia radica en que demuestra una vía para desplegar modelos multimodales con contexto muy largo en hardware asequible (RTX 5060 Ti de 16 GB), con métricas de rendimiento verificadas y paridad bit a bit entre modos de ejecución en VRAM completa y con streaming. No obstante, depende de un runtime específico y de kernels cerrados para Blackwell, lo que limita su portabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con torre de visión BF16 y decodificación especulativa (MTP) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se detalla el número de expertos activos) |
| Longitud de contexto | Hasta 1.048.576 tokens (`model_max_length`); rendimiento verificado entre 32K y 128K; opción `max-seq` configurable (por ejemplo, 8192) |
| Tipos de cuantizacion | Pesos cuantizados propietarios del runtime Weave; KV cache en `bf16` y `q8_global`; visión en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (shards: `embed_head_global.safetensors`, `layers_00_05.safetensors`, `layers_06_11.safetensors`, `layers_12_17.safetensors`, `layers_18_23.safetensors`, `mtp_wv63.safetensors`, `vision_bf16.safetensors`) |

## Arquitectura y entrenamiento

El modelo base es `thinkingmachines/Inkling-2-Mini`, una arquitectura MoE multimodal. La versión Weave no documenta el proceso de entrenamiento original (número de tokens, composición del dataset, si hubo RLHF o DPO); la model card se centra en el proceso de cuantización y en el runtime de inferencia. Se sabe que incorpora una torre de visión en BF16 (`vision_bf16.safetensors`, 636,5 MB) y un módulo de decodificación especulativa denominado `mtp_wv63.safetensors` (multi-token prediction).

La innovación técnica principal es el runtime Weave, que incluye kernels SASS precompilados para `sm_120`/`sm_120a` (Blackwell), decodificación especulativa con tasas de aceptación (`tau`) medias de 3,683 a 3,803, y un mecanismo de streaming por capas para ejecutar el modelo con un presupuesto de VRAM de 6,80 GiB. La cuantización aplicada mantiene una divergencia KL de 0,068819 respecto al profesor FP y una perplejidad de 5,39794 frente a 5,30031 del profesor en el conjunto de validación. El modelo soporta atención con escalado logarítmico (`n_floor=8192, alpha=0.1`) para contextos de hasta 1M tokens.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento matemático y generación de código (verificado en benchmarks de decodificación especulativa).
- Comprensión de imágenes: pipeline `image-text-to-text` con torre de visión BF16.
- Decodificación especulativa integrada, con aceleración notable en código, matemáticas, JSON y prosa.
- Servidor local compatible con APIs de OpenAI y Anthropic (endpoints de chat, SSE, `image_url`, `image`, `input_image`).
- Soporte de contexto muy largo (hasta 1M tokens) con recuperación verificada de agujas en posiciones 10%, 50% y 90%.
- Ejecución en dos modos: VRAM completa (16 GB) y streaming por capas (8 GB).
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Asistente conversacional local con contexto largo: el modelo puede mantener conversaciones multi-turno con ventanas de 32K a 128K tokens en una RTX 5060 Ti de 16 GB, con un throughput de 101,85 tok/s a 128K, adecuado para chat con historial extenso o documentos largos adjuntos.
- Análisis de documentos e imágenes: al ser multimodal, permite extraer información de capturas, diagramas o páginas escaneadas junto con texto, usando la torre de visión BF16 sin pérdida de precisión respecto a la ejecución en VRAM completa.
- Generación de código en local: la decodificación especulativa alcanza 646,90 tok/s en continuación de código de 512 tokens y 550,11 tok/s en 2048 tokens, lo que lo hace viable para autocompletado en editores o pipelines de CI/CD que requieran privacidad.
- Procesamiento de JSON estructurado: con 287,52 tok/s en modo especulativo para JSON, es adecuado para extracción de datos, generación de respuestas de API y transformación de documentos a formatos estructurados.
- Recuperación en corpus masivos (needle-in-a-haystack): con 1M tokens de contexto y recuperación 3/3 en pruebas, sirve para búsqueda semántica sobre logs, expedientes o bases documentales extensas sin fragmentación.
- Despliegue en servidor local compatible con OpenAI/Anthropic: el servidor `qfn-inkling2-serve` permite integrar el modelo en aplicaciones existentes que ya usan esas APIs, con soporte de streaming SSE y cuatro flujos concurrentes en 2,89 s.
- Inferencia en hardware de gama media con 8 GB: el modo `8gb_tiered` con 6,55 GiB de pico permite ejecutar el modelo en GPUs más modestas, a 123,05 tok/s en modo especulativo, para prototipado o entornos con VRAM limitada.

## Benchmarks y rendimiento

Rendimiento medido en NVIDIA RTX PRO 6000 Blackwell (`sm_120a`, runtime v1.5.1):

| Metrica | Contexto / Lote | Resultado |
|---|---|---|
| Decodificación simple `M=1` | `B=1` | 205,17 tok/s |
| Decodificación especulativa (código) | `B=1` | 275,18 tok/s |
| Decodificación especulativa (matemáticas) | `B=1` | 340,03 tok/s |
| Decodificación especulativa (JSON) | `B=1` | 287,52 tok/s |
| Decodificación especulativa (prosa) | `B=1` | 294,81 tok/s |
| Decodificación especulativa (continuación código 512) | `B=1` | 646,90 tok/s |
| Decodificación especulativa (continuación código 2048) | `B=1` | 550,11 tok/s |
| Decodificación por lotes | `B=4` / `B=8` / `B=16` (2K ctx) | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill | 512 tokens | 8268,2 tok/s (61,92 ms) |
| Prefill | 2048 tokens | 11868,3 tok/s (172,56 ms) |
| Prefill | 8192 tokens | 12411,1 tok/s (660,06 ms) |
| Prefill | 32768 tokens | 11304,3 tok/s (2898,73 ms) |

Calidad de cuantización (validación ciega, 16.376 tokens no vistos):

| Metrica | Profesor FP | Cuantizado |
|---|---|---|
| KLD vs profesor | — | 0,068819 (92,422% acuerdo Top-1) |
| Perplejidad `All_Val` | 5,30031 | 5,39794 |
| Perplejidad C4 | 10,98 | 11,52 |
| Perplejidad Math | 4,69 | 4,89 |
| Perplejidad Code | 2,116 | 2,123 |
| Perplejidad Chat | 7,24 | 7,10 |

Rendimiento en otras GPUs:

| GPU | Modo | Resultado |
|---|---|---|
| RTX 5060 Ti 16 GB | `all_vram`, `max_seq=131072` | 101,85 tok/s (13,65 GiB pico) |
| RTX PRO 6000 Blackwell | `all_vram`, `B=1` greedy | 145,96 tok/s |
| RTX PRO 6000 Blackwell | `all_vram`, especulativo `B=1` | 232,91 tok/s (media 3 prompts) / 264,78 tok/s muestreado |
| RTX PRO 6000 Blackwell | `B=32` batching continuo | 1603,3 tok/s |
| Modo 8 GB (`8gb_tiered`) | Pico 6,55 GiB | 123,05 tok/s especulativo |

Recuperación en contexto de 1M tokens (A100-SXM4-80GB):

| Modo KV | Recall | VRAM | Prefill 1M | Decode (MTP-8) | `tau` media |
|---|---|---|---|---|---|
| `bf16` | 3/3 | 48,41 GiB | 994,20 s (1054,7 tok/s) | 14,89 tok/s | 3,803 |
| `q8_global` | 3/3 | 30,97 GiB | 1008,15 s (1040,1 tok/s) | 13,20 tok/s | 3,683 |

## Requisitos de hardware

- VRAM estimada: 16 GB para modo `all_vram` (pico de 13,65 GiB en RTX 5060 Ti con contexto de 128K); 8 GB para modo `8gb_tiered` (pico de 6,55 GiB); 48,41 GiB en `bf16` o 30,97 GiB en `q8_global` para contexto de 1M tokens.
- GPUs recomendadas: NVIDIA RTX PRO 6000 Blackwell (máximo rendimiento), RTX 5060 Ti 16 GB (consumo), A100-SXM4-80GB (contexto de 1M).
- Cabe en GPU de consumo: sí, en RTX 5060 Ti 16 GB y en GPUs de 8 GB mediante streaming por capas.
- Opciones de despliegue: exclusivamente mediante Weave Universal Runtime (`wv_runtime` v1.5.11+, `qfn_inkling2_sm120==1.3.0`), con servidor local compatible con OpenAI/Anthropic. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 8268,2 a 12411,1 tok/s según longitud; decodificación de 101,85 a 205,17 tok/s en `B=1`; hasta 1603,3 tok/s en `B=32` con batching continuo.
- Requisitos de software: Python 3.13 (`cp313`), CUDA 13.0, PyTorch, ruedas SASS precompiladas para `win_amd64` y `linux_x86_64`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Weave | no disponible (MoE) | 1.048.576 tokens | 101,85–205,17 tok/s en `B=1`; 1603,3 tok/s en `B=32` | Apache 2.0 | Hugging Face + runtime Weave |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Otros modelos multimodales MoE de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes sobre modelos comparables de la misma categoría en la información proporcionada. La comparación más directa es con el modelo base, del que no se detallan parámetros ni benchmarks en esta ficha.

## Limitaciones y advertencias

- Dependencia total del runtime Weave: no es ejecutable con vLLM, llama.cpp, Ollama ni TGI; requiere `wv_runtime` y kernels SASS específicos para Blackwell (`sm_120`/`sm_120a`), lo que limita su uso a esas GPUs o a las arquitecturas cubiertas por el runtime (`sm_80`–`sm_120a`).
- Los kernels están precompilados y son SASS-only, lo que reduce la portabilidad y la capacidad de inspección del código de bajo nivel.
- La cuantización introduce una degradación medible: KLD de 0,068819 y perplejidad de 5,39794 frente a 5,30031 del profesor, con mayor impacto en C4 (10,98 → 11,52).
- El contexto de 1M tokens requiere 30,97 GiB (q8_global) o 48,41 GiB (bf16) de VRAM y un prefill de aproximadamente 1000 s en A100, con decodificación de solo 13–15 tok/s.
- No se documentan sesgos conocidos, idiomas soportados ni comportamiento de alucinación; se desconoce la composición del dataset de entrenamiento original.
- El rendimiento en GPUs no Blackwell no está verificado en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el runtime y las ruedas precompiladas tienen su propio repositorio (`Grawnch/wv-runtime-binaries`) cuyos términos no se detallan.
- El modelo tiene 270 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Grawnch/Inkling-2-Mini-Weave
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime Weave: https://huggingface.co/Grawnch/wv-runtime-binaries
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.

# Grawnch/Inkling-2-Mini-WV-SM120-Staging

## Resumen

Inkling-2-Mini-WV-SM120-Staging es un checkpoint derivado de `thinkingmachines/Inkling-2-Mini`, publicado por el usuario Grawnch. No se trata de un modelo entrenado desde cero, sino de una compilación optimizada del modelo base orientada a la inferencia nativa en GPUs Blackwell (`sm_120` / `sm_120a`) mediante el runtime propietario Weave Universal Runtime (`wv_universal_runtime`). El repositorio empaqueta los pesos cuantizados (10,12 GB en shards safetensors), un encoder de visión en BF16 y wheels SASS precompiladas para Python 3.13 en Linux y Windows.

El modelo base es multimodal (`image + text -> text`) con arquitectura MoE y una longitud de contexto declarada de 1.048.576 tokens, con atención de escalado logarítmico (`n_floor=8192`, `alpha=0.1`). La compilación de Grawnch añade decodificación especulativa con módulo MTP (`mtp_wv63.safetensors`), soporte de KV cache global en `bf16` o `q8_global`, y un servidor local compatible con las APIs de OpenAI y Anthropic.

Su relevancia radica en la ingeniería de despliegue: demuestra ejecución completa en VRAM de 16 GB con contexto de 32K a 128K, y un modo "tiered" que cabe en 8 GB con streaming de capas desde CPU, manteniendo paridad bit a bit (0.0 de `max_abs_diff`) entre ambos modos. Está pensado para desarrolladores que quieran servir un modelo multimodal MoE de gran contexto en hardware consumer Blackwell sin recurrir a frameworks genéricos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con módulo MTP para decodificación especulativa |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (el modelo base es MoE, pero no se publica el reparto) |
| Longitud de contexto | 1.048.576 tokens (`model_max_length`); modos prácticos de 32K–128K en 16 GB |
| Tipos de cuantización | Pesos cuantizados propietarios del runtime Weave; KV cache en `bf16` o `q8_global`; visión en BF16 nativo |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (shards `embed_head_global`, `layers_00_05` a `layers_18_23`, `mtp_wv63`, `vision_bf16`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal que procesa imágenes y texto para generar texto. La compilación de Grawnch no aporta información sobre el entrenamiento original (número de tokens, composición del dataset, etapas de RLHF o DPO); la model card se centra exclusivamente en el proceso de cuantización y en el runtime de inferencia. Los pesos se distribuyen en shards por bloques de capas (0–5, 6–11, 12–17, 18–23) más un shard de embedding/cabeza global y un encoder de visión en BF16 de 636,5 MB.

La innovación técnica principal es el motor Weave: kernels SASS precompilados para `sm_120` y `sm_120a`, decodificación especulativa integrada con MTP, atención con escalado logarítmico para contexto extremo y un esquema de tiering que permite ejecutar el modelo con un presupuesto de VRAM estricto (≤ 6,80 GiB en modo 8 GB) mediante streaming de capas desde CPU y streaming de la torre de visión en fragmentos de menos de 60 MiB. La cuantización se valida contra el profesor FP de referencia con una divergencia KL de 0,068819 y un 92,422 % de coincidencia top-1 sobre 16.376 tokens de validación retenidos.

## Capacidades

- Generación de texto conversacional multi-turno con contexto muy largo (hasta 1M tokens declarados).
- Comprensión de imágenes combinada con texto (`image + text -> text`) mediante encoder de visión BF16.
- Razonamiento y matemáticas: los benchmarks internos reportan perplejidad separada para dominios de matemáticas y código.
- Generación de código, con soporte de continuación de código (`code_cont_512`, `code_cont_2048` en las pruebas de throughput).
- Salida estructurada JSON, verificada en las pruebas del servidor HTTP.
- Decodificación especulativa con MTP para acelerar la generación.
- Servidor local compatible con las APIs de OpenAI y Anthropic (incluye `image_url`, `image` de Anthropic y `input_image` de Responses).
- Soporte de batching continuo (hasta B=32 en las mediciones).
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente conversacional de contexto largo: con 1M tokens de ventana y atención log-scaling, puede mantener hilos de conversación con documentación extensa adjunta sin truncar, algo verificado con pruebas needle-in-a-haystack a 10 %, 50 % y 90 % de profundidad.
- Análisis de documentos con imágenes: al aceptar pares imagen-texto, sirve para extraer información de capturas, diagramas o páginas escaneadas combinadas con instrucciones textuales, con la torre de visión ejecutable incluso en modo 8 GB.
- Servidor local de inferencia para desarrollo: el runtime expone una API compatible con OpenAI y Anthropic, lo que permite sustituir endpoints en prototipos sin reescribir el cliente.
- Generación de código en estación de trabajo: el modo especulativo alcanza 646,90 tok/s en continuación de código de 512 tokens sobre RTX PRO 6000, adecuado para autocompletado y refactorización interactiva.
- Despliegue en hardware consumer Blackwell: con una RTX 5060 Ti de 16 GB se obtienen 101,85 tok/s a 128K de contexto asignado, lo que hace viable un asistente personal multimodal en una sola GPU de gama media.
- Procesamiento batch de evaluaciones: el batching continuo (1.603,3 tok/s a B=32) permite ejecutar conjuntos de evaluación o generación masiva de respuestas sobre muchos prompts en una sola máquina.
- Recuperación sobre corpus enormes: el modo `q8_global` reduce el KV a 30,97 GiB para 1M de contexto, lo que permite hacer recall sobre repositorios documentales completos en GPUs de 32 GB.

## Benchmarks y rendimiento

Calidad (validación retenida de 16.376 tokens):

| Métrica | Profesor / referencia | Cuantizado |
|---|---|---|
| Perplejidad `All_Val` | 5,30031 | 5,39794 |
| Perplejidad C4 | 10,98 | 11,52 |
| Perplejidad Math | 4,69 | 4,89 |
| Perplejidad Code | 2,116 | 2,123 |
| Perplejidad Chat | 7,24 | 7,10 |
| KLD vs profesor | — | 0,068819 (92,422 % top-1) |

Throughput verificado (RTX PRO 6000 Blackwell, `sm_120a`, runtime v1.5.1):

| Métrica | Contexto / batch | Resultado |
|---|---|---|
| Decode simple M=1 | B=1 | 205,17 tok/s |
| Decode especulativo | B=1 | 275,18 (código) – 340,03 (matemáticas) tok/s |
| Decode batcheado | B=4 / B=8 / B=16 | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill S=512 | 512 tokens | 8268,2 tok/s (61,92 ms) |
| Prefill S=2048 | 2.048 tokens | 11868,3 tok/s (172,56 ms) |
| Prefill S=8192 | 8.192 tokens | 12411,1 tok/s (660,06 ms) |
| Prefill S=32768 | 32.768 tokens | 11304,3 tok/s (2898,73 ms) |

Otras mediciones: RTX 5060 Ti 16 GB a 128K asignado, 101,85 tok/s con 13,65 GiB de VRAM pico; modo 8 GB con 6,55 GiB pico y 123,05 tok/s especulativo; servidor HTTP a 273,8 tok/s en JSON especulativo. Prueba needle-in-a-haystack a 1M tokens en A100-80GB: 3/3 aciertos tanto en KV `bf16` (48,41 GiB, 14,89 tok/s decode) como en `q8_global` (30,97 GiB, 13,20 tok/s decode).

## Requisitos de hardware

- VRAM mínima: 8 GB en modo tiered (`8gb_tiered`, pico medido de 6,55 GiB con streaming de capas).
- VRAM recomendada: 16 GB para ejecución completa en VRAM con contexto de 32K–128K (pico de 13,65 GiB en RTX 5060 Ti).
- Contexto de 1M tokens: 30,97 GiB con KV `q8_global` (cabe en GPUs de 32 GB) o 48,41 GiB con KV `bf16` (requiere A100-80GB o similar).
- GPUs verificadas: RTX 5060 Ti 16 GB, RTX PRO 6000 Blackwell, A100-SXM4-80GB.
- GPUs soportadas por el runtime: arquitecturas `sm_80` a `sm_120a`.
- Requisito de plataforma: Python 3.13 (`cp313`), CUDA 13.0, wheels SASS precompiladas para Linux x86_64 y Windows amd64.
- Despliegue: exclusivamente mediante `wv_runtime` (instalador `wv_runtime_installer-1.5.2`); no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia de prefill: 61,92 ms para 512 tokens y 2.898,73 ms para 32K tokens en RTX PRO 6000.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini-WV-SM120-Staging | no disponible (MoE) | 1.048.576 | apache-2.0 | Hugging Face, runtime Weave |
| thinkingmachines/Inkling-2-Mini (base) | no disponible (MoE) | 1.048.576 | apache-2.0 | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos multimodales de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- El repositorio se etiqueta como "Staging", lo que sugiere que no es una versión estable de producción.
- Dependencia total del runtime propietario Weave: no hay pesos GGUF ni integración con frameworks estándar de inferencia, lo que limita la portabilidad.
- Requiere GPUs NVIDIA con arquitectura entre `sm_80` y `sm_120a` y CUDA 13.0; no funciona en hardware AMD, Apple Silicon ni GPUs anteriores a Ampere.
- El estado "Staging" y la ausencia de likes y de documentación sobre el entrenamiento original dificultan evaluar sesgos y calidad fuera de los benchmarks internos del autor.
- Riesgo de alucinación inherente al modelo base; no se publican evaluaciones de veracidad ni de sesgo.
- Idiomas soportados no declarados: no se puede garantizar un rendimiento adecuado en castellano sin pruebas propias.
- Las cifras de throughput y calidad proceden de la model card del autor y no han sido verificadas de forma independiente.
- El contexto de 1M tokens exige entre 31 y 48 GiB de VRAM solo para KV cache, fuera del alcance de GPUs consumer.
- La licencia apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `thinkingmachines/Inkling-2-Mini` por si impusieran restricciones adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Inkling-2-Mini-WV-SM120-Staging
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime universal (wheels): https://huggingface.co/Grawnch/wv-runtime-binaries

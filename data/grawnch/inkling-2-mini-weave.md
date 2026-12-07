# Grawnch/Inkling-2-Mini-Weave

## Resumen

Inkling-2-Mini-Weave es un motor de inferencia empaquetado como repositorio de Hugging Face que distribuye los pesos cuantizados del modelo multimodal `thinkingmachines/Inkling-2-Mini` junto con un runtime CUDA nativo para GPUs Blackwell (`sm_120`/`sm_120a`). Lo desarrolla el usuario Grawnch y combina tres piezas: los pesos en safetensors (unos 10,12 GB en disco, con torre de visión en BF16 de 636,5 MB), un motor de ejecución (`qfn_inkling2_sm120==1.3.0`) con decodificación especulativa integrada y un servidor local compatible con las APIs de OpenAI y Anthropic. No es un modelo nuevo, sino una distribución optimizada del modelo base de Thinking Machines.

El problema que resuelve es el despliegue eficiente de un modelo MoE multimodal en hardware de consumo: permite ejecución completa en VRAM en tarjetas de 16 GB con contexto de 32K a 128K, y un modo con streaming CPU-GPU por capas que cabe en un presupuesto de 6,80 GiB (tier de 8 GB). El modelo base admite hasta 1.048.576 tokens de contexto según su `config.json`, y esta distribución incluye decodificación especulativa con MTP (multi-token prediction) que eleva el throughput de forma notable.

Es relevante ahora porque demuestra un patrón de empaquetado poco habitual: pesos cuantizados, kernels SASS precompilados para Python 3.13 y servidor compatible con OpenAI/Anthropic en un único repositorio, con paridad bit a bit entre los modos de 16 GB y 8 GB. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text), pesos cuantizados vía modelopt; runtime propietario `inkling2_loop` |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base es MoE, pero no se publica el recuento) |
| Longitud de contexto | 1.048.576 tokens según `config.json`; modos verificados de 32K a 128K en 16 GB y hasta 128K en modo 8 GB |
| Tipos de cuantizacion | Pesos pre-cuantizados en el repo (9,43 GiB / 10,12 GB en disco); torre de visión en BF16; KV cache en `bf16` o `q8_global` |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (shards `embed_head_global`, `layers_00_05` a `layers_18_23`, `mtp_wv63`, `vision_bf16`) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE multimodal que procesa imagen y texto y genera texto. Esta distribución no reentrena: cuantiza los pesos del modelo original (etiqueta `modelopt`, `base_model:quantized`) y los reparte en seis shards de safetensors más un checkpoint MTP independiente (`mtp_wv63.safetensors`) que alimenta la decodificación especulativa. La torre de visión se mantiene en BF16 sin cuantizar en un fichero separado de 636,5 MB, con paridad de 0 ULP entre ejecución residente en GPU y streaming por capas.

La innovación técnica central es el runtime: kernels SASS precompilados solo para Blackwell (`sm_120` y `sm_120a`), decodificación especulativa con MTP de hasta 8 tokens, atención con log-scaling (`n_floor=8192`, `alpha=0.1`) para sostener el contexto de 1M tokens, y un esquema de tiering que transmite capas desde CPU a GPU con un presupuesto estricto de 6,80 GiB. La validación de calidad reportada sobre 16.376 tokens ocultos da una divergencia KL de 0,068819 frente al profesor FP (92,422% de acuerdo top-1) y perplejidad de 5,39794 frente a 5,30031 del profesor. No se documentan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno, con plantilla de chat propia (`chat_template.jinja`).
- Procesamiento multimodal imagen-texto: entrada de imágenes vía `image_url` (OpenAI), bloque `image` (Anthropic) e `input_image` (Responses API), con torre de visión BF16.
- Decodificación especulativa con MTP, con ganancias medidas especialmente en continuación de código (hasta 646,90 tok/s en `code_cont_512`).
- Servidor local compatible con las APIs de OpenAI y Anthropic, incluyendo streaming SSE concurrente.
- Recuperación en contexto largo: needle-in-a-haystack verificado con 3/3 aciertos a 1.048.576 tokens.
- Capacidades de código, matemáticas y JSON potenciadas por el modo especulativo, según los perfiles de throughput medidos.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional local con imágenes: el servidor compatible con OpenAI permite conectar un cliente existente sin cambios y enviar capturas o fotos junto al texto, con la torre de visión ejecutándose en BF16 y paridad exacta entre modos de memoria.
- Procesamiento de documentos largos en una sola pasada: con contexto verificado de hasta 1M tokens y recall 3/3 en needle-in-a-haystack, es adecuado para resumir o extraer datos de expedientes, contratos o logs extensos sin trocear.
- Generación de código en estación de trabajo: el perfil especulativo alcanza 646,90 tok/s en continuación de código de 512 tokens, lo que lo hace viable para autocompletado interactivo en un IDE sobre una RTX 5060 Ti de 16 GB.
- Despliegue en hardware de gama media: el modo `8gb_tiered` con pico de 6,55 GiB permite servir el modelo en GPUs de 8 GB con streaming de capas y visión en vivo, útil para prototipos y demos.
- Servicio HTTP multiusuario en un solo servidor: el batching continuo medido a B=32 rinde 1.603,3 tok/s en RTX PRO 6000, suficiente para un equipo pequeño con varias sesiones concurrentes (4 streams SSE en 2,89 s).
- Extracción estructurada y JSON: el modo especulativo de JSON rinde 287,52 tok/s y el servidor alcanza 273,8+ tok/s en chat JSON, adecuado para pipelines de parsing de documentos a esquemas.
- Investigación en cuantización y decodificación especulativa: el repositorio incluye el código Python legible del runtime (`engine.py`, `vision.py`, `serve.py`), lo que facilita reproducir los experimentos de paridad y throughput.

## Benchmarks y rendimiento

Throughput verificado en RTX PRO 6000 Blackwell (`sm_120a`, runtime v1.5.1):

| Metrica | Contexto / lote | Resultado |
|---|---|---|
| Decode simple M=1 | B=1 | 205,17 tok/s |
| Decode especulativo (code) | B=1 | 275,18 tok/s |
| Decode especulativo (math) | B=1 | 340,03 tok/s |
| Decode especulativo (json) | B=1 | 287,52 tok/s |
| Decode especulativo (prose) | B=1 | 294,81 tok/s |
| Decode especulativo (code_cont_512) | B=1 | 646,90 tok/s |
| Decode especulativo (code_cont_2048) | B=1 | 550,11 tok/s |
| Decode batcheado | B=4 / B=8 / B=16, 2K ctx | 682,9 / 1150,4 / 1143,3 tok/s |
| Prefill | S=512 | 8268,2 tok/s (61,92 ms) |
| Prefill | S=2048 | 11868,3 tok/s (172,56 ms) |
| Prefill | S=8192 | 12411,1 tok/s (660,06 ms) |
| Prefill | S=32768 | 11304,3 tok/s (2898,73 ms) |

Calidad y otros entornos:

| Metrica | Valor |
|---|---|
| KLD vs profesor FP (16.376 tokens ocultos) | 0,068819 (92,422% acuerdo top-1) |
| Perplejidad All_Val | 5,39794 (profesor 5,30031) |
| Perplejidad por dominio (C4 / Math / Code / Chat) | 11,52 / 4,89 / 2,123 / 7,10 |
| Paridad 16 GB vs 8 GB | 0,0 max_abs_diff en 408 tokens (100% match greedy) |
| RTX 5060 Ti 16 GB, 128K asignado | 101,85 tok/s, 13,65 GiB pico |
| Modo 8 GB, especulativo | 123,05 tok/s, 6,55 GiB pico |
| NIAH a 1M tokens (A100, KV bf16) | 3/3 recall, 48,41 GiB, prefill 994,20 s |
| NIAH a 1M tokens (A100, KV q8_global) | 3/3 recall, 30,97 GiB, prefill 1.008,15 s |

No se han publicado resultados de benchmarks académicos estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia completa: 13,65 GiB de pico en RTX 5060 Ti 16 GB con contexto de 128K; el modo tiered exige un presupuesto de 6,80 GiB y mide 6,55 GiB de pico.
- GPU recomendadas: RTX PRO 6000 Blackwell (máximo throughput medido), RTX 5060 Ti 16 GB (verificado), A100-SXM4-80GB para contexto de 1M (48,41 GiB con KV bf16 o 30,97 GiB con `q8_global`, que cabe en GPUs de 32 GB).
- Cabe en GPU de consumo: sí, en tarjetas Blackwell de 16 GB en modo completo y en GPUs de 8 GB con streaming de capas. Los kernels están compilados solo para `sm_120`/`sm_120a`; el wheel universal cubre `sm_80`–`sm_120a`.
- Opciones de despliegue: runtime propio `wv_universal_runtime` (wheel `wv_runtime_installer-1.5.2`, Python 3.13 `cp313`, Linux y Windows) y servidor `qfn-inkling2-serve`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 8.268 a 12.411 tok/s según longitud; decode de 101,85 tok/s (RTX 5060 Ti) a 205,17 tok/s (RTX PRO 6000) sin especulación; servidor HTTP con 4 streams SSE concurrentes en 2,89 s.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye datos de modelos alternativos de la misma categoría (MoE multimodal con contexto de 1M) con los que comparar parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Dependencia estricta de hardware: los kernels SASS están compilados solo para Blackwell (`sm_120`/`sm_120a`); el rendimiento en otras arquitecturas no está verificado y puede requerir el wheel universal con rendimiento inferior.
- Requiere Python 3.13 (`cp313`); no hay soporte documentado para otras versiones.
- El repositorio pesa 19,2 GB y las descargas son muy bajas (235), con 0 likes: es una distribución de autor individual, sin validación comunitaria amplia.
- La calidad se reporta frente al propio profesor FP del autor; no hay evaluación independiente con benchmarks académicos estándar.
- Los pesos están pre-cuantizados con modelopt; no se documentan los tipos de cuantización exactos ni los parámetros totales o activos, lo que dificulta estimar el comportamiento fuera de los perfiles medidos.
- Idiomas soportados no disponibles: no se puede garantizar calidad en castellano ni en otros idiomas distintos del inglés sin evaluación propia.
- Riesgo de alucinación inherente al modelo base; no se documentan evaluaciones de sesgo ni de seguridad.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base (`thinkingmachines/Inkling-2-Mini`) y del runtime, que se distribuye como wheel propietario en un repositorio aparte.
- El contexto de 1M tokens exige 30,97–48,41 GiB de VRAM solo para KV cache y prefill de unos 16 minutos en A100; no es viable en GPU de consumo a esa longitud.

## Enlaces

- Repositorio del modelo: https://huggingface.co/Grawnch/Inkling-2-Mini-Weave
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime universal (wheels): https://huggingface.co/Grawnch/wv-runtime-binaries

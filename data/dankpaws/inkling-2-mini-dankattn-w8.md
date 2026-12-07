# Dankpaws/Inkling-2-Mini-DankAttn-w8

## Resumen

Inkling-2-Mini-DankAttn-w8 es un empaquetado de pesos del modelo base `thinkingmachines/Inkling-2-Mini` (revision `b85c3cfa615fc413cc9af3379f491b963f3b586a`), publicado por el usuario Dankpaws para su motor de inferencia DankAttn sobre Apple Silicon con Metal 4. No es un modelo nuevo ni un fine-tune: es una reempaquetado de cuantizaciones (W8 propio combinado con NVFP4 y MXFP8 nativos del upstream) en el formato propietario `pack-*.bin`, que no carga en Transformers, MLX ni llama.cpp.

El modelo subyacente es un transformer MoE con núcleo "looped" de 26,4B parámetros: 24 capas físicas que se ejecutan en 3 pasadas para dar 48 capas lógicas, de las cuales 40 usan atención SWA-1024 y 8 son de atención global. Incluye dos drafters de decodificación especulativa empaquetados (DFlash2 de difusión por bloques y DSpark MTP), lo que lo hace relevante para quien quiera servir el modelo en Macs con memoria unificada de 32 GB o más con throughput competitivo.

La relevancia práctica está en su perfil de despliegue: ~20,1 GB de pesos mapeados y ~21,4 GB de estado GPU cableado con contexto de 32k, lo que permite ejecutar un MoE de 26,4B en un MacBook Pro de 32 GB. La licencia es Apache 2.0 y el repo ocupa 20,5 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con núcleo looped (24 capas físicas, 48 lógicas en 3 pasadas); 40 capas SWA-1024 + 8 capas de atención global |
| Parametros totales | 26,4B (modelo base) |
| Parametros activos | top-8 de 128 expertos por capa en las capas 0-19 (dato de activos totales no disponible) |
| Longitud de contexto | Hasta 128k (cap=128k con ~23,4 GB totales); 32k con ~21,4 GB |
| Tipos de cuantizacion | Expertos MoE capas 0-19 en NVFP4 nativo; capas 20-23 en MXFP8 nativo; proyecciones de atención y `lm_head` en W8 DankAttn; embeddings y proyecciones pequeñas en BF16; normas, routers y convs en f32; KV global en int8 simétrico por cabeza |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `pack-*.bin` propietario de DankAttn (no compatible con safetensors, GGUF, MLX ni Transformers) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26,4B parámetros y una innovación estructural denominada "looped core": 24 capas físicas se reutilizan en tres pasadas para producir 48 capas lógicas. La atención alterna entre 40 capas con ventana deslizante de 1024 tokens y 8 capas de atención global, un diseño que reduce el coste del KV cache en contextos largos. El router selecciona top-8 de 128 expertos en las capas 0-19, que en este empaquetado conservan su cuantización NVFP4 nativa sin re-cuantización (copia bit-exacta de `weight`, `weight_scale` y `weight_scale_2`); las capas 20-23 usan MXFP8 nativo con escalas E8M0.

No se dispone de información sobre el dataset de entrenamiento, número de tokens, composición ni si hubo RLHF o DPO. La innovación destacable de este empaquetado es la integración de dos drafters de decodificación especulativa: DFlash2, un drafter de difusión por bloques con 5 capas Qwen3 SWA-2048 en W6, convoluciones dinámicas agrupadas de 2 taps en f32 y un `select_head` de rango 256; y DSpark MTP, un drafter multi-token con proyecciones W8 y `mask_embed`/`markov_w1`/`w` en BF16. La verificación especulativa es bit-exacta (`0.000e+00`) frente a decodificación plana a cualquier temperatura, según el autor.

## Capacidades

- Generación de texto conversacional y de prosa (pipeline `text-generation`, tag `conversational`).
- Generación de código, con benchmarks del autor sobre prompts de código de 4k tokens.
- Razonamiento multi-paso y agentes, implícito en el tag `speculative-decoding` y en el soporte de drafters encadenados.
- Decodificación especulativa con dos drafters seleccionables en tiempo de ejecución (`INK_DRAFTER=dflash2|dspark|none`).
- Procesamiento por lotes multi-lane (hasta 8 streams concurrentes con Split-KV y prefijos compartidos).
- Caché de prefijos en SSD con restauración bit-exacta (12,8 ms para 1,5k tokens, 20,9 ms para 8k).
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.
- Visión, audio o modo thinking: no disponible.

## Casos de uso

- Asistente de código en local sobre Mac: el modelo genera código a 62,9 tok/s en modo greedy en un MacBook Pro base M5 de 32 GB, suficiente para autocompletado interactivo y revisión de parches sin salir del portátil.
- Servidor OpenAI-compatible en estación de trabajo Apple: `dankattn run inkling2` expone una API compatible con OpenAI en el puerto 8342, lo que permite integrarlo en herramientas que ya hablan ese protocolo sin adaptadores.
- Procesamiento de documentos largos: con contexto de 128k y 8 capas de atención global, puede resumir o extraer información de contratos, informes o transcripciones extensas manteniendo coherencia entre secciones.
- Generación de prosa y documentación técnica: el drafter DFlash2 alcanza 145,7 tok/s en prosa con contexto de 131k en un M5 Ultra, lo que lo hace viable para redacción asistida de documentación en lote.
- Relleno paralelo de secciones: la función `:4x-fast`/`:8x-fast` con SSE permite generar varias secciones de un documento simultáneamente (319-343 tok/s efectivos visibles), útil para plantillas y scaffolding.
- Atención al cliente multi-turno: la ventana de 128k y el KV cache int8 permiten mantener conversaciones largas con historial extenso sin degradar el rendimiento en un Mac de 64-96 GB.
- Evaluación e investigación de decodificación especulativa: al incluir dos drafters conmutables y verificación bit-exacta, sirve como banco de pruebas para comparar estrategias de spec decoding sobre hardware Apple.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (versión `v2026.11.26`, DFlash2 frente a DSpark, verificación bit-exacta):

| Workload | DSpark (previo) | DFlash2 (nuevo) | Delta |
|---|---|---|---|
| Prefill 2k / 8k / 32k / 64k (M5 Ultra, MP=512) | — | 4.582 / 4.292 / 3.396 / 2.646 tok/s GPU | — |
| Single-stream código (131k cap, M5 Ultra) | 146,0 tok/s | 154,5 tok/s | +5,9% |
| Single-stream prosa (131k cap, M5 Ultra) | 117,5 tok/s | 145,7 tok/s | +24,0% |
| Concurrente 4x / 8x (M5 Ultra) | 265,8 / 368,5 tok/s | 295,0 / 379,6 tok/s | +11,0% / +3,0% |
| CLI 4k código greedy (M5 Ultra) | 279,7 tok/s | 314,8 tok/s | +12,5% |
| CLI 4k doc greedy (M5 Ultra) | 162,7 tok/s | 183,7 tok/s | +12,9% |
| Decode plano M=1 ctx=512 / 8k (M5 Pro 32 GB) | — | 25,3 / 24,0 tok/s wall | — |
| Prefill 2.048 / 8.192 tok (M5 Pro 32 GB) | — | 730 / 719 tok/s GPU | — |
| Single-stream greedy código (M5 Pro 32 GB) | 50,7 tok/s | 62,9 tok/s | +24,1% |
| Single-stream T=1.0, min_p=0.02 (M5 Pro 32 GB) | 58,3 tok/s | 69,0 tok/s | +18,4% |

Calidad frente a referencia: MMLU 86,23% (SGLang BF16-KV: 85,96%; llama.cpp IQ4_NL: 84,04%), KL 0,00042 frente a proyecciones densas BF16 y 100% de acuerdo top-1. No se han publicado resultados de benchmarks estándar adicionales (HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- Apple Silicon con Metal 4 y `MetalPerformancePrimitives`; probado en M5 Ultra 96 GB y MacBook Pro base M5 de 32 GB.
- Memoria unificada: ~20,1 GB de pesos mapeados (con DFlash2) o ~19,9 GB (con DSpark), más ~1,30 GB de estado GPU cableado a 32k de contexto (~21,4 GB totales) o ~3,3 GB a 128k (~23,4 GB totales).
- Configuración multi-lane: ~13,5 GB de estado GPU para 8 lanes (128k principal + 7 lanes laterales de 16k con Split-KV) en Macs de 64-96 GB o más.
- Almacenamiento: ~19,5 GB en SSD local (`pack-00.bin` 8,0 GB, `pack-01.bin` 8,0 GB, `pack-02.bin` 2,4 GB, `pack-df2-00.bin` 543 MiB, `pack-mtp-00.bin` 365 MiB).
- No compatible con GPU NVIDIA ni con consumer GPU x86; requiere el motor DankAttn (v2026.11.26+), no vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 24-69 tok/s en MacBook Pro M5 32 GB según carga; 154-380 tok/s en M5 Ultra 96 GB según configuración.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / motor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-DankAttn-w8 | 26,4B MoE (top-8 de 128) | 32k-128k | `pack-*.bin` / DankAttn (Apple Silicon) | Apache 2.0 | Hugging Face, 64 descargas |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B MoE | no disponible | safetensors / Transformers, SGLang | Apache 2.0 | Hugging Face |
| incoai/Inkling-2-Mini-DFlash2 | drafter (5 capas Qwen3 SWA-2048) | no disponible | safetensors | no disponible | Hugging Face |
| llama.cpp IQ4_NL (misma base, según el autor) | 26,4B MoE cuantizado | no disponible | GGUF / llama.cpp | Apache 2.0 | no disponible |

La comparativa de rendimiento solo está disponible frente a SGLang BF16-KV (MMLU 85,96% vs. 86,23%) y llama.cpp IQ4_NL (84,04%), ambos inferiores en calidad según el autor. No se dispone de comparación con otros modelos de tamaño similar.

## Limitaciones y advertencias

- Formato propietario: los pesos no cargan en Transformers, MLX, llama.cpp ni vLLM; solo funcionan con DankAttn en Apple Silicon con Metal 4.
- Dependencia de hardware: requiere Mac con memoria unificada de al menos 32 GB; no hay soporte para GPU NVIDIA, AMD ni x86.
- Idiomas soportados no documentados; no se puede asumir cobertura multilingüe.
- Sin datos sobre dataset de entrenamiento, sesgos, tasas de alucinación ni procesos de alineación (RLHF/DPO) del modelo base.
- La cuantización NVFP4/MXFP8 de los expertos conserva los formatos upstream, pero las proyecciones densas en W8 introducen una desviación medida (KL 0,00042); para aplicaciones sensibles a la precisión conviene validar contra el modelo base.
- El KV cache global es int8 simétrico por cabeza, lo que puede afectar a tareas de recuperación exacta en contextos muy largos.
- Repo con 64 descargas y 0 likes: ecosistema pequeño, poca validación comunitaria y riesgo de que el formato o el motor cambien sin compatibilidad hacia atrás.
- La licencia Apache 2.0 cubre el empaquetado, pero conviene verificar la licencia del modelo base y de los drafters (DFlash2 de incoai) antes de uso comercial.

## Enlaces

- Repo Hugging Face: https://huggingface.co/Dankpaws/Inkling-2-Mini-DankAttn-w8
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Drafter DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Motor DankAttn: https://github.com/Dankpaws/DankAttn
- Script de instalación: https://raw.githubusercontent.com/Dankpaws/DankAttn/main/install.sh

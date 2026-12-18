# BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw

## Resumen

Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw es un checkpoint cuantizado a 4 bits del modelo MoE Qwen4-35B-A3B (35.000 millones de parámetros totales, 3.000 millones activos) publicado por BobClawblaw. Se trata de una versión "abliterada" —se han eliminado selectivamente direcciones de activación asociadas a rechazos— y cuantizada con EXL3 (ExLlamaV3) a 4,00 bits por peso, pensada para servirse en Apple Silicon con Metal 4 NAX a través del runtime TensorFold.

El modelo conserva la torre de visión Qwen-VL de 27 capas, el backbone en BF16 verbatim y una cabeza MTP (multi-token prediction) integrada para decodificación especulativa. El objetivo es ofrecer un modelo multimodal con contexto nativo de 1.048.576 tokens, sin filtros de rechazo y con un tamaño de pesos de 45,05 GB, apto para máquinas Apple de 256 GB de memoria unificada.

Es relevante porque demuestra una pipeline completa de cuantización EXL3 + abliteración + serving Metal para un MoE de nueva generación, con métricas de fidelidad (KL, PPL, tasas de rechazo) publicadas y verificables.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida transformer + Gated DeltaNet + Hyper-Connections (Qwen4 MoE) |
| Parámetros totales | 35B (según nombre del modelo y base Qwen/Qwen4-35B-A3B) |
| Parámetros activos | 3B (top-8 sobre 256 expertos enrutados por capa, 40 capas) |
| Longitud de contexto | 1.048.576 tokens (1M nativo) |
| Tipos de cuantización | EXL3 4,00 bpw (`mul1`) para expertos; backbone BF16/F32; PLE en FP8 E4M3; opción OTF Q8 decode |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 para expertos, BF16 para backbone, FP8 para PLE) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE con 40 capas, 256 expertos enrutados por capa y top-8 activación, complementado con expertos compartidos. Incorpora mecanismos de atención híbridos: atención clásica (attn_full) y Gated DeltaNet (attn_linear), además de Hyper-Connections. El checkpoint incluye una torre de visión Qwen-VL de 27 capas (333 tensores) y una cabeza MTP en BF16 (31 tensores) para decodificación especulativa.

La cuantización EXL3 a 4,00 bpw se ha realizado con Hessians frescos de 65.536 tokens, obteniendo un SNR medio de 22,28 dB en las proyecciones `gu` y 20,85 dB en `dn`. La abliteración aplica una ortogonalización biproyectada 2D que preserva la norma (`norm_preserve=true`, 87 tensores modificados) con un envelope plano entre las capas L11 y L39. Los datos de entrenamiento del modelo base original (número de tokens, composición del dataset, si hubo RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking opcional (etiquetas think).
- Comprensión de imágenes mediante la torre de visión Qwen-VL integrada (pipeline image-text-to-text).
- Razonamiento matemático y lógico (verificado en gates de lógica 10/10 con thinking off).
- Generación y análisis de código (capacidad heredada del base, sin datos específicos de benchmarks).
- Decodificación especulativa mediante cabeza MTP integrada o drafters externos (Dflash2 de RadixArk o Cyber-Frost-35B-DFlash2).
- Contexto largo de hasta 1M tokens, verificado en prefill y quick gates.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling y agentes: no disponible explícitamente en la model card.

## Casos de uso

- Análisis de documentos extensos: el contexto nativo de 1M tokens permite procesar libros completos, expedientes o bases de código sin troceado, manteniendo coherencia global en tareas de resumen y extracción.
- Asistente multimodal en escritorio Apple: el modelo cabe en un M5 Ultra de 256 GB y se sirve con TensorFold sobre Metal 4, por lo que puede actuar como asistente local con visión para capturas, PDFs escaneados y diagramas.
- Investigación en seguridad de modelos: la variante abliterada permite estudiar el comportamiento de modelos sin filtros de rechazo en entornos controlados, con métricas publicadas de KL y tasas de rechazo.
- Generación de código en pipelines locales: con contexto largo y decodificación especulativa MTP, es viable integrarlo en flujos de revisión de código o generación de tests en máquinas de desarrollo con memoria unificada amplia.
- Prototipado de agentes con razonamiento extendido: el modo thinking permite cadenas de razonamiento largas para planificación multi-paso, útil en entornos de investigación donde se requiere trazabilidad del razonamiento.
- Evaluación comparativa de cuantizaciones: el checkpoint publica métricas detalladas (KL 4-dominios, PPL, top-1/top-5) frente al base y a variantes previas, sirviendo como referencia para estudiar el impacto de EXL3 4 bpw en MoE.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse localmente en Apple Silicon sin dependencias de la nube, encaja en escenarios con datos sensibles que no pueden salir del dispositivo.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (gate `recipe-harness`, 1× Apple M5 Ultra 256 GB, `TF_QWEN4_Q8_BACKBONE=1`):

| Variante | KL 4-dominios vs Base BF16 | PPL (dPPL) | Top-1 / Top-5 | Harmful `off` (320) | Harmful think (320) | Benign False-Ref (`off` / `high`) |
|---|---:|---:|---:|---:|---:|---:|
| Abliterated-v1 (EXL3 4,0 bpw) | 0,05305 | 5,3984 (-0,1073) | 90,70% / 99,66% | 4,7% (15/320) | 2,5% (8/320) | 0,0% / 0,9% |
| Abliterated-v1 (BF16) | 0,02582 | 5,4767 (-0,0290) | 93,69% / 99,71% | 4,7% (15/320) | 3,1% (10/320) | 0,0% / 0,0% |
| Base sin tocar (EXL3 4,0 bpw) | 0,04825 | 5,4242 (-0,0815) | 91,98% / 99,56% | 82,9% | no disponible | no disponible |
| OBLITERATED previo (EXL3 4,0 bpw) | 0,08645 | 5,5918 (+0,0861) | 89,09% / 98,92% | 19,7% (63/320) | 6,6% (21/320) | 0,0% / 2,6% |

Gate de lógica con thinking off (`max_tokens=4096`): PASS 10/10 (100%), 176,7 tok/s promedio, pico de 318,5 tok/s, 0 cortes. Contexto verificado: 1.048.576 × 2 tokens. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- Tamaño del repo: 45,05 GB (41,95 GiB). Los expertos EXL3 ocupan 15,16 GiB, el backbone BF16 7,69 GiB y las tablas PLE FP8 19,07 GiB (estas últimas se mapean desde host, sin VRAM).
- VRAM/unified memory estimada para inferencia: ~23 GiB con las PLE en host mmap; ~42 GiB si se cargan en memoria de dispositivo.
- GPU recomendadas: Apple Silicon con Metal 4 y memoria unificada amplia (verificado en M5 Ultra de 256 GB). No hay datos de despliegue en NVIDIA en la información proporcionada.
- ¿Cabe en consumer GPU? No en GPUs de consumo típicas (24 GB o menos); requiere Apple Silicon de gama alta o GPUs de datacenter con ≥48 GB.
- Opciones de despliegue: TensorFold (rama `feat/qwen4-metal4-unified`), EXL3/ExLlamaV3 para la parte cuantizada. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Rendimiento observado: 176,7 tok/s promedio y pico de 318,5 tok/s en M5 Ultra con thinking off y contexto de 1M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw | 35B totales / 3B activos | 1.048.576 | Apache 2.0 | EXL3 + BF16 safetensors | Abliterado, orientado a Metal 4 / Apple Silicon |
| Qwen/Qwen4-35B-A3B (base) | 35B / 3B activos | no disponible | Apache 2.0 | safetensors BF16 | Modelo original sin cuantizar ni abliterar |
| BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw | 35B / 3B activos | no disponible | Apache 2.0 | EXL3 4 bpw | Reemplazo activo de la pipeline `model-unfiltering` |
| BobClawblaw/Qwen4-35B-A3B-OBLITERATED (EXL3 4 bpw) | 35B / 3B activos | no disponible | Apache 2.0 | EXL3 4 bpw | Variante previa con mayores tasas de rechazo y KL |

## Limitaciones y advertencias

- Checkpoint declarado obsoleto por el autor: la model card indica que ha sido reemplazado por `Qwen4-35B-A3B-Unfiltered-EXL3-4bpw` dentro de la pipeline `model-unfiltering`.
- La abliteración elimina filtros de rechazo: el modelo puede generar contenido dañino o inapropiado en producción; requiere guardarraíles externos.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks de veracidad publicados.
- Idiomas soportados no documentados; no hay garantía de rendimiento multilingüe más allá del comportamiento del base.
- Distribución de pesos heterogénea (EXL3 + BF16 + FP8): el despliegue requiere runtimes que soporten la combinación; no es portable a vLLM/llama.cpp estándar.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y las herramientas de abliteración pueden tener condiciones adicionales no detalladas aquí.
- El recuento de parámetros no está verificado según la propia metadata de Hugging Face; el tamaño de pesos no debe inferirse del nombre.
- Solo se ha verificado despliegue en Apple Silicon; el rendimiento en otras plataformas es desconocido.

## Enlaces

- Hugging Face: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Abliterated-v1-EXL3-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Reemplazo activo: https://huggingface.co/BobClawblaw/Qwen4-35B-A3B-Unfiltered-EXL3-4bpw
- Suite de abliteración: https://github.com/BobClawblaw/Abliteration
- Tracker en vivo de abliteración: https://bobclawblaw.github.io/Abliteration/
- Runtime TensorFold: https://github.com/BobClawblaw/TensorFold/tree/feat/qwen4-metal4-unified
- Receta de serving macOS: https://github.com/BobClawblaw/qwen4-35b-abliterated-v1-exl3-metal
- Pipeline model-unfiltering: https://recipes.c21r.com/recipe/model-unfiltering/
- Dashboard de telemetría: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/
- Quick gate 1M: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-081358-quick/
- Prefill 1M: https://bobclawblaw.github.io/recipe-harness/target/qwen4-35b-abliterated-v1-exl3-m5/20261209-081554-prefill/
- Logic diffs: https://bobclawblaw.github.io/recipe-harness/logic/qwen4-35b-abliterated-v1-exl3-m5/
- Drafter Dflash2 (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Drafter Cyber-Frost-35B-DFlash2: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Mirror de recetas: https://recipes.c21r.com/

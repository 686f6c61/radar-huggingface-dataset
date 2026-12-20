# hostkimjang/Muse-Glimmer-1.5-30B-Oblique18-FP8

## Resumen

Muse-Glimmer-1.5-30B-Oblique18-FP8 es una cuantización en bloque FP8 (esquema `compressed-tensors` `FP8_BLOCK` de 128x128) del checkpoint abliterado Oblique-18, derivado a su vez del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B` en BF16. Lo publica el usuario hostkimjang en Hugging Face y está pensado para servir en vLLM tanto en GPUs Ampere (A100, SM80) mediante Marlin W8A16 como en Ada/Hopper/Blackwell (SM89+) con W8A8 FP8 nativo, conservando el codificador de visión en BF16 y el soporte de decodificación especulativa con el drafter oficial DFlash-2.

El modelo tiene 29.776.626.688 parámetros de pesos, una ventana de contexto de 1.048.576 tokens (1M) según las pruebas de servicio publicadas, y pipeline `image-text-to-text`. Su relevancia práctica es que permite desplegar un modelo multimodal de ~30B con contexto de 1M en una única A100 de 80 GB (37,91 GiB cargados, 27,75 GiB de caché KV disponibles, 1,75x de concurrencia a contexto completo) con una degradación de perplejidad de solo +0,222 % frente al BF16 abliterado.

La cuantización afecta únicamente a 416 matrices lineales 2D del decodificador (capas 0 a 51, `self_attn` y `mlp`), mientras que los 1.020 tensores restantes (torre de visión, adaptador, proyección de visión, embeddings, `lm_head` y normas 1D) permanecen en BF16 sin tocar. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de 52 capas + torre de visión + adaptador y proyección de visión); detalles internos de atención no disponibles |
| Parametros totales | 29.776.626.688 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 1.048.576 tokens (1M), verificado en servicio con vLLM |
| Tipos de cuantizacion | FP8 en bloque 128x128 (`float8_e4m3fn` + escalas `float32` por bloque) en 416 matrices del decodificador; BF16 en visión, embeddings, `lm_head` y normas. Compatible con Marlin W8A16 (Ampere) y W8A8 FP8 (Ada/Hopper/Blackwell) |
| Idiomas soportados | No disponible (el corpus de evaluación incluye prosa técnica y literaria en coreano, código, STEM en inglés y JSON/CoT en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`compressed-tensors`, `FP8_BLOCK`); tamaño del repo 34,4 GB |

## Arquitectura y entrenamiento

El checkpoint base es `meta-models/Muse-Glimmer-1.5-30B` (commit BF16 `4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa`), un modelo multimodal de ~30B con decodificador de 52 capas, torre de visión con 809 pesos y `vision_adapter`/`vision_projection`. Sobre él se aplicó una abliteración denominada Oblique-18, reconstruida en FP32 y redondeada una sola vez a BF16 a partir de `satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF` (`oblique-ablation.safetensors`, SHA-256 `fc8458339dbd0bae864c6531d677f521579dbccff79c5103f46705aa8f59b8ea`). Esa abliteración modifica solo 18 proyecciones de salida de atención (capas 21–36, 40 y 46), dejando bit a bit idénticos los taps tempranos de DFlash-2 (L1 y L13), los 809 pesos del codificador de visión, los embeddings y `lm_head`.

La cuantización FP8 convierte 416 matrices 2D del decodificador a `float8_e4m3fn` con escalas `float32` por bloque de 128x128 (1.852 tensores en total, 32,03 GiB de pesos), excluyendo explícitamente todo lo relacionado con visión, `lm_head` y embeddings. El modelo soporta decodificación especulativa con el drafter oficial DFlash-2 (`meta-models/Muse-Glimmer-1.5-30B-assistant`), con `num_speculative_tokens=15` en las pruebas publicadas. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno con ventana de contexto de 1M tokens.
- Comprensión de imagen y texto (`image-text-to-text`): el codificador de visión se mantiene en BF16, con 10/10 tareas de un benchmark multimodal de 10 tareas y 11 imágenes PNG resueltas en 8,82 s.
- Modo de razonamiento configurable mediante `reasoning_effort` (`low` con thinking desactivado y `xhigh` con thinking activado), con etiquetas think en la salida.
- Generación de código y matemáticas/STEM: el corpus de evaluación cubre `coding` y `en_stem`.
- Salida estructurada JSON y llamadas a herramientas (tool calling), evaluadas en el dominio `structured_tool_ko`.
- Decodificación especulativa con DFlash-2 (taps tempranos L1 y L13 preservados).
- Capacidad multilingüe comprobada en coreano e inglés; no hay lista oficial de idiomas.
- Comportamiento abliterado: 0/16 rechazos duros en la comprobación A/B frente a 16/16 del modelo stock, y 0/8 rechazos benignos.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, fotos de producto, documentos) gracias a su pipeline image-text-to-text y a la ventana de 1M tokens, que permite arrastrar historial largo sin truncar.
- Análisis de documentos extensos con imágenes: con 1M de contexto y 1,75x de concurrencia a contexto completo en una A100-80GB, es adecuado para procesar informes, manuales o expedientes completos con tablas y figuras en una sola pasada.
- Generación de código en producción: el dominio `coding` muestra una degradación de perplejidad de solo +0,122 % frente al BF16, y el soporte de tool calling y salida JSON lo hace integrable en pipelines de CI/CD y agentes de código.
- Asistentes agénticos con razonamiento multi-paso: el modo `reasoning_effort=xhigh` con thinking activado y la decodificación especulativa DFlash-2 (hasta 287,10 tok/s en batch-4) permiten cadenas de razonamiento largas con latencia controlada.
- Servicio de inferencia de alto rendimiento en hardware heterogéneo: el mismo checkpoint funciona con Marlin W8A16 en A100 (SM80) y con W8A8 FP8 nativo en Ada/Hopper/Blackwell, lo que simplifica el despliegue en flotas mixtas.
- Procesamiento de datos estructurados y extracción de información: el dominio `structured_tool_ko` (JSON, tool-call y CoT) valida la generación de salidas estructuradas con Top-1 Agree del 98,33 % frente al BF16.
- Investigación sobre alineación y abliteración: al modificar solo 18 proyecciones de atención y publicar métricas A/B de rechazos, sirve como referencia reproducible para estudiar el efecto de la abliteración en modelos multimodales.

## Benchmarks y rendimiento

Evaluación token a token (`echo=True, max_tokens=0`) sobre un corpus alineado de 32 pasajes (15.057 tokens de prompt, 15.025 tokens puntuados, `corpus_sha256=9971ae1dd2eb`).

Comparativa global frente a BF16 stock y NVFP4 oficial:

| Modelo / Formato | PPL | ΔPPL (%) | Top-20 KL (media) | Top-1 Agree | KL en `ko_prose` |
|---|---:|---:|---:|---:|---:|
| Stock BF16 (referencia) | 2,9396 | 0,000 % | 0,00000 | 100,00 % | 0,00000 |
| Oblique-18 BF16 | 2,9382 | -0,048 % | 0,00110 | 98,88 % | 0,00205 |
| Oblique-18 FP8 Block-128 W8A16 (A100) | 2,9468 (sim.) / 2,9447 (live) | +0,246 % | 0,00322 | 98,02 % | 0,00591 |
| Oblique-18 FP8 Block-128 W8A8 (Blackwell) | 2,9561 | +0,560 % | 0,00742 | 96,82 % | 0,01386 |
| NVFP4 oficial stock | 3,0299 | +3,071 % | 0,02968 | 94,29 % | 0,06241 |

Desglose por dominio en A100-80GB (SM80, Marlin W8A16) frente a Oblique-18 BF16:

| Dominio | PPL BF16 → FP8 | ΔPPL (%) | Top-20 KL | Top-1 Agree |
|---|---:|---:|---:|---:|
| `ko_prose` | 6,1904 → 6,2188 | +0,458 % | 0,00455 | 96,80 % |
| `coding` | 1,4921 → 1,4939 | +0,122 % | 0,00114 | 99,24 % |
| `en_stem` | 4,4242 → 4,4326 | +0,190 % | 0,00303 | 98,34 % |
| `structured_tool_ko` | 2,7009 → 2,7055 | +0,172 % | 0,00224 | 98,33 % |

Rendimiento en servicio (1x A100 80GB PCIe, vLLM `0.36.0rc1.dev437`, DFlash-2 con `K=15`):

| Modo | Single (tok/s) | Batch-4 (tok/s) | mean_accepted_len |
|---|---:|---:|---:|
| `reasoning_effort=low` (thinking off) | 126,06 | 275,33 (68,83/req) | 3,301 / 3,358 |
| `reasoning_effort=xhigh` (thinking on) | 129,04 | 287,10 (71,78/req) | 3,513 / 3,288 |

## Requisitos de hardware

- VRAM cargada en 1x A100-80GB: 37,91 GiB en total (backbone FP8 + drafter DFlash-2 BF16 + codificador de visión BF16), con 27,75 GiB disponibles para caché KV (1.830.794 tokens, 1,75x de concurrencia a 1M de contexto).
- Pesos del repo: 34,4 GB; pesos cuantizados declarados: 32,03 GiB.
- GPU recomendadas: A100 80GB (SM80, Marlin W8A16) verificada en vivo; Hopper, Ada y Blackwell (SM89/SM90/SM120) con W8A8 FP8 nativo. No se han publicado pruebas en GPUs de consumo.
- Opciones de despliegue: vLLM (verificado con `0.36.0rc1.dev437` y los PR #75696, #75878, #75811 y #75744), junto con el drafter `meta-models/Muse-Glimmer-1.5-30B-assistant`. No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Throughput medido: 126–129 tok/s en single y 275–287 tok/s en batch-4 sobre una A100-80GB con DFlash-2.
- Latencia: no disponible de forma desagregada; el benchmark multimodal completo (10 tareas, 11 PNG) se resolvió en 8,82 s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion / formato | PPL (corpus de 15.025 tokens) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Oblique18-FP8 (este) | 29,78B | 1.048.576 | FP8 Block-128 + BF16 en visión | 2,9447 (live A100) | Apache 2.0 | Hugging Face, vLLM |
| Muse-Glimmer-1.5-30B Oblique-18 BF16 | 29,78B (aprox.) | 1.048.576 | BF16 | 2,9382 | Apache 2.0 (según modelo base) | Hugging Face |
| Muse-Glimmer-1.5-30B stock BF16 | 29,78B (aprox.) | 1.048.576 | BF16 | 2,9396 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B NVFP4 oficial stock | no disponible | 1.048.576 | NVFP4 | 3,0299 | Apache 2.0 | Hugging Face |

No se dispone de datos de otros modelos de la misma categoría ajenos a la familia Muse-Glimmer.

## Limitaciones y advertencias

- La abliteración elimina rechazos (0/16 frente a 16/16 del stock), lo que incrementa el riesgo de generar contenido dañino o no filtrado; requiere salvaguardas externas en producción.
- La cuantización FP8 introduce una degradación medible: +0,222 % de PPL en A100 W8A16 y +0,560 % en W8A8 Blackwell, con Top-1 Agree del 98,28 % y 96,82 % respectivamente; la caída es mayor en prosa coreana (+0,458 %).
- Solo se han publicado evaluaciones en coreano e inglés; el comportamiento en castellano u otros idiomas no está verificado.
- La ventana de 1M tokens exige hardware de gama alta: en una A100-80GB solo permite 1,75x de concurrencia a contexto completo.
- El despliegue verificado depende de una versión de desarrollo de vLLM (`0.36.0rc1.dev437`) y de varios PR concretos; no se garantiza compatibilidad con versiones estables.
- El modelo base es de terceros (`meta-models`) y la model card no documenta el dataset de entrenamiento, los sesgos ni el proceso de alineación; no hay datos sobre riesgo de alucinación más allá de las métricas de perplejidad.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y no se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hostkimjang/Muse-Glimmer-1.5-30B-Oblique18-FP8
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter DFlash-2: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Checkpoint abliterado de origen (GGUF): https://huggingface.co/satellitedown/Muse-Glimmer-1.5-30B-Abliterated-GGUF/tree/6cba64063998a1e9aa485b37a5632ca28f529e96

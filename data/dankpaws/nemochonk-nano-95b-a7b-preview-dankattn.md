# Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DankAttn es un pack de pesos preempaquetados del modelo multimodal mistralai/NemoChonk-Nano-95B-A7B-Preview (Mistral × NVIDIA), publicado por el usuario Dankpaws el mismo día del lanzamiento del modelo base (Day-0, 17 de diciembre de 2026). El pack está formateado específicamente para DankAttn, un motor de inferencia Metal 4 para Apple Silicon, y conserva la precisión nativa de servicio del checkpoint original sin re-cuantización de los expertos enrutados.

El modelo base es un transformer híbrido de 95 000 millones de parámetros totales con 7 000 millones activos (MoE disperso, top-10 sobre 512 expertos enrutados), que combina 32 bloques de atención lineal Gated DeltaProduct con 8 bloques de atención dispersa multi-query (DSA) y una torre de visión Pixtral ViT. Incluye un borrador especulativo MTP de profundidad 3 y soporte de decodificación especulativa con lookups de prefijos 3-gram.

Su relevancia radica en que permite ejecutar un modelo multimodal de 95B en Macs con 96 GB o más de memoria unificada, algo inviable con pesos en BF16 completos. El pack ocupa unos 70 GiB en SSD y requiere aproximadamente 71,5 GiB de memoria cableada con `cap=4096`. Es un lanzamiento preliminar (Day-0) con optimizaciones de kernel y benchmarks completos todavía en curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE: 32 bloques Gated DeltaProduct (atención lineal) + 8 bloques DSA sparse multi-query attention, 28 bloques MoE latentes + 4 FFN densos, 40 bloques de decodificador de texto; torre de visión Pixtral ViT con patch-merger 2×2 |
| Parametros totales | 95B (según el nombre del modelo; no se detalla el desglose exacto) |
| Parametros activos | 7B (A7B, según el nombre del modelo) |
| Longitud de contexto | Hasta 1M (contexto nativo mencionado en requisitos de memoria); `cap=4096` y `DANKATTN_CAP=16384` en ejemplos de despliegue; DSA con indexadores top-2048 por capa |
| Tipos de cuantizacion | MXFP4 (E2M1, grupo 32, escalas UE8M0) en expertos MoE enrutados; MXFP8 (E4M3FN, grupo 32, escalas UE8M0) en MQA dispersa, indexadores, FFN densos, expertos compartidos y MTP; BF16 en mixers recurrentes GDP, proyecciones latentes, embeddings, lm_head, normas y ViT; KV cache FP8 en runtime (grupo 128) en las 8 capas DSA y BF16 en el bloque MTP |
| Idiomas soportados | No disponible (la model card del pack no especifica idiomas) |
| Licencia | Mistral 5 Ecosystem Open-Weight License (el motor DankAttn es MIT) |
| Formato de pesos | Pack nativo DankAttn: `pack-00.bin` a `pack-17.bin`, `pack-mtp-00.bin`, `pack-vision-00.bin`, `manifest.json`, `params.json`, `tekken.json` (Tekken v15) |

## Arquitectura y entrenamiento

La arquitectura del modelo base es un transformer híbrido con dos mecanismos de atención alternados en 40 bloques: 32 bloques de Gated DeltaProduct, un mecanismo de atención lineal recurrente, y 8 bloques de DSA (atención dispersa multi-query) con indexadores FP8 top-2048 por capa. El bloque MoE tiene 28 capas con 512 expertos enrutados, selección top-10 y un experto compartido, con dimensión latente de 768 a oculta de 4096; se añaden 4 FFN densos. Los residuales son de 3 flujos ("wide residuals") y los logits del router, las decaimientos/betas de GDP y las FMA de residuales anchos se ejecutan en FP32.

El pack no re-entrena ni re-cuantiza: preserva la precisión nativa de servicio del checkpoint (MXFP4 en expertos enrutados, MXFP8 en el resto de pesos cuantificados, BF16 en el resto). Incluye un borrador especulativo MTP (Multi-Token Prediction) de profundidad 3, empaquetado en `pack-mtp-00.bin`, que se combina con lookups de prefijos 3-gram para decodificación especulativa. Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada.

## Capacidades

- Generación de texto multimodal: el pipeline es `image-text-to-text`, con torre de visión Pixtral ViT y patch-merger 2×2.
- Razonamiento con niveles de esfuerzo configurables: soporta `reasoning_effort` con valores `low`, `high` (por defecto) y `max`, separando `reasoning_content` y bloques de pensamiento de Anthropic automáticamente.
- Atención de contexto largo: hasta 1M de tokens nativos, con DSA activando los top-2048 tokens relevantes por capa.
- Decodificación especulativa: MTP de profundidad 3 más lookups de prefijos 3-gram, con 79,5% de aceptación de borradores en las pruebas preliminares.
- Servidor compatible con OpenAI y Anthropic: el motor DankAttn expone una API en el puerto 8345.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling / function calling y uso en agentes: no disponible en la información proporcionada (la model card no lo menciona explícitamente).

## Casos de uso

- Inferencia local de un modelo multimodal de 95B en Mac Studio: el pack permite ejecutar el modelo base con pesos nativos en Apple Silicon de 96 GB o más, sin necesidad de GPU dedicada, usando el motor DankAttn con Metal 4.
- Asistencia multimodal sobre documentos e imágenes: el pipeline `image-text-to-text` con Pixtral ViT permite procesar imágenes junto con texto en un servidor local compatible con OpenAI, útil para análisis de capturas, diagramas o documentos escaneados.
- Procesamiento de contexto largo en local: con hasta 1M de tokens de contexto nativo y DSA top-2048, es adecuado para resumir o consultar repositorios de código, libros o transcripciones extensas en una máquina de escritorio.
- Razonamiento con esfuerzo configurable: el parámetro `reasoning_effort` (`low`, `high`, `max`) permite ajustar el coste de cómputo por consulta en flujos de razonamiento complejo, separando el contenido de razonamiento de la respuesta final.
- Servidor local compatible con OpenAI/Anthropic para desarrollo de agentes: el servidor `nemochonk_serve.sh` expone una API que permite conectar clientes existentes (SDKs de OpenAI o Anthropic) a un modelo local sin cambiar el código de integración.
- Evaluación y desarrollo de motores de inferencia: el pack incluye fixtures de comparación (`compare_fixtures.py`) contra una referencia dorada en PyTorch FP32, útil para validar implementaciones de kernels Metal o portar la arquitectura a otros motores.
- Decodificación especulativa de alto rendimiento en local: la combinación de MTP depth-3 y lookups 3-gram ofrece 83 tok/s frente a 46,2 tok/s en decodificación autoregresiva pura en M5 Ultra, adecuado para aplicaciones interactivas con requisitos de latencia estrictos.

## Benchmarks y rendimiento

La model card publica métricas preliminares de calidad y determinismo frente a una referencia dorada en PyTorch FP32, medidas en Mac Studio M5 Ultra de 96 GB:

| Prompt | Filas | KL(golden ‖ DankAttn) | Referencia PyTorch BF16 | Top-1 Agree | Top-20 Overlap |
|---|---:|---:|---:|---:|---:|
| `raw_paris` | 20 | 2,42e-3 | 3,6e-3 | 95,0% | 95,3% |
| `raw_code` | 26 | 3,78e-3 | 4,8e-3 | 100,0% | 96,4% |
| `chat_primes` | 24 | 2,06e-2 | 1,1e-2 | 91,7% | 94,2% |
| `long_3k` (DSA top-2048 activo) | últimas 8 / todas 3.072 | 4,39e-2 | 4,0e-2 | 100,0% / 99,35% | 94,1% |

Además, se reporta bit-exactitud (`0.000e+00` PASS) en las pruebas `vtest` (M=1 frente a M=16) y `pfcheck` sobre los 40 bloques completos.

Rendimiento preliminar (Day-0, sin optimizar, M5 Ultra 96 GB):

| Carga de trabajo | Baseline Day-0 | Notas |
|---|---:|---|
| Decodificación especulativa (MTP depth-3, 128 tok) | 83,0 tok/s | 1,80× frente a AR; 79,5% de aceptación de borradores (89/112) |
| Decodificación AR simple (128 tok) | 46,2 tok/s | 21,2 ms/tok en GPU |
| Prefill (3.072 tok, DSA activo) | 387,6 tok/s | Ruta `M=16` sin optimizar; pase de kernels de prefill en curso |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; la model card indica que la suite completa de benchmarks y la perplejidad sobre held-out están en progreso (TBD).

## Requisitos de hardware

- Memoria unificada estimada (pack Day-0): ~71,5 GiB cableados con `cap=4096`; ~77,7 GiB con contexto nativo de 1M y ambos overlays. El pack Day-0 incluye ~16 GiB de búferes de compatibilidad FP16 redundantes que se eliminarán en una revisión posterior.
- Almacenamiento: ~70 GiB en SSD (`pack-00.bin` a `pack-17.bin`, más `pack-mtp-00.bin` y `pack-vision-00.bin`).
- Hardware: Apple Silicon con Metal 4 / `MetalPerformancePrimitives`. Se recomienda Mac Studio M5 Ultra de 96 GB con `iogpu.wired_limit_mb=90112`.
- GPU dedicadas (A100, H100, RTX 4090): no soportadas por este pack, que está formateado exclusivamente para el motor DankAttn en Metal.
- Consumer GPU: no aplica; el pack está diseñado para memoria unificada de Apple Silicon, no para GPUs con VRAM discreta.
- Opciones de despliegue: DankAttn (compilación con `sh build.sh nemochonk`, servidor `server/nemochonk_serve.sh` en el puerto 8345, compatible con OpenAI y Anthropic). Requiere un cargador Tekken v15 (`mistral-common==2.0.0rc1` o `tiktoken`).
- Latencia y throughput estimados: 46,2 tok/s en decodificación AR (21,2 ms/tok en GPU) y 83,0 tok/s con decodificación especulativa MTP depth-3 en M5 Ultra 96 GB; prefill de 387,6 tok/s a 3.072 tokens en la ruta `M=16` sin optimizar.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estándar del modelo base ni de alternativas comparables en la información proporcionada. La siguiente tabla recoge únicamente los datos verificables del pack frente al modelo base del que deriva:

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DankAttn (este pack) | 95B totales / 7B activos | Hasta 1M (nativo); `cap=4096` en ejemplo | Pack DankAttn nativo (MXFP4/MXFP8/BF16) | Mistral 5 Ecosystem Open-Weight License | Hugging Face, 0 descargas, 0 likes (Day-0) |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | Hasta 1M (nativo) | Checkpoint original (no detallado) | Mistral 5 Ecosystem Open-Weight License | Hugging Face (modelo base) |

No hay información disponible sobre modelos de la misma categoría (MoE multimodal de ~95B con contexto de 1M) para una comparativa cuantitativa.

## Limitaciones y advertencias

- Lanzamiento Day-0: el pack se publicó el mismo día del lanzamiento del modelo base y el autor advierte de posibles refinamientos del formato, reducciones de huella en disco y memoria, y mediciones completas de benchmarks pendientes.
- Búferes redundantes: el pack Day-0 incluye ~16 GiB de búferes de compatibilidad FP16 que se eliminarán en una revisión posterior; la huella actual (~71,5 GiB cableados) es mayor de lo necesario.
- Plataforma exclusiva: solo funciona en Apple Silicon con Metal 4 y el motor DankAttn; no es portable a GPUs NVIDIA/AMD ni a otros motores de inferencia sin conversión.
- Benchmarks estándar ausentes: no hay resultados publicados de MMLU, HumanEval, GSM8K ni perplejidad sobre held-out; la calidad solo está validada frente a una referencia dorada en PyTorch FP32 con fixtures limitados.
- Idiomas no especificados: la model card no detalla los idiomas soportados por el modelo base.
- Tool calling y agentes: no se documenta soporte explícito de function calling ni de razonamiento multi-paso en la información disponible.
- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License impone condiciones para uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción. El motor DankAttn es MIT, pero los pesos no.
- Sesgos y alucinaciones: no hay información específica sobre sesgos conocidos ni tasas de alucinación; al ser un modelo de 95B con 7B activos, la calidad por consulta depende de la selección de expertos y del contexto.
- Dependencia de Tekken v15: requiere `mistral-common==2.0.0rc1` o `tiktoken` para el tokenizador; versiones incompatibles pueden romper el servidor.
- Estado de madurez del motor: DankAttn se describe como "Wave-1 bring-up" con kernels de prefill y decode sin optimizar; el rendimiento publicado es un baseline preliminar, no el techo del motor.

## Enlaces

- Pack en Hugging Face: https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor DankAttn (GitHub): https://github.com/Dankpaws/DankAttn
- Licencia del pack (LICENSE.md): https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn/blob/main/LICENSE.md

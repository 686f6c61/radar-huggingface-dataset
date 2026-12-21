# Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn

## Resumen

NemoChonk-Nano-95B-A7B-Preview-DankAttn es un pack de pesos preempaquetados en precisión nativa del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview (desarrollado por Mistral y NVIDIA), preparado por el usuario Dankpaws para su motor de inferencia DankAttn sobre Apple Silicon con Metal 4. El modelo base es un transformer híbrido multimodal de 95.000 millones de parámetros totales con 7.000 millones activos (MoE) y una ventana de contexto nativa de 1 millón de tokens, que combina 32 bloques de atención lineal Gated DeltaProduct con 8 bloques de atención dispersa DSA multi-query y un codificador de visión Pixtral ViT.

La relevancia de este pack es que permite ejecutar el modelo completo en memoria unificada de Apple Silicon (Mac Studio M5 Ultra de 96 GB) sin recuantizar los expertos enrutados, conservando el formato MXFP4/MXFP8 original del checkpoint e incluyendo decodificación especulativa MTP de profundidad 3. Es importante señalar que este pack Day-0 está marcado como **deprecado** por el autor: existe una versión Prime con mejor rendimiento, menor huella en disco y menor perplejidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido: 32 bloques Gated DeltaProduct (atención lineal) + 8 bloques DSA sparse multi-query attention, 28 bloques MoE latentes + 4 FFN densos, residuos anchos de 3 flujos |
| Parametros totales | 95B (según nombre del modelo) |
| Parametros activos | 7B (según nombre del modelo) |
| Longitud de contexto | 1M tokens (nativa); cap de ejecución configurable (ejemplo: 4096 o 16384) |
| Tipos de cuantizacion | MXFP4 (E2M1, grupo 32) para expertos MoE enrutados; MXFP8 (E4M3FN, grupo 32) para MQA dispersa, indexadores, FFN densos, expertos compartidos y MTP; BF16 para mixers GDP, proyecciones latentes, embeddings, lm_head, normas y ViT; KV cache FP8 en runtime |
| Idiomas soportados | no disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (motor DankAttn: MIT) |
| Formato de pesos | Packs binarios propietarios de DankAttn (`pack-00.bin` a `pack-17.bin`, `pack-mtp-00.bin`, `pack-vision-00.bin`), más `manifest.json`, `params.json` y `tekken.json` (tokenizador Tekken v15) |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido que alterna 32 bloques de atención lineal Gated DeltaProduct (GDP) con 8 bloques de atención dispersa DSA multi-query con indexadores FP8 top-2048 por capa. Incluye 28 bloques MoE latentes con 512 expertos enrutados (top-10) más un experto compartido, y 4 FFN densos. Los residuos son de 3 flujos anchos. El componente de visión es un Pixtral ViT independiente con patch-merger 2×2. El pack añade un borrador especulativo MTP de profundidad 3 (`pack-mtp-00.bin`) y un fallback de búsqueda de prefijos 3-gram cuando el overlay no está presente.

Los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada. El pack no recuantiza los pesos: conserva la precisión nativa de servicio del checkpoint (MXFP4/MXFP8 con escalas UE8M0 de potencias de dos exactas) y añade buffers de compatibilidad FP16 redundantes (~12,5 GiB) que el autor indica que se eliminarán en una revisión posterior.

## Capacidades

- Generación de texto multimodal (pipeline `image-text-to-text`): entrada de imagen y texto.
- Visión por computador mediante el overlay Pixtral ViT con patch-merger 2×2.
- Razonamiento con control de esfuerzo: soporta `reasoning_effort` con valores `low`, `high` (por defecto) y `max`, separando `reasoning_content` y bloques de pensamiento de Anthropic automáticamente (etiquetas think).
- Decodificación especulativa nativa con MTP de profundidad 3.
- Atención dispersa DSA con indexadores top-2048 por capa, activa en contextos largos.
- Servidor compatible con APIs OpenAI y Anthropic en el puerto 8345.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- **Inferencia local multimodal en Apple Silicon**: ejecutar un modelo de 95B con visión en un Mac Studio M5 Ultra de 96 GB mediante memoria unificada, sin GPU dedicada ni servidores en la nube, usando el servidor compatible con OpenAI/Anthropic del motor DankAttn.
- **Procesamiento de documentos extensos con contexto largo**: aprovechar la ventana nativa de 1M tokens (con DSA top-2048 activo) para analizar contratos, informes o bases de código completas en una sola pasada, ajustando `NEMOCHONK_CAP` al presupuesto de memoria disponible.
- **Análisis de imágenes en pipelines de investigación**: usar el overlay Pixtral ViT para tareas de image-text-to-text (descripción, extracción de información de capturas o documentos escaneados) en entornos de desarrollo con `opencv-python-headless`.
- **Razonamiento con esfuerzo configurable**: seleccionar `reasoning_effort` (`low`, `high`, `max`) según la tarea para equilibrar latencia y profundidad de razonamiento en aplicaciones de análisis o resolución de problemas.
- **Prototipado de decodificación especulativa**: emplear el borrador MTP de profundidad 3 como referencia para medir aceptación de borradores (79,5% en las pruebas Day-0) e integrar técnicas especulativas en pipelines propios.
- **Evaluación comparativa de motores de inferencia**: usar el pack como fixture de paridad bit-exacta (`vtest`, `pfcheck`) frente a la referencia PyTorch FP32 para validar implementaciones de kernels Metal.

## Benchmarks y rendimiento

Calidad preliminar Day-0 frente a la referencia dorada PyTorch FP32 (Mac Studio M5 Ultra, 96 GB):

| Prompt | Filas | KL(golden ‖ DankAttn) | Ref. PyTorch BF16 | Top-1 Agree | Top-20 Overlap |
|---|---:|---:|---:|---:|---:|
| `raw_paris` | 20 | 2,42e-3 | 3,6e-3 | 95,0% | 95,3% |
| `raw_code` | 26 | 3,78e-3 | 4,8e-3 | 100,0% | 96,4% |
| `chat_primes` | 24 | 2,06e-2 | 1,1e-2 | 91,7% | 94,2% |
| `long_3k` (DSA top-2048 activo) | últimas 8 / 3.072 | 4,39e-2 | 4,0e-2 | 100,0% / 99,35% | 94,1% |

Rendimiento preliminar Day-0 (M5 Ultra 96 GB, rama `feat/nemochonk`):

| Carga de trabajo | Resultado Day-0 | Notas |
|---|---:|---|
| Decodificación especulativa (MTP profundidad 3, 128 tok) | 90,5 tok/s | 1,71× frente a AR; 79,5% de aceptación de borrador (89/112) |
| Decodificación AR simple (128 tok) | 53,0 tok/s | 18,5 ms/tok de GPU |
| Prefill (3.072 tok, DSA activo) | 2.555,9 tok/s | `PFM=512` + `mmp` + `nc_dsa_prefill` (desde 387,6 tok/s de línea base) |

Paridad bit-exacta: `vtest` completo de 40 bloques (`M=1` vs `M=16`) y `pfcheck` con resultado `0.000e+00` PASS. Perplejidad completa en held-out, paridad de fixtures de visión y suites multi-carga están pendientes (TBD). El pack Prime reporta WikiText-2 de 7,8892 frente a 7,8977 en este Day-0 (referencia FP32: 7,8871), y 147,58 tok/s en decodificación especulativa frente a 121,39 tok/s.

## Requisitos de hardware

- **Memoria unificada**: ~72,1 GiB cableados estimados con `cap=4096`; ~80,3 GiB con contexto nativo de 1M y ambos overlays. Incluye ~12,5 GiB de buffers FP16 redundantes que se eliminarán en una revisión posterior.
- **Almacenamiento**: ~70 GiB en SSD (`pack-00.bin` a `pack-17.bin` + `pack-mtp-00.bin` + `pack-vision-00.bin`).
- **Hardware requerido**: Apple Silicon con Metal 4 / `MetalPerformancePrimitives`; recomendado Mac Studio M5 Ultra de 96 GB con `iogpu.wired_limit_mb=90112`.
- **GPU compatibles**: no disponible para GPU NVIDIA/AMD; el pack está formateado exclusivamente para Metal/Apple Silicon.
- **Opciones de despliegue**: motor DankAttn (compilación con `sh build.sh nemochonk`, servidor OpenAI/Anthropic en el puerto 8345); requiere loader Tekken v15 (`mistral-common==2.0.0rc1` o `tiktoken`) y `opencv-python-headless` para visión. No compatible con vLLM, llama.cpp, Ollama ni TGI según la información disponible.
- **Latencia y throughput**: 18,5 ms/tok en AR simple; 53,0 tok/s AR; 90,5 tok/s con decodificación especulativa MTP; 2.555,9 tok/s de prefill a 3.072 tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-DankAttn (Day-0) | 95B totales / 7B activos | 1M nativo | 90,5 tok/s spec decode (M5 Ultra) | Mistral 5 Ecosystem Open-Weight | Pack DankAttn, deprecado |
| NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime | 95B totales / 7B activos | 1M nativo | 147,58 tok/s spec decode; KL y WikiText-2 mejores | Mistral 5 Ecosystem Open-Weight | Pack DankAttn, recomendado |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | 1M nativo | no disponible | Mistral 5 Ecosystem Open-Weight | Checkpoint original |

## Limitaciones y advertencias

- **Pack deprecado**: el autor recomienda migrar a `Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime`, que es un 21,6% más rápido en decodificación especulativa, un 14,6% más rápido en AR, 5,84 GB más pequeño y con mejor perplejidad.
- **Exclusivo de Apple Silicon**: requiere Metal 4; no hay ruta de despliegue documentada para GPU NVIDIA, AMD o CPU.
- **Memoria elevada**: ~72,1 GiB cableados en configuración mínima; ~80,3 GiB con contexto de 1M. No cabe en Macs de 64 GB ni en GPUs de consumo convencionales.
- **Buffers redundantes**: el pack Day-0 incluye ~12,5 GiB de buffers FP16 de compatibilidad que desperdician memoria hasta su limpieza.
- **Evaluación incompleta**: perplejidad completa en held-out, paridad de fixtures de visión y suites multi-carga están marcadas como TBD.
- **Licencia**: Mistral 5 Ecosystem Open-Weight License; revisar `LICENSE.md` para restricciones de uso comercial antes de producción.
- **Sesgos e idiomas**: no hay información disponible sobre sesgos ni sobre idiomas soportados.
- **Riesgo de alucinación**: no cuantificado en la información proporcionada.

## Enlaces

- Hugging Face (este pack): https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn
- Versión recomendada (Prime): https://huggingface.co/Dankpaws/NemoChonk-Nano-95B-A7B-Preview-DankAttn-Prime
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Motor DankAttn: https://github.com/Dankpaws/DankAttn

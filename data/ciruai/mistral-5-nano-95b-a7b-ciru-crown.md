# ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN

## Resumen

Mistral 5 Nano 95B A7B · Ciru CROWN es una release cuantizada y multimodal (texto + visión) del modelo MoE `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión fijada `9cd610c3f4de49ebdaed5ca745acee74757713d6`), publicada por el usuario `ciruai` el 21 de diciembre de 2026. Emplea el formato y runtime propietario `hrx-loom` (libería `hrx-loom 0.3.0+ciru.6`) y está optimizada de forma nativa para AMD Strix Halo (`gfx1151`, 128 GB de memoria unificada), con un tamaño de repositorio de 59,2 GB (55,13 GiB efectivos: 52,02 GiB de LLM + 3,11 GiB de visión).

El modelo es un transformer disperso (MoE) con 95B de parámetros totales y 7B activos, equipado con un encoder de visión Pixtral de 30 capas en BF16 sin pérdida. La release destaca por mantener una fidelidad muy alta frente al BF16 original: cuantiza las 314 matrices densas del tronco y `lm_head` a 7,25 bpw con GPTQ Hessiano de doble dominio, logrando un KLD WT2 a 4K de 0,00129 frente a 0,00351 del MXFP8 estándar de Hugging Face (2,7× menor), mientras conserva en MXFP4 nativo los 512 expertos enrutados de las 24 capas MoE.

Su relevancia actual radica en que demuestra que es posible ejecutar un MoE multimodal de 95B con contexto de 1M tokens, decodificación especulativa MTP-2 bit-exacta y prefill de hasta 2.094 t/s sobre hardware de consumo con memoria unificada (Strix Halo), sin recurrir a GPUs de datacenter.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (sparse mixture-of-experts) con encoder de visión Pixtral ViT de 30 capas |
| Parámetros totales | 95B (según el nombre del modelo; no se detalla el desglose exacto en la información disponible) |
| Parámetros activos | 7B (A7B, según el nombre del modelo) |
| Longitud de contexto | Hasta 1M tokens (DSA Top-2048, KV en F16 exacto, con NIAH verificado de 4K a 256K) |
| Tipos de cuantización | Densos y `lm_head`: 7,25 bpw `H_256` Hessian-GPTQ `G7U_Fscale`; expertos enrutados: MXFP4 nativo; visión: BF16 sin pérdida; KV: F16 exacto |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh |
| Licencia | mistral-5-ecosystem-open-weight-license (`other`) |
| Formato de pesos | Formato propietario `hrx-loom` (librería `hrx-loom`); no se indica soporte GGUF/safetensors en la información disponible |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer MoE de 95B parámetros totales y 7B activos, con 24 capas MoE que contienen 512 expertos enrutados en total, más un tronco denso y una cabeza `lm_head`. Encima se incorpora un encoder de visión Pixtral ViT de 30 capas con `H=2048`, 16 cabezas de atención, `patch=14`, RoPE 2D, PatchMerger `2×2` channel-major y un adaptador GELU-tanh de 2048→3072→3072; acepta imágenes simples o múltiples de hasta 1540×1540 (máximo 3.079 tokens de imagen) con intercalado exacto de `[IMG_BREAK]`/`[IMG_END]`.

En cuanto a entrenamiento, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo RLHF/DPO; lo que se documenta son las innovaciones de cuantización e inferencia añadidas por `ciruai`. Entre ellas destacan la cuantización GPTQ Hessiana de doble dominio (`H_256` con rotación y 80K) de las 314 matrices densas, la preservación literal de los expertos MXFP4 sin re-cuantizar, la decodificación especulativa MTP-2 cero-ULP (7/7 bit-exacta frente a autoregresivo), la atención DSA Top-2048 en WMMA F16 sin spills, kernels WMMA `db32` con `prefill_capacity=8192`, epílogos fusionados (`GDP Conv1d + SiLU + QK-L2-Norm`, MoE-down + `combine_norm_h256`, ReLU2+F16) y soporte de hasta 768 imágenes por conversación tras la actualización de runtime del 26 de diciembre de 2026.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta texto e imágenes como entrada (pipeline `image-text-to-text`).
- Visión: encoder Pixtral de 30 capas en BF16, entrada de imagen única o múltiple hasta 1540×1540 (máximo 3.079 tokens de imagen), con `[IMG_BREAK]`/`[IMG_END]` exactos.
- Razonamiento explícito con modo "thinking": la model card menciona etiquetas think y manejo de `enable_thinking` / `reasoning_effort`.
- Tool calling / function calling: formateo nativo Mistral v15 con `[INST]`, `[THINK]` y `[TOOL_CALLS]`, con guardarraíles JSON estrictos en argumentos.
- Agentes multi-paso: verificado multi-turno con llamadas a funciones encadenadas.
- Multilingüe en 10 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso y chino.
- Contexto largo: hasta 1M tokens con NIAH 5/5 al 100% entre 4K y 256K.
- Decodificación especulativa MTP-2: coherente bit-a-bit (0-ULP) con la generación autoregresiva.
- Capacidad multi-imagen ampliada a 768 imágenes por conversación en la versión de runtime `hrx-loom 0.3.0+ciru.6`.

## Casos de uso

- Atención al cliente multimodal automatizada: gestión de conversaciones multi-turno donde el usuario sube capturas, recibos o fotos de producto, con planes de hasta 768 imágenes por conversación y contexto de hasta 1M tokens para hilos largos.
- Asistentes documentales con tablas y figuras: extracción y razonamiento sobre documentos densos combinando texto largo y diagramas de hasta 1540×1540, aprovechando la visión BF16 sin pérdida para precisión de OCR y lectura de gráficos.
- Agentes de automatización con tool calling: integración en agentes que invocan APIs o ejecutan acciones (reservas, consultas a bases de datos, control de flujos) gracias a los guardarraíles JSON estrictos y al formateo Mistral v15 nativo.
- Generación de código y análisis técnico asistido: en pipelines de desarrollo donde el modelo interpreta también capturas de errores, diagramas de arquitectura o screenshots de consola en inglés y otros idiomas.
- Procesamiento masivo en servidor único Strix Halo: despliegues en estaciones de trabajo con 128 GB de memoria unificada que atienden hasta C8 peticiones concurrentes a 146-153 t/s agregados sin necesidad de GPU de datacenter.
- Análisis de imagen médica, industrial o de inspección visual: clasificación y descripción de lotes de imágenes con múltiples consultas por lotes, gracias al modo multi-imagen y al contexto largo para mantener el historial del proceso.
- Evaluación de documentos multilingües: resumen y extracción de información en francés, alemán, español, portugués, italiano, japonés, coreano, ruso o chino con el mismo checkpoint.

## Benchmarks y rendimiento

| Métrica | Ciru CROWN | Stock HF MXFP8 | Ciru MASTERCLASS |
|---|---:|---:|---:|
| KLD WT2 a 4K (vs BF16) | 0,00129 | 0,00351 | 0,00955 |
| KLD OOD a 8K (vs BF16) | 0,00874 | 0,01313 | 0,01487 (99,95% Top-5) |
| Decodificación C1 AR (`d=0`) | 41,13 t/s | no disponible | 53,12 t/s |
| Decodificación C1 MTP-2 (`d=2`) | 54,7–67,3 t/s | no disponible | 69,8–81,0 t/s |
| Throughput concurrente C4 / C8 | 107,0 / 146,0 t/s | no disponible | 124,2 / 153,3 t/s |
| Prefill sin caché (Strix Halo) | hasta 2.094 t/s (1.989 @4K, 2.090 @8K, 2.094 @16K, 1.985 @65K, 1.775 @128K) | no disponible | no disponible |
| NIAH (4K–256K) | 5/5 al 100% | no disponible | no disponible |
| Fidelidad visión Pixtral (coseno medio por fila vs oráculo BF16) | 0,999951 (MAE 7,2e-5, error `[IMG_BREAK]` 0,000000) | no disponible | no disponible |

No se han publicado resultados convencionales de benchmarks de razonamiento o código (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño total: 55,13 GiB (52,02 GiB de LLM + 3,11 GiB de visión); el repositorio ocupa 59,2 GB.
- Memoria estimada: al ser un MoE con cuantización 7,25 bpw + MXFP4, se recomienda un sistema con ≥64 GB de memoria unificada o VRAM para cargar el checkpoint completo; la release está diseñada y verificada para AMD Strix Halo con 128 GB de memoria unificada.
- GPU objetivo: AMD Strix Halo (`gfx1151`, iGPU Radeon con memoria unificada de 128 GB). No se indica compatibilidad con GPUs NVIDIA o Apple Silicon en la información disponible.
- ¿Cabe en GPU de consumo? Cabe en una configuración Strix Halo (128 GB unificados); en GPUs consumer dedicadas con 24 GB (como RTX 4090) no caben 55 GiB de pesos, y la información disponible no menciona versiones más cuantizadas para esas tarjetas.
- Despliegue: únicamente mediante el runtime `hrx-loom` (versión `0.3.0+ciru.6`), con scripts `program/control.loom` y `program/prepare.loom`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Rendimiento medido (Strix Halo): 41,13 t/s AR en C1, 54,7–67,3 t/s con MTP-2, 107,0/146,0 t/s agregados a C4/C8, y prefill de hasta 2.094 t/s sin caché. Se satura el ancho de banda de DRAM frío a 227–236 GB/s.
- KV cache: en F16 exacto; el contexto máximo anunciado (1M) implica consumo de KV proporcional a la longitud, no desglosado en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KLD / fidelidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ciru CROWN (este modelo) | 95B totales / 7B activos | Hasta 1M | KLD WT2 4K = 0,00129; OOD 8K = 0,00874 | Mistral 5 ecosystem open weight | Hugging Face (228 descargas, 6 likes) |
| Ciru MASTERCLASS | 95B / 7B | No indicado | KLD WT2 4K = 0,00955; OOD 8K = 0,01487 | Misma licencia | Hugging Face (release hermana) |
| Stock HF MXFP8 | 95B / 7B | No indicado | KLD WT2 4K = 0,00351; OOD 8K = 0,01313 | Misma licencia | Formato estándar HF |
| Base `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 95B / 7B | No indicado en la información disponible | Oráculo BF16 de referencia | Mistral 5 ecosystem open weight license | Hugging Face |

No se han documentado comparaciones frente a modelos de otros proveedores (Llama, Qwen, DeepSeek) en la información disponible.

## Limitaciones y advertencias

- Requiere el runtime propietario `hrx-loom` y hardware AMD `gfx1151` (Strix Halo); no hay documentación de portabilidad a CUDA, Metal, vLLM o llama.cpp.
- Licencia `mistral-5-ecosystem-open-weight-license` con cláusulas propias (enlace `LICENSE.md`); conviene revisar los términos exactos antes de uso comercial.
- Riesgo de alucinación inherente a un modelo generativo de 95B; las métricas de fidelidad publicadas (KLD) miden la cuantización frente al BF16 de referencia, no la precisión factual del modelo base.
- Los benchmarks publicados evalúan fidelidad de cuantización y rendimiento de inferencia, no tareas de razonamiento o código (MMLU, HumanEval, GSM8K no aparecen).
- Los datos de KLD WT2/OOD se obtuvieron mediante evaluación offline top-128 contra el oráculo BF16, lo que supone una aproximación de evaluación, no un benchmark integral.
- La cuantización a 7,25 bpw de las matrices densas introduce una degradación pequeña pero no nula (KLD ≥ 0); los expertos enrutados se preservan en MXFP4 nativo, no en BF16.
- La model card no detalla la composición del dataset de entrenamiento ni si pasó por RLHF/DPO, por lo que no puede evaluarse el sesgo original del modelo base.
- El soporte multilingüe cubre 10 idiomas, entre ellos el español; no se documenta calidad específica en idiomas fuera de esos 10.
- Los benchmarks de rendimiento son en Strix Halo con memoria unificada; extrapolaciones a otros entornos no están respaldadas por datos publicados.

## Enlaces

- Hugging Face: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-CROWN
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Release hermana: https://huggingface.co/ciruai/Mistral-5-Nano-95B-A7B-Ciru-MASTERCLASS
- Licencia (`LICENSE.md`): enlazada desde la model card del repositorio (no se incluye URL directa en la información disponible)

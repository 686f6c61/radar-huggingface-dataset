# asf0/NemoChonk-Nano-95B-Strix-W8

## Resumen

NemoChonk-Nano-95B-Strix-W8 es una cuantización calibrada con GPTQ en formato MXFP8 de `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano), un modelo MoE de 95,2B parámetros totales y 6,7B activos con ventana de contexto de 1M tokens y entrada de texto e imagen. El checkpoint lo produce el autor `asf0` mediante su herramienta `libstrix` y está específicamente optimizado para AMD Strix Halo (`gfx1151`), combinando kernels HIP y la NPU XDNA2.

La relevancia de este checkpoint radica en que reduce el peso en disco a unos 58 GiB (4 shards de safetensors) manteniendo una fidelidad muy alta frente al modelo original en BF16: un KLD de WikiText-2 de 0,00320 a 2k de contexto y una tasa de acuerdo top-1 del 97,4–97,8%. A cambio, introduce una dependencia fuerte del runtime: requiere la imagen Docker `ghcr.io/asf0/strix-vllm:0.3.5` y no funciona en vLLM estándar con CUDA ni con ROCm upstream.

El modelo conserva la arquitectura MoE del original con atención GDN/GDP y proyecciones latentes MoE cuantizadas a MXFP8, mientras que los expertos enrutados mantienen MXFP4 y el resto (FFN densa, expertos compartidos, `lm_head`, torre de visión, `w_beta`/`w_decay` y cabeza MTP) permanece en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDN/GDP y proyecciones latentes MoE (hereda la de Mistral 5 Nano) |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1M tokens |
| Tipos de cuantizacion | GPTQ MXFP8 calibrado (atención GDN/GDP y proyecciones latentes MoE), MXFP4 original (expertos enrutados), BF16 (FFN densa, expertos compartidos, `lm_head`, torre de visión, `w_beta`/`w_decay`, cabeza MTP) |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`mistral-5-ecosystem-open-weight-license`) |
| Formato de pesos | safetensors (4 shards, ~58 GiB en disco) |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base `mistralai/NemoChonk-Nano-95B-A7B-Preview`, un MoE con 95,2B parámetros totales y 6,7B activos. La cuantización se aplica sobre 216 tensores: las proyecciones de atención GDN/GDP (`attention.{wq,wk,wv,wo_gate,wo}`) y las proyecciones latentes del MoE (`routed_expert_{down,up}_proj`) pasan a GPTQ MXFP8 calibrado con `float8_e4m3fn` y escalas `e8m0` por bloque de 32; los expertos enrutados conservan su MXFP4 original. El resto de componentes permanecen en BF16.

El proceso de calibración, implementado en `bench/model/quant_mistral5.py` con `--mode w8`, realiza un barrido completo GPTQ OBS con `gptq_damp=0.01`, `group_size=32` y búsqueda de escalas `e8m0` ponderada por activaciones sobre `{e0 - 2, e0 - 1, e0, e0 + 1}`. Las Hessianas por proyección se capturan sobre WikiText-2 raw. El repo incluye `quant_diagnostics.json` con el error relativo por tensor. No se dispone de información sobre datos de entrenamiento, RLHF o DPO del modelo base en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento en modo texto e imagen (`image-text-to-text`).
- Entrada multimodal: el pipeline declarado es image-text-to-text y la torre de visión se mantiene en BF16.
- Decodificación especulativa mediante cabeza MTP (multi-token prediction), con `MTP=2` como valor recomendado.
- Tool calling y function calling: el runtime recomienda `--tool-call-parser=mistral` y `--reasoning-parser=mistral`.
- Modo de razonamiento explícito mediante etiquetas think, gestionado por el parser de razonamiento de Mistral.
- Capacidades multilingües en 49 idiomas, incluyendo lenguas con alfabetos no latinos (árabe, persa, hindi, bengalí, tamil, telugu, kannada, malayalam, marati, guyaratí, urdu, oriya, tailandés, hebreo, japonés, coreano, chino).
- Contexto largo de hasta 1M tokens, con KV cache en `fp8_ds_mla`.
- Aceleración de prefill mediante NPU XDNA2 cuando está disponible `/dev/accel/accel0` (con `K=3072` y `>= 1024` tokens).

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite arrastrar historiales extensos y documentación de producto sin truncar. El parser de tool calling de Mistral facilita integrar consultas a sistemas internos.
- Generación de código en producción: con tool calling y modo de razonamiento, puede integrarse en pipelines de CI/CD para revisión de parches, generación de tests o resolución de incidencias con acceso a herramientas externas.
- Análisis de documentos con imagen: al aceptar entrada image-text-to-text, es adecuado para extracción de información de capturas, diagramas o documentos escaneados combinados con texto largo.
- Asistentes de razonamiento multi-paso: el modo think y la cabeza MTP permiten cadenas de razonamiento con decodificación especulativa, útil en agentes que planifican tareas.
- Despliegue en hardware Strix Halo: es el caso de uso principal del checkpoint, orientado a estaciones con AMD Strix Halo (`gfx1151`) donde se aprovecha la NPU XDNA2 para prefill y se mantiene un throughput de ~36–37 tok/s en decode sin draft.
- Servicio multilingüe: con 49 idiomas cubiertos, es apto para plataformas de soporte o traducción asistida en mercados con alfabetos no latinos.
- Evaluación de cuantización: el repo incluye `quant_diagnostics.json` y scripts de reproducción, por lo que sirve como referencia para estudiar el impacto de GPTQ MXFP8 frente a BF16 en modelos MoE grandes.

## Benchmarks y rendimiento

Resultados publicados en la model card, medidos en AMD Strix Halo `gfx1151` con `GPU_UTIL=0.80`, NPU automática activada y KV `fp8_ds_mla`:

| Metrica | Preview original | Strix-W8 (este repo) | Strix-W4 |
|---|---|---|---|
| Pesos cargados / KV libre (0.80) | 60,7 / 31,8 GiB (37,5× @ 131k) | 56,5 / 35,8 GiB (42,2× @ 131k) | 55,2 / 37,1 GiB (43,8× @ 131k) |
| Decode servido con MTP=2 (1 / 4 / 8) | 47,8 / 106,9 / 134,7 tok/s | 47,5 / 106,0 / 126,3 tok/s | 56,7 / 122,0 / 139,6 tok/s |
| Decode sin draft (2k / 32k / 64k) | 37,3 / 37,0 / 36,7 tok/s | 36,9 / 36,6 / 36,3 tok/s | 51,6 / 50,9 / 50,4 tok/s |
| Batched b=16 @ 8k (sin draft) | 269 tok/s | 270 tok/s | 285 tok/s |
| Prefill con NPU auto (2k / 8k / 32k / 64k) | 2.612 / 3.121 / 3.034 / 2.929 tok/s | 2.560 / 3.100 / 3.015 / 2.918 tok/s | 2.632 / 3.173 / 3.060 / 2.959 tok/s |
| WikiText-2 KLD vs. BF16 (2k / 32k, GPU) | 0,00176 / 0,00177 | 2k: 0,00320 | 0,02496 / 0,02381 |
| WikiText-2 KLD vs. BF16 (2k / 32k, NPU) | 0,00355 / 0,00190 | 2k: 0,00413 | 0,02623 / 0,02408 |
| Acuerdo top-1 vs. BF16 | 98,0–98,3% | 97,4–97,8% | 92,0–93,5% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa ~58 GiB en disco; en la configuración de referencia con `GPU_UTIL=0.80` se cargan 56,5 GiB de pesos y quedan 35,8 GiB libres para KV cache.
- Hardware objetivo: AMD Strix Halo (`gfx1151`) con kernels HIP y NPU XDNA2. No se indica compatibilidad con GPUs NVIDIA (CUDA) ni con ROCm upstream.
- No cabe en GPUs de consumo convencionales (RTX 4090 de 24 GiB, etc.); el tamaño de pesos excede la VRAM de cualquier GPU de consumo individual.
- Despliegue: exclusivamente mediante la imagen Docker `ghcr.io/asf0/strix-vllm:0.3.5` (o `:latest`) y el repositorio `asf0/libstrix`. No funciona en vLLM estándar con CUDA ni con ROCm upstream.
- Flags recomendados: `--tokenizer-mode=mistral --config-format=mistral --load-format=mistral --safetensors-load-strategy=lazy`, `MTP=2`, `STRIX_LM_HEAD_W8=w4rescore` (o `w2rescore`), `--kv-cache-dtype=auto`, `--max-num-batched-tokens=8192`, `--max-num-seqs=8`, `--tool-call-parser=mistral`, `--reasoning-parser=mistral`, `--gpu-memory-utilization=0.80`.
- Rendimiento observado: ~36–37 tok/s en decode sin draft, hasta ~106 tok/s con MTP=2 a b=4 y 126,3 tok/s a b=8; prefill de 2.560 a 3.100 tok/s con NPU automática.
- Muestreo recomendado: `temperature=1.0`, `top_p=1.0`, `min_p=0.005`.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NemoChonk-Nano-95B-Strix-W8 (este repo) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Cuantización GPTQ MXFP8 calibrada para Strix Halo; KLD 0,00320 a 2k; requiere `strix-vllm` |
| NemoChonk-Nano-95B-Strix-W4 | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Variante MXFP4 más rápida en decode (~51 tok/s sin draft) pero con KLD de ~0,025 y acuerdo top-1 de 92–93,5% |
| NemoChonk-Nano-95B-A7B-Preview (original) | 95,2B / 6,7B | 1M | Mistral 5 Ecosystem Open-Weight License | Versión BF16 de referencia; KLD 0,00176–0,00177; ocupa 60,7 GiB cargados |

No se dispone de comparativas con modelos externos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Dependencia estricta del runtime: el checkpoint no funciona en CUDA ni en ROCm upstream; solo con `strix-vllm` y `libstrix` en AMD Strix Halo.
- Restricción de licencia: la Mistral 5 Ecosystem Open-Weight License puede imponer condiciones para uso comercial; es necesario revisar `LICENSE.md` antes de desplegar en producción.
- Pérdida de fidelidad respecto al BF16: KLD de 0,00320 a 2k y acuerdo top-1 del 97,4–97,8%; el error aumenta en contextos más largos (no se reporta KLD a 32k para esta variante).
- Riesgo de alucinación: no se documenta evaluación específica de alucinación en la información disponible.
- Sesgos: no se documentan sesgos conocidos del modelo base en la información proporcionada.
- El número de descargas y likes es 0 y el checkpoint se creó el 2026-12-21, por lo que no hay evidencia pública de uso en producción.
- La cuantización está calibrada con WikiText-2 raw; dominios muy distintos (código, matemáticas, multimodal) pueden degradar más de lo que refleja el KLD reportado.
- `lm_head` en BF16 por defecto; las variantes `w4rescore`/`w2rescore` del LM head son opcionales y asimétricas, con rescoring top-K en BF16.

## Enlaces

- Hugging Face: https://huggingface.co/asf0/NemoChonk-Nano-95B-Strix-W8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante W4: https://huggingface.co/asf0/NemoChonk-Nano-95B-Strix-W4
- Repositorio libstrix: https://github.com/asf0/libstrix
- Script de cuantización: https://github.com/asf0/libstrix/blob/main/bench/model/quant_mistral5.py
- Imagen Docker: `ghcr.io/asf0/strix-vllm:0.3.5` (o `:latest`)
- Licencia: `LICENSE.md` en el repositorio de Hugging Face

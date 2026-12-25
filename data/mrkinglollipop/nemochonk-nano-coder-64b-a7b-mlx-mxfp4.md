# MrKingLollipop/NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4

## Resumen

NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4 es un port nativo para Apple Silicon (formato MLX) del modelo `mistralai/NemoChonk-Nano-95B-A7B-Preview`, publicado por el usuario MrKingLollipop el 18 de diciembre de 2026. El modelo original lo desarrolla Mistral AI y esta variante lo adapta para ejecutarse de forma eficiente en chips de Apple mediante el framework MLX, con cuantizacion MXFP4 en los expertos enrutados y 4 bits en el tronco compartido.

Se trata de un modelo de mezcla de expertos (MoE) de大约 64,3B parametros totales con 6,7B parametros activos por token, disenado para tareas de programacion y flujos agenticos. Su ventana de contexto alcanza 1 millon de tokens, soportada por una arquitectura hibrida que combina atencion lineal Gated DeltaProduct, SparseMQA con indexador DSA y decodificacion especulativa MTP de profundidad 3.

La relevancia de esta variante radica en que permite ejecutar localmente en Macs de 64 GB o mas un modelo de escala 64B con contexto de 1M tokens, manteniendo los expertos MXFP4 sin perdida de cuantizacion y ofreciendo velocidades de entre 70 y 81 tokens por segundo incluso a 106.000 tokens de contexto. El checkpoint ocupa 33,6 GiB y el repositorio completo 48,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion lineal Gated DeltaProduct, SparseMQA con DSA, WideResidual de 3 flujos y cabeza MTP |
| Parametros totales | ~64,3B (segun model card; recuento de parametros sin verificar) |
| Parametros activos | ~6,7B |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | MXFP4 (E2M1 + escalas E8M0, bloques de 32) en expertos enrutados; 4 bits (group_size=64) en el tronco compartido; routers, gates, norm y indexador en FP32/BF16 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (license: other, license_name: mistral-5-ecosystem-open-weight-license) |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Tamano del checkpoint | 33,6 GiB |
| Tamano del repositorio | 48,7 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Fecha de creacion | 2026-12-18 |
| Descargas | 720 |
| Likes | 2 |

## Arquitectura y entrenamiento

El modelo base `NemoChonk-Nano-95B-A7B-Preview` emplea una arquitectura MoE llamada `MistralLatentMoE` con 336 expertos enrutados por capa y top-10 en activacion. Sobre esa base, esta variante MLX aplica una poda orientada a programacion: de los 512 expertos del tronco original se retienen 336, seleccionados mediante perfilado de enrutador sobre trayectorias de codigo en TypeScript, Python, Swift y Rust (se reporta retencion de >96,4% de la masa de enrutamiento por capa, sin solapamiento con benchmarks). La cabeza drafter MTP conserva los 512 expertos completos. Los expertos MXFP4 se preservan bit a bit en el formato `mode="mxfp4"` de MLX (`group_size=32, bits=4`) mediante capas `QuantizedSwitchLinear` apiladas de forma `[336, out, in]`, sin recuantizacion adicional.

La arquitectura destaca por combinar atencion lineal Gated DeltaProduct (con 3 contracciones de Householder), capas SparseMQA sin posicionamiento explicito (NoPE) con un indexador DSA top-2048, un mecanismo WideResidual de tres flujos y una cabeza de decodificacion especulativa MTP de profundidad 3. El tronco compartido pasa de BF16 a 4 bits (group_size=64), preservando routers, gates de WideResidual, parametros recurrentes de GDP, convoluciones 1d, capas norm y pesos del indexador DSA en FP32/BF16. No se detallan en la informacion proporcionada datos sobre tokens de entrenamiento, composicion del dataset ni proceso de RLHF o DPO.

## Capacidades

- Generacion de texto orientada a codigo en TypeScript, Python, Swift y Rust (segun el perfilado de trayectorias de programacion).
- Razonamiento multi-paso y flujos agenticos, etiquetados explicitamente con `coding` y `agentic` en los tags del modelo.
- Contexto largo de 1M tokens con cache KV reducida gracias a atencion lineal GDP y SparseMQA con `n_kv_heads = 1` y `head_dim = 256`.
- Decodificacion especulativa integrada mediante cabeza MTP de profundidad 3, con todos los 512 expertos retenidos en el drafter.
- Modo de razonamiento configurable mediante el parametro `reasoning_effort` con valores `"low"`, `"high"` o `"max"`.
- Inferencia local en Apple Silicon con el runner `nemochonk_mlx_runner.py` incluido, con soporte para offloading de expertos a NVMe mediante `SlotCache` y prefetch asincrono.
- Integracion con `mlx-lm` (API de carga `load_nemochonk`) y soporte de chat templates estandar de Mistral.
- No se indica soporte explicito de tool calling, vision, audio ni capacidades multimodales en la informacion disponible.

## Casos de uso

- Asistencia de programacion local en Mac: el modelo puede generar codigo en Rust, Python, TypeScript o Swift directamente en un Mac de 64 GB o 128 GB, con velocidades de ~72-81 tok/s en contexto corto, sin requerir GPU dedicada ni servicio en la nube.
- Analisis de repositorios grandes: gracias a los 1M tokens de contexto y una cache KV de ~0,25 GiB para 106.000 tokens, el modelo puede razonar sobre codebases completas en una sola pasada manteniendo ~70,5 tok/s incluso a 106K tokens.
- Agentes autonomos de desarrollo: con `reasoning_effort` ajustable y perfilado sobre trayectorias agenticas, es adecuado para bucles de planificacion y ejecucion paso a paso en entornos de edicion de codigo.
- Generacion de codigo con especulacion local: la cabeza MTP de profundidad 3 acelera la generacion autoregresiva en tareas de autocompletado intensivo donde el modelo predice tokens de forma repetitiva.
- Prototipado offline y confidencial: al ejecutarse 100% en memoria unificada de Apple Silicon sin dependencias externas, encaja en entornos con requisitos de privacidad donde no se puede enviar codigo a APIs externas.
- Experimentacion en investigacion: util para estudiar arquitecturas hibridas MoE con atencion lineal y decodificacion especulativa en un entorno controlado, dado el runner single-file y el script de patch reproducible para oMLX 0.8.8.
- Offloading de expertos a NVMe: los 422B Flash mencionados en la model card (referencia al modelo base o variantes mayores) pueden ejecutarse en 47-75 GiB de memoria unificada gracias al offloader `SlotCache` con 24 hilos y `os.preadv`, util para escenarios con RAM limitada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona datos de rendimiento de inferencia para el modelo base Nano 95B medidos en un M5 Max de 128 GB: ~72-81 tok/s en contexto corto y ~70,5 tok/s a 106.000 tokens con MTP de profundidad 3. No se proporcionan puntuaciones de HumanEval, MMLU, GSM8K ni similares.

## Requisitos de hardware

- Checkpoint en disco: 33,6 GiB (48,7 GB de repositorio completo).
- Memoria unificada necesaria: 48 GB+ o 64 GB+ para cargar el modelo completo en RAM sin offloading (32,6 GiB de pesos mas overhead de runtime y cache KV).
- Con `offload_fraction=1.0`, todos los expertos residen en RAM; con offloading a NVMe, el modelo puede ejecutarse en 47-75 GiB de memoria unificada (referencia a variantes 422B Flash).
- Cache KV estimada: ~0,25 GiB para 106.000 tokens.
- Recomendacion: Macs con Apple Silicon (M5 Max 128 GB medido para el modelo base; 64 GB como minimo razonable para el port completo).
- Despliegue: MLX nativo via `nemochonk_mlx_runner.py`, `mlx-lm` como API compatible, oMLX 0.8.8 (requiere patch reversible `omlx_088_patch_compact_oqh2.py` por el esquema de config plano `MistralLarge5ForCausalLM`). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en modelo base Nano 95B sobre M5 Max 128 GB: ~72-81 tok/s en contexto corto, ~70,5 tok/s a 106K tokens con MTP depth=3.
- No se proporcionan datos de latencia especificos para este port de 64B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4 (este) | ~64,3B totales / 6,7B activos | 1M | Mistral 5 Ecosystem Open-Weight | MLX, Apple Silicon |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | ~95B totales / 6,7B activos (segun nombre; no detallado) | 1M | Mistral 5 Ecosystem Open-Weight | Repositorio original, formato no especificado |
| Variante 422B Flash (mencionada como referencia) | No disponible | No disponible | No disponible | Requiere offloading NVMe en 47-75 GiB |

No se dispone de datos de comparativas con otros modelos de la misma categoria (por ejemplo, alternativas MoE de codigo de Mistral, DeepSeek o Qwen) en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros (64,3B totales / 6,7B activos) aparece en la model card pero el sistema de Hugging Face lo marca como no verificado.
- La poda de 512 a 336 expertos del tronco se realizo con perfilado especifico de TypeScript, Python, Swift y Rust; el rendimiento en otros lenguajes o dominios puede degradarse y no esta cuantificado.
- El modelo base es un "Preview", por lo que puede haber cambios de comportamiento, calidad no definitiva y cambios de API.
- Licencia `other` con nombre `mistral-5-ecosystem-open-weight-license`: es necesario revisar `LICENSE.md` para entender las condiciones de uso comercial y redistribucion, especialmente la atribucion obligatoria ("2026 - Mistral").
- El modelo es exclusivamente MLX/Apple Silicon: no es ejecutable en GPU NVIDIA, AMD ni CPU convencional sin reconversion y sin perder las optimizaciones especificas de este port.
- El uso en oMLX 0.8.8 falla con `KeyError: 'n_layers'` sin aplicar el patch incluido; el patch debe revisarse antes de aplicarlo en produccion.
- No hay informacion sobre idiomas soportados, sesgos conocidos, tasas de alucinacion ni evaluaciones de seguridad.
- El modelo esta etiquetado como `text-generation`; no se documentan capacidades multimodales ni tool calling explicito.
- El repositorio incluye un runner de un solo archivo con offloading NVMe; su uso en produccion deberia auditarse, al no proceder del autor original del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MrKingLollipop/NemoChonk-Nano-Coder-64B-A7B-MLX-MXFP4
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Licencia: se encuentra en `LICENSE.md` dentro del repositorio de Hugging Face (no se proporciona URL directa en la informacion disponible).
- Runner MLX incluido: `nemochonk_mlx_runner.py` en el repositorio.
- Patch para oMLX 0.8.8: `omlx_088_patch_compact_oqh2.py` en el repositorio.
- Documentacion de MLX: no se proporciona enlace directo en la informacion disponible.
- No se han proporcionado enlaces a papers, blogs, demos ni repositorios adicionales.

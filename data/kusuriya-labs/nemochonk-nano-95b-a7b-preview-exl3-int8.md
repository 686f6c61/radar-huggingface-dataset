# kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8 es una cuantización de tipo EXL3-INT8 del modelo Mistral 5 `Mistral5ForCausalLM` desarrollado por Mistral AI, publicada por el usuario kusuriya-labs. El modelo base es un Mixture-of-Experts (MoE) de 95,2B parámetros totales con 6,7B parámetros activos por token, y esta versión cuantizada reduce el peso en disco a unos 39,96 GiB (42,90 GB) mediante una combinación mixta de EXL3-INT8, Int8W32 y BF16.

La relevancia de esta ficha radica en que el formato de pesos no es compatible con Transformers, vLLM ni ExLlamaV3 estándar: requiere el runtime nativo de `kusuriya-labs/shelf`, cuyo soporte C++ está en fase de despliegue. Se distribuye mediante ramas de Git (`--revision`), con la rama `3.25bpw` como checkpoint principal. El modelo está orientado a generación de texto en inglés y japonés y hereda la licencia Mistral 5 Ecosystem Open-Weight License del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mistral 5, `Mistral5ForCausalLM`) con MTP (multi-token prediction) |
| Parametros totales | 95,2B (98,49B incluyendo MTP según el conteo del repo cuantizado) |
| Parametros activos | 6,7B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8 (3,0 / 3,5 / 6,0 bpw), Int8W32, BF16; media efectiva 3,478 bpw almacenados |
| Idiomas soportados | en, ja |
| Licencia | Mistral 5 Ecosystem Open-Weight License (`license: other`) |
| Formato de pesos | EXL3-INT8 mixto con Int8W32 y BF16 (no safetensors estándar, no GGUF); 6 shards en rama `3.25bpw` |

## Arquitectura y entrenamiento

El modelo base es un Mixture-of-Experts de Mistral 5 con 95,2B parámetros totales y 6,7B activos por token, con atención backbone, expertos enrutados (`w1`, `w2`), expertos compartidos, capas densas FFN en las capas 1 y 3, un indexador DSA (*Lightning Indexer*) en la atención y un módulo MTP (multi-token prediction) que permite decodificación especulativa. La cuantización EXL3-INT8 se realizó con `kusuriya-labs/shelf (tools/quantize/exl3_int8)` (commit `3a5db4ec195cb6c31392fd910f6745c696d836dc`) usando calibración de 64 × 2048 = 131.072 tokens, con `--sigma-reg 0.025`, `--cholesky-precision fp64` y `--svh-refit`.

La asignación de bits es heterogénea: los expertos enrutados `w1` usan 3,0 bpw y `w2` 3,5 bpw (media enrutada 3,25 bpw), mientras que el backbone de atención, FFN densa, expertos compartidos y MTP usan 6,0 bpw. Los embeddings y el LM head se almacenan en `int8_w32` (8,5 bpw efectivos), y las proyecciones latentes MoE, el indexador DSA y las normas/gates se mantienen en BF16. En total el repositorio contiene 30.427 módulos cuantizados y 98.490.560.223 parámetros almacenados.

No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens vistos ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto en inglés y japonés.
- Razonamiento y matemáticas (capacidad heredada del modelo base, sin benchmarks publicados en la información disponible).
- Generación de código (el informe de calidad incluye PPL sobre código: 4,5538 en la versión cuantizada frente a 4,6370 en la referencia FP32).
- Soporte de decodificación especulativa mediante el módulo MTP incluido en el checkpoint.
- Capacidades MoE con 6,7B parámetros activos por token, lo que reduce el coste de inferencia frente a un modelo denso de 95B.
- No se menciona soporte de tool calling, function calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Inferencia de bajo coste en GPUs AMD ROCm: el checkpoint está etiquetado con `rocm` y validado en 4× R9700, por lo que es adecuado para despliegues sobre hardware AMD con el runtime `kusuriya-labs/shelf`.
- Servicio de generación de texto bilingüe inglés-japonés: el modelo está entrenado y validado en ambos idiomas (KLD EN 0,006054, JA 0,008389), útil para asistentes o traducción en esos pares.
- Evaluación de técnicas de cuantización: el repositorio incluye métricas oracle (KLD, Top-1 agreement, PPL) frente a la referencia FP32, lo que lo convierte en un caso de estudio para investigar cuantización extrema (~3,5 bpw) en MoE de 95B.
- Prototipado de decodificación especulativa con MTP: el módulo MTP incluido permite experimentar con speculative decoding en pipelines de investigación.
- Generación de código en entornos con restricciones de memoria: con ~40 GiB de pesos en disco, cabe en configuraciones multi-GPU de gama alta y sirve para tareas de autocompletado o generación de código en inglés.
- Investigación académica sobre modelos MoE de gran escala: al ser una versión cuantizada de un modelo de 95B, permite estudiar el comportamiento de expertos enrutados con recursos limitados.
- Despliegue en clústeres con licencia comercial: siempre que no se superen los umbrales de la licencia (MaaS o ingresos > 1.000 millones USD en 12 meses), puede usarse en productos internos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican métricas de calidad de la cuantización frente a la referencia FP32:

| Metrica | Valor | Notas |
|---|---|---|
| Mean KLD (EN + JA, 64 pos) | 0,007221 | EN: 0,006054; JA: 0,008389 |
| Median KLD | 0,005681 | — |
| Max KLD | 0,052697 | — |
| Top-1 agreement | 95,31% | 61 / 64 posiciones |
| Top-5 overlap | 94,06% | Top-1 de referencia en Top-5 cuantizado: 100,0% |
| PPL EN / JA / Code | 6,0619 / 5,6264 / 4,5538 | Referencia FP32: 5,9933 / 5,7449 / 4,6370 |
| Validación de formato | PASS | 29.959 tensores EXL3 verificados, 0 errores NaN/Inf |

## Requisitos de hardware

- VRAM estimada para inferencia: ~40 GiB para los pesos en la rama `3.25bpw` (39,96 GiB en disco), más overhead de KV cache y activaciones; el modelo base en BF16 requeriría ~190 GB.
- GPU recomendadas: el autor valida en 4× AMD Radeon R9700 (ROCm); no se han publicado pruebas en NVIDIA A100, H100 ni RTX 4090.
- Cabe en GPU consumer: no de forma individual; requiere configuración multi-GPU (por ejemplo, 4× R9700 o equivalente con ≥48 GB agregados).
- Opciones de despliegue: únicamente `kusuriya-labs/shelf` (runtime C++ nativo, en fase de despliegue). No es cargable con Transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8 | 95,2B total / 6,7B activos | no disponible | EXL3-INT8 mixto | Mistral 5 Ecosystem Open-Weight | HF, rama `3.25bpw`, runtime shelf |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95,2B total / 6,7B activos | no disponible | BF16/MXFP4 | Mistral 5 Ecosystem Open-Weight | HF |
| Otros MoE de ~95B (p. ej. Mixtral 8x7B, 46,7B) | 46,7B total / 12,9B activos | 32K | safetensors, GGUF | Apache 2.0 | HF, vLLM, llama.cpp |

La comparación con modelos de la misma categoría (MoE de ~95B) no está disponible en la información proporcionada; la tabla anterior incluye solo referencias del propio repositorio y un modelo MoE de tamaño inferior como referencia de formato y despliegue.

## Limitaciones y advertencias

- Formato no estándar: los pesos EXL3-INT8 (`mul1 = 0x00DCD12D`) no son cargables por Transformers, vLLM ni ExLlamaV3; el runtime `kusuriya-labs/shelf` está en fase de despliegue, lo que limita su uso en producción hoy.
- Licencia restrictiva: bajo la sección 2 de la licencia, si el licenciatario o sus afiliados operan un negocio de Model as a Service (MaaS) o superan 1.000 millones USD de ingresos agregados en 12 meses, deben negociar una licencia comercial separada con Mistral.
- Idiomas limitados a inglés y japonés; no se garantiza rendimiento en castellano ni en otros idiomas.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones de seguridad o sesgos.
- La cuantización introduce degradación medible: KLD medio de 0,007221 y Top-1 agreement del 95,31% frente a la referencia FP32.
- El repositorio `main` solo contiene documentación y licencia; los pesos deben descargarse especificando `--revision 3.25bpw`.
- No se dispone de información sobre longitud de contexto, datos de entrenamiento ni benchmarks estándar del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Runtime de cuantización: https://github.com/kusuriya-labs/shelf
- Licencia: LICENSE.md en el repositorio
- Model card del modelo base: SOURCE_MODEL_CARD.md en el repositorio

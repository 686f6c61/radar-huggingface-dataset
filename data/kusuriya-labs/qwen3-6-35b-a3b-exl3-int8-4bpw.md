# kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw

## Resumen

Qwen3.6-35B-A3B-EXL3-INT8-4bpw es una cuantización de 4 bits por peso (4.0 bpw) del modelo multimodal Qwen/Qwen3.6-35B-A3B, publicada por el usuario kusuriya-labs. El modelo base es un transformer MoE (Mixture of Experts) con arquitectura `Qwen3_5MoeForConditionalGeneration`, 40 capas, 256 expertos y 8 expertos activos por token, y capacidad image-text-to-text. La cuantización emplea el formato EXL3-INT8 con codebook mul24, un esquema propietario que sitúa los pesos decodificados en una rejilla INT8 fija.

El propósito de esta ficha es facilitar la evaluación de una cuantización orientada a hardware AMD ROCm (tag `rocm`), pensada para ejecutarse en GPUs como la Radeon AI PRO R9700 de 32 GiB. El resultado son tres shards safetensors que suman unos 18,1 GiB, lo que permite cargar un modelo de aproximadamente 9.700 millones de parámetros reales en una sola GPU de consumo profesional. La relevancia actual radica en que demuestra la viabilidad de servir modelos MoE multimodales de gran tamaño en hardware AMD con pérdida de calidad medida y documentada.

Es importante subrayar que estos pesos no son compatibles con Transformers, vLLM ni ExLlamaV3 upstream: requieren el runtime `kusuriya-labs/shelf`, ya que el codebook alterado (marcador `.mul1` con valor `0x00DCD12D`) no se decodifica correctamente en las herramientas estándar. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (`Qwen3_5MoeForConditionalGeneration`), 40 capas, 256 expertos, 8 activos por token |
| Parametros totales | 9.719.054.336 (según safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 8 expertos por token (A3B según el nombre del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-INT8, 4.0 bpw (cuerpo), LM head 6 bit, vision tower 6 bit, MTP 4 bit; embeddings, norms, routers MoE y parámetros GDN sin cuantizar |
| Idiomas soportados | en, ja |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (3 shards, ~18,1 GiB; repo 27,3 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas y 256 expertos, de los cuales 8 se activan por token, combinando atención completa con capas GDN (probablemente variantes de atención lineal o state-space). Incluye una torre de visión (164 capas lineales) para entrada image-text-to-text y un bloque MTP (Multi-Token Prediction) con 776 capas lineales, lo que sugiere decodificación especulativa nativa. La cuantización EXL3-INT8 usa un codebook trellis mul24 que fija los pesos decodificados en una rejilla INT8; el proceso se calibró con 128 filas de 1.024 tokens (seed 0) y se validaron los 31.911 tensores EXL3 (todos con `.mul1 = 0x00DCD12D`, sin `.s0`).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base, ya que la model card de esta cuantización no los detalla. La innovación técnica destacable es el propio esquema EXL3-INT8 con codebook mul24, que difiere del EXL3 estándar y exige un runtime específico (`kusuriya-labs/shelf`). El proceso de cuantización se ejecutó con la herramienta EXL3-INT8_Quantizer (commit `3f3c341`, backend Triton, PyTorch 2.14.1+cu130, Triton 3.8.0) en una Google Colab L4 durante unas 9,8 horas.

## Capacidades

- Generación de texto conversacional en inglés y japonés, con plantilla de chat y modo thinking desactivable.
- Entrada multimodal image-text-to-text (torre de visión incluida, aunque su precisión no fue evaluada).
- Razonamiento de múltiples pasos y respuesta a instrucciones (verificado con prompts de capital, haiku y explicación técnica).
- Soporte de decodificación especulativa mediante bloque MTP (incluido a 4 bit, aunque no evaluado en el build de referencia).
- Capacidad MoE con 8 expertos activos por token, orientada a eficiencia de cómputo.
- No se documenta soporte explícito de tool calling ni function calling en la información disponible.
- No se documenta soporte de audio ni otras modalidades más allá de imagen y texto.

## Casos de uso

- Asistente conversacional bilingüe inglés-japonés: el modelo responde con plantilla de chat y thinking desactivable, adecuado para atención al cliente en esos dos idiomas con latencia controlada en una sola GPU.
- Despliegue en hardware AMD ROCm: gracias a sus ~18,1 GiB en 4 bpw, cabe en una Radeon AI PRO R9700 de 32 GiB, lo que permite servir el modelo en estaciones de trabajo con GPUs AMD sin depender de CUDA.
- Procesamiento de documentos con imagen y texto: la torre de visión a 6 bit permite flujos image-text-to-text, aunque debe validarse la precisión de imagen antes de producción.
- Prototipado e investigación de cuantización: sirve como referencia para estudiar el impacto del esquema EXL3-INT8 mul24 frente al BF16 original (KLD medio 0,0572, acuerdo top-1 del 90,63%).
- Generación de contenido creativo breve: la prueba de haiku en inglés demuestra capacidad de composición poética con formato controlado.
- Evaluación comparativa de runtimes: útil para medir throughput y latencia de Shelf frente a otras pilas (decode 136,44 tok/s, prefill 5.298,94 tok/s en el hardware de referencia).
- Experimentación con decodificación especulativa: el bloque MTP a 4 bit permite probar aceleración de inferencia, aunque requiere el flag `--mtp` del runtime shelf-swarm.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Decode (tg 128) | 136,44 tok/s (p50 por token 137,59 tok/s) |
| Prefill (pp 512) | 5.298,94 tok/s (rango 5.296,83–5.321,42) |
| KLD medio vs BF16 | 0,0572 |
| KLD mediano | 0,0160 |
| KLD p99 | 0,518 |
| Acuerdo top-1 | 90,63% |
| Solapamiento top-5 medio | 89,18% |
| Perplejidad BF16 referencia | 5,29 |
| Perplejidad este modelo | 4,68 |

Medido el 2026-12-02 en una Radeon AI PRO R9700 (32 GiB, gfx1201), ROCm 10.2, shelf-swarm `main@6a732098`, KV en BF16, page size 16, timing por eventos GPU. La referencia BF16 se obtuvo con Transformers 5.14.1 en CPU (el original de ~67 GB no cabe en una R9700), por lo que las cifras incluyen diferencias de runtime además de la cuantización. No se publican resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~18,1 GiB para los pesos en 4 bpw; añadir KV cache BF16 y overhead del runtime (la referencia usa 32 GiB en total).
- GPU recomendada: Radeon AI PRO R9700 (32 GiB, gfx1201) validada; cualquier GPU AMD con ROCm 10.2 y al menos 24-32 GiB.
- No se documenta compatibilidad con GPUs NVIDIA en esta ficha; el tag `rocm` y el runtime Shelf sugieren orientación a AMD.
- Cabe en GPUs de consumo profesional con 24 GiB o más, siempre que el runtime Shelf esté disponible.
- Opciones de despliegue: exclusivamente `kusuriya-labs/shelf` (shelf-swarm, shelf-bench); no compatible con vLLM, Transformers ni ExLlamaV3 upstream.
- Latencia y throughput: 136,44 tok/s en decode y 5.298,94 tok/s en prefill sobre R9700; son observaciones de un sistema concreto, no garantías.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw | 9,72B reales (35B-A3B nominal) | no disponible | EXL3-INT8 4 bpw | Apache 2.0 | Solo runtime Shelf |
| Qwen/Qwen3.6-35B-A3B (base BF16) | 35B-A3B | no disponible | BF16 (~67 GB) | Apache 2.0 | Transformers, vLLM |
| Otras cuantizaciones EXL3 estándar del mismo base | 35B-A3B | no disponible | EXL3 estándar | Apache 2.0 | ExLlamaV3 upstream |

La comparativa con modelos de otros fabricantes no está disponible en la información proporcionada. La diferencia clave frente al base BF16 es el tamaño (18,1 GiB frente a ~67 GB) y la pérdida medida (KLD medio 0,0572, top-1 90,63%), a cambio de perder compatibilidad con las pilas estándar.

## Limitaciones y advertencias

- Compatibilidad restringida: no funciona en Transformers, vLLM ni ExLlamaV3 upstream; requiere `kusuriya-labs/shelf` por el codebook mul24 alterado.
- La torre de visión está cuantizada a 6 bit y su precisión no fue evaluada; no se recomienda su uso en producción de image-text-to-text sin validación previa.
- El bloque MTP a 4 bit no fue evaluado con `--mtp` en el build de referencia.
- La comparación de calidad incluye diferencias de runtime (referencia en CPU con Transformers frente a Shelf), por lo que el KLD no aísla únicamente el efecto de la cuantización.
- La perplejidad inferior a BF16 (4,68 frente a 5,29) se midió en solo 1.024 posiciones y no demuestra superioridad de calidad.
- El KLD varía fuertemente por posición (mediana 0,016 frente a media 0,057), con colas hasta p99 de 0,518.
- Idiomas limitados a inglés y japonés; no se documenta soporte de castellano.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo.
- Las cifras de velocidad son observaciones en un sistema compartido con otros procesos, no garantías de rendimiento.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia del runtime Shelf debe verificarse para producción.

## Enlaces

- Hugging Face: https://huggingface.co/kusuriya-labs/Qwen3.6-35B-A3B-EXL3-INT8-4bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Herramienta de cuantización: https://github.com/jyohukuchan/EXL3-INT8_Quantizer
- Runtime requerido: `kusuriya-labs/shelf` (referenciado en la model card; no se proporciona URL directa)
- No se han encontrado papers, blogs ni demos adicionales en la información disponible.

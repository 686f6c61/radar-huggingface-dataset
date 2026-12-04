# AustinM731/gpt-oss-20b-iq4r-v4

## Resumen

GPT-OSS 20B IQ4R-V4 es una cuantización del modelo `openai/gpt-oss-20b` de OpenAI, publicada por el usuario AustinM731, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance, orientado específicamente a GPUs AMD RDNA4 (Radeon AI PRO R9700) y APUs Strix Halo bajo ROCm. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos que combina un tronco de atención en int8 rotado (IQ8R) con expertos enrutados cuantizados a 4 bits mediante GPTQ con códigos de trellis computados (IQR-V4).

El modelo base es un transformer con arquitectura Mixture-of-Experts de 24 capas y 32 expertos con top-4 softmax, atención alterna entre ventana deslizante de 128 tokens y atención completa con sinks aprendidos, y contexto extendido a 131K mediante YaRN. La conversión parte de los pesos originales MXFP4, que se de-cuantizan, se reordenan en `[gate | up]` y se rellenan con ceros de 2880 a 3072 para cumplir los requisitos de alineación del motor radiance 2.x, que retiró el soporte de MXFP4.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de cuantización agresiva (4 bits en expertos, 8 bits en atención) con métricas de fidelidad frente al modelo BF16 de referencia; por otro, muestra el ecosistema emergente de motores de inferencia alternativos optimizados para hardware AMD, un nicho tradicionalmente dominado por CUDA. El checkpoint ocupa 12,65 GiB y mantiene una perplexity prácticamente idéntica a la referencia (ratio 0,997x).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`gptoss`), 24 capas, 32 expertos, top-4 softmax |
| Parametros totales | no disponible (modelo base gpt-oss-20b, ~20B nominales) |
| Parametros activos | no disponible (top-4 de 32 expertos por token) |
| Longitud de contexto | 131K (YaRN); configurado a 32K / 16K en los ejemplos de despliegue |
| Tipos de cuantizacion | IQ8R int8 rotado en tronco de atención; IQR-V4 4-bit computed-trellis GPTQ en expertos; int8 sin rotar en cabeza de salida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.rad` (contenedor propietario del motor radiance); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base `openai/gpt-oss-20b` es un transformer Mixture-of-Experts con 24 capas, 32 expertos y enrutamiento top-4 mediante softmax, con 64 cabezas de consulta y 8 de clave/valor de dimensión 64. La atención alterna capas de ventana deslizante de 128 tokens con capas de atención completa que incorporan sinks aprendidos, y el contexto se extiende hasta 131K mediante YaRN. El formato de chat y de llamada a herramientas es OpenAI Harmony.

Esta conversión concreta no entrena el modelo, sino que lo recuantiza. El proceso parte de los pesos MXFP4 originales, los de-cuantiza, los de-intercala en el layout `[gate | up]` y los rellena con ceros de 2880 a 3072 para satisfacer la restricción `K % 256 == 0` de IQ8R (y `K % 128 == 0` de IQR-V4) que impone radiance 2.x. El padding se compensa con un reescalado exacto de RMSNorm (`w * sqrt(15/16)`, `eps * 15/16 = 9.375e-6`) y se verificó contra `transformers` con el modelo original antes de cuantizar (5 de 5 top-5 siguientes tokens idénticos en orden exacto). Los expertos enrutados usan códigos de trellis computados de 4 bits (IQR-V4, `tcq=16`, `tcq_code=mad`, `fwht128`, `tcq_order=1`) ajustados con GPTQ sobre Hessianos de 131K tokens, con Hessianos agrupados para `gate_up` y por experto más agrupados para `down`. El tronco de atención (`q`, `k`, `v`, `o`) se cuantiza a int8 rotado (IQ8R, grupo 256, escala de fila `u8` + `bf16`, `fwht128`, búsqueda de escala), y la cabeza de salida a int8 sin rotar (grupo 128, escala `bf16`, `logits_gemm_i8`). Norms, sinks de atención, sesgos, pesos del router y embeddings se mantienen en BF16/F32.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base gpt-oss-20b.
- Generación de código, incluyendo el formato de chat y llamada a herramientas OpenAI Harmony, con parser Harmony soportado por el motor.
- Soporte de tool calling / function calling mediante el formato Harmony.
- Capacidades de agente y razonamiento multi-paso (multi-step reasoning) por la arquitectura del modelo base.
- Contexto largo: hasta 131K tokens con YaRN; en los ejemplos de despliegue se configura a 32K (R9700) o 16K (Strix Halo).
- Capacidades multilingües: no disponible (los idiomas no se detallan en la información proporcionada).
- No se documentan capacidades de visión ni audio en esta conversión.

## Casos de uso

- Despliegue en hardware AMD RDNA4: el contenedor `.rad` está pensado para el motor radiance sobre Radeon AI PRO R9700 y Strix Halo, lo que permite servir un MoE de 20B en GPUs AMD sin depender de CUDA; con 1 tarjeta se alcanzan 144,5 tok/s en decodificación mono-flujo a 32K de contexto.
- Servicio de chat multi-turno con contexto largo: gracias a los 131K tokens de ventana (32K configurados en el ejemplo), el modelo puede mantener conversaciones extensas o procesar documentos largos en una sola pasada sin truncar.
- Asistentes con llamada a herramientas: el formato Harmony permite integrar el modelo en pipelines de agentes que invocan APIs, ejecutan código o consultan bases de datos, con parser dedicado en el motor.
- Generación de código en producción: el modelo base está orientado a tareas de código y la conversión mantiene una perplejidad de 6,46 frente a 6,42 de la referencia en el split de código Evol-Instruct-Code, lo que la hace apta para autocompletado y generación en entornos de desarrollo.
- Inferencia por lotes en servidores multi-GPU: con TP=4 sobre cuatro R9700 se alcanzan 643,5 tok/s en decodificación de 4 vías y 19.094 tok/s de prefill, adecuado para cargas de trabajo concurrentes en un servidor de inferencia.
- Prototipado en estaciones de trabajo con APU Strix Halo: con 13,24 GiB de VRAM y 56,4 tok/s en decodificación mono-flujo a 16K, es viable para desarrollo local y pruebas de integración en equipos sin GPU dedicada.
- Evaluación de motores de inferencia alternativos: útil para equipos que comparan radiance frente a vLLM o llama.cpp en hardware AMD, ya que incluye métricas de fidelidad KL y throughput reproducibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card sí incluye métricas de fidelidad de la cuantización frente a la referencia BF16 y de throughput.

Fidelidad (KL frente a referencia BF16, `kld-top: 512`, 28 documentos, 20.888 posiciones):

| Split | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL (cand / ref) |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 20.888 | 0,0316 | 0,0056 | 0,4845 | 90,44% | 35,57 / 35,68 (0,997x) |
| `evol_code_heldout` | 10.461 | 0,0305 | 0,0021 | 0,5274 | 94,21% | 6,46 / 6,42 (1,005x) |
| `wikitext2_test` | 10.427 | 0,0326 | 0,0084 | 0,4735 | 86,65% | 196,97 / 199,29 (0,988x) |

Throughput (`all_vram`, KV en `bf16`, 0 operaciones en host):

| Hardware | Kernel / TP | Contexto | VRAM / tarjeta | Decodificación mono-flujo | Decodificación lote 4 | Prefill (~2,8K) |
|---|---|---:|---:|---:|---:|---:|
| 1× Radeon AI PRO R9700 (`gfx1201`) | `libr4d`, TP=1 | 32K | 17,76 GiB | 144,5 tok/s | 335,0 tok/s | 10.534 tok/s |
| 2× Radeon AI PRO R9700 (`gfx1201`, P2P) | `libr4d`, TP=2 | 32K | 9,01 GiB | 181,9 tok/s | 504,2 tok/s | 14.819 tok/s |
| 4× Radeon AI PRO R9700 (`gfx1201`, P2P) | `libr4d`, TP=4 | 32K | 4,63 GiB | 216,8 tok/s | 643,5 tok/s | 19.094 tok/s |
| Radeon 8060S / Strix Halo (`gfx1151`) | `libhalo`, TP=1 | 16K | 13,24 GiB | 56,4 tok/s | — | — |

## Requisitos de hardware

- VRAM estimada: 17,76 GiB por tarjeta con una R9700 a 32K de contexto; 9,01 GiB con TP=2; 4,63 GiB con TP=4; 13,24 GiB en Strix Halo a 16K.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`, RDNA4) y APU Radeon 8060S / Strix Halo (`gfx1151`) bajo ROCm. No se documenta soporte para GPU NVIDIA en esta conversión.
- Cabe en GPU de consumo: no disponible; el formato `.rad` y los kernels `libr4d` / `libhalo` están orientados a hardware AMD profesional y APUs, no se indica compatibilidad con GPUs de consumo convencionales.
- Opciones de despliegue: únicamente el motor radiance (build con plugin de arquitectura `gptoss` y parser Harmony). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este contenedor.
- Latencia y throughput: 144,5 tok/s mono-flujo y 10.534 tok/s de prefill en una R9700; 216,8 tok/s mono-flujo y 19.094 tok/s de prefill con TP=4; 56,4 tok/s mono-flujo en Strix Halo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GPT-OSS 20B IQ4R-V4 (este) | ~20B (MoE, top-4 de 32) | 131K (32K configurado) | IQ8R + IQR-V4 4-bit GPTQ | Apache 2.0 | Solo motor radiance, contenedor `.rad` |
| `openai/gpt-oss-20b` (original) | ~20B (MoE, top-4 de 32) | 131K | MXFP4 nativo | Apache 2.0 | `transformers`, safetensors, amplio soporte de motores |
| Cuantizaciones GGUF de gpt-oss-20b | ~20B (MoE, top-4 de 32) | 131K | Q4_K_M, Q5_K_M, Q8_0, etc. | Apache 2.0 | llama.cpp, Ollama, amplio ecosistema |

No se dispone de datos de benchmarks comparativos con otras cuantizaciones del mismo modelo en la información proporcionada.

## Limitaciones y advertencias

- Dependencia total del motor radiance: el formato `.rad` no es portable a vLLM, llama.cpp, Ollama ni TGI; requiere una build con plugin `gptoss` y parser Harmony.
- Compatibilidad de hardware restringida a AMD RDNA4 y Strix Halo bajo ROCm; no se documenta soporte para NVIDIA ni para GPUs de consumo.
- La cuantización a 4 bits en expertos introduce desviaciones: el acuerdo top-1 global es del 90,44% y baja al 86,65% en WikiText-2, con KL P99 de 0,4845; en tareas sensibles a la fidelidad de logits puede no ser adecuada.
- El padding de 2880 a 3072 y el reescalado de RMSNorm son transformaciones estructurales; aunque se verificaron contra `transformers`, cualquier cambio en el motor puede romper la equivalencia.
- Riesgo de alucinación y sesgos: heredados del modelo base gpt-oss-20b; no se documentan evaluaciones de sesgo específicas para esta conversión.
- Idiomas soportados: no disponibles; no se puede garantizar un rendimiento multilingüe concreto sin evaluarlo.
- Licencia Apache 2.0 permite uso comercial, pero el contenedor depende de un motor de inferencia cuyo soporte y mantenimiento no están garantizados por OpenAI.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; conviene validar el checkpoint (SHA-256 `f4464432...`) antes de usarlo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AustinM731/gpt-oss-20b-iq4r-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Motor radiance: https://codeberg.org/StillDeadcode/radiance

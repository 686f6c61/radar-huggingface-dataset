# AustinM731/gpt-oss-20b-iq4r-v4

## Resumen

`AustinM731/gpt-oss-20b-iq4r-v4` es una cuantizacion de `openai/gpt-oss-20b` empaquetada en un unico contenedor `.rad` para el motor de inferencia Radiance, orientado a GPUs AMD RDNA4 (Radeon AI PRO R9700, `gfx1201`) y a Strix Halo (`gfx1151`) sobre ROCm. No es un modelo nuevo: es una conversion de pesos del modelo MoE de OpenAI a un formato de cuantizacion mixta que combina un tronco de atencion en int8 rotado (IQ8R) con expertos enrutados en 4 bits mediante trellis computado (IQR-V4) ajustados con GPTQ.

La relevancia practica es de infraestructura: Radiance 2.x retiro el soporte de MXFP4, por lo que el autor des-cuantiza los pesos originales, des-intercala `[gate | up]` y rellena con ceros de 2880 a 3072 dimensiones aplicando un reescalado exacto de RMSNorm (`w * sqrt(15/16)`, `eps = 9.375e-6`) para cumplir los requisitos de alineamiento del kernel (`K % 256 == 0` en IQ8R, `K % 128 == 0` en IQR-V4). El resultado ocupa 12,65 GiB y permite servir un MoE de 24 capas y 32 expertos (top-4 softmax) con 131K de contexto YaRN en una sola GPU de 18 GiB.

El modelo conserva la arquitectura `gptoss` original: atencion alterna entre ventana deslizante de 128 tokens y atencion completa con sinks aprendidos, 64 cabezas de query y 8 de KV con dimension 64, y el formato de chat y tool-calling Harmony de OpenAI. La licencia Apache 2.0 se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (`gptoss`): 24 capas, 32 expertos, top-4 softmax; atencion alterna ventana deslizante de 128 tokens / completa con sinks aprendidos; YaRN |
| Parametros totales | No disponible en la informacion proporcionada (el nombre del modelo indica 20B) |
| Parametros activos | No disponible en la informacion proporcionada |
| Longitud de contexto | 131K (YaRN); configurado a 32K en el ejemplo de servidor y 16K en Strix Halo |
| Tipos de cuantizacion | Mixta: expertos enrutados IQR-V4 4-bit (trellis computado, `tcq=16`, `tcq_code=mad`, `fwht128`, `tcq_order=1`, GPTQ); tronco de atencion IQ8R int8 rotado (`group=256`, escala `bf16`); cabeza de salida int8 sin rotar (`group=128`); normas, sinks, sesgos, router y embeddings en BF16/F32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor `.rad` (Radiance), 12,65 GiB (`13.581.054.304` bytes), SHA-256 `f4464432c42f53abe0c5401d8fdc185e7fb5e81f2669ba617d5704248a249e2b` |

## Arquitectura y entrenamiento

El checkpoint es una conversion del modelo base `openai/gpt-oss-20b`, no un entrenamiento nuevo. La arquitectura es un transformer MoE de 24 capas con 32 expertos y enrutamiento top-4 con softmax, 64 cabezas de query y 8 de KV de dimension 64, atencion alterna entre ventana deslizante de 128 tokens y atencion completa con sinks aprendidos, y extension de contexto mediante YaRN hasta 131K. La cabeza de salida es una matriz `output.weight` cuantizada de forma independiente.

El proceso de cuantizacion tiene tres pasos tecnicos destacables. Primero, de-cuantizacion desde los pesos MXFP4 originales y des-intercalado a `[gate | up]`. Segundo, relleno con ceros de 2880 a 3072 dimensiones con reescalado de RMSNorm matematicamente exacto, verificado contra `transformers` con el modelo original antes de cuantizar (5/5 tokens siguientes identicos en orden de rango). Tercero, ajuste GPTQ de los expertos enrutados contra Hessians de 131K tokens (agregado para `gate_up`, por experto y agregado para `down`), con codigos de trellis computado IQR-V4. El tronco de atencion usa int8 rotado con `fwht128` y busqueda de escala; la cabeza de salida usa int8 sin rotar con `logits_gemm_i8`.

## Capacidades

- Generacion de texto autoregresiva con el formato de chat Harmony de OpenAI.
- Tool calling y function calling nativos mediante el parser Harmony.
- Razonamiento multi-paso y flujos de agente, heredados del modelo base.
- Contexto largo de hasta 131K tokens mediante YaRN (32K en la configuracion de servidor de ejemplo).
- Atencion con sinks aprendidos y ventana deslizante alterna, que reduce el coste de KV en secuencias largas.
- Generacion de codigo, matematicas y texto general (capacidades del modelo base `gpt-oss-20b`).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Vision y audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de inferencia en GPU AMD consumer o de estacion de trabajo: el contenedor `.rad` esta disenado para ROCm sobre RDNA4 (`gfx1201`) y Strix Halo (`gfx1151`), de modo que un MoE de 20B cabe en 17,76 GiB de VRAM con 32K de contexto y ofrece 144,5 tok/s en decodificacion de flujo unico en una R9700.
- Atencion al cliente multi-turno: el contexto de 32K configurado (hasta 131K con YaRN) y el formato Harmony permiten mantener historiales largos y llamadas a herramientas de consulta de pedidos o CRM en una sola sesion.
- Agentes con tool calling en produccion: el parser Harmony soporta el esquema de llamadas a funciones de OpenAI, por lo que el modelo se integra en orquestadores de agentes sin adaptadores adicionales.
- Generacion de codigo asistida en IDE o pipelines: el split de evaluacion `evol_code_heldout` muestra 94,21% de acuerdo top-1 frente a la referencia BF16 con KL medio de 0,0305, lo que indica que la cuantizacion preserva el comportamiento en codigo.
- Procesamiento de documentos largos en local: con 16K de contexto en Strix Halo y 13,24 GiB de VRAM, se pueden resumir o extraer informacion de contratos e informes sin salir del equipo.
- Despliegue multi-GPU con tensor parallelism: con 2 o 4 R9700 en P2P, el modelo escala a 181,9 y 216,8 tok/s por flujo y 504,2 y 643,5 tok/s en lote de 4, adecuado para servir varios usuarios concurrentes.
- Evaluacion comparativa de cuantizaciones: el autor publica metricas KL frente a BF16 sobre 20.888 posiciones, lo que permite usar este checkpoint como referencia reproducible en estudios de perdida de calidad por cuantizacion.

## Benchmarks y rendimiento

Calidad medida con el modo KL de Radiance (`kld-top: 512`) sobre 28 documentos retenidos (20.888 posiciones: WikiText-2 test disjunto y Evol-Instruct-Code con formato Harmony retenido), frente a la referencia BF16:

| Split | Posiciones | KL medio | KL mediana | KL P99 | Acuerdo top-1 | PPL (cand / ref) |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 20.888 | 0,0316 | 0,0056 | 0,4845 | 90,44% | 35,57 / 35,68 (0,997x) |
| `evol_code_heldout` | 10.461 | 0,0305 | 0,0021 | 0,5274 | 94,21% | 6,46 / 6,42 (1,005x) |
| `wikitext2_test` | 10.427 | 0,0326 | 0,0084 | 0,4735 | 86,65% | 196,97 / 199,29 (0,988x) |

Rendimiento (`all_vram`, KV en `bf16`, 0 operaciones en host):

| Hardware | Kernel / TP | Contexto | VRAM / tarjeta | Decodificacion 1 flujo | Decodificacion lote 4 | Prefill (~2,8K prompt) |
|---|---|---:|---:|---:|---:|---:|
| 1x AMD Radeon AI PRO R9700 (`gfx1201`) | `libr4d`, TP=1 | 32K | 17,76 GiB | 144,5 tok/s | 335,0 tok/s | 10.534 tok/s |
| 2x AMD Radeon AI PRO R9700 (`gfx1201`, P2P) | `libr4d`, TP=2 | 32K | 9,01 GiB | 181,9 tok/s | 504,2 tok/s | 14.819 tok/s |
| 4x AMD Radeon AI PRO R9700 (`gfx1201`, P2P) | `libr4d`, TP=4 | 32K | 4,63 GiB | 216,8 tok/s | 643,5 tok/s | 19.094 tok/s |
| AMD Radeon 8060S / Strix Halo (`gfx1151`) | `libhalo`, TP=1 | 16K | 13,24 GiB | 56,4 tok/s | no disponible | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 17,76 GiB en una R9700 con 32K de contexto y KV en `bf16`; 13,24 GiB en Strix Halo con 16K; 9,01 GiB por tarjeta con TP=2 y 4,63 GiB por tarjeta con TP=4.
- GPU recomendadas: AMD Radeon AI PRO R9700 (`gfx1201`) y AMD Radeon 8060S / Strix Halo (`gfx1151`). No hay datos para GPUs NVIDIA en la informacion disponible.
- Cabe en GPU consumer: si, en GPUs AMD RDNA4 con al menos 18 GiB de VRAM para 32K de contexto, y en Strix Halo con memoria unificada para 16K.
- Opciones de despliegue: motor Radiance con el plugin de arquitectura `gptoss` y soporte del parser Harmony; configuracion de servidor con `placement: all_vram`, `max-model-len: 32768`, `max-num-seqs: 4`, `max-num-batched-tokens: 2048`, `kv-cache-dtype: bf16`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 144,5 tok/s (1 flujo) y 335,0 tok/s (lote 4) en una R9700; 216,8 y 643,5 tok/s con TP=4; 56,4 tok/s en Strix Halo; prefill de 10.534 a 19.094 tok/s segun TP.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / motor | Licencia | Rendimiento publicado |
|---|---|---|---|---|---|
| `AustinM731/gpt-oss-20b-iq4r-v4` | 20B (MoE, 32 expertos) | 131K YaRN (32K configurado) | `.rad` / Radiance (ROCm, RDNA4) | Apache 2.0 | KL 0,0316 medio; 144,5 tok/s en 1x R9700 |
| `openai/gpt-oss-20b` (base) | 20B (MoE, 32 expertos) | 131K YaRN | Safetensors MXFP4 / `transformers` | Apache 2.0 | Referencia BF16 del autor; sin datos de throughput en la informacion disponible |
| Otras cuantizaciones de `gpt-oss-20b` | 20B | 131K | GGUF, AWQ, GPTQ (no verificado) | Apache 2.0 | No disponible |

La comparativa se limita al modelo base y a cuantizaciones genericas, porque la informacion proporcionada no incluye datos de otros checkpoints concretos. La diferencia clave frente al original es el formato y el motor: este checkpoint solo es utilizable en Radiance sobre ROCm, mientras que el original se sirve con `transformers` u otros motores compatibles con MXFP4.

## Limitaciones y advertencias

- Dependencia exclusiva de Radiance 2.x con el plugin `gptoss` y el parser Harmony; no es cargable en `transformers`, vLLM, llama.cpp ni Ollama en su formato `.rad`.
- Solo hay datos de rendimiento para GPUs AMD RDNA4 y Strix Halo; el comportamiento en NVIDIA no esta verificado.
- La cuantizacion introduce una perdida medible: 90,44% de acuerdo top-1 global y 86,65% en WikiText-2, con KL P99 de 0,48.
- El relleno de 2880 a 3072 dimensiones con reescalado de RMSNorm es una modificacion estructural; aunque se verifico con 5/5 tokens identicos, no se han publicado evaluaciones de calidad extensas con benchmarks estandar.
- Riesgo de alucinacion inherente al modelo base: no hay datos especificos en la informacion disponible.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; la evaluacion solo cubre ingles (WikiText-2) y codigo.
- Licencia Apache 2.0: permite uso comercial, pero el autor del checkpoint no ofrece garantias ni soporte; el repositorio tiene 22 descargas y 0 likes, por lo que no hay validacion de la comunidad.
- El contexto maximo de 131K depende de YaRN y no se ha medido calidad a esa longitud; las cifras de throughput son a 32K (R9700) y 16K (Strix Halo).

## Enlaces

- Hugging Face: https://huggingface.co/AustinM731/gpt-oss-20b-iq4r-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Motor Radiance: https://codeberg.org/StillDeadcode/radiance
- Licencia: https://huggingface.co/AustinM731/gpt-oss-20b-iq4r-v4/blob/main/LICENSE

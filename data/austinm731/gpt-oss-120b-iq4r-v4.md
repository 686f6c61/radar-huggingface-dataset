# AustinM731/gpt-oss-120b-iq4r-v4

## Resumen

GPT-OSS 120B IQ4R-V4 es una cuantización del modelo openai/gpt-oss-120b, publicada por el usuario AustinM731, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 (Radeon AI PRO R9700) y plataformas Strix Halo con ROCm. No se trata de un modelo nuevo, sino de una conversión de pesos del modelo original de OpenAI: el trunk de atención se almacena en int8 rotado (IQ8R) y los expertos enrutados en 4 bits mediante GPTQ con códigos de trellis computados (IQR-V4).

El modelo base es un transformer de tipo Mixture-of-Experts con 36 capas, 128 expertos por capa con top-4 softmax, atención alternando ventana deslizante de 128 tokens y atención completa con sinks aprendidos, y contexto extendido a 131K mediante YaRN. La conversión requirió de-cuantizar los pesos originales MXFP4, des-intercalar el layout `[gate | up]` y rellenar con ceros de 2880 a 3072 dimensiones aplicando un reescalado exacto de RMSNorm para mantener la equivalencia matemática.

La relevancia de esta ficha es doble: por un lado documenta una vía de despliegue de gpt-oss-120b sobre hardware AMD consumer y profesional, un nicho con pocas opciones maduras; por otro, expone un pipeline de cuantización poco habitual (trellis GPTQ sobre expertos, int8 rotado en atención) con métricas de fidelidad KL frente a la referencia BF16. El repositorio ocupa 69,1 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `gptoss` (transformer MoE, 36 capas, 128 expertos, top-4 softmax) |
| Parametros totales | no disponible (modelo base gpt-oss-120b) |
| Parametros activos | no disponible (top-4 de 128 expertos por capa) |
| Longitud de contexto | 131K (YaRN); configuraciones de servicio a 16K, 32K y 131K |
| Tipos de cuantizacion | Expertos enrutados: 4 bits IQR-V4 (trellis GPTQ); trunk de atencion: int8 rotado IQ8R; cabeza de salida: int8 no rotado; normas, sesgos, embeddings y router en BF16/F32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | contenedor `.rad` (radiance); no hay safetensors ni GGUF en el repo |
| Tamano del archivo | 64,31 GiB (69.054.034.272 bytes) |
| SHA-256 | `6575cac5a4e7f31818fa38a2c7e178c8cc04c99a479dda2421a374120e017182` |
| Cabezas / dimension | 64 cabezas Q, 8 cabezas KV, 64 dimensiones por cabeza |
| Atencion | ventana deslizante de 128 tokens alternada con atencion completa, sinks aprendidos |
| Formato de chat | OpenAI Harmony (chat y tool-call) |
| Motor de inferencia | radiance 2.x con plugin `gptoss` y parser Harmony |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del gpt-oss-120b de OpenAI: un transformer decoder-only con mezcla de expertos, 36 capas, 128 expertos por capa y enrutamiento top-4 con softmax. La atención alterna capas de ventana deslizante de 128 tokens con capas de atención completa, incorpora sinks de atención aprendidos y emplea 64 cabezas de consulta frente a 8 de clave/valor con dimensión 64. El contexto se extiende hasta 131K tokens mediante YaRN. El formato de conversación y de llamada a herramientas es OpenAI Harmony.

La conversión realizada por AustinM731 no reentrena el modelo, sino que transforma los pesos originales en MXFP4 a un formato servible por radiance 2.x, que retiró el soporte de MXFP4 y exige que la dimensión K sea múltiplo de 256 para IQ8R y de 128 para IQR-V4. Para ello se de-cuantizaron los pesos, se des-intercaló el layout `[gate | up]` y se rellenó de 2880 a 3072 dimensiones con ceros, compensando con un reescalado exacto de RMSNorm (`w * sqrt(15/16)`, `eps * 15/16 = 9,375e-6`). Los expertos enrutados se ajustaron con GPTQ contra Hessianos de 131K tokens (pooled en `gate_up`, por experto y pooled en `down`), usando códigos de trellis de 4 bits (`tcq=16`, `tcq_code=mad`, `tcq_rows=64`, `fwht128`, `tcq_order=1`). El trunk de atención (`q`, `k`, `v`, `o`) se cuantizó a int8 rotado con grupo 256, escala `u8` más `bf16` por fila y búsqueda de escala; la cabeza de salida se dejó en int8 no rotado con grupo 128 y `logits_gemm_i8`. No se documenta ningún proceso de RLHF o DPO adicional en esta conversión.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados del modelo base gpt-oss-120b.
- Generación de código y resolución de problemas matemáticos, con soporte nativo de llamada a herramientas en formato Harmony.
- Tool calling y function calling mediante el parser Harmony incluido en radiance.
- Flujos de agente y razonamiento encadenado, con soporte de etiquetas think del formato Harmony.
- Contexto largo de hasta 131K tokens, útil para documentos extensos y conversaciones multi-turno prolongadas.
- Capacidades multilingües: no documentadas en la información disponible.
- Visión y audio: no disponibles en esta conversión.
- Inferencia por lotes (hasta 4 secuencias concurrentes según la configuración de ejemplo).

## Casos de uso

- Despliegue de gpt-oss-120b en hardware AMD RDNA4: el contenedor `.rad` permite servir el modelo con radiance sobre Radeon AI PRO R9700 sin necesidad de convertir pesos a GGUF ni recurrir a CUDA, cubriendo un hueco de tooling en el ecosistema ROCm.
- Estaciones de trabajo con Strix Halo y 128 GiB de memoria unificada: la configuración `all_vram` con `max-model-len: 32768` permite ejecutar el modelo íntegramente en memoria unificada, adecuado para prototipado local sin GPUs dedicadas.
- Servicio con una sola GPU de 32 GiB: el modo `expert_tiered` con `host-pool-mib: 65536` descarga parte de los expertos a RAM del host, habilitando inferencia a 36,4 tok/s en una R9700 con al menos 64 GiB de RAM.
- Atención al cliente automatizada: el contexto de 131K y el formato Harmony permiten gestionar conversaciones multi-turno con historial extenso y llamadas a APIs internas de soporte.
- Generación de código en pipelines: el soporte de tool calling y el formato Harmony facilitan integrar el modelo en flujos de CI/CD para revisión de parches, generación de tests o explicación de errores de compilación.
- Procesamiento de documentos largos: con 131K tokens de contexto se pueden resumir o extraer información de contratos, informes técnicos o bases de código completas en una sola pasada.
- Investigación en cuantización: las métricas de fidelidad KL publicadas y el pipeline de trellis GPTQ sirven como referencia para estudiar el impacto de esquemas de cuantización agresivos sobre MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica métricas de fidelidad frente a la referencia BF16 y de throughput.

| Split | Posiciones | KL media | KL mediana | KL P99 | Acuerdo top-1 | PPL (cand / ref) |
|---|---:|---:|---:|---:|---:|---:|
| Todos | 20.888 | 0,0714 | 0,0131 | 1,0794 | 86,04 % | 79,09 / 72,58 (1,090x) |
| wikitext2_test | 10.427 | 0,0395 | 0,0124 | 0,4920 | 84,19 % | 124,17 / 114,22 (1,087x) |
| evol_code_heldout | 10.461 | 0,1033 | 0,0147 | 1,7528 | 87,88 % | 50,45 / 46,19 (1,092x) |

| Hardware | Colocación / TP | Contexto | Huella de memoria | Decode 1 stream | Decode batch 4 | Prefill (~2,8K) |
|---|---|---:|---|---:|---:|---:|
| 4x Radeon AI PRO R9700 (gfx1201, P2P) | all_vram, TP=4 | 32K | 18,20 GiB VRAM/tarjeta | 145,2 tok/s | 405,4 tok/s | 12.191 tok/s |
| 4x Radeon AI PRO R9700 (gfx1201, P2P) | all_vram, TP=4 | 131K | 24,95 GiB VRAM/tarjeta | 145,2 tok/s | 404,3 tok/s | 12.233 tok/s |
| 2x Radeon AI PRO R9700 (gfx1201, P2P) | expert_tiered, TP=2 | 32K | 31,20 GiB VRAM + 5,93 GiB RAM/tarjeta | 122,8 tok/s | 298,5 tok/s | 8.991 tok/s |
| 1x Radeon AI PRO R9700 (gfx1201) | expert_tiered, TP=1 | 16K | 28,05 GiB VRAM + 35,67 GiB RAM | 36,4 tok/s | no disponible | ~1.520 tok/s |

## Requisitos de hardware

- VRAM estimada: 18,20 GiB por tarjeta con 4x R9700 en TP=4 y contexto de 32K; 24,95 GiB por tarjeta con contexto de 131K; 28,05 GiB en una sola R9700 con contexto de 16K y descarga de expertos a RAM.
- GPU recomendadas: AMD Radeon AI PRO R9700 (gfx1201, RDNA4) con enlaces P2P para TP=2/4; plataformas Strix Halo con 128 GiB de memoria unificada.
- Cabe en GPU consumer: sí, en una R9700 de 32 GiB con al menos 64 GiB de RAM de sistema en modo `expert_tiered`; no se documenta compatibilidad con GPUs NVIDIA ni con ROCm fuera de RDNA4.
- Opciones de despliegue: exclusivamente radiance 2.x con plugin `gptoss` y parser Harmony; no hay pesos GGUF, por lo que llama.cpp, Ollama, vLLM o TGI no son compatibles con este repositorio.
- Latencia y throughput: 145,2 tok/s en decode de un solo stream con 4x R9700; 405,4 tok/s en batch de 4; prefill de 12.191 tok/s con prompt de ~2,8K tokens; 36,4 tok/s en una sola R9700 con expertos descargados a RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| openai/gpt-oss-120b (original) | no disponible (MoE 120B) | 131K | safetensors MXFP4 | apache-2.0 | NVIDIA / CUDA, vLLM, TGI |
| AustinM731/gpt-oss-120b-iq4r-v4 | no disponible (MoE 120B) | 131K | `.rad` (radiance) | apache-2.0 | AMD RDNA4 / Strix Halo, ROCm |
| Alternativas GGUF de gpt-oss-120b | no disponible | 131K | GGUF | apache-2.0 | CPU + GPU mixto, llama.cpp |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de benchmarks que permitan contrastar con otras familias de tamaño similar. La diferencia principal frente al original es el formato de pesos y el motor de inferencia: el original se sirve con MXFP4 en ecosistemas CUDA, mientras que esta conversión exige radiance y hardware AMD RDNA4. Frente a las alternativas GGUF, la ventaja es el rendimiento en GPUs AMD con TP y P2P; la desventaja es la dependencia de un único motor y la ausencia de soporte en herramientas estándar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al heredar el modelo base, arrastra los sesgos de gpt-oss-120b.
- Riesgo de alucinación: inherente al modelo base; la cuantización añade una degradación medible (KL media de 0,0714 y PPL 1,090x frente a BF16), con mayor desviación en la cola (KL P99 de 1,0794 en el conjunto global).
- El split `evol_code_heldout` omite `<|channel|>analysis` antes de `<|channel|>final`, lo que sitúa al modelo fuera de distribución y eleva tanto la PPL de referencia como la KL de cola; la mediana se mantiene en 0,0147.
- Limitaciones de contexto: el contexto máximo útil es 131K, pero las configuraciones de servicio publicadas usan 16K o 32K; superar esos valores requiere memoria adicional.
- Limitaciones de idioma: no se documentan los idiomas soportados; no hay garantía de calidad fuera de los idiomas cubiertos por el modelo base.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base openai/gpt-oss-120b y del motor radiance.
- Dependencia de hardware y software: solo funciona con radiance 2.x en AMD RDNA4 o Strix Halo; no hay pesos en safetensors ni GGUF en el repositorio, lo que impide usarlo con vLLM, TGI, llama.cpp u Ollama.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (29 de noviembre de 2026), por lo que no hay validación comunitaria independiente.
- El relleno de 2880 a 3072 dimensiones con ceros y el reescalado de RMSNorm son transformaciones matemáticamente exactas según el autor, pero no han sido verificadas por terceros.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AustinM731/gpt-oss-120b-iq4r-v4
- Modelo base: https://huggingface.co/openai/gpt-oss-120b
- Motor radiance: https://codeberg.org/StillDeadcode/radiance

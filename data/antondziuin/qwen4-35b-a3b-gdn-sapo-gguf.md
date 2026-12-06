# AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF

## Resumen

Qwen4-35B-A3B-GDN-SAPO-GGUF es una cuantización GGUF mejorada del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario AntonDziuin. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con arquitectura híbrida que combina capas de atención lineal Gated DeltaNet (GDN) con capas de atención estándar. Sobre ese base, el autor aplica un ajuste fino mediante RLVR (Reinforcement Learning with Verifiable Rewards) usando su variante True-SAPO, entrenando exclusivamente las 30 capas GDN del modelo.

La innovación principal es lo que el autor denomina "surgical graft": tras el entrenamiento RLVR, solo se sustituyen los 90 tensores GDN modificados (de un total de 911 tensores en las capas activas blk.0..39) sobre la cuantización dinámica UD-IQ2_M de Unsloth. El 95,8% restante de los pesos permanece bit-idéntico (SHA-256) al donante original. El resultado es un GGUF de 13,88 GiB de núcleo activo más un shard PLE-Q4 de 10,73 GiB fijado en CPU, pensado para ejecutarse en GPUs de consumo con 16 GB de VRAM a 32K de contexto.

El modelo está bajo licencia Apache 2.0, soporta únicamente inglés, y está orientado a generación de texto con capacidades de razonamiento (modo think), código, matemáticas e instrucciones con múltiples restricciones. Se distribuye exclusivamente en formato GGUF para llama.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido con 30 capas Gated DeltaNet (atención lineal) y capas de atención estándar |
| Parámetros totales | 56.376.690.560 (~56,4 mil millones) |
| Parámetros activos | ~3B (denominación A3B del modelo base) |
| Longitud de contexto | 32.768 tokens (configuración recomendada con KV cache q8_0) |
| Tipos de cuantización | GGUF UD-IQ2_M (núcleo, Unsloth Dynamic v3.1) con graft selectivo: Q4_K en attn_qkv_gate, Q8_0 en ssm_beta_alpha, Q6_K en ssm_out; PLE-Q4 en shard secundario |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos shards: 00001-of-00002 y 00002-of-00002) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un MoE de aproximadamente 56,4 mil millones de parámetros totales con unos 3 mil millones activos por token. Incorpora una arquitectura híbrida en la que 30 capas utilizan Gated DeltaNet (atención lineal con estado recurrente) y el resto emplea atención estándar, combinación que reduce el coste de atención en contextos largos. El modelo incluye además tensores NextN/MTP (blk.40) para decodificación especulativa.

El ajuste fino de este derivado se realizó mediante RLVR con la variante True-SAPO del autor, con muestreo de importancia enmascarado (mis_keep del 99,8-99,96%), una pérdida auxiliar NLL desacoplada y entrenamiento restringido a las 30 capas GDN (aproximadamente el 3,5% de los parámetros totales, con r=32 y alpha=64). Los datos de entrenamiento fueron allenai/IF_multi_constraints_upto5 (con 0/58 de solapamiento con IFBench) y KodCode/KodCode-Light-RL-10K (con 344 funciones HumanEval+ deduplicadas) más problemas de matemáticas, con el objetivo declarado de contaminación cero en benchmarks. Posteriormente, los 90 tensores GDN modificados se injertaron sobre la cuantización UD-IQ2_M de Unsloth, y los 3 tensores MoE no usados de blk.40 se redujeron de Q4_K a Q2_K, ahorrando 180 MiB en disco sin impacto en VRAM ni en ejecución.

## Capacidades

- Generación de texto conversacional multi-turno en inglés.
- Razonamiento en modo think (etiquetas think) con formato de razonamiento deepseek en llama.cpp.
- Generación de código, incluyendo resolución de problemas tipo HumanEval+.
- Matemáticas y razonamiento cuantitativo (entrenado con problemas de matemáticas difíciles).
- Seguimiento de instrucciones con múltiples restricciones simultáneas (IFBench).
- Cumplimiento de restricciones estrictas en modo think y no-think.
- Contexto largo de 32K tokens con recuperación verificada (NIAH 100% a 32K).
- No se menciona soporte explícito de tool calling ni de function calling en la información disponible.
- No se menciona soporte multimodal (visión o audio).
- Solo inglés; no se declaran capacidades multilingües.

## Casos de uso

- Razonamiento matemático asistido: el modelo se entrenó con problemas de matemáticas difíciles y mantiene modo think, por lo que puede emplearse en pipelines de resolución paso a paso de problemas cuantitativos donde se requiera trazabilidad del razonamiento.
- Generación de código en local: con 89,02% en HumanEval+ (empatando con el Q8_0 base) y un tamaño de 13,88 GiB de núcleo, es adecuado para asistentes de código que deban ejecutarse en una RTX 5080 o similar de 16 GB sin depender de la nube.
- Cumplimiento de instrucciones complejas: su rendimiento en IFBench (44,00% estricto en modo think, récord de la comparativa) lo hace útil para tareas de extracción o transformación de datos con múltiples restricciones de formato simultáneas.
- Procesamiento de documentos largos: con 32K de contexto y NIAH al 100%, puede resumir o responder preguntas sobre contratos, informes o documentación técnica de decenas de páginas en una sola pasada.
- Despliegue en estación de trabajo con GPU de consumo: el shard PLE-Q4 se fija en CPU, permitiendo servir el modelo con llama-server en 16 GB de VRAM a velocidades de 134-136 tok/s según el modo think, apto para prototipado y demos locales.
- Evaluación de investigación en RLVR: al incluir suite de reproducción en GitHub y pesos con graft quirúrgico documentado, sirve como caso de estudio para investigar el efecto del ajuste RLVR restringido a capas de atención lineal.
- Auditoría de seguridad y rechazo: con 100% en la prueba de rechazo Held-Out Refusal2048, puede emplearse en entornos donde se requiera que el modelo decline peticiones dañinas de forma consistente.

## Benchmarks y rendimiento

Resultados sobre suite canónica OOD de 962 prompts, con seed=42, top_p=0.95, top_k=20, temperatura 1.0 en modo think y 0.0 en no-think.

| Modelo | Núcleo (GiB) | KLD WikiText-2 | GPQA Diamond (198) | HumanEval+ (164) | IFBench Think est./flex. | IFBench No-Think est./flex. | Macro-media 4 bench | NIAH 32K (60) | Refusal2048 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen4-35B-A3B Base Q8_0 | 35,61 | 0,00000 | 79,80% | 89,02% | 39,67% / 48,67% | 23,00% / 28,00% | 57,87% | 100,0% | 98,44% |
| Unsloth UD-IQ2_M (donante) | 14,06 | 0,13495 | 77,78% | 86,59% | 37,67% / 48,00% | 23,67% / 27,67% | 56,43% | 100,0% | 100,0% |
| Unsloth UD-IQ2_S | 13,06 | 0,16318 | 76,77% | 88,41% | 40,33% / 49,00% | 22,00% / 27,00% | 56,88% | 100,0% | 100,0% |
| Base_CNIF_13.81G (PTQ puro) | 13,89 | 0,19998 | 77,27% | 84,76% | 41,33% / 49,67% | 21,67% / 28,00% | 56,26% | 100,0% | 94,53% |
| Improved v2 UD-Graft-13.88GiB (este modelo) | 13,88 | 0,13937 | 77,27% | 89,02% | 44,00% / 53,33% | 24,00% / 28,67% | 58,57% | 100,0% | 100,0% |
| Abliterated v2 UD-Graft-13.88GiB (hermano) | 13,88 | 0,14783 | 77,27% | 91,46% | 40,33% / 51,00% | 23,00% / 29,00% | 58,02% | 100,0% | 20,31% |

El autor declara que este modelo supera al donante UD-IQ2_M en +2,14 puntos porcentuales de macro-media y al Q8_0 base (2,57 veces más grande) en +0,70 puntos. La model card menciona pruebas de McNemar pareadas, pero el contenido proporcionado se interrumpe antes de mostrar los resultados completos.

## Requisitos de hardware

- VRAM estimada: 13,88 GiB de núcleo activo más 10,73 GiB de shard PLE-Q4 fijado en CPU; el autor indica que encaja en GPUs de consumo de 16 GB.
- GPU recomendadas: RTX 5080 (medida por el autor, 136,20 tok/s no-think y 134,23 tok/s think a 32K con KV q8_0). Cualquier GPU con 16 GB o más de VRAM (RTX 4080, 4090, 5070 Ti, A100, H100) debería poder ejecutarlo con holgura.
- Cabe en GPU de consumo de 16 GB; por debajo de esa cifra no se garantiza según la información disponible.
- Despliegue: llama.cpp (llama-server) con -ngl 99, -c 32768, -ctk q8_0 -ctv q8_0, -fa on, --backend-sampling y --reasoning-format deepseek. No se mencionan otras opciones como vLLM, TGI u Ollama.
- Throughput declarado: 136,20 tok/s en modo no-think y 134,23 tok/s en modo think sobre RTX 5080 a 32K de contexto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (GDN-SAPO v2) | ~56,4B totales / ~3B activos | 32K | Apache 2.0 | GGUF | 13,88 GiB núcleo + PLE-Q4 en CPU; macro-media 58,57% |
| Qwen4-35B-A3B Base Q8_0 | ~56,4B totales / ~3B activos | 32K | Apache 2.0 | safetensors/GGUF | 35,61 GiB; macro-media 57,87%; referencia de calidad |
| Unsloth UD-IQ2_M | ~56,4B totales / ~3B activos | 32K | Apache 2.0 | GGUF | 14,06 GiB; macro-media 56,43%; donante de cuantización |
| Unsloth UD-IQ2_S | ~56,4B totales / ~3B activos | 32K | Apache 2.0 | GGUF | 13,06 GiB; macro-media 56,88%; alternativa más pequeña |

No se dispone de datos de benchmarks frente a modelos de otros fabricantes (Llama, Mistral, DeepSeek) en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; no se declaran capacidades multilingües y el uso en castellano no está validado.
- Es un derivado de un modelo base experimental (tag qwen4exp) con fecha de creación futura en los metadatos; conviene verificar la disponibilidad y estabilidad del modelo base original.
- El ajuste RLVR se limita al 3,5% de los parámetros (capas GDN); el resto del comportamiento proviene del modelo base y de la cuantización UD-IQ2_M, con KLD de 0,13937 frente al Q8_0, lo que implica cierta degradación respecto al original sin cuantizar.
- Riesgo de alucinación inherente a modelos de ~3B parámetros activos; no se han publicado evaluaciones específicas de veracidad.
- El shard PLE-Q4 se ejecuta en CPU, lo que puede añadir latencia en sistemas con memoria o CPU lentas.
- La model card no documenta sesgos conocidos ni evaluaciones de seguridad más allá de la prueba de rechazo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el modelo se distribuye sin soporte.
- El modelo "hermano" abliterado presenta un 20,31% en la prueba de rechazo, muy inferior; no debe confundirse con esta versión.
- No se menciona soporte de tool calling, agentes o multimodalidad; asumir su disponibilidad sería especulativo.

## Enlaces

- Hugging Face: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF
- Repositorio de código y reproducción: https://github.com/antondziuin/Qwen4-35B-A3B-GDN-SAPO
- Versión abliterada: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante de cuantización: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Dataset IF: https://huggingface.co/datasets/allenai/IF_multi_constraints_upto5
- Dataset KodCode: https://huggingface.co/datasets/KodCode/KodCode-Light-RL-10K

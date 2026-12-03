# geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head

## Resumen

`geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head` es una cuantización de 3 bits del modelo `Qwen/Qwen3.8-27B` de Alibaba, publicada por el usuario geudrik. El objetivo es reducir el peso del modelo base a aproximadamente 3 bits por peso (bpw) manteniendo una divergencia KL baja respecto al maestro en BF16, de modo que el modelo pueda servirse en GPUs de consumo con VRAM limitada sin degradar en exceso la calidad de generación.

La cuantización emplea el formato EXL3 (ExLlamaV3) para el tronco del transformer, un `lm_head` en FP8 hardware (`float8_e4m3fn`) y embeddings de tokens en 4 bits simétricos con grupo 64 (`q4_g64_sym`). Se carga en vLLM mediante el plugin `vllm-exl3-dense` v0.3.3 y está pensada para GPUs Blackwell (SM120). El autor reporta una KL media de 0.12630 sobre un conjunto de evaluación de 60.433 tokens, inferior a la de otras cuantizaciones de 3 bpw comparadas.

El modelo base Qwen3.8-27B es un transformer híbrido con arquitectura Gated DeltaNet (48 capas) más atención clásica (16 capas), con decodificación especulativa MTP. Esta ficha describe únicamente los datos publicados en la model card del autor; los detalles del modelo base no incluidos en ella se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido (48 capas Gated DeltaNet + 16 capas de atención) sobre Qwen3.8-27B; cuantización EXL3 del tronco |
| Parametros totales | 7.088.355.056 (según safetensors del repo cuantizado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128k tokens (evaluado en el estrato `s3_long_ctx` a 128k; contexto nativo del base no disponible) |
| Tipos de cuantizacion | EXL3 3.00 bpw (tronco), FP8 `float8_e4m3fn` (`lm_head`), `q4_g64_sym` 4 bits grupo 64 (embeddings de tokens); existe build compañera de 2.50 bpw |
| Idiomas soportados | no disponible (la evaluación incluye un estrato `s2_rare_facts_cjk`, lo que sugiere cobertura de CJK, pero no se detalla la lista) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (11.43 GiB en disco; 10.60 GiB de pesos de lenguaje y MTP en VRAM) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura híbrida compuesta por 48 capas Gated DeltaNet (atención lineal con estado recurrente) y 16 capas de atención clásica, con decodificación especulativa mediante MTP (multi-token prediction). La cuantización parte de los pesos BF16 originales, preservando los parámetros de decaimiento `A_log` en FP32 exacto, y aplica EXL3 con `--scaled_hessian` de exllamav3 v1.6.8 sobre un conjunto de calibración con estado de 720.896 tokens: 288 filas de 2.048 tokens de código, matemáticas, herramientas y multilingüe, más 8 filas de 16.384 tokens de contexto largo.

La asignación de bits por tensor es idéntica en todos los brazos de 3.00 bpw evaluados (receta `recipe_3.00bpw.yaml`), lo que permite aislar el efecto del encoder, los datos de calibración, las matrices Hessian y el formato del `lm_head`. El autor justifica el uso de FP8 para el `lm_head` (proyección de vocabulario de 248.320 x 5.120) frente a EXL3 de 8 bits: ocupan la misma memoria (1.185 GiB), añaden una KL despreciable (0.00077 frente a 0.00015 nats) y empatan en decodificación monoflujo (0.86 ms), pero a tamaño de lote 256 el `cutlass_scaled_mm` de vLLM ejecuta en 1.43 ms frente a 4.79 ms de EXL3 de 8 bits (3.35x más rápido). El plugin deduplica además el `lm_head` FP8 entre el modelo base y `Qwen3_5MTP` (1.185 GiB ahorrados) y los embeddings `q4_g64_sym` (1.739 GiB ahorrados). No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas: evaluado en el estrato `s1_math_physics` con KL de 0.12728 en el agregado de texto.
- Código y uso de herramientas: evaluado en el estrato `s0_code_tools` (KL 0.18878), lo que implica soporte de tool calling en el modelo base.
- Contexto largo: evaluado a 128k tokens (`s3_long_ctx`, KL 0.08496) con seguimiento de aguja verificado en 22.788 tokens de prefill.
- Decodificación especulativa MTP (`MTP=k3`): paridad funcional con `MTP=off` verificada (30/32 rollouts greedy bit-exactos, 2/32 casi-empates estrictos).
- Multilingüe: el conjunto de evaluación incluye hechos raros en CJK (`s2_rare_facts_cjk`); lista completa de idiomas no disponible.
- Capacidades multimodales del base: el conjunto de evaluación incluye un estrato `s4_multimodal`, aunque no se detalla el alcance.

## Casos de uso

- Despliegue en GPU de consumo con 16-24 GiB: el build de 3.00 bpw ocupa 11.43 GiB en disco y 10.60 GiB de pesos en VRAM, por lo que cabe en tarjetas como RTX 4090 o RTX 5090 dejando espacio para caché KV FP8 y estado Gated DeltaNet.
- Asistente de código en local: el soporte de tool calling y el bajo KL en el estrato `s0_code_tools` (0.18878) permiten integrarlo en pipelines de CI/CD o en editores sin depender de API externa.
- Procesamiento de documentos largos: con contexto de hasta 128k tokens y KL de 0.08496 en ese régimen, es adecuado para resumen y extracción sobre contratos, informes o bases de código extensas.
- Servicio de inferencia con vLLM: el plugin `vllm-exl3-dense` v0.3.3 y el `lm_head` FP8 acelerado con `cutlass_scaled_mm` (1.43 ms a lote 256) lo hacen viable para servir varios usuarios concurrentes en una sola GPU Blackwell.
- Razonamiento matemático y físico asistido: útil en entornos educativos o de investigación donde se requiere privacidad y no se puede enviar datos a la nube.
- Experimentación con cuantización de bajo bitrate: sirve como referencia reproducible (receta YAML, evaluación KL sobre 60.433 tokens) para investigadores que estudien el régimen de 2-3 bpw.
- Atención al cliente automatizada en local: conversaciones multi-turno con contexto largo y latencia de decodificación de 110,45 tok/s medida en el test de estrés con 26.788 tokens.

## Benchmarks y rendimiento

Evaluación de divergencia KL contra el maestro BF16 de `Qwen/Qwen3.8-27B` sobre 60.433 tokens en seis estratos, más deriva del estado recurrente Gated DeltaNet a 128k:

| Checkpoint | KL global (6 estratos) | KL texto (5 estratos) | `s0` Código/Herramientas | `s3` contexto 128k | Deriva GDN 128k |
|---|---|---|---|---|---|
| Este modelo (3.00bpw-fp8head) | 0.12630 | 0.12728 | 0.18878 | 0.08496 | 0.1608 |
| `arm2` (EXL3 4 bits, mismo encoder) | 0.12574 | 0.12665 | 0.18739 | 0.08576 | 0.1610 |
| `arm3` (YAQA 1-sided) | 0.13471 | 0.13634 | 0.19703 | 0.10100 | 0.1763 |
| `arm1` (`cal_trace`) | 0.14338 | 0.14563 | 0.24497 | 0.08402 | 0.1633 |
| `SCP_3.00bpw` (upstream) | 0.15029 | 0.15186 | 0.25640 | 0.07980 | 0.1527 |
| `arm4` (YAQA 2-sided) | 0.16289 | 0.16459 | 0.22848 | 0.12829 | 0.2082 |
| `NariQ 3.0bpw` (GGUF) | 0.19662 | 0.20097 | 0.25639 | 0.14691 | 0.2133 |

Cualificación en vLLM en vivo (plugin v0.3.3):

| Prueba | Resultado |
|---|---|
| KL estricta `short4` | 0.12546 nats (0.786x de `SCP_3.00bpw` en 0.15961; 0.830x de `QUASAR-NVFP4` 4 bits en 0.15108) |
| Tasa de cambio de top-1 | 4.87% (frente a 5.75% de `NVFP4`) |
| Paridad `MTP=k3` vs `MTP=off` | 30/32 rollouts bit-exactos, 2/32 casi-empates (≤0.5 nats); 1.539/1.540 tokens teacher-forced coinciden en top-1 |
| Estrés con tope de VRAM 16.5 GiB | 26.788 tokens totales recordados con precisión a 110,45 tok/s |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: 10.60 GiB de pesos de lenguaje y MTP; 11.43 GiB totales en disco. En el test con tope de 16.5 GiB se midieron 15.65 GiB de proceso con 2.05 GiB de caché KV FP8 y caché Gated DeltaNet en FP16.
- GPU recomendadas: Blackwell SM120 (el tag `blackwell`/`sm120` indica que el plugin está optimizado para esa generación); el build compañero de 2.50 bpw está pensado para tarjetas de 16 GiB.
- GPU de consumo: cabe en tarjetas de 16 GiB o más (el build de 2.50 bpw reporta 14.30 GiB de proceso a 26.8k de contexto); el de 3.00 bpw requiere margen adicional para caché KV.
- Opciones de despliegue: vLLM con el plugin `vllm-exl3-dense` v0.3.3 (Apache-2.0). No se mencionan llama.cpp, Ollama ni TGI en la información disponible.
- Rendimiento medido: 110,45 tok/s en decodificación tras un prefill de 22.788 tokens; 0.86 ms por paso en decodificación monoflujo con `MTP=k3`; 1.43 ms en `cutlass_scaled_mm` a M=256.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL global | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (3.00bpw-fp8head) | 7,09B (cuantizado) | 128k | 0.12630 | Apache-2.0 | safetensors EXL3 + FP8 |
| `SCP_3.00bpw` (upstream) | no disponible | no disponible | 0.15029 | no disponible | EXL3 |
| `NariQ 3.0bpw` (GGUF) | no disponible | no disponible | 0.19662 | no disponible | GGUF (9.43 GiB texto) |
| `QUASAR-NVFP4` (4 bits) | no disponible | no disponible | 0.15108 (KL `short4` en vivo) | no disponible | NVFP4 |
| Build compañera 2.50 bpw | no disponible | 26.8k medido | 0.20775 | Apache-2.0 | safetensors EXL3 + FP8 |

## Limitaciones y advertencias

- Cuantización de 3 bits: la KL de 0.12630 implica una divergencia no nula respecto al maestro BF16; la tasa de cambio de top-1 es del 4.87%, relevante en tareas de alta precisión.
- Dependencia de hardware: los tags `blackwell` y `sm120` y el uso de `cutlass_scaled_mm` sugieren que el rendimiento óptimo requiere GPUs Blackwell; en generaciones anteriores el plugin puede no funcionar o degradar.
- Dependencia de software: requiere vLLM con el plugin `vllm-exl3-dense` v0.3.3; no hay soporte documentado para llama.cpp, Ollama u otros runtimes.
- Idiomas: la lista de idiomas soportados no está publicada; la evaluación solo cubre un estrato CJK parcial.
- Sesgos y alucinaciones: no se documentan en la información disponible; al ser una cuantización del base, hereda los del modelo original, que tampoco se detallan.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse la licencia del modelo base `Qwen/Qwen3.8-27B` para producción.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de los resultados reportados por el autor.
- El repositorio no incluye datos de benchmarks de tareas estándar, solo métricas de divergencia KL.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head
- Build compañera de 2.50 bpw: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-2.50bpw-fp8head
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Receta de cuantización: `recipe_3.00bpw.yaml` (incluida en el repositorio)
- Resumen de cualificación: `qualification_summary.json` (incluido en el repositorio)

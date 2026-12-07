# geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head

## Resumen

Qwen3.8-27B-EXL3-3.00bpw-fp8head es una cuantización de 3 bits del modelo Qwen3.8-27B publicada por el usuario geudrik en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una conversión directa de los pesos BF16 del modelo base de Qwen a un trunk EXL3 de 2.9998 bits por peso, con un lm_head en FP8 y embeddings de 4 bits. El objetivo es reducir el peso en disco y en VRAM hasta unos 10,6 GiB de pesos de lenguaje y MTP, manteniendo una fidelidad alta respecto al profesor original medida en KL divergence.

La relevancia de esta ficha está en que documenta una técnica de cuantización agresiva (3 bits) con evaluación controlada contra el modelo original, algo poco habitual en el ecosistema. El autor reporta una KL media de 0,12220 sobre un conjunto de 60.433 tokens en seis estratos, frente a 0,15029 de la cuantización upstream SCP_3.00bpw y 0,19662 de NariQ 3.0bpw. Está pensada para servir el modelo en vLLM sobre GPUs Blackwell (SM120) con el plugin vllm-exl3-dense.

El modelo base Qwen3.8-27B es, según la información disponible, un transformer con capas Gated DeltaNet (atención recurrente híbrida), visión y Multi-Token Prediction (MTP). El checkpoint cuantizado conserva esas capacidades pero las empaqueta en un formato específico que requiere el plugin mencionado, no es un GGUF ni un safetensors estándar cargable por transformers sin más.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención recurrente) y MTP; cuantización EXL3 dense |
| Parametros totales | 6.855.333.760 (según safetensors del repo cuantizado); el modelo base se denomina 27B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 128k (evaluado en el estrato s3_long_ctx a 128k); contexto activo probado a 26,8k en la variante 2.50bpw |
| Tipos de cuantizacion | EXL3 3.00 bpw (2.9998) en trunk; lm_head FP8 e4m3fn per-row; embeddings q4_g64_sym; pesos de visión 4-bit; A_log en F32 |
| Idiomas soportados | no disponible (la model card no los enumera) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (requiere plugin vllm-exl3-dense v0.3.4 para vLLM) |

## Arquitectura y entrenamiento

El checkpoint es una cuantización, no un entrenamiento. El autor parte de los pesos BF16 de Qwen/Qwen3.8-27B (commit 37561816e66b5b9153b1b64c10968c18c1e6f4a0) y los convierte a un trunk EXL3 de 2.9998 bits por peso con 400 matrices de trunk que coinciden con la receta recipe_3.00bpw.yaml. El lm_head se guarda en float8_e4m3fn por fila, los embeddings de tokens en 4 bits simétrico grupo 64 (q4_g64_sym), los pesos de visión en 4 bits y los 48 tensores A_log de Gated DeltaNet en F32 exacto.

La innovación técnica principal es el proceso de calibración y evaluación. El autor sustituye el conjunto cal_trace de 444k tokens y 2.048 de longitud por una mezcla stateful de 720.896 tokens con longitudes 2k y 16k, y usa exllamav3 v1.6.8 con --scaled_hessian. Compara varias alternativas (arm1 a arm4, incluyendo variantes YAQA de una y dos caras) y elige la que minimiza la KL. Además, justifica el uso de FP8 en el lm_head frente a EXL3 de 4 y 8 bits con mediciones de latencia en SM120: FP8 logra 0,00077 nats de delta KL, 0,86 ms en decode M=1 y 1,43 ms en prefill M=256, frente a 4,79 ms del EXL3 de 8 bits. El plugin vllm-exl3-dense v0.3.4 deduplica el lm_head FP8 y los embeddings entre el modelo base y el módulo MTP, ahorrando 1,185 GiB y 0,629 GiB respectivamente.

## Capacidades

- Generación de texto y conversación multi-turno, según el pipeline text-generation y la etiqueta conversational.
- Razonamiento, código y matemáticas: el modelo base Qwen3.8-27B está evaluado en estratos s0_code_tools y s1_math_physics, y la cuantización preserva esas capacidades con KL de 0,19411 en código y herramientas.
- Capacidades multimodales: el checkpoint incluye pesos de visión en 4 bits y se evalúa en el estrato s4_multimodal.
- Contexto largo: evaluado hasta 128k tokens (estrato s3_long_ctx) con deriva de estado recurrente Gated DeltaNet de 0,1567.
- Tool calling y function calling: el estrato s0_code_tools sugiere soporte de herramientas; el autor menciona explícitamente "structured tool calls" como motivo para no usar 4 bits en el lm_head.
- Decodificación especulativa mediante MTP (Multi-Token Prediction), con el módulo Qwen3_5MTP incluido y deduplicado en VRAM.
- Soporte multilingüe: no disponible en detalle; el estrato s2_rare_facts_cjk indica cobertura de chino, japonés y coreano en la evaluación.
- Modo thinking: no confirmado en la información disponible.

## Casos de uso

- Despliegue en GPUs de 16 GiB con contexto amplio: el autor indica que esta variante de 3.00 bpw ocupa 10,60 GiB de pesos de lenguaje y MTP en VRAM, dejando espacio para KV cache; para 16 GiB con más margen recomienda la variante 2.50bpw (13,69 GiB activos a 26,8k de contexto).
- Servicio de chat multi-turno en vLLM: con el plugin vllm-exl3-dense y el módulo MTP se puede activar decodificación especulativa, lo que reduce la latencia de generación en cargas conversacionales.
- Generación de código asistida: el modelo conserva tool calling y un lm_head FP8 que preserva los logits de tokens raros de herramientas e identificadores, adecuado para asistentes de código integrados en IDE o CI/CD.
- Procesamiento de documentos largos: la ventana de 128k permite resumir o extraer información de contratos, informes o expedientes sin trocear, con deriva recurrente controlada (0,1567 en el estrato de 128k).
- Análisis multimodal de capturas o documentos escaneados: los pesos de visión en 4 bits permiten tareas de image-to-text dentro del mismo checkpoint.
- Evaluación e investigación de cuantización: al incluir la receta, el conjunto de calibración y las métricas KL por estrato, sirve como referencia reproducible para estudiar el impacto de 3 bits en modelos híbridos con DeltaNet.
- Inferencia en estaciones Blackwell (RTX PRO 6000, SM120): el checkpoint está cualificado en esa arquitectura con el contenedor indicado, lo que facilita el despliegue en entornos de workstation profesional.

## Benchmarks y rendimiento

Los datos disponibles son métricas de fidelidad de cuantización (KL divergence), no benchmarks de tareas estándar como MMLU o HumanEval.

| Checkpoint | KL global (6 estratos) | KL texto (5 estratos) | s0 código/herramientas | s3 contexto 128k | Deriva GDN 128k |
|---|---|---|---|---|---|
| Este modelo (3.00bpw-fp8head v2) | 0,12220 | 0,12344 | 0,19411 | 0,08895 | 0,1567 |
| arm2 (4-bit EXL3 head) | 0,12574 | 0,12665 | 0,18739 | 0,08576 | 0,1610 |
| arm3 (YAQA 1 cara) | 0,13471 | 0,13634 | 0,19703 | 0,10100 | 0,1763 |
| arm1 (cal_trace control) | 0,14460 | 0,14563 | 0,25200 | 0,08275 | 0,1633 |
| Upstream SCP_3.00bpw | 0,15029 | 0,15186 | 0,25640 | 0,07980 | 0,1527 |
| arm4 (YAQA 2 caras) | 0,16289 | 0,16459 | 0,22848 | 0,12829 | 0,2082 |
| NariQ 3.0bpw (GGUF) | 0,19662 | 0,20097 | 0,25639 | 0,14691 | 0,2133 |

Además, el autor reporta una KL live en vLLM short4 de 0,12297, un 23,0% inferior a SCP_3.00bpw (0,15961) y un 18,6% inferior a QUASAR-NVFP4 de 4 bits (0,15108). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 10,60 GiB para pesos de lenguaje y MTP; 10,99 GiB en disco. El lm_head FP8 ocupa 1,185 GiB y los embeddings q4 0,629 GiB, ambos deduplicados con MTP.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (SM120) es la plataforma cualificada; también tarjetas Blackwell de 16 GiB según el autor, aunque para 16 GiB recomienda la variante 2.50bpw.
- Cabe en GPU consumer: sí, en GPUs con al menos 16 GiB (RTX 4080/4090/5080, RTX PRO 6000). No cabe en GPUs de 8 o 12 GiB con contexto largo.
- Opciones de despliegue: vLLM con el plugin vllm-exl3-dense v0.3.4 (requerido); no es compatible con llama.cpp, Ollama ni TGI según el formato EXL3 y las etiquetas del repo.
- Latencia y throughput: el autor mide 0,86 ms en decode M=1 y 1,43 ms en prefill M=256 solo para el lm_head FP8; no se publican cifras globales de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KL global (6 estratos) | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (EXL3 3.00bpw fp8head) | 6,86B en safetensors (base 27B) | 128k | 0,12220 | apache-2.0 | safetensors + plugin vLLM |
| Upstream SCP_3.00bpw | base 27B | 128k | 0,15029 | apache-2.0 | EXL3 |
| NariQ 3.0bpw | base 27B | no disponible | 0,19662 | no disponible | GGUF |
| QUASAR-NVFP4 4 bits | base 27B | no disponible | 0,15108 (short4) | no disponible | NVFP4 |

No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, Qwen3.8-27B en BF16 o cuantizaciones de 4 bits de otros autores) más allá de las métricas KL reportadas.

## Limitaciones y advertencias

- Es una cuantización de 3 bits: aunque la KL sea baja, hay pérdida de fidelidad respecto al BF16, especialmente en tokens raros, herramientas y símbolos; el autor lo reconoce al justificar el lm_head FP8.
- Requiere el plugin vllm-exl3-dense v0.3.4 y una versión concreta de vLLM; no funciona con transformers estándar, llama.cpp ni Ollama.
- Cualificado únicamente en NVIDIA Blackwell SM120; el rendimiento en otras arquitecturas (Ampere, Hopper, Ada) no está documentado.
- Riesgo de alucinación: no se han publicado evaluaciones de veracidad ni de sesgos en la información disponible.
- Idiomas soportados no documentados; la evaluación incluye CJK pero no se detalla cobertura multilingüe.
- La licencia apache-2.0 del checkpoint no exime de verificar la licencia del modelo base Qwen/Qwen3.8-27B, que puede tener condiciones adicionales.
- El número de parámetros en safetensors (6,86B) no coincide con la denominación 27B del modelo base; conviene validar el conteo real antes de dimensionar despliegues.
- El checkpoint es reciente (diciembre de 2026) y tiene muy pocas descargas (54) y cero likes, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-3.00bpw-fp8head
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Variante 2.50bpw: https://huggingface.co/geudrik/Qwen3.8-27B-EXL3-2.50bpw-fp8head
- Receta de cuantización: recipe_3.00bpw.yaml (incluida en el repo)
- Resumen de cualificación: qualification_summary.json (incluido en el repo)
- Contenedor vLLM usado: ghcr.io/local-inference-lab/vllm:karmic-kraken-beta-20261020 (referenciado en la model card)

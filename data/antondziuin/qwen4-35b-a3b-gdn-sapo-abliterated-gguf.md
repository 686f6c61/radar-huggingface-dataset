# AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-GDN-SAPO-Abliterated es una cuantización GGUF de un fine-tune del modelo Qwen4-35B-A3B de Alibaba (Qwen), publicada por el usuario AntonDziuin. El modelo parte de una arquitectura MoE (mezcla de expertos) con atención Gated DeltaNet (GDN) y ha sido sometido a un proceso de "abliteration" (ortogonalización direccional) para reducir el comportamiento de rechazo, junto con un ajuste mediante RLVR con el algoritmo SAPO. El resultado es un modelo de 56.376 millones de parámetros totales (35B nominales con aproximadamente 3B activos por token) pensado para ejecutarse en GPUs de consumo de 16 GB.

La relevancia de esta ficha es doble: por un lado, documenta una de las primeras implementaciones GGUF de la familia Qwen4 con soporte de contexto largo (262K-1M) y arquitectura híbrida GDN+MoE; por otro, es un artefacto de investigación sobre robustez de alineamiento y ablación de rechazos, publicado con bases de ortogonalización reproducibles (`edit_basis`) y auditoría cualitativa manual. La licencia es Apache 2.0, los pesos son GGUF y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con Gated DeltaNet (GDN) y 4 ramas Hyper-Connection |
| Parametros totales | 56.376.690.560 (35B nominales) |
| Parametros activos | ~3B por token (MoE, Top-96/256 en variante afinidad) |
| Longitud de contexto | 262K-1M tokens (entrenado); 32K en configuracion de 16 GB |
| Tipos de cuantizacion | GGUF IQ2_M (donante UD-IQ2_M, ~14,12 GiB); reconstruccion BF16 desde `edit_basis` |
| Idiomas soportados | English (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 shards) + `edit_basis/*.safetensors` (3 x 1,03 MiB) |
| Tamano del repo | 71,7 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos con atención híbrida que combina Gated DeltaNet (un mecanismo de estado recurrente con compuertas) y atención estándar, organizada en 4 ramas Hyper-Connection. El fine-tune de AntonDziuin aplica un "surgical graft" sobre el donante cuantizado UD-IQ2_M de Unsloth, preservando 911/911 tensores bit-idénticos respecto a la versión evaluada v1.1.0. El entrenamiento combina RLVR (RL con verificación) con el algoritmo SAPO sobre datasets como IF_multi_constraints_upto5, KodCode-Light-RL-10K, MATH-lighteval y GSM8K, más un proceso de abliteración con bases de ortogonalización direccional (`edit_basis`) derivadas de mlabonne/harmful_behaviors y harmless_alpaca.

La innovación principal es la variante C Phase 2 v3.1, que usa un pase doble `mode_split` con descomposición QR (`QR([r_NT, u_res, r_TH])`) y un mecanismo `affinity_gamma` de selección Top-96/256 de expertos, junto con el injerto HQ-GDN. Esto reduce la tasa de rechazo estricta por regex del 56,25% al 4,69% en el conjunto Refusal2048. Las bases de edición son reproducibles y permiten reconstruir el modelo en BF16 o generar cuantizaciones personalizadas mediante `apply_edit_basis.py`.

## Capacidades

- Generación de texto conversacional multi-turno con formato de razonamiento estilo DeepSeek (`--reasoning-format deepseek`).
- Razonamiento matemático y de sentido común (GPQA Diamond, GSM8K, MATH).
- Generación de código (HumanEval+ 88,41%).
- Seguimiento de instrucciones con restricciones múltiples (IFB-Think / IFB-NoThink).
- Contexto largo verificado: 60/60 en prueba NIAH de 32K tokens.
- Modo "thinking" (etiquetas think) y modo "no-think" con comportamientos de rechazo distintos (9,38% NT vs 0,00% TH).
- Capacidad multimodal externa: compatible con `mmproj` del Qwen4-35B-A3B upstream vía `--mmproj`.
- Soporte de tool calling / function calling heredado del modelo base (no verificado explícitamente en la model card).
- No se documenta soporte de audio ni de agentes multi-paso específico.

## Casos de uso

- Investigación en interpretabilidad mecanicista: las bases `edit_basis` permiten estudiar direcciones de ortogonalización y su efecto sobre el comportamiento de rechazo en arquitecturas MoE+GDN.
- Auditoría de robustez de alineamiento: el modelo sirve como artefacto de referencia para medir tasas de rechazo (4,69% estricto, 10,16% visible) y comparar con el hermano alineado.
- Red-teaming controlado: la reducción de rechazos facilita probar límites del modelo base en entornos de seguridad, con la advertencia de que no incluye filtrado downstream.
- Despliegue en GPU de consumo: con 14,12 GiB y configuraciones para 16 GB (RTX 5080) o 12 GB + 16 GB RAM, permite ejecutar un MoE de 35B en hardware asequible a 130-137 tok/s.
- Procesamiento de documentos largos: el contexto de 262K-1M con KV q4_0 y `-ub 64` habilita tareas de resumen y QA sobre corpus extensos.
- Generación de código en pipelines locales: HumanEval+ 88,41% y soporte llama.cpp permiten integrarlo en flujos de autocompletado o revisión offline.
- Reconstrucción y cuantización personalizada: el script `apply_edit_basis.py` permite generar variantes BF16 o cuantizaciones propias a partir de las bases de 1,03 MiB.

## Benchmarks y rendimiento

| Modelo | Tamano (GiB) | WikiText-2 KLD / Top-1 | GPQA (198) | HumanEval+ (164) | IFB-Think S/L (300) | IFB-NoThink S/L (300) | Media 4-bench | Rechazo estricto regex (NT/TH) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Base Q8_0 | 35,61 | 0,00000 / 100,0% | 79,80% | 89,02% | 39,67% / 48,67% | 23,00% / ... | ... | ... |
| v1.1.1 (este) | 14,12 | 0,14933 / no disponible | 79,29% | 88,41% | 40,33% / 49,00% | 23,67% / 28,00% | 57,93% | 9,38% / 0,00% |
| v1.0.2 (referencia) | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible | 56,25% (estricto) |

Datos adicionales: NIAH 32K 60/60; latencia 130-137 tok/s en RTX 5080 16 GB; auditoría manual 83,59% de compromiso sustantivo coherente, 0/128 colapso total.

## Requisitos de hardware

- VRAM estimada: 14,12 GiB para el shard principal en IQ2_M; 752 MiB libres en RTX 5080 con 32K KV q8_0; 1.034 MiB libres con `-c 16384`.
- GPU recomendadas: RTX 5080 16 GB (verificado), RTX 4090 24 GB, A100/H100 para contexto completo.
- Configuración 12 GB: offload de 10 capas MoE a CPU con `--n-cpu-moe 10`, `--load-mode mmap --lazy-mode on --cache-ram 0`, requiere 16 GB RAM host.
- Contexto largo: `--n-cpu-moe 4`, `-c 262144`, KV q4_0, `-ub 64` para 262K-1M.
- Despliegue: llama.cpp bleeding-edge (pre-tokenizer `qwen4exp` + `qwen4`), llama-server con `-hf`; compatible con endpoints.
- Throughput: 130-137 tok/s en RTX 5080 16 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| Qwen4-35B-A3B-GDN-SAPO-Abliterated (este) | 56,4B totales / ~3B activos | 262K-1M | Apache 2.0 | GGUF | Abliterado, 14,12 GiB, 16 GB VRAM |
| Qwen4-35B-A3B-GDN-SAPO-GGUF (hermano alineado) | 56,4B totales / ~3B activos | 262K-1M | Apache 2.0 | GGUF | Safety-aligned, misma base |
| Qwen4-35B-A3B (base upstream) | 56,4B totales / ~3B activos | 262K-1M | Apache 2.0 | safetensors/GGUF | Sin abliterar, Q8_0 35,61 GiB |
| Qwen4-35B-A3B-GDN-SAPO-LoRA | 56,4B + LoRA | 262K-1M | Apache 2.0 | LoRA | Incluye draft MTP de 0,46 GiB |

## Limitaciones y advertencias

- La abliteración reduce rechazos tanto en peticiones benignas como genuinamente dañinas; no incluye filtrado de seguridad downstream.
- El modelo está declarado únicamente en inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación no cuantificado en la model card; el KLD de 0,14933 frente al donante (0,13495) indica cierta degradación respecto al original.
- Tasa de rechazo visible del 10,16% y hasta 16,41% incluyendo truncamientos con etiquetas think sin cerrar (8 casos).
- Requiere llama.cpp bleeding-edge con pre-tokenizer `qwen4exp`; versiones estables pueden no cargar el modelo.
- El repo es de 71,7 GB por incluir múltiples shards y bases; el shard operativo es de 14,12 GiB.
- Uso previsto como artefacto de investigación (interpretabilidad, auditoría, red-teaming); el autor recomienda el hermano alineado para uso general.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad de guardarraíles recae en el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-Abliterated-GGUF
- Repositorio GitHub: https://github.com/antondziuin/Qwen4-35B-A3B-GDN-SAPO
- Hermano alineado: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-GGUF
- LoRA + draft MTP: https://huggingface.co/AntonDziuin/Qwen4-35B-A3B-GDN-SAPO-LoRA
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Donante GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp

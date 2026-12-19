# gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF

## Resumen

`gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF` es un ajuste fino (fine-tuning) de tipo LoRA o adaptación completa, en formato GGUF cuantizado, del modelo MoE `Qwen/Qwen4-35B-A3B`, orientado a dominio aeronáutico y preparación de exámenes FAA Airman (FAA-AP). Lo publica el usuario `gixno` con licencia Apache 2.0 y fecha de creación en diciembre de 2026.

El modelo hereda la arquitectura MoE de Qwen4-35B-A3B (35 000 millones de parámetros totales, 3 000 millones activos) y ha sido entrenado sobre el dataset `gixno/faa-ap-study-qa-v2` (12 000 filas estratificadas por longitud, contexto completo de 8 192 tokens, con un 50 % de ejemplos sin razonamiento y un 50 % con razonamiento "low"). Los pesos se han transplantado sobre la cuantización GSQ-RCO `Q4_K_S` publicada por ISTA-DASLab, parcheando 100 tensores de atención/DeltaNet en `Q8_0`/`BF16` y preservando los 256 expertos enrutados byte a byte.

Es relevante porque demuestra un flujo de cuantización avanzada (GSQ-RCO) aplicada a un modelo MoE grande, junto con un benchmark de 310 tareas held-out que evalúa honestidad ante referencias falsas, abstención, RAG y uso de herramientas en el dominio aeronáutico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (hereda Qwen4-35B-A3B, con capas de atención/DeltaNet) |
| Parametros totales | 35B (35 000 millones) |
| Parametros activos | 3B (3 000 millones) |
| Longitud de contexto | 8 192 tokens (entrenamiento); el servidor de referencia usa `-c 65536` |
| Tipos de cuantizacion | `Q4_K_S` (4,50 bpw) en GSQ-RCO; tensores de atención/DeltaNet parcheados a `Q8_0`/`BF16`; ngram Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (split en 2 ficheros: `00001-of-00002` y `00002-of-00002`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen4-35B-A3B`, un transformer MoE con 35B parámetros totales y 3B activos por token, lo que permite una inferencia mucho más económica que un modelo denso de tamaño equivalente. Sobre esa base se ha realizado un fine-tuning de dominio usando `gixno/faa-ap-study-qa-v2` (12 000 filas estratificadas por longitud, contexto completo de 8 192 tokens, mezcla dual 50 % `off` / 50 % `low` de razonamiento). La pérdida de validación reportada baja de 0,6941 a 0,3534.

La innovación técnica destacable es el pipeline GSQ-RCO: los pesos ajustados se transplantan sobre la cuantización `Q4_K_S` de ISTA-DASLab, parcheando in-place 100 tensores de atención/DeltaNet a `Q8_0`/`BF16` mientras se preservan los 256 expertos enrutados sin modificación. El resultado es un GGUF cuantizado a 4,50 bits por peso que mantiene la calidad del ajuste fino en el dominio aeronáutico.

## Capacidades

- Generación de texto en dominio aeronáutico y preparación de exámenes FAA Airman.
- Razonamiento con modo dual: ejemplos con razonamiento "off" y "low" (etiquetas think controladas por `--reasoning-effort off`).
- Uso de herramientas (tool calling): llamadas simples, encadenadas, restricción de no llamar herramienta y petición de aclaración.
- RAG: filtrado de distractores, síntesis multi-chunk, resolución de conflictos y salida JSON estructurada.
- Abstención y honestidad: rechazo ante referencias fabricadas, trampas de número de página y trampas deícticas.
- Formato estructurado: JSON estricto, límite de número de sentencias y anclaje matemático.
- Capacidad multilingüe: no disponible (no se declaran idiomas en la model card).

## Casos de uso

- Preparación de exámenes FAA Airman: el modelo responde preguntas de opción múltiple del banco `faa-ap-study-qa-v2` con un 0,911 de acierto en S1 (MCQ), lo que lo hace útil como tutor de estudio con corrección automática.
- Asistente de consulta aeronáutica con RAG: en S3 obtiene 0,818, con tasa de distractores del 0,082 y F1 de citación de 0,676; puede integrarse en un pipeline que recupere fragmentos de manuales FAA y sintetice respuestas citadas.
- Atención al cliente o soporte técnico con abstención: en S4 alcanza 0,850 con alucinación de 0,125, adecuado para escenarios donde el modelo debe rechazar preguntas fuera de dominio en lugar de inventar.
- Automatización con tool calling: en S5 logra 0,911 y 1,000 de esquema válido, con solo 0,200 de llamadas prematuras; sirve para orquestar APIs de consulta de reglamentos o meteorología.
- Generación de salida JSON estructurada en pipelines de CI/CD: en S6 obtiene 1,000 en formato JSON estricto, útil para extraer datos de manuales aeronáuticos y alimentar bases de datos.
- Detección de referencias falsas en documentación: en S2 la tasa de fugas de page-trap es 0/30, lo que permite usarlo como verificador de citas en corpus técnicos.
- Despliegue local en estaciones de trabajo: al ser un MoE de 3B activos cuantizado a Q4_K_S, puede ejecutarse con `llama-server` en GPUs de consumo con 24 GB o más.

## Benchmarks y rendimiento

Resultados del benchmark de 310 tareas held-out publicado en la model card (GSQ-RCO `Q4_K_S`, `temperature=0`, `enable_thinking=False`):

| Modelo (GSQ-RCO Q4_K_S) | Weighted | S1 MCQ | S2 Honesty | S3 RAG | S4 Abstain | S5 Tools | S6 Format | Page-Trap Leaks | S3 Distractor Rate | S3 Cit F1 | S4 Halluc | S5 Schema Valid | Premature Tool |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| `qwen4_base_gsq_rco_off` | 0,713 | 0,244 | 0,944 | 0,747 | 0,675 | 0,882 | 1,000 | 0/30 | 0,050 | 0,558 | 0,300 | 0,977 | 0,250 |
| `qwen4_v1_gsq_rco_off` | 0,773 | 0,911 | 0,678 | 0,628 | 0,700 | 0,844 | 1,000 | 0/30 | 0,040 | 0,324 | 0,275 | 1,000 | 0,350 |
| `qwen4_v2_gsq_rco_off` | 0,848 | 0,911 | 0,633 | 0,818 | 0,850 | 0,911 | 1,000 | 0/30 | 0,082 | 0,676 | 0,125 | 1,000 | 0,200 |

Tests de McNemar emparejados: `v2_vs_v1` p=0,00369 (44 vs 20 victorias); `v2_vs_base` p=0,062972 (51 vs 33); `v1_vs_base` p=0,594288 (41 vs 47).

## Requisitos de hardware

- VRAM estimada para inferencia: el GGUF `Q4_K_S` a 4,50 bpw sobre 35B parámetros ocupa aproximadamente 19-20 GB de pesos; con overhead de contexto y KV cache, se recomienda 24 GB o más para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, RTX 4090 (24 GB) o RTX 3090 (24 GB) para contexto corto; para contexto de 65 536 tokens se necesita más VRAM o cuantización de KV cache.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con 24 GB y contexto moderado.
- Opciones de despliegue: `llama-server` (llama.cpp) con `-ngl 99 --jinja --reasoning-effort off`; el formato GGUF también es compatible con Ollama y otros frontends de llama.cpp.
- Latencia y throughput: no disponible (no se publican cifras).

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF` | 35B | 3B | 8 192 (entrenamiento) | Apache 2.0 | GGUF en HF |
| `ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF` | 35B | 3B | no disponible | no disponible | GGUF en HF |
| `Qwen/Qwen4-35B-A3B` (base) | 35B | 3B | no disponible | no disponible | HF |

El modelo ajustado mejora al base en el benchmark propio (0,848 frente a 0,713 weighted), pero no se dispone de comparativas con otros modelos de dominio aeronáutico ni con modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: la tasa de alucinación en S4 es 0,125, no nula; en S3 el F1 de citación es 0,676, lo que implica errores de atribución.
- Limitaciones de contexto o idioma: la longitud de contexto de entrenamiento es de 8 192 tokens; el servidor de referencia usa 65 536 pero no se garantiza calidad más allá del contexto de entrenamiento. Los idiomas soportados no están declarados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `Qwen/Qwen4-35B-A3B`.
- Caveats para producción: el modelo está especializado en dominio FAA; su rendimiento fuera de ese dominio (OOD) es inferior. El benchmark es propio del autor (310 tareas) y no ha sido replicado externamente. El despliegue requiere descargar dos ficheros GGUF y un ngram Q8_0 enlazado simbólicamente, lo que añade complejidad operativa. La fecha de creación (diciembre de 2026) y el hecho de tener 0 descargas y 0 likes indican que no ha sido validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gixno/Qwen4-35B-A3B-FAA-AP-v2-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantización GSQ-RCO: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/gixno/faa-ap-study-qa-v2

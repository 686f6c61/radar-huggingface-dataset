# auditdpo/qwen3-1.7b-easy-len-50-dpo

## Resumen

`auditdpo/qwen3-1.7b-easy-len-50-dpo` es un checkpoint afinado mediante DPO (Direct Preference Optimization) sobre el modelo Qwen3-1.7B, partiendo del SFT `auditdpo/qwen3-1.7b-sft`. Lo publica el usuario `auditdpo` como parte del proyecto de investigación `audit_dpo` alojado en GitHub, cuyo objetivo es auditar el comportamiento de modelos de lenguaje durante el entrenamiento con preferencias. No es un modelo de propósito general pensado para producción, sino un artefacto de investigación reproducible: semilla 42, dataset concreto, hiperparámetros documentados y logs por par en el directorio `run/`.

El modelo conserva la arquitectura y el tamaño del Qwen3-1.7B original (1.720.574.976 parámetros en formato safetensors), por lo que hereda las capacidades del modelo base, pero su interés principal es metodológico: permite reproducir y auditar el efecto del DPO sobre un modelo pequeño con un dataset de 30.340 pares de preferencia y un valor de beta de 0,01. Es relevante ahora porque se enmarca en la línea de trabajo sobre alineamiento auditable y porque ofrece trazabilidad completa del proceso de entrenamiento, algo poco habitual en checkpoints de DPO publicados.

La licencia Apache 2.0 permite uso comercial y modificación, aunque el autor no documenta idiomas soportados ni datos de evaluación de capacidades. La información disponible es escasa: no hay benchmarks, no hay pipeline declarado y no hay model card extendida más allá de la tabla de hiperparámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3-1.7B) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3-1.7B; no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible en la informacion; el repo solo contiene safetensors |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | auditdpo/qwen3-1.7b-sft (commit 416063e) |
| Dataset de entrenamiento | auditdpo/train, config easylen50_dpo (commit 170c3d0) |
| Pares de preferencia | 30.340 |
| Beta DPO | 0,01 |
| Learning rate | 8e-07 |
| Batch efectivo | 128 |
| Loss DPO media | 0,447813 |
| Semilla | 42 |
| Tamano del repo | 6,9 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen3-1.7B, un transformer decoder-only con atención estándar (no se documentan innovaciones específicas en esta ficha). El modelo parte del checkpoint SFT `auditdpo/qwen3-1.7b-sft` en el commit `416063e281b929eddc7b53f4b3b2fe2b355c4eda` y se afina con DPO sobre el dataset `auditdpo/train`, configuración `easylen50_dpo`, commit `170c3d02551571b22eea2c667e5f73d2b1eb18e0`.

El entrenamiento usa 30.340 pares de preferencia, un beta de 0,01 (muy bajo, lo que implica una regularización débil respecto al modelo de referencia), learning rate de 8e-07 y batch efectivo de 128. La loss DPO media sobre pares es 0,447813. El autor publica los logs y las pérdidas por par en el directorio `run/` del repositorio, lo que permite auditar el proceso paso a paso. No se documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas adicionales de RLHF más allá del DPO.

## Capacidades

- Generación de texto autoregresiva, heredada del Qwen3-1.7B base.
- Razonamiento y respuesta a instrucciones, condicionados por el SFT previo y el DPO posterior.
- Código y matemáticas: capacidades presumibles del base, no verificadas en esta ficha.
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingües: no documentadas (idiomas no disponibles).
- Modo thinking: el base Qwen3 lo soporta, pero no se confirma en este checkpoint.
- Visión y audio: no soportados (modelo de texto).

## Casos de uso

- Investigación sobre DPO: reproducir el entrenamiento con la semilla 42 y los hiperparámetros documentados para estudiar cómo afecta el beta bajo (0,01) al desplazamiento de la política respecto al SFT.
- Auditoría de alineamiento: analizar los logs por par del directorio `run/` para identificar pares con pérdida anómala y estudiar sesgos introducidos por el dataset de preferencias.
- Evaluación comparativa SFT vs DPO: usar el par `qwen3-1.7b-sft` y este checkpoint para medir el efecto del DPO en tareas controladas con un modelo de 1,7B parámetros.
- Prototipado de bajo coste: al ser un modelo pequeño (1,7B), cabe en GPU de consumo y sirve para experimentar con pipelines de generación antes de escalar a modelos mayores.
- Generación de texto asistida en entornos con recursos limitados: despliegue en una sola GPU consumer para tareas de resumen o redacción, siempre que se validen las capacidades reales del checkpoint.
- Base para nuevos afinamientos: punto de partida para experimentos de DPO o SFT posteriores con datasets propios, dado que la licencia Apache 2.0 lo permite.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,5 GB solo para pesos (1,72B × 2 bytes), más overhead de activaciones y KV cache.
- VRAM estimada en cuantización 8 bits: ~1,8 GB; en 4 bits: ~1 GB (estimaciones teóricas, no verificadas en la información).
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para fp16; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son suficientes.
- Cabe en GPU de consumo: sí, en la mayoría de modelos con 8 GB o más.
- Opciones de despliegue: transformers (según el snippet de la model card), vLLM, llama.cpp u Ollama si se generan pesos GGUF (no incluidos en el repo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| auditdpo/qwen3-1.7b-easy-len-50-dpo | 1,72B | no disponible | Apache 2.0 | Hugging Face | Checkpoint DPO de investigación |
| auditdpo/qwen3-1.7b-sft | 1,72B | no disponible | no disponible | Hugging Face | Modelo SFT del que parte |
| Qwen3-1.7B (base original) | 1,72B | no disponible en esta ficha | Apache 2.0 (según Qwen) | Hugging Face | Modelo base de referencia |

No se dispone de datos de rendimiento para comparar cuantitativamente con alternativas.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce el rendimiento real en MMLU, HumanEval, GSM8K u otras tareas.
- El beta de 0,01 es muy bajo, lo que puede producir un desplazamiento agresivo respecto al SFT y degradar capacidades si el dataset de preferencias no está bien curado.
- Riesgo de alucinación inherente a modelos de 1,7B parámetros; no se documenta mitigación específica.
- Sesgos: no se documenta la composición del dataset `auditdpo/train`, por lo que no se pueden evaluar sesgos conocidos.
- Idiomas soportados no disponibles: no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Aunque la licencia es Apache 2.0, el uso comercial debería ir precedido de una evaluación propia del checkpoint, dado que es un artefacto de investigación.
- No se incluyen pesos cuantizados (GGUF, AWQ, GPTQ) en el repositorio.
- La model card no documenta el pipeline ni el contexto máximo efectivo de este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/auditdpo/qwen3-1.7b-easy-len-50-dpo
- Repositorio del proyecto: https://github.com/IvanDobrovolsky/audit_dpo
- Modelo SFT base: https://huggingface.co/auditdpo/qwen3-1.7b-sft
- Dataset de entrenamiento: https://huggingface.co/datasets/auditdpo/train

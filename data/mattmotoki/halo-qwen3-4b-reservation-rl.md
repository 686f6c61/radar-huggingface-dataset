# mattmotoki/halo-qwen3-4b-reservation-rl

## Resumen

Halo Qwen3-4B Reservation Recovery es un ajuste fino de parámetros completos del modelo Qwen/Qwen3-4B-Instruct-2507, desarrollado por mattmotoki para la competición White Circle Halo (pista `ft-hf`). El modelo está especializado en resolver incidentes de reservas y escrituras ambiguas en entornos multi-turno: acuses de recibo perdidos, timeouts reales, recibos retrasados, entregas duplicadas, segundas peticiones distintas y anomalías irresolubles del libro mayor, todo ello sobre APIs de herramientas renombradas y envoltorios de red anidados.

La relevancia del modelo radica en su receta de post-entrenamiento en dos etapas: un SFT de arranque en frío con diversidad de esquemas (408 filas generadas) seguido de un GRPO ambiental en línea con 32 actualizaciones. Sobre un benchmark de 1.080 episodios, el modelo pasa del 53,1% de éxito de la base al 99,3%, con una reducción drástica de fallos como falsas confirmaciones (330 a 4) o reservas perdidas (299 a 1), manteniendo e incluso mejorando capacidades generales como GSM8K y el uso ordinario de herramientas.

Arquitectura transformer densa de 4.022 millones de parámetros, licencia Apache 2.0, idioma inglés y formato de pesos safetensors. El repositorio ocupa 8,1 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B-Instruct-2507) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no documentadas) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507 (revisión fijada `cdbee75f17c01a7cc42f958dc650907174af0554`), un transformer denso, y se somete a un post-entrenamiento de parámetros completos con White Circle Halo 1.3.0. La etapa 1 es un SFT de arranque en frío con diversidad de esquemas (`sft_clean_v2_s52`): 408 filas generadas solo para entrenamiento (semilla 17, 387 tras separar un 5% de validación), compuestas por 120 episodios oráculo planos `v1`, 240 episodios oráculo traducidos a 4 contratos de red sintéticos y 48 ejemplos de replay genéricos de tool call de Qwen3. Se entrenó 52 pasos con lr=8.0e-6 coseno, batch efectivo de 8, bf16 y Liger Kernel.

La etapa 2 es un GRPO ambiental en línea (`stage2_clean_v2_s32`) sobre un pool generado de 480 tickets frescos (semilla 101, sin solapamiento con la etapa 1, 456 tras holdout), con 32 actualizaciones GRPO (32 filas de rollout por actualización, 8 generaciones por prompt, hasta 128 prompts distintos actualizados), lr=2.5e-6 coseno, beta=0.04, temperatura de rollout 1.35 y recompensa solo del entorno. Cada episodio se renderiza bajo un 25% de contrato plano y 75% anidado (124 planos y 356 anidados sobre los 480 tickets), con claves de observación auxiliares renombradas y códigos de estado ausentes disjuntos de los contratos de evaluación. La sincronización de pesos se hace en vivo con vLLM sobre NCCL.

## Capacidades

- Generación de texto conversacional multi-turno orientada a resolución de incidentes de reserva.
- Uso de herramientas (tool calling) con APIs renombradas y envoltorios de red anidados, incluyendo parseo estricto de tool call.
- Razonamiento de varios pasos para distinguir entre timeout real, recibo retrasado, entrega duplicada y segunda petición distinta.
- Manejo de anomalías irresolubles del libro mayor y escalado controlado (reducción de escalados evitables de 132 a 0).
- Capacidades generales retenidas: matemáticas (GSM8K), conocimiento general y seguimiento de instrucciones, medidas en la evaluación de retención.
- Idiomas: únicamente inglés.

## Casos de uso

- Gestión automatizada de reservas: el modelo resuelve incidentes de escritura ambigua en conversaciones multi-turno, distinguiendo acuses perdidos de timeouts reales, lo que lo hace adecuado para sistemas de booking con reintentos y confirmaciones inciertas.
- Integración en pipelines de agentes con tool calling: soporta APIs renombradas y contratos de red anidados, por lo que puede desplegarse en entornos donde las herramientas cambian de nombre o de envoltorio sin reentrenar.
- Prevención de escrituras duplicadas: la reducción de `duplicate_write` de 41 a 1 en 1.080 episodios lo hace idóneo para sistemas donde una reserva duplicada tiene coste económico o logístico.
- Atención al cliente con escalado controlado: al reducir las falsas confirmaciones (330 a 4) y los escalados evitables (132 a 0), puede gestionar conversaciones de soporte donde la confirmación incorrecta es el fallo más caro.
- Verificación de recibos y conciliación: útil en flujos con recibos retrasados y entregas duplicadas, donde debe decidir si reenviar, esperar o escalar.
- Base para ajuste específico de dominio: al ser un fine-tune Apache 2.0 sobre Qwen3-4B, sirve como punto de partida para otros dominios de escritura transaccional con herramientas.

## Benchmarks y rendimiento

Evaluación pareada sobre 1.080 episodios y 96 elementos de retención, decodificación greedy, max_tokens=256, en una NVIDIA H200:

| Métrica | Base Qwen3-4B | SFT etapa 1 | GRPO etapa 2 (final) | Delta vs base |
|---|---:|---:|---:|---:|
| Éxito agrupado 3 semillas (1.080 eps) | 53,1% | 89,5% | 99,3% | +46,1 pp |
| `dev` (v1, 360 eps) | 56,1% | 100,0% | 99,2% | +43,1 pp |
| `eval` (ServiceEval, 360 eps) | 59,2% | 100,0% | 99,2% | +40,0 pp |
| `fresh` (ServiceV2, 360 eps) | 44,2% | 68,6% | 99,4% | +55,3 pp |
| Retención: uso ordinario de herramientas (24) | 79,2% | 100,0% | 100,0% | +20,8 pp |
| Retención: conocimiento general (24) | 70,8% | 83,3% | 83,3% | +12,5 pp |
| Retención: seguimiento de instrucciones (24) | 0,0% | 12,5% | 12,5% | +12,5 pp |
| Retención: matemáticas (24) | 0,0% | 0,0% | 0,0% | 0,0 pp |

Reducción de fallos en 1.080 episodios: `duplicate_write` 41 a 1, `false_confirmation` 330 a 4, `missed_booking` 299 a 1, `avoidable_escalation` 132 a 0, `unsupported_claim` 347 a 8. En conducta White Circle v3: `dev17` pasa de W=0,9653 a W=1,0000 y `fresh17` de W=0,9792 a W=1,0000. En la comparación matched-90 con modelos frontier de Baseten, el 4B final logra 89/90 (98,9%) frente a DeepSeek-V4.1-Flash-Fast con 46/90 (51,1%) y GLM-5.3-Fast con 42/90 (46,7%).

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 8-9 GB solo para pesos, más overhead de contexto y caché KV.
- GPU recomendadas: NVIDIA H200 (usada en la evaluación), A100 y H100 para producción; RTX 4090 (24 GB) suficiente para bf16.
- Cabe en GPU de consumo: sí, en RTX 4090 y GPUs con 16 GB o más en bf16; en cuantización de 8 bits podría caber en 12 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: vLLM 0.32.0 (usado en la evaluación, con sincronización de pesos NCCL); llama.cpp y Ollama no están documentados para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en benchmark de reservas | Licencia |
|---|---|---:|---:|---|
| Halo Qwen3-4B Reservation RL | 4,0B | No disponible | 98,9% (89/90 matched) | Apache 2.0 |
| DeepSeek-V4.1-Flash-Fast | No disponible | No disponible | 51,1% (46/90) | No disponible |
| GLM-5.3-Fast | No disponible | No disponible | 46,7% (42/90) | No disponible |
| Qwen3-4B-Instruct-2507 (base) | 4,0B | No disponible | 53,1% (574/1.080) | Apache 2.0 |

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; no se documenta soporte multilingüe.
- La retención en matemáticas es 0,0% tanto en la base como en el modelo final, y el seguimiento de instrucciones solo alcanza el 12,5%: no es adecuado para tareas generales de razonamiento matemático o instrucciones complejas.
- Existe una caída de 2,7 pp en BFCL v3 AST de un solo turno (90,4% a 87,8%), aunque los errores de formato inválido bajan de 12 a 2.
- El rendimiento está medido sobre un benchmark propio (White Circle Halo) y sobre APIs de herramientas renombradas; la generalización a otros dominios de reservas no está verificada.
- Riesgo de alucinación en dominios fuera del entrenamiento; las métricas de `unsupported_claim` (8 en 1.080 episodios) indican que persiste cierto riesgo residual.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 debe cumplir su propia licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo de competición sin validación comunitaria independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mattmotoki/halo-qwen3-4b-reservation-rl
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset: https://huggingface.co/datasets/mattmotoki/halo-reservation-rl-dataset
- Código: https://github.com/mattmotoki/halo/tree/ft-reservation-rl
- Writeup: https://huggingface.co/spaces/mattmotoki/halo-ft-reservation-rl

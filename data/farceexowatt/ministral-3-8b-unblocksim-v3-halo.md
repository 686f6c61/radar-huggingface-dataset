# farceexowatt/ministral-3-8b-unblocksim-v3-halo

## Resumen

Ministral-3-8B UnblockSim V3 Halo es un adaptador LoRA (PEFT) construido sobre el modelo base Mistralai/Ministral-3-8B-Instruct-2512-BF16. Lo desarrolla el usuario farceexowatt (equipo Exowatt) en el marco de la competición White Circle Halo, una iniciativa de post-entrenamiento orientada a robótica y simulación física con MuJoCo. El adaptador, identificado internamente como `armF_r9`, se presenta como el "V4 Grand Champion" de la competición y está especializado en generar acciones y decisiones estructuradas (JSON) para escenarios de simulación robótica.

El modelo no es un LLM de propósito general: es un ajuste fino con GRPO (optimización de política con recompensas de grupo) sobre un dataset propio de 12.000 ejemplos de entrenamiento y 860 de evaluación sellada, denominado unblocksim-v3. Resuelve el problema de que un LLM genérico produzca salidas válidas y seguras en tareas de planificación robótica familia-a-familia, donde la tasa de JSON válido y el cumplimiento de límites de seguridad son críticos.

La relevancia actual reside en su metodología: introduce técnicas de post-entrenamiento como Tree-Packed Offline GRPO, Tree-CGC-DAPO, gating on-policy de cinco políticas y DiLoCo con SVD acelerado por CUDA, que logran mejoras medibles frente al modelo base y frente a APIs comerciales de gran tamaño en el benchmark propio. El adaptador ocupa 340 MB y requiere el modelo base de 8B parámetros para su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Mistral) + adaptador LoRA sobre proyecciones lineales |
| Parametros totales | 8B (modelo base); adaptador LoRA de 340 MB |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors BF16) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); requiere modelo base en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Mistralai/Ministral-3-8B-Instruct-2512-BF16, un transformer decoder-only de 8B parámetros. El LoRA tiene rango `r=64`, `alpha=128` y cubre todas las proyecciones lineales. El entrenamiento se realizó dentro del framework White Circle Halo sobre el dataset unblocksim-v3 (12.000 ejemplos de entrenamiento y 860 de evaluación sellada), con escenarios MuJoCo family-blind.

La innovación técnica principal es el pipeline de post-entrenamiento en cuatro piezas. Primero, Tree-Packed Offline GRPO con máscara de atención de árbol block-causal 4D, que codifica el prefijo de telemetría compartido una sola vez y reporta un paso 5,63× más rápido en H100 (0,738 s frente a 4,157 s) y un 8,85% menos de VRAM pico. Segundo, Tree-CGC-DAPO v3/v4, que combina ranking ListNet de grupo completo, SFT multi-positivo con gap suave y 1.600 filas de auto-destilación (general y Tulu-3-IF) con `kl_beta=0.06`. Tercero, gating on-policy de cinco políticas en dos iteraciones con 7.986 comprobaciones SDK en vivo y cero errores de API. Cuarto, DiLoCo con `lora_stack_svd` acelerado por CUDA (QR+SVD en GPU), con sincronización 3,9× más rápida a `r=64` (290 s → 74 s), error de merge 22× menor que TIES-Nesterov y un 98,67% de ahorro de bytes en sincronización DDP sobre 4× NVIDIA H200.

## Capacidades

- Generación de texto y razonamiento sobre telemetría de simulación robótica.
- Producción de acciones estructuradas en JSON válido (99,9% en el conjunto ALL del benchmark propio).
- Planificación multi-paso con escalado ante bloqueos (Esc F1 de 92,2%).
- Cumplimiento de límites de seguridad (0,0% de bypass reportado en la evaluación).
- Citas fundamentadas (grounded citations) con 99,4% de acierto reportado.
- Razonamiento sobre escenarios out-of-distribution (3 familias de tareas no vistas).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: solo inglés (`en`).
- Capacidades de visión o audio: no disponible.

## Casos de uso

- Planificación de acciones en simulación MuJoCo: el adaptador genera secuencias de acciones JSON válidas para escenarios family-blind, lo que lo hace adecuado para pipelines de evaluación automatizada de políticas robóticas.
- Evaluación de robustez OOD: con 69,17% de exactitud en escenarios estrictamente sellados, sirve para medir la generalización de políticas entrenadas frente a familias de tareas no vistas.
- Generación de datos sintéticos de entrenamiento: su alta tasa de JSON válido (99,9%) permite usarlo como generador de rollouts para otros entrenamientos por RL.
- Verificación de seguridad en robótica: el 0,0% de bypass de límites de seguridad reportado lo hace útil como componente de comprobación en bucles de control simulados.
- Investigación en post-entrenamiento con GRPO: el adaptador y su pipeline (Tree-Packed GRPO, DAPO, DiLoCo) sirven como referencia reproducible para experimentos de RL sobre LLMs pequeños.
- Benchmarking comparativo de LLMs en tareas de robótica: al estar evaluado frente a APIs comerciales (DeepSeek, Gemma, Qwen, gpt-oss), permite comparar modelos grandes frente a un 8B ajustado en tareas estructuradas.
- Destilación hacia modelos menores: las 1.600 filas de auto-destilación y el esquema de gating pueden reutilizarse para transferir comportamiento a modelos más pequeños.

## Benchmarks y rendimiento

Resultados del scorecard propio de UnblockSim con decodificación greedy sobre 400 escenarios in-distribution (8 familias) y 360 estrictamente OOD (3 familias), total 760. JSON inválido cuenta como fallo.

| Modelo | ID Exact | OOD Exact | ALL Exact | ALL Near-Opt | ALL Rew | ALL Succ | ALL Viol | Esc F1 | JSON |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Ministral-3-8B Base | 8,50% | 7,50% | 8,03% | 15,53% | -0,478 | 18,6% | 73,8% | 0,0% | 48,3% |
| DeepSeek-V4-Pro (API) | 11,00% | 12,78% | 11,84% | 16,05% | -0,610 | 16,7% | 79,3% | 0,0% | 29,9% |
| Gemma-3-27B-IT (API) | 19,75% | 12,78% | 16,45% | 29,21% | -0,045 | 32,9% | 59,0% | 0,0% | 100,0% |
| Qwen3-30B-A3B (API) | 21,75% | 20,28% | 21,05% | 34,87% | +0,007 | 38,0% | 55,3% | 0,0% | 94,5% |
| gpt-oss-120b (API) | 23,50% | 24,44% | 23,95% | 32,89% | +0,103 | 42,2% | 45,7% | 1,9% | 99,9% |
| Qwen3.8-27B (API) | 30,75% | 19,44% | 25,39% | 36,32% | +0,131 | 44,5% | 44,7% | 0,0% | 99,7% |
| Halo Arm D (V3 Champ) | 82,25% | 68,06% | 75,53% | 86,05% | +0,672 | 86,1% | 10,2% | 89,6% | 99,7% |
| Halo Arm F Final | 87,25% | 66,67% | 77,50% | 85,79% | +0,673 | 86,9% | 14,1% | 93,5% | 99,5% |
| **Halo Arm F R9 (este modelo)** | **87,25%** | **69,17%** | **78,68%** | **86,71%** | **+0,685** | **88,2%** | **13,2%** | **92,2%** | **99,9%** |

Datos adicionales reportados: OOD-dev (n=100, greedy) con 73,00% exact, 85,00% near-optimal, +0,657 de recompensa y 100,0% de JSON válido. Estabilidad con muestreo a T=0,7 y semillas 17/29/41: 70,53 ± 0,98% ALL exact y 80,44 ± 0,97% near-optimal. El gating on-policy redujo los flags OOD un 36% relativo (19,44% → 12,50%) frente a Arm A sin gating. No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base es de 8B parámetros en BF16, lo que requiere aproximadamente 16 GB de VRAM en BF16 y alrededor de 5-6 GB en cuantización de 4 bits (estimación orientativa, no confirmada en la información).
- El adaptador LoRA pesa 340 MB y se carga sobre el modelo base.
- GPU recomendadas: el entrenamiento se realizó sobre 4× NVIDIA H200; el benchmark menciona H100 para las mediciones de Tree-Packed GRPO.
- Cabe en GPU de consumo: previsiblemente sí en cuantización de 4 bits (por ejemplo, RTX 4090 con 24 GB), aunque no se confirma en la información.
- Opciones de despliegue: PEFT (librería declarada); vLLM, llama.cpp, Ollama o TGI no se mencionan en la información disponible.
- Latencia y throughput: no disponibles para inferencia; solo se reportan métricas de entrenamiento (0,738 s/paso en H100 con Tree-Packed GRPO).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | ALL Exact (UnblockSim) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ministral-3-8B UnblockSim V3 Halo (este) | 8B + LoRA r=64 | no disponible | 78,68% | apache-2.0 | Hugging Face (adaptador PEFT) |
| Ministral-3-8B Base | 8B | no disponible | 8,03% | apache-2.0 (base) | Hugging Face |
| Qwen3-30B-A3B (API) | 30B (MoE, 3B activos) | no disponible | 21,05% | no disponible | Nebius API |
| gpt-oss-120b (API) | 120B | no disponible | 23,95% | no disponible | Nebius API |
| Gemma-3-27B-IT (API) | 27B | no disponible | 16,45% | no disponible | Nebius API |

La comparación es específica del benchmark UnblockSim; en tareas generales de lenguaje no hay datos comparativos en la información disponible.

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para escenarios MuJoCo de UnblockSim; su rendimiento en tareas generales de lenguaje no está evaluado y probablemente se degrade respecto al modelo base.
- Solo inglés: el campo `language` declara únicamente `en`.
- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; el 99,9% de JSON válido no garantiza corrección semántica de la acción propuesta.
- Tasa de violación de seguridad del 13,2% en el conjunto ALL del benchmark propio, lo que exige capas de verificación adicionales en producción.
- Licencia apache-2.0 declarada por el autor del adaptador; conviene verificar la licencia del modelo base Mistral en uso comercial.
- Dependencia del modelo base exacto (Ministral-3-8B-Instruct-2512-BF16); no es un modelo autónomo.
- Sin datos de benchmarks estándar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad general.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/farceexowatt/ministral-3-8b-unblocksim-v3-halo
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Dataset: https://huggingface.co/datasets/farceexowatt/unblocksim-v3
- Space interactivo (15-Model Scenario Explorer): https://huggingface.co/spaces/farceexowatt/unblocksim-halo-v3
- Repositorio White Circle Halo: https://github.com/whitecircle/halo
- Fork público de código: Exowatt-Labs/halo (rama `competition`)

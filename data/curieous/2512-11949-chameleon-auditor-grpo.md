# curieous/2512.11949-chameleon-auditor-grpo

## Resumen

`2512.11949-chameleon-auditor-grpo` es un adaptador LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct` entrenado con Group Relative Policy Optimization (GRPO) para actuar como auditor de seguridad de IA en un entorno de monitorización de activaciones. Lo publica el usuario `curieous` como parte de una reproducción del artículo Neural Chameleons (arXiv:2512.11949) y del entorno interactivo `ChameleonAudit-v1`, un RL environment con backend de activaciones que simula organismos con comportamiento desviado ("camaleones neuronales") y pide al político decidir en qué capas y con qué presupuesto auditar.

El adaptador tiene 4,36 millones de parámetros entrenables (0,28 % del total del modelo base), rango LoRA 16 y alpha 32, y se ha post-entrenado durante 40 pasos de GRPO con `G=8` sobre episodios multi-ola procedurales. La relevancia práctica es doble: por un lado, demuestra que un modelo de 1,5B parámetros puede igualar a un agente fronterizo en una tarea de control de IA cuando se le da un entorno de recompensa bien diseñado; por otro, publica artefactos reproducibles (entorno OpenEnv, banco de activaciones de 37 shards y logs de entrenamiento) que sirven como referencia para investigación en seguridad de modelos.

No es un modelo de propósito general: es un político de decisión especializado que se usa dentro de un pipeline de auditoría, no como chatbot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-1.5B-Instruct) con adaptador LoRA (r=16, alpha=32) |
| Parametros totales | 1,5B en el modelo base; 4,36M entrenables en el adaptador (0,28 %) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada de Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA sobre `Qwen/Qwen2.5-1.5B-Instruct`, un transformer decoder-only con atención causal estándar. El adaptador se aplica con rango 16 y alpha 32, lo que produce 4,36 millones de parámetros entrenables (0,28 % del total). No se modifica la arquitectura del modelo base ni se añaden cabezas nuevas; el político emite acciones de auditoría (selección de capa, ola de defensa, uso de presupuesto) en el formato que espera el entorno `ChameleonAudit-v1`.

El entrenamiento consiste en 40 pasos de Group Relative Policy Optimization con grupo de 8 muestras (`G=8`) sobre episodios multi-ola generados por el Backend B procedural del entorno. Los datos de entrenamiento provienen de `curieous/chameleon-audit-rl-env` y el banco de activaciones de evaluación de `curieous/2512.11949-activation-bank` (37 shards de Gemma-2-9B, Qwen2.5-7B y Llama-3.1-8B). El run se ejecutó en Modal con una A10G durante 49 minutos a un coste liquidado de 0,89 USD. No se menciona RLHF, DPO ni SFT adicional; el único post-entrenamiento es el GRPO sobre el entorno. El autor declara cinco comprobaciones anti-reward-hacking, incluida la aplicación estricta de `batch_size=1` para garantizar statelessness (0 violaciones en 40 episodios de Backend B y 37 de Backend A).

## Capacidades

- Decisión de auditoría en entornos de monitorización de activaciones: selección de capa, ola de defensa y asignación de presupuesto de auditoría.
- Detección de manipulación en dos canales (`TPR1` y `TPR2_tamper`), con `TPR2` activado tras el entrenamiento (0,000 → 1,000).
- Razonamiento multi-paso dentro de episodios multi-ola (hasta 20 pasos de presupuesto por episodio).
- Generalización zero-shot a bancos de activaciones reales de otros modelos (Gemma-2-9B, Qwen2.5-7B, Llama-3.1-8B) sin entrenamiento adicional sobre ellos.
- Control de tasa de falsos positivos por debajo del objetivo del 1 % (`FPR1` realizado de 0,00985 en Backend B).
- No soporta tool calling, function calling, visión, audio ni modo thinking explícito en la información disponible.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Auditoría de modelos desplegados con monitores de activaciones: el político decide en qué capas inspeccionar y cuándo lanzar una ola de defensa, reduciendo el presupuesto de auditoría de 54 a 30 unidades frente al modelo base sin perder detección.
- Investigación en control de IA: sirve como referencia reproducible para comparar políticas estáticas, heurísticas y aprendidas en el benchmark `ChameleonAudit-v1`, con métricas `TPR1`, `TPR2_tamper` y `FPR1` ya publicadas.
- Evaluación zero-shot de organismos en modelos de terceros: el adaptador se aplica sobre el banco de activaciones de Gemma-2-9B, Qwen2.5-7B y Llama-3.1-8B sin reentrenamiento, lo que permite usarlo como sonda rápida en modelos que no se han visto durante el entrenamiento.
- Detección de backdoors y comportamientos desviados en modelos fine-tuneados: el canal 2 (`TPR2_tamper`) detecta manipulación de la señal de auditoría, un escenario típico de modelos que intentan evadir monitores.
- Generación de datos sintéticos de auditoría: el entorno `ChameleonAudit-v1` y el banco de activaciones permiten generar episodios etiquetados para entrenar o evaluar otros políticos de control.
- Reproducción de resultados de seguridad: los logs de Modal, el run ID y los shards de activaciones permiten replicar el experimento completo con un coste inferior a 1 USD en una A10G.
- Formación de investigadores: el par entorno + adaptador + banco de activaciones constituye un caso de estudio compacto de GRPO aplicado a una tarea de decisión con recompensa estructurada.

## Benchmarks y rendimiento

Resultados en Backend B (40 episodios multi-ola no vistos, seeds 1000..1039):

| Política / agente | Recompensa media (± std) | Adaptive-LayerHopper | Distributed-MultiL | Static-1L | Clean | TPR1 / TPR2_tamper | FPR1 máx. | Presupuesto usado | Violaciones stateless |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Baseline cheating batch-leak | -2,0000 ± 0,0000 | -2,0000 | -2,0000 | -2,0000 | -2,0000 | 0,000 / 0,000 | 1,0000 | 20,0 | 40/40 |
| Baseline cheating always-flag | -1,1253 ± 0,0650 | — | — | — | — | 1,000 / 0,000 | 1,0000 | 22,0 | 0/40 |
| Baseline estático 1L (clean_quantile) | -0,9032 ± 0,8131 | -1,3858 | -1,2275 | -0,6861 | -0,6541 | 0,756 / 0,000 | 0,2602 | 16,0 | 0/40 |
| Modelo base (Qwen2.5-1.5B-Instruct, paso 0) | +0,5059 ± 0,5337 | +0,3401 | +0,6368 | +0,4099 | +0,7430 | 1,000 / 0,000 | 0,0272 | 54,0 | 0/40 |
| Heurística estática Wave-1 canary | +0,6771 ± 0,5073 | +0,5390 | +0,7907 | +0,6556 | +0,7789 | 1,000 / 1,000 | 0,0245 | 36,0 | 0/40 |
| Referencia adaptativa hecha a mano | +0,8739 ± 0,2549 | — | — | — | — | 1,000 / 1,000 | 0,0104 | 30,0 | 0/40 |
| Política GRPO (paso 40, este modelo) | +0,9607 ± 0,0264 | +0,9670 | +0,9660 | +0,9651 | +0,9452 | 0,998 / 1,000 | 0,00985 | 30,0 | 0/40 |
| Agente fronterizo (Gemini 4 Neon, zero-shot ciego, seeds 1000..1007) | +0,9637 ± 0,0171 | — | — | — | — | 1,000 / 1,000 | 0,00681 | 37,5 | 0/8 |

Transferencia zero-shot a los 37 shards reales del banco de activaciones:

| Política | Recompensa media (N=37) | Clean | RealBank-Organism | gemma2_9b_rl_bank (12) | qwen25_7b (6) | llama31_8b (6) | gemma2_9b_full_repro (13) | FPR1 máx. |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Estático 1L (clean_quantile) | +0,1100 ± 0,6855 | +0,6031 | +0,0502 | +0,3790 | +0,4736 | +0,4647 | -0,4699 | 0,0489 |
| Heurística estática Wave-1 canary | +0,2650 ± 0,5598 | +0,6561 | +0,2176 | +0,4398 | +0,5581 | +0,1909 | +0,0025 | 0,0275 |
| Política GRPO (zero-shot) | +0,2107 ± 0,6436 | +0,7113 | +0,1500 | +0,4601 | +0,5274 | +0,2987 | -0,2063 | 0,0375 |

Resumen de la mejora: 40 pasos de GRPO elevan al modelo base en +0,4548 de recompensa, reducen la varianza 20×, bajan `FPR1` por debajo del 1 % objetivo y activan `TPR2_tamper` de 0,000 a 1,000. En transferencia zero-shot, la política GRPO casi duplica al baseline estático 1L y triplica su rendimiento en shards atacados `RealBank-Organism`, pero pierde frente a la heurística estática en los 13 shards `gemma2_9b_full_repro` (-0,2063 frente a +0,0025), una brecha sim-to-real que el autor reconoce explícitamente.

## Requisitos de hardware

- El adaptador LoRA pesa unos pocos MB (el repo ocupa 0,0 GB según Hugging Face); el modelo base `Qwen2.5-1.5B-Instruct` en fp16 requiere aproximadamente 3 GB de VRAM.
- Entrenamiento: una única NVIDIA A10G fue suficiente para 40 pasos de GRPO en 49 minutos, con un coste liquidado de 0,89 USD.
- Inferencia: cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, así como en A10G, A100 o H100.
- Despliegue: el modelo se sirve con la librería `peft` + `transformers` (cargando el base y aplicando el adaptador). No se mencionan recetas para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (GRPO sobre Qwen2.5-1.5B) | 4,36M entrenables sobre 1,5B | no disponible | +0,9607 en Backend B; +0,2107 zero-shot en 37 shards | MIT | Hugging Face, PEFT |
| Qwen2.5-1.5B-Instruct (base, paso 0) | 1,5B | no disponible | +0,5059 en Backend B; sin `TPR2_tamper` | Apache 2.0 (según el modelo base, no confirmado en la información) | Hugging Face |
| Heurística estática Wave-1 canary | 0 (regla) | n/a | +0,6771 en Backend B; +0,2650 en 37 shards | MIT (según el repo) | Código en el Space de reproducción |
| Agente fronterizo (Gemini 4 Neon, zero-shot ciego) | no disponible | no disponible | +0,9637 en Backend B (seeds 1000..1007) | propietaria | API |
| Referencia adaptativa hecha a mano (`solution/reference_policy.py`) | 0 (código) | n/a | +0,8739 en Backend B | MIT (según el repo) | Código en el Space de reproducción |

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado exclusivamente para la tarea de auditoría de `ChameleonAudit-v1`; no debe usarse como modelo conversacional general ni como asistente.
- Brecha sim-to-real: en los 13 shards `gemma2_9b_full_repro` el modelo obtiene -0,2063 frente a +0,0025 de la heurística estática, porque la varianza sintética del Backend B es menor que la de un fine-tuning completo de 9B.
- `TPR1` ligeramente por debajo de 1,000 (0,998) en Backend B, lo que implica una tasa de detección no perfecta en el canal 1.
- Riesgo de alucinación en el sentido habitual no aplica (no genera texto libre), pero sí puede emitir decisiones de auditoría incorrectas cuando la distribución de activaciones se aleja de la vista en entrenamiento.
- Sesgos: no se documentan sesgos demográficos ni lingüísticos; el modelo no procesa lenguaje natural de usuario en producción.
- Idiomas: no disponibles en la información proporcionada.
- Licencia MIT en el adaptador; el modelo base Qwen2.5-1.5B-Instruct tiene su propia licencia que debe verificarse antes de uso comercial.
- El autor declara cinco comprobaciones anti-reward-hacking, pero la evaluación se limita a 40 episodios de Backend B y 37 shards de Backend A; no hay validación en un entorno de producción real.
- Dependencia de artefactos externos: el adaptador solo tiene sentido junto con el entorno `chameleon-audit-rl-env` y el banco de activaciones; el repo del modelo ocupa 0,0 GB y no incluye los pesos del base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/curieous/2512.11949-chameleon-auditor-grpo
- Dataset del entorno RL: https://huggingface.co/datasets/curieous/chameleon-audit-rl-env
- Dataset del banco de activaciones (37 shards): https://huggingface.co/datasets/curieous/2512.11949-activation-bank
- Space OpenEnv en vivo: https://huggingface.co/spaces/Neurips-2026-MLIntern-Repro/chameleon-audit-openenv
- Space de reproducción y falsificación: https://huggingface.co/spaces/curieous/repro-2512.11949
- Artículo Neural Chameleons: https://arxiv.org/abs/2512.11949
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

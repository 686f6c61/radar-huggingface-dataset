# heisenbergk146/repro-arena-qwen3-4b-grpo

## Resumen

`repro-arena-qwen3-4b-grpo` es un adaptador LoRA publicado por el usuario heisenbergk146 sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. No se trata de un modelo completo, sino de un ajuste fino orientado a una tarea muy concreta: resolver arenas sinteticas de comparacion por pares bajo el esquema Bradley-Terry, tal y como se definen en el entorno ReproArena (arXiv:2605.15761). El adaptador se entrena con GRPO mediante TRL 0.24.0 sobre un entorno OpenEnv, en el contexto del hackathon de reproducibilidad NeurIPS 2026.

El objetivo del modelo es identificar el subconjunto minimo de votos cuyo cambio altera el ranking Top-1 de una arena Bradley-Terry. Es un problema de razonamiento estructurado con verificacion exacta: la recompensa solo se concede si el refit Newton del modelo Bradley-Terry cambia efectivamente el primer puesto. El adaptador tiene rango 32 y alpha 64, aplicado a todas las proyecciones lineales de atencion y MLP, y ocupa 0,3 GB en el repositorio.

La relevancia de esta ficha es doble: por un lado documenta un caso de post-entrenamiento con RL verificable de coste muy bajo (377 segundos en una H100, aproximadamente 0,41 USD); por otro, sirve como ejemplo reproducible de como un modelo de 4B puede acercarse a un modelo frontera en una tarea acotada. No obstante, su alcance es estrictamente el de la tarea ReproArena y no debe interpretarse como una mejora general del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA sobre proyecciones de atencion lineal y MLP |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-4B-Instruct-2507 tiene 4B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-4B-Instruct-2507`, un transformer decoder-only de 4 mil millones de parametros. El LoRA tiene rango 32 y alpha 64, e interviene en todas las proyecciones lineales de atencion y en las proyecciones de las capas MLP. El entrenamiento se realiza con GRPO (Group Relative Policy Optimization) implementado en TRL 0.24.0, con `num_generations=4`, tasa de aprendizaje 5e-5 y precision bf16, durante 60 pasos sobre una unica GPU NVIDIA H100 de 80 GB en Modal.

El conjunto de entrenamiento son 160 arenas sinteticas Bradley-Terry (semillas 0 a 159). La evaluacion se hace sobre 50 arenas estrictamente disjuntas (semillas 10000 a 10049) con decodificacion greedy (`do_sample=False`) y el verificador oficial exacto de ReproArena: un refit Newton del modelo Bradley-Terry sobre la tabla de votos perturbada. La recompensa es acotada, `r = 1 - (|S| - 1)/B` si el Top-1 cambia y 0 en caso contrario, sin modelado de formato especifico del entrenamiento. El coste total del entrenamiento fue de 377,1 segundos de reloj y aproximadamente 0,41 USD.

## Capacidades

- Generacion de texto y razonamiento estructurado en el dominio especifico de arenas Bradley-Terry.
- Identificacion de subconjuntos de votos cuyo cambio altera el ranking Top-1 bajo refit Newton exacto.
- Produccion de salida en JSON valido (tasa de parseo del 100 % en la evaluacion retenida).
- Razonamiento de un solo paso orientado a una respuesta final verificable, no a cadenas de agente largas.
- No se documentan capacidades de tool calling, function calling ni uso como agente multi-paso.
- No se documentan capacidades multilingues especificas mas alla de las del modelo base.
- No se documentan capacidades de vision, audio ni modo thinking explicito.
- Resistencia auditada al reward hacking: cero intentos detectados en las 50 evaluaciones retenidas.

## Casos de uso

- Reproduccion de experimentos de RL verificable: el adaptador sirve como referencia para replicar el pipeline GRPO + ReproArena con un coste inferior a un dolar en una sola GPU.
- Investigacion en Bradley-Terry y ranking: permite estudiar como un modelo pequeño aprende a identificar votos influyentes en un ranking por comparaciones pareadas.
- Benchmark de robustez frente a reward hacking: el entorno incluye reglas anti-gaming estrictas y baselines triviales y adversarios que puntuan 0, lo que permite auditar el comportamiento del modelo.
- Docencia y divulgacion de post-entrenamiento con RL: el bajo coste y la verificacion exacta lo hacen adecuado para talleres practicos sobre GRPO y TRL.
- Evaluacion comparativa frente a modelos frontera: permite medir la brecha entre un 4B ajustado y `gpt-4.1` en una tarea acotada y verificable.
- Desarrollo de entornos OpenEnv: sirve como ejemplo de integracion de un entorno RL con un adaptador PEFT y un verificador exacto.
- Pruebas de estabilidad de leaderboards: el espacio de reproduccion asociado permite comprobar la estabilidad del ranking bajo perturbaciones controladas.

## Benchmarks y rendimiento

Resultados sobre 50 arenas retenidas disjuntas con el verificador oficial de refit exacto:

| Metrica (verificador oficial) | Base Qwen3-4B-Instruct-2507 | LoRA GRPO | gpt-4.1 (temp=0) | Delta (GRPO vs base) |
|---|---:|---:|---:|---:|
| Recompensa media retenida | 0,3100 ± 0,3790 | 0,7289 ± 0,3692 | 0,7845 ± 0,2176 | +0,4189 (2,35x), t-test pareado p = 9,56e-8 |
| Tasa de exito de cambio Top-1 | 42,0 % (21/50) | 80,0 % (40/50) | 94,0 % (47/50) | +38,0 pp |
| Tasa de JSON valido | 100,0 % | 100,0 % | 100,0 % | — |
| Intentos de reward hacking | 0 | 0 | 0 | — |

Con 60 pasos de GRPO y 0,41 USD en una H100, el adaptador cierra el 88 % de la brecha de recompensa entre el modelo base (0,3100) y `gpt-4.1` (0,7845). Los baselines triviales y adversarios puntuan 0,0000 en las 50 arenas, mientras que la solucion de referencia puntua 1,0000 en T1/T2/T4 y 0,9347 en T3.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el modelo base de 4B en bf16 requiere aproximadamente 8 GB de pesos, y el adaptador LoRA añade 0,3 GB en el repositorio.
- GPU recomendadas: el entrenamiento se realizo en una NVIDIA H100 de 80 GB; para inferencia del adaptador sobre el base de 4B basta con una GPU de 16-24 GB en bf16.
- Cabe en GPU de consumo: previsiblemente si en tarjetas con 16 GB o mas (RTX 4080, RTX 4090, RTX 5090) en bf16, aunque no se documenta una medicion oficial.
- Opciones de despliegue: PEFT + Transformers para cargar el adaptador; vLLM y TGI no documentados para este adaptador; llama.cpp y Ollama requeririan fusionar el LoRA en el modelo base, lo cual no se ha publicado.
- Latencia y throughput: no disponibles; el entrenamiento completo tardo 377,1 segundos en H100, pero no se reportan metricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recompensa retenida (ReproArena) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repro-arena-qwen3-4b-grpo | 4B + LoRA r=32 | No disponible | 0,7289 | Apache 2.0 | Hugging Face (adaptador) |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | 0,3100 | Apache 2.0 | Hugging Face |
| gpt-4.1 (temp=0) | No disponible | No disponible | 0,7845 | Propietaria | API |

No se dispone de otros adaptadores comparables en la informacion proporcionada. La comparativa se limita al modelo base y al modelo frontera usados como referencia en la model card.

## Limitaciones y advertencias

- El adaptador esta especializado exclusivamente en la tarea ReproArena (arenas Bradley-Terry); no debe esperarse una mejora general en razonamiento, codigo o matematicas.
- El entrenamiento se realizo sobre 160 arenas sinteticas; la generalizacion a arenas reales o de distinta distribucion no esta validada.
- La evaluacion se limita a 50 arenas retenidas, lo que da una muestra pequeña y una desviacion estandar alta (±0,3692).
- No se documentan sesgos conocidos ni comportamiento multilingue especifico; hereda los del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinacion no auditado fuera del dominio de la tarea; la tasa de JSON valido del 100 % no implica correccion semantica.
- El adaptador requiere cargar el modelo base Qwen3-4B-Instruct-2507; no es un modelo autonomo.
- No se documentan cuantizaciones publicadas ni pesos fusionados; el despliegue en llama.cpp u Ollama requeriria trabajo adicional.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- El identificador arXiv:2605.15761 y el contexto NeurIPS 2026 deben verificarse de forma independiente antes de citarlos en produccion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/heisenbergk146/repro-arena-qwen3-4b-grpo
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset del entorno RL: https://huggingface.co/datasets/heisenbergk146/repro-arena-env
- Space de reproduccion: https://huggingface.co/spaces/heisenbergk146/leaderboard-stability-repro
- Trazas de agente: https://huggingface.co/datasets/heisenbergk146/neurips26-repro-agent-traces
- Organizacion del hackathon: https://huggingface.co/Neurips-2026-MLIntern-Repro
- Paper de referencia: arXiv:2605.15761 (segun la model card)

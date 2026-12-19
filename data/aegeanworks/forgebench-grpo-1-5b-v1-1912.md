# AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912

## Resumen

ForgeBench-GRPO-1.5B-V1-1912 es un conjunto de dos adaptadores LoRA entrenados por AegeanWorks sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. El entrenamiento utiliza GRPO/RLVR (Group Relative Policy Optimization con refuerzo verificable) en línea sobre un pool descontaminado de 7.702 problemas de programación en Python (MBPP train/val y KodCode-V1, con 0 % de solapamiento con MBPP-test y HumanEval). El objetivo es mejorar la capacidad de generación de código correcto de una sola pasada en un modelo pequeño de 1,5B parámetros.

Es relevante porque demuestra que es posible obtener mejoras estadísticamente significativas (McNemar p < 0,05) en un modelo de 1,5B mediante RL con recompensa verificable y hardware de consumo (AMD Radeon RX 9060 XT de 15,8 GB). El adaptador añade +6,5 puntos porcentuales en MBPP-test-200 respecto al modelo base, con replicación independiente en dos checkpoints (v11 y v12).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2.5-Coder-1.5B-Instruct) + adaptadores LoRA |
| Parametros totales | No disponible (el repositorio contiene solo adaptadores LoRA; el modelo base tiene 1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptadores GGUF F16; el modelo base admite cuantizaciones GGUF (Q4_K_M probado en los ejemplos) |
| Idiomas soportados | No disponibles |
| Licencia | aegean-license-1.1 (licencia "other" del adaptador); modelo base Apache-2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) y GGUF (adaptadores LoRA F16) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA con rango r=16 y lora_alpha=32 (ajustado a 16 o 24 segun la escala de evaluacion), dropout 0, aplicados a las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj del modelo base Qwen2.5-Coder-1.5B-Instruct. El entrenamiento emplea GRPO/RLVR en linea con G=8 rollouts on-policy por prompt (temperatura 0,8, top-k 50, max_new 128) y una recompensa densa por test: 1,0 si pasan todos los tests unitarios, y 0,05 + 0,25 * fraccion_pasada en caso contrario. Se aplica normalizacion de ventaja relativa al grupo (se omiten grupos uniformes), un paso de optimizador por lote de rollouts (ratio PPO equivalente a 1, es decir, REINFORCE), sin penalizacion KL en v11/v12, LR coseno de 2e-5 (v11) y luego 1e-5 (v12), AdamW y clipping de norma de gradiente a 1,0.

El pool de entrenamiento contiene 7.702 problemas unicos verificados: 464 de MBPP train/val y 7.238 de KodCode-V1, descontaminados frente a MBPP-test-200, MBPP-test-60 y HumanEval. El entrenamiento se realizo en una AMD Radeon RX 9060 XT (15,8 GB) via ROCm 7.2.0 sobre WSL2, con aproximadamente 0,86 s por actualizacion de prompt. La cadena de ejecuciones fue v2, v3b, v8/v9b (lr 2e-5), v11 (90 actualizaciones, sin KL) y v12 (continuacion desde v11 ckpt-final, lr 1e-5, semilla 44).

## Capacidades

- Generacion de codigo Python de una sola pasada, con mejora medida en MBPP-test-200.
- Razonamiento de programacion mediante RLVR con recompensa verificable por tests unitarios.
- Integracion como adaptador LoRA sobre Qwen2.5-Coder-1.5B-Instruct, heredando las capacidades del modelo base (generacion de texto, codigo, tool calling del base).
- No se documentan capacidades de vision, audio ni modo de pensamiento explicito en la informacion disponible.
- Soporte multilingue: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion de funciones Python en pipelines de evaluacion automatica: el adaptador mejora la tasa de acierto en tests unitarios de una sola pasada (+6,5 pp en MBPP-test-200), lo que reduce el numero de reintentos necesarios en generacion de codigo verificable.
- Prototipado en entornos con GPU de consumo: al ser un adaptador LoRA sobre un modelo de 1,5B, puede ejecutarse en GPUs de gama media con cuantizacion Q4_K_M mediante llama.cpp, ideal para desarrollo local.
- Investigacion en RLVR: sirve como referencia reproducible de un pipeline GRPO con recompensa densa por test, con codigo y resultados publicados en el repositorio Forgebench.
- Evaluacion de tecnicas de decodificacion especulativa o solvers de inferencia: el adaptador es combinable con el solver Entropy-Tree + Amnesiac Repair del proyecto, que aporta mejoras adicionales (+15,5 pp en MBPP-200, +25,0 pp en HumanEval-164).
- Fine-tuning incremental sobre codigo: al ser un adaptador PEFT, puede cargarse con PeftModel y combinarse con otros adaptadores o servir como punto de partida para nuevos ciclos de RL.
- Benchmarking de robustez estadistica: los datos incluyen intervalos de Wilson y pruebas de McNemar, utiles para validar metodologias de evaluacion en modelos pequenos de codigo.

## Benchmarks y rendimiento

Resultados en MBPP test-200 (single-shot, hash 94404757c32cad48):

| Modelo | Aciertos | Wilson 95% | Delta vs base | Ganancias / perdidas | McNemar p |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (single-shot) | 60/200 (30,0%) | [24,1%, 36,7%] | — | — | — |
| v11-ckpt-75, escala 0,5 | 73/200 (36,5%) | [30,1%, 43,4%] | +6,5 pp | 20 / 7 | 0,0192 |
| v12-ckpt-75, escala 0,75 (replicacion) | 73/200 (36,5%) | [30,1%, 43,4%] | +6,5 pp | 22 / 9 | 0,0294 |

Subconjunto estrictamente no visto de 140 items (MBPP test items 60-199):

| Modelo | Aciertos | Delta vs base | Ganancias / perdidas | McNemar p |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 41/140 (29,3%) | — | — | — |
| v11-ckpt-75, escala 0,5 | 51/140 (36,4%) | +7,14 pp | 15 / 5 | 0,0414 |
| v12-ckpt-75, escala 0,75 | 52/140 (37,1%) | +7,86 pp | 18 / 7 | 0,0433 |

Slice de desarrollo MBPP-60 (usado para seleccionar checkpoint; baseline single-shot 19/60 = 31,7%): v11-ckpt-75 obtuvo 22/60 en escalas 0,5 y 0,75 (p = 0,453); v12-ckpt-75 obtuvo 20/60 a 0,5 y 21/60 a 0,75.

## Requisitos de hardware

- El adaptador es LoRA sobre un modelo base de 1,5B; el repositorio ocupa 0,2 GB.
- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base de 1,5B en cuantizacion Q4_K_M cabe en GPUs de consumo con 8 GB o menos.
- GPU recomendadas: el entrenamiento se realizo en AMD Radeon RX 9060 XT (15,8 GB) con ROCm 7.2.0 sobre WSL2; para inferencia, cualquier GPU compatible con llama.cpp o PEFT.
- Cabe en GPU de consumo: si, con cuantizacion GGUF del modelo base (Q4_K_M probado en los ejemplos).
- Opciones de despliegue: llama.cpp / llama-server con `--lora-scaled` (probado), PEFT con transformers, y cualquier runtime compatible con adaptadores LoRA.
- Latencia y throughput: no disponibles; el entrenamiento reporta ~0,86 s por actualizacion de prompt.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP test-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible | 60/200 (30,0%) | Apache-2.0 | Hugging Face |
| ForgeBench-GRPO-1.5B-V1 (v11-ckpt-75) | 1,5B + LoRA r=16 | No disponible | 73/200 (36,5%) | aegean-license-1.1 | Hugging Face |
| ForgeBench-GRPO-1.5B-V1 (v12-ckpt-75) | 1,5B + LoRA r=16 | No disponible | 73/200 (36,5%) | aegean-license-1.1 | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgo de seleccion: el checkpoint y la escala LoRA se eligieron a partir de un barrido de 12 configuraciones en el slice de desarrollo MBPP-60, por lo que los p-valores citados no corrigen por seleccion.
- Un solo benchmark: no hay confirmacion en HumanEval para los adaptadores; ambos adaptadores son de una sola semilla.
- La mejora de +6,5 pp es solo por pesos; el solver de inferencia del proyecto aporta mejoras mayores (+15,5 pp en MBPP-200, +25,0 pp en HumanEval-164) y es combinable.
- Licencia: el adaptador usa aegean-license-1.1 (licencia "other"), distinta de la Apache-2.0 del modelo base; revisar restricciones de uso comercial en el enlace de licencia.
- Riesgo de alucinacion: no documentado en la informacion proporcionada; el modelo base de 1,5B tiene capacidad limitada en tareas fuera de Python.
- Idiomas soportados: no disponibles en la informacion proporcionada.
- Contexto: no disponible en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912
- Repositorio Forgebench: https://github.com/AegeanWorks/Forgebench
- Benchmark card: https://github.com/AegeanWorks/Forgebench/blob/main/docs/BENCHMARK_CARD.md
- Licencia: https://github.com/AegeanWorks/Forgebench/blob/main/LICENSE
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

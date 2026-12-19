# AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912-LoRA

## Resumen

ForgeBench-GRPO-1.5B-V1-1912-LoRA es un conjunto de dos adaptadores LoRA (PEFT) publicados por AegeanWorks sobre el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct. El proyecto ForgeBench busca mejorar la capacidad de generacion de codigo Python de un modelo pequeno mediante entrenamiento con refuerzo online (GRPO/RLVR) sobre un pool de 7.702 problemas verificados y descontaminados frente a MBPP-test y HumanEval.

El adaptador principal (`v11-ckpt-75`, escala 0.5) y su replicacion (`v12-ckpt-75`, escala 0.75) elevan la tasa de acierto single-shot en MBPP test-200 del 30,0% del modelo base al 36,5% (+6,5 puntos porcentuales), con significacion estadistica McNemar p = 0,0192 y p = 0,0294 respectivamente. Es el primer resultado con pesos entrenados del proyecto que supera el umbral p < 0,05 en una porcion retenida bloqueada y que se replica en dos checkpoints independientes.

Su relevancia practica radica en que demuestra que un ajuste LoRA de rango 16 entrenado en una GPU de consumo (AMD Radeon RX 9060 XT, 15,8 GB) puede producir mejoras medibles y estadisticamente significativas en un modelo de 1,5B, con adaptadores distribuidos tanto en formato PEFT (safetensors) como en GGUF LoRA para llama.cpp.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-1.5B-Instruct) con adaptadores LoRA PEFT |
| Parametros totales | No disponible (adaptador LoRA r=16; el modelo base tiene 1,5B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-Coder-1.5B-Instruct) |
| Tipos de cuantizacion | GGUF LoRA en F16; el modelo base admite cuantizaciones GGUF (ejemplo documentado: q4_k_m) |
| Idiomas soportados | No disponibles (heredados del modelo base) |
| Licencia | Apache-2.0 |
| Formato de pesos | PEFT (safetensors) y GGUF LoRA (F16) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango 16 con `lora_alpha=32`, dropout 0, aplicados sobre las proyecciones `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` del modelo base Qwen2.5-Coder-1.5B-Instruct. Se entrenaron con GRPO/RLVR online: G=8 rollouts on-policy por prompt (temperatura 0,8, top-k 50, max_new 128), recompensa densa por test (`1.0` si pasan todos los tests unitarios, `0.05 + 0.25 * passed_fraction` en caso contrario), normalizacion de ventaja relativa al grupo (se omiten grupos uniformes), un paso de optimizador por lote de rollouts (ratio PPO identicamente 1, equivalente a REINFORCE), sin penalizacion KL en v11/v12, LR coseno de `2e-5` (v11) y luego `1e-5` (v12), AdamW y grad-norm clip 1.0.

El pool de entrenamiento consta de 7.702 problemas unicos verificados: 464 de MBPP train/val y 7.238 de KodCode-V1, descontaminados frente a MBPP-test-200, MBPP-test-60 y HumanEval (0% de solapamiento). El entrenamiento se ejecuto en una AMD Radeon RX 9060 XT (15,8 GB) via ROCm 7.2.0 sobre WSL2, con un tiempo aproximado de 0,86 s por actualizacion de prompt. La cadena de ejecuciones fue v2 -> v3b -> v8/v9b (lr 2e-5) -> v11 (90 actualizaciones, sin KL) -> v12 (continuacion desde v11 `ckpt-final`, lr 1e-5, semilla 44). Los adaptadores se empaquetan de forma que `lora_alpha=16` corresponde a escala 0.5 en llama.cpp y `lora_alpha=24` a escala 0.75.

## Capacidades

- Generacion de codigo Python, con enfasis en resolucion de problemas de programacion tipo MBPP (funciones a partir de descripcion en lenguaje natural).
- Razonamiento paso a paso para sintesis de codigo y verificacion contra tests unitarios (inferencia de recompensa verificable en entrenamiento).
- Capacidades heredadas del modelo base Qwen2.5-Coder-1.5B-Instruct: generacion de texto, instrucciones en lenguaje natural, soporte de chat (modelo Instruct).
- Compatibilidad con tool calling y agentes: no documentada de forma especifica para este adaptador; disponible solo en la medida en que lo herede del modelo base.
- Capacidades multilingues: no documentadas en la informacion proporcionada.
- Modo de pensamiento extendido (etiquetas think): no documentado en la informacion proporcionada.
- Vision y audio: no soportados.

## Casos de uso

- Generacion asistida de funciones Python en entornos de desarrollo: el adaptador mejora la tasa de acierto single-shot en MBPP test-200 del 30,0% al 36,5%, por lo que resulta adecuado para autocompletar o proponer implementaciones de funciones pequenas a partir de una descripcion, con verificacion posterior mediante tests.
- Pipelines de evaluacion y benchmarking de modelos pequenos de codigo: el repositorio incluye el adaptador y los registros de resultados (`results/T-coder15-grpo-v11-ckpt75-mbpp200.json`), lo que permite reproducir la comparacion frente al modelo base con el mismo arnes de MBPP.
- Despliegue local en GPU de consumo: al ser un LoRA de rango 16 sobre un modelo de 1,5B, puede servirse con llama.cpp y el modelo base cuantizado (por ejemplo q4_k_m) en una unica GPU consumer, con `--lora-scaled` aplicando la escala evaluada (0.5 para v11, 0.75 para v12).
- Investigacion en RLVR y GRPO: el adaptador sirve como referencia reproducible de entrenamiento con GRPO sin penalizacion KL sobre un pool descontaminado, util para estudiar la estabilidad del refuerzo online en modelos pequenos.
- Combinacion con el solver de inferencia de ForgeBench: el adaptador (+6,5 pp en MBPP-200) puede combinarse con el solver apilado Entropy-Tree + Amnesiac Repair del proyecto, que por si solo reporta +15,5 pp en MBPP-200 y +25,0 pp en HumanEval-164 sobre el mismo modelo base.
- Evaluacion de tecnicas de escalado de LoRA: los dos adaptadores (v11 a escala 0.5 y v12 a escala 0.75) permiten comparar el efecto de la escala del adaptador en la misma tarea, con resultados equivalentes (73/200 en ambos) y replicacion independiente.
- Prototipado de asistentes de codigo en entornos con restricciones de hardware: al requerir solo el modelo base cuantizado mas un LoRA F16 de pequeno tamano, es viable en portatiles con GPU integrada o dedicada de gama media.

## Benchmarks y rendimiento

Resultados single-shot en MBPP test-200 (`slices/mbpp-test-200.jsonl`, hash `94404757c32cad48`):

| Modelo | Aciertos | Wilson 95% | Delta vs base | Ganancias / perdidas | McNemar p |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (single-shot) | 60/200 (30,0%) | [24,1%, 36,7%] | — | — | — |
| `v11-ckpt-75`, escala 0.5 | 73/200 (36,5%) | [30,1%, 43,4%] | +6,5 pp | 20 / 7 | 0,0192 |
| `v12-ckpt-75`, escala 0.75 (replicacion) | 73/200 (36,5%) | [30,1%, 43,4%] | +6,5 pp | 22 / 9 | 0,0294 |

Subconjunto estrictamente no visto de 140 items (MBPP test items 60-199):

| Modelo | Aciertos | Delta vs base | Ganancias / perdidas | McNemar p |
|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct | 41/140 (29,3%) | — | — | — |
| `v11-ckpt-75`, escala 0.5 | 51/140 (36,4%) | +7,14 pp | 15 / 5 | 0,0414 |
| `v12-ckpt-75`, escala 0.75 | 52/140 (37,1%) | +7,86 pp | 18 / 7 | 0,0433 |

Porcion de desarrollo MBPP-60 (usada para seleccion de checkpoint; baseline single-shot 19/60 = 31,7%): `v11-ckpt-75` obtuvo 22/60 en ambas escalas 0.5 y 0.75 (p = 0,453); `v12-ckpt-75` obtuvo 20/60 a 0.5 y 21/60 a 0.75.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base tiene 1,5B parametros; el repositorio del adaptador ocupa 0,2 GB. El ejemplo de despliegue usa `qwen2.5-coder-1.5b-instruct-q4_k_m.gguf` mas el LoRA F16.
- GPU recomendadas: no se especifican requisitos de inferencia. El entrenamiento se realizo en una AMD Radeon RX 9060 XT (15,8 GB) via ROCm 7.2.0 sobre WSL2.
- GPU de consumo: el ejemplo de llama.cpp con q4_k_m sugiere que cabe en GPU consumer de gama media; no se detalla un modelo concreto de GPU para inferencia.
- Opciones de despliegue: llama.cpp (`llama-server` con `--lora-scaled` y los GGUF LoRA de `gguf/`) y PEFT con `transformers` (`PeftModel.from_pretrained` sobre el modelo base en bfloat16, subcarpetas `v11-ckpt-75/` o `v12-ckpt-75/`).
- Latencia y throughput: no disponibles. Solo se documenta el tiempo de entrenamiento: ~0,86 s por actualizacion de prompt en la RX 9060 XT.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MBPP-200 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (base) | 1,5B | No disponible en la informacion | 60/200 (30,0%) | Apache-2.0 | Hugging Face |
| ForgeBench-GRPO-1.5B-V1-1912-LoRA (v11, escala 0.5) | 1,5B base + LoRA r=16 | No disponible en la informacion | 73/200 (36,5%) | Apache-2.0 | Hugging Face |
| ForgeBench-GRPO-1.5B-V1-1912-LoRA (v12, escala 0.75) | 1,5B base + LoRA r=16 | No disponible en la informacion | 73/200 (36,5%) | Apache-2.0 | Hugging Face |
| ForgeBench-GRPO-1.5B-V1-1912 (modelo fusionado) | 1,5B | No disponible en la informacion | No disponible en la informacion | Apache-2.0 | Hugging Face |

No se han publicado en la informacion disponible comparativas con otros modelos de la misma categoria (por ejemplo, otros modelos de codigo de 1-2B) mas alla del modelo base y el modelo fusionado del mismo proyecto.

## Limitaciones y advertencias

- Sesgo de seleccion: el checkpoint y la escala del LoRA se eligieron a partir de un barrido de 12 configuraciones sobre el conjunto de desarrollo MBPP-60, por lo que los valores p citados no corrigen por seleccion. La replicacion (`v12-ckpt-75`, escala 0.75) reproduce de forma independiente el mismo resultado de 73/200.
- Un solo benchmark: no hay confirmacion en HumanEval para los adaptadores; ambos adaptadores son de una sola semilla.
- Ganancia solo por pesos: el LoRA aporta +6,5 pp en MBPP-200 por si mismo. El solver apilado de inferencia de ForgeBench (Entropy-Tree + Amnesiac Repair) produce mejoras mayores sobre el mismo base (+15,5 pp en MBPP-200 y +25,0 pp en HumanEval-164) y puede combinarse con el adaptador.
- Riesgo de alucinacion: no se documenta de forma especifica; al tratarse de un modelo de codigo de 1,5B, es esperable que genere soluciones sintacticamente plausibles pero incorrectas, por lo que se recomienda validacion con tests unitarios.
- Limitaciones de idioma: los idiomas soportados no estan documentados en la informacion proporcionada; el pool de entrenamiento es exclusivamente Python y en ingles (MBPP y KodCode-V1).
- Restricciones de licencia: Apache-2.0, la misma que el modelo base Qwen/Qwen2.5-Coder-1.5B-Instruct; se debe consultar la model card del base para atribucion.
- Caveat de produccion: la evaluacion es single-shot y sobre un unico benchmark; no se han publicado datos de latencia, throughput ni comportamiento en conversaciones multi-turno o tareas fuera de MBPP.
- El recuento de parametros no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912-LoRA
- Modelo fusionado completo: https://huggingface.co/AegeanWorks/ForgeBench-GRPO-1.5B-V1-1912
- Codigo y suite de benchmarks: https://github.com/AegeanWorks/Forgebench
- Benchmark card: https://github.com/AegeanWorks/Forgebench/blob/main/docs/BENCHMARK_CARD.md
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct

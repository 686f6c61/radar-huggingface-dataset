# flintglass/PrismCode-27B

## Resumen

PrismCode-27B es un ajuste fino (fine-tune) especializado en generacion de codigo Python desarrollado por flintglass sobre el modelo base Qwen/Qwen3.8-27B (Apache-2.0). El modelo se entrena mediante RLVR (Reinforcement Learning with Verifiable Rewards) con un algoritmo GRPO on-policy (PPO-clipped, `r=32`, 20 pasos, `K=8` rollouts por prompt), usando como recompensa la ejecucion real de tests unitarios en subprocesos aislados. El autor declara cero SFT sintetico y cero destilacion de modelos propietarios, lo que lo posiciona como un especialista de codigo entrenado exclusivamente con senal verificable de ejecucion.

Con 27.781.427.952 parametros (27,78 B) y pesos en safetensors, se presenta como el cuarto miembro de la "coleccion 27B" de flintglass junto a PrismAgent-27B, PrismVerify-27B y PrismSQL-27B. Su propuesta de valor es mejorar la precision estricta en EvalPlus (HumanEval+ y MBPP+) respecto al base, manteniendo o reduciendo el numero de tokens generados: +1,22 puntos en HumanEval+ y +1,32 en MBPP+ con un 28 % menos de tokens en esta ultima.

Es relevante ahora porque demuestra que el RLVR on-policy con recompensa de ejecucion puede exprimir mejoras medibles sobre un base ya fuerte sin recurrir a datos sinteticos ni destilacion, y porque se distribuye bajo Apache-2.0 con cuantizaciones GGUF oficiales, lo que facilita su adopcion en pipelines de generacion de codigo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5/Qwen3, segun tags `qwen3_5` y `qwen3`); detalles internos no disponibles |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF oficiales: `Q4_K_M`, `Q5_K_M`, `Q6_K`; pesos originales en bfloat16 |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 (atribucion CC BY 4.0 para mezclas que usan `nvidia/OpenCodeInstruct`) |
| Formato de pesos | safetensors (repo de 55,6 GB); GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte del base Qwen/Qwen3.8-27B, un transformer decoder-only de 27,78 B parametros. Sobre el se aplica un entrenamiento de RLVR puro on-policy mediante GRPO con clipping tipo PPO (`r=32`, 20 pasos de entrenamiento, `K=8` rollouts por prompt). La recompensa se obtiene ejecutando tests unitarios en subprocesos aislados, con penalizacion cero por acortar la longitud de la respuesta, lo que evita el sesgo habitual hacia salidas mas cortas a costa de correccion. El autor declara explicitamente ausencia de SFT sintetico y de destilacion de modelos propietarios.

Entre los datos de entrenamiento se menciona el uso de mezclas que incluyen `nvidia/OpenCodeInstruct`, sujetas a atribucion CC BY 4.0. No se especifica el numero total de tokens de entrenamiento ni la composicion completa del dataset. La innovacion tecnica destacable es el uso de recompensa de ejecucion verificable en un regimen estrictamente on-policy, con ejecucion aislada de tests, lo que reduce el riesgo de recompensas espurias.

## Capacidades

- Generacion de codigo Python, con foco en funciones y soluciones verificables por tests unitarios.
- Razonamiento de codigo orientado a correccion estricta (edge cases de EvalPlus).
- Reduccion de verbosidad: genera menos tokens que el base manteniendo o mejorando la precision.
- Modo de generacion sin razonamiento explicito (`enable_thinking=False` en la plantilla de chat); el modelo soporta etiquetas think segun la plantilla de Qwen.
- Soporte de chat multi-turno mediante `apply_chat_template`.
- Capacidad multimodal declarada por el pipeline `image-text-to-text` en los tags, aunque la model card solo documenta generacion de texto; tratar con cautela.
- No se documentan tool calling, function calling ni capacidades de agente en la informacion disponible.
- Multilingue: solo se declara ingles (`en`).

## Casos de uso

- Generacion de funciones Python en produccion: el modelo resuelve tareas tipo HumanEval/MBPP con alta precision estricta, adecuado para autocompletar o sintetizar funciones con firma y docstring dados, validando despues con tests.
- Reparacion de codigo guiada por tests: gracias al entrenamiento con recompensa de ejecucion, es apropiado para iterar sobre fragmentos que fallan tests unitarios y proponer correcciones que pasen los edge cases.
- Asistente de coding en IDE: su menor verbosidad (hasta -28 % de tokens en MBPP+) reduce latencia y coste en autocompletado o sugerencias inline.
- Generacion de tests unitarios y casos limite: util para ampliar suites de pruebas en pipelines de CI/CD, donde el modelo propone casos adicionales que luego se ejecutan.
- Migracion y refactorizacion de codigo Python: puede reescribir funciones manteniendo contrato de entrada/salida, verificable con la suite de tests existente.
- Evaluacion comparativa de modelos de codigo: sirve como referencia especializada en EvalPlus estricto para benchmarking interno frente al base y a otros modelos.
- Despliegue local en entornos con requisitos de privacidad: al ser Apache-2.0 y ofrecer GGUF, puede ejecutarse en infraestructura propia sin depender de APIs externas.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre EvalPlus estricto (542 tareas), decodificacion greedy (`temperature=0.0`, `enable_thinking=False`):

| Benchmark | Tareas | Qwen3.8-27B (base) | PrismCode-27B | Delta | Tokens medios (base -> PrismCode) |
|---|---:|---:|---:|---:|---:|
| HumanEval+ (EvalPlus strict) | 164 | 88,41 % (145/164) | 89,63 % (147/164) | +1,22 pts | 272,1 -> 247,9 (-9 %) |
| MBPP+ (EvalPlus strict) | 378 | 78,57 % (297/378) | 79,89 % (302/378) | +1,32 pts | 154,2 -> 111,6 (-28 %) |
| EvalPlus macro average | 542 | 83,49 % | 84,76 % | +1,27 pts | no disponible |
| EvalPlus micro average | 542 | 81,55 % (442/542) | 82,84 % (449/542) | +1,29 pts | no disponible |

Baselines verificados en `leaderboard.json` sobre `PrismCode-Hard` (segun el autor): Gemma-4-31B-IT 90,76 %, GPT-OSS-120B 89,95 %, DeepSeek-V3.2 83,15 %, Qwen3.6-35B-A3B 83,15 %, Qwen3.8-27B 81,25 %. Nota del autor: las tareas de test de `PrismCode-Hard` comparten el mismo pipeline generador sintetico que el split de entrenamiento (problemas disjuntos, no OOD humano independiente) y la seleccion de checkpoint uso monitorizacion de validacion/benchmark, lo que puede inflar los resultados.

## Requisitos de hardware

- VRAM para inferencia en bfloat16: aproximadamente 55,6 GB de pesos, mas overhead de activaciones y KV cache; se recomienda 64-80 GB.
- VRAM con GGUF: `Q4_K_M` en torno a 16-18 GB, `Q5_K_M` en torno a 19-21 GB, `Q6_K` en torno a 22-24 GB (estimaciones segun tamano de pesos; no confirmadas por el autor).
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16; para cuantizaciones GGUF, RTX 4090 (24 GB) puede ejecutar `Q4_K_M` y `Q5_K_M`; `Q6_K` queda al limite.
- Cabe en GPU de consumo: si, con GGUF `Q4_K_M`/`Q5_K_M` en RTX 4090 o similar de 24 GB; en GPUs de 16 GB requeriria cuantizaciones mas agresivas no publicadas oficialmente.
- Opciones de despliegue: `transformers` (documentado en la model card), llama.cpp/Ollama con los GGUF oficiales, vLLM y TGI (compatibilidad no confirmada explicitamente, aunque el tag `endpoints_compatible` sugiere soporte de endpoints).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | EvalPlus / codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismCode-27B | 27,78 B | no disponible | 89,63 % HumanEval+, 79,89 % MBPP+ | Apache-2.0 | HF + GGUF |
| Qwen3.8-27B (base) | 27 B (aprox.) | no disponible | 88,41 % HumanEval+, 78,57 % MBPP+ | Apache-2.0 | HF |
| Gemma-4-31B-IT | 31 B (aprox.) | no disponible | 90,76 % en PrismCode-Hard | no disponible en la informacion | HF |
| Qwen3.6-35B-A3B | 35 B (MoE, 3 B activos aprox.) | no disponible | 83,15 % en PrismCode-Hard | Apache-2.0 (segun Qwen) | HF |

Comparativa limitada: los datos de Gemma-4-31B-IT y Qwen3.6-35B-A3B provienen del leaderboard `PrismCode-Hard` citado por el autor, no de EvalPlus estandar, por lo que no son directamente comparables con las cifras de HumanEval+/MBPP+.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles; no se garantiza calidad en castellano u otros idiomas.
- Especializado en Python; su rendimiento en otros lenguajes de programacion no esta documentado y probablemente sea inferior al del base.
- Riesgo de alucinacion en APIs, librerias o firmas no vistas durante el entrenamiento; validar siempre con ejecucion de tests.
- La evaluacion `PrismCode-Hard` no es OOD humano independiente (mismo pipeline sintetico que el train split) y la seleccion de checkpoint uso monitorizacion de benchmarks, lo que puede sobreestimar el rendimiento real.
- Las mejoras sobre el base son modestas (+1,22 a +1,32 puntos); no es un salto cualitativo en capacidad bruta.
- La capacidad multimodal (`image-text-to-text`) aparece en tags pero no esta documentada en la model card; no asumirla en produccion.
- Requiere atribucion CC BY 4.0 para las mezclas que usan `nvidia/OpenCodeInstruct`; revisar obligaciones de atribucion incluso bajo Apache-2.0.
- No se documentan capacidades de tool calling ni de agente; para flujos agenticos es preferible PrismAgent-27B del mismo autor.
- Longitud de contexto no especificada: no disenar pipelines que dependan de ventanas largas sin verificarlo empiricamente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismCode-27B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismCode-27B-GGUF
- PrismAgent-27B: https://huggingface.co/flintglass/PrismAgent-27B
- PrismVerify-27B: https://huggingface.co/flintglass/PrismVerify-27B
- PrismSQL-27B: https://huggingface.co/flintglass/PrismSQL-27B
- Modelo base Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset NVIDIA OpenCodeInstruct: https://huggingface.co/datasets/nvidia/OpenCodeInstruct

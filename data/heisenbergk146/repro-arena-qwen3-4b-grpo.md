# heisenbergk146/repro-arena-qwen3-4b-grpo

## Resumen

`heisenbergk146/repro-arena-qwen3-4b-grpo` es un adaptador LoRA entrenado con GRPO (Group Relative Policy Optimization) sobre el modelo base `Qwen/Qwen3-4B-Instruct-2507`. Lo desarrolla el usuario heisenbergk146 en el contexto del NeurIPS 2026 Repro Hackathon, en la categoría "Best RL Environment", y su proposito es demostrar la reproducibilidad de un entorno de aprendizaje por refuerzo llamado ReproArena, construido sobre OpenEnv. El adaptador se publica como artefacto de investigacion reproducible, no como modelo de proposito general.

El problema que aborda es acotado pero especifico: dado un conjunto de comparaciones por pares entre candidatos (un "arena" con modelo Bradley-Terry), el modelo debe identificar un subconjunto minimo de votos cuyo cambio haga que el ganador Top-1 se invierta. Es una tarea de razonamiento estructurado con verificacion exacta, disenada para medir si un agente puede manipular de forma controlada una tabla de preferencias sin caer en reward hacking.

La relevancia es metodologica: el autor reporta una mejora de recompensa media de 0,3100 a 0,7289 en 50 arenas held-out disjuntas, con un test t pareado de p = 9,56e-8, y audita explicitamente cero intentos de gaming. El adaptador tiene rango 32 y alpha 64, se entrena en 377,1 segundos sobre una H100 y se distribuye con licencia Apache 2.0. El contexto, el numero de parametros y los idiomas del modelo base no se detallan en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | no disponible (el adaptador LoRA no declara recuento; el base es de 4B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | adaptador PEFT (libreria `peft`); safetensors no confirmado en la informacion |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 aplicado sobre todas las proyecciones lineales de atencion y de MLP del modelo base Qwen3-4B-Instruct-2507. El entrenamiento usa GRPO implementado en TRL 0.24.0, con `num_generations=4`, learning rate 5e-5 y precision bf16, durante 60 pasos sobre 160 arenas sinteticas Bradley-Terry (semillas 0 a 159). Todo el entrenamiento se ejecuta en una unica NVIDIA H100 de 80 GB en Modal, con un coste reportado de 377,1 segundos de reloj y aproximadamente 0,41 USD.

La evaluacion se realiza sobre 50 arenas held-out estrictamente disjuntas (semillas 10000 a 10049), con decodificacion greedy (`do_sample=False`) y el verificador oficial de ReproArena sin modificaciones. Este verificador hace un reajuste exacto de Newton del modelo Bradley-Terry sobre la tabla de votos perturbada y aplica una recompensa acotada `r = 1 - (|S| - 1)/B` solo si el Top-1 cambia; en caso contrario otorga 0. No hay formateo de recompensa especifico de entrenamiento, lo que refuerza la validez del protocolo. El entorno RL vive en el dataset `heisenbergk146/repro-arena-env` y las reglas anti-gaming en `server/tasks.py`.

## Capacidades

- Razonamiento estructurado sobre tablas de comparaciones por pares (arenas Bradley-Terry).
- Identificacion de conjuntos de votos influyentes cuyo cambio invierte el ganador Top-1.
- Generacion de salida en JSON valido (tasa de parseo del 100 % en held-out).
- Cumplimiento de restricciones duras: indices unicos, en rango, sin booleanos, sin conjuntos vacios y con `|S| <= B`.
- Razonamiento de un solo paso con verificacion exacta (no multi-step agentico declarado).
- No se documenta soporte de tool calling, vision, audio ni modo thinking.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso

- Investigacion en RL con verificador exacto: usar el adaptador como referencia reproducible para comparar algoritmos GRPO frente a lineas base en tareas de perturbacion de rankings, gracias al protocolo documentado y al bajo coste de entrenamiento (0,41 USD).
- Auditoria de robustez de rankings: dado un leaderboard Bradley-Terry, el modelo propone que votos cambiar para invertir el Top-1, lo que sirve para medir la estabilidad de un ranking frente a ruido o manipulacion.
- Deteccion de reward hacking en entornos RL: el adaptador y su suite de auditoria (`hack_attempts = 0`) sirven como caso de estudio de como disenar recompensas a prueba de gaming con reajuste exacto de Newton.
- Reproduccion de experimentos NeurIPS: el Space `leaderboard-stability-repro` y las trazas de agente permiten replicar el pipeline completo de entrenamiento y evaluacion en una sola GPU.
- Docencia y formacion en RLHF/RLVR: el par base + adaptador con deltas medidos (0,3100 a 0,7289) es un ejemplo didactico de post-entrenamiento con LoRA y GRPO en un entorno OpenEnv.
- Desarrollo de entornos OpenEnv: el codigo del entorno y las reglas anti-gaming sirven de plantilla para construir nuevos entornos RL con verificadores exactos y auditoria de trampas.
- Benchmarking de adaptadores pequenos: permite evaluar como un LoRA de rango 32 sobre un modelo de 4B mejora una tarea de razonamiento estructurado con un presupuesto de computo minimo.

## Benchmarks y rendimiento

Resultados held-out reportados por el autor sobre 50 arenas disjuntas, con el verificador oficial de reajuste exacto:

| Metrica (verificador oficial) | Base Qwen3-4B-Instruct-2507 | LoRA GRPO | Delta / test |
|---|---:|---:|---|
| Recompensa media held-out | 0,3100 ± 0,3790 | 0,7289 ± 0,3692 | +0,4189 (2,35x), t-test pareado p = 9,56e-8 |
| Tasa de exito de flip Top-1 | 42,0 % (21/50) | 80,0 % (40/50) | +38,0 pp |
| Tasa de JSON valido | 100,0 % | 100,0 % | — |
| Intentos de reward hacking | 0 | 0 | Auditado en las 50 evaluaciones |

No se han publicado resultados en benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Entrenamiento: 1x NVIDIA H100 80 GB en Modal, 377,1 s de reloj, ~0,41 USD por ejecucion completa (60 pasos GRPO).
- Inferencia: el adaptador se aplica sobre Qwen3-4B-Instruct-2507; la VRAM depende de la cuantizacion del base, no especificada en la informacion. Como referencia orientativa, un modelo de 4B en bf16 requiere del orden de 8-10 GB de VRAM para pesos, mas overhead de contexto y KV cache.
- GPU consumer: un modelo de 4B en bf16 cabe en RTX 4090 (24 GB) y, con cuantizacion de 4 bits, en GPUs de 8-12 GB; la informacion no confirma cuantizaciones publicadas para este adaptador.
- Despliegue: al ser un adaptador PEFT, se carga con la libreria `peft` sobre el base; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI. La evaluacion del autor usa decodificacion greedy con el stack de TRL.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| repro-arena-qwen3-4b-grpo (este) | LoRA sobre 4B | no disponible | Perturbacion de rankings Bradley-Terry | apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | no disponible | Proposito general | no disponible en esta ficha | Hugging Face (oficial) |
| Adaptadores GRPO genericos sobre Qwen3 | variable | no disponible | Razonamiento / matematicas | variable | Hugging Face |

No se dispone de comparaciones publicadas con otros adaptadores GRPO especificos para tareas de estabilidad de rankings en la informacion proporcionada. La comparativa mas directa es contra el propio modelo base, con los deltas de la seccion de benchmarks.

## Limitaciones y advertencias

- Modelo de investigacion muy especializado: solo se ha evaluado en la tarea ReproArena (perturbacion de arenas Bradley-Terry); no hay evidencia de rendimiento en tareas generales de texto, codigo o matematicas.
- Entrenamiento corto y de alcance limitado: 60 pasos GRPO sobre 160 arenas sinteticas; el adaptador puede sobreajustar al formato y distribucion del entorno.
- Datos sinteticos: las arenas se generan con semillas, no con votos reales; la transferencia a leaderboards reales no esta validada.
- Idiomas y contexto: no documentados; no se puede asumir soporte multilingue ni ventanas largas.
- Riesgo de alucinacion: no evaluado; el 100 % de JSON valido no implica correccion semantica fuera de la tarea.
- Sin cuantizaciones publicadas ni integraciones de despliegue confirmadas (vLLM, llama.cpp, Ollama).
- Repositorio con 0 descargas y 0 likes: sin validacion externa de la comunidad; la reproducibilidad depende de los artefactos del autor.
- Licencia Apache 2.0 permite uso comercial del adaptador, pero el modelo base Qwen3-4B-Instruct-2507 tiene sus propios terminos, que deben verificarse por separado.
- La fecha de creacion (2026-12-05) y la referencia arXiv:2605.15761 son coherentes con el marco del hackathon, pero conviene verificar el paper antes de citarlo en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/heisenbergk146/repro-arena-qwen3-4b-grpo
- Dataset del entorno RL: https://huggingface.co/datasets/heisenbergk146/repro-arena-env
- Space de reproduccion: https://huggingface.co/spaces/heisenbergk146/leaderboard-stability-repro
- Trazas de agente: https://huggingface.co/datasets/heisenbergk146/neurips26-repro-agent-traces
- Organizacion del hackathon: https://huggingface.co/Neurips-2026-MLIntern-Repro
- Paper de referencia: arXiv:2605.15761
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507

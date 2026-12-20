# leolin65/physical-ai-cup-stacking

## Resumen
`leolin65/physical-ai-cup-stacking` es la página de proyecto de un trabajo de robótica de imitación para la tarea de apilar vasos (cup stacking) en simulación Isaac Sim, con un brazo Franka. El repositorio no contiene pesos: actúa como índice que enlaza los checkpoints publicados (políticas ACT entrenadas con LeRobot 0.4.4) y los datasets de demostraciones. El autor es leolin65 y el contexto es un proyecto de curso (TAICA Physical AI, nivel entrada).

La política recibe imagen de cámara frontal, imagen de cámara de muñeca y estado articular, y predice una secuencia de acciones. El resultado principal del proyecto es que el checkpoint enviado (`leolin65/act_r3_outer2x_a1_te`) alcanza 43/50 y 45/50 rollouts exitosos en dos semillas de evaluación, partiendo de 0/50 en la primera ronda. La conclusión técnica más relevante es que la mayor mejora (de 28/50 a 43/50) no vino de reentrenar, sino de cambiar la ejecución de la política a temporal ensembling en inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet-18, implementado en LeRobot 0.4.4 |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; chunk de acciones de 100 pasos (`chunk size 100`) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin salida textual) |
| Licencia | no disponible |
| Formato de pesos | no disponible en esta ficha; los checkpoints se distribuyen en repositorios LeRobot separados |

Otros hiperparámetros declarados: batch 32, learning rate 2e-5, entrenamiento con AMP, 40.000 pasos en el checkpoint enviado.

## Arquitectura y entrenamiento
ACT es un transformer de acción por trozos (action chunking): predice 100 acciones futuras a partir de la observación actual y, por defecto, las ejecuta en bucle abierto hasta volver a observar. El backbone visual es ResNet-18 y el entrenamiento es por imitación supervisada sobre demostraciones teleoperadas en Isaac Sim (`HCIS-CupStacking-SingleArm-v0`), sin RLHF ni DPO.

El proyecto documenta tres hallazgos de entrenamiento. Primero, la cobertura del dataset fue determinante: las demostraciones iniciales cubrían solo la esquina cercana del rectángulo de evaluación y la política puntuaba 0/50; completar cobertura de pose, iluminación y redacción elevó el resultado a 28/50 con 178 episodios. Segundo, la pérdida de entrenamiento no predice el éxito: tres semillas de entrenamiento terminan con pérdida 0,026-0,027 y puntúan 28/50, 23/50 y 14/50 en ejecución en bucle abierto, por lo que la selección de checkpoints se hizo por la puntuación de 50 rollouts. Tercero, la mezcla de datos importó más que el tamaño tras aplicar temporal ensembling: 208 demostraciones adicionales en el lado lejano mejoraron esa región de 25/32 a 29/32 pero degradaron la cercana de 18/18 a 15/18.

La innovación operativa destacada es el temporal ensembling en inferencia: con `n_action_steps` de 100 a 1 y `temporal_ensemble_coeff` de null a 0,01 en `config.json`, la política replanifica en cada paso y ejecuta la media ponderada de todos los planes para el paso actual. Sobre las mismas 50 escenas recuperó 15 fallos sin perder ninguno (McNemar exacto p = 6,1e-5) y redujo la dispersión entre semillas de 14 a 5 episodios.

## Capacidades
- Control robótico de manipulación: recoger un vaso azul y apilarlo sobre un vaso rosa en simulación.
- Política multimodal de imitación: entrada de cámara frontal, cámara de muñeca y estado articular; salida de acciones articulares.
- Action chunking con predicción de 100 acciones y replanificación opcional paso a paso mediante temporal ensembling.
- Evaluación reproducible sobre el script público `eval/cup_stacking_eval.py` con 50 rollouts por semilla.
- No dispone de generación de texto, razonamiento lingüístico, código, matemáticas, tool calling, agentes, capacidades multilingües, visión general ni modo de razonamiento explícito.

## Casos de uso
- Investigación en imitación robótica: punto de partida reproducible para estudiar el efecto de la cobertura del dataset y de la ejecución en bucle abierto frente a temporal ensembling en una tarea de manipulación concreta.
- Benchmark de políticas de manipulación en Isaac Sim: la tarea `HCIS-CupStacking-SingleArm-v0` y el script de evaluación permiten comparar ACT, Diffusion Policy u otras políticas bajo el mismo protocolo de 50 rollouts.
- Docencia y proyectos de curso: el repositorio documenta el pipeline completo (datasets, comandos de entrenamiento, scripts de Slurm, log de pérdida) y sirve como material de referencia para aprender LeRobot 0.4.4.
- Estudio de selección de checkpoints: evidencia empírica de que la pérdida de entrenamiento no correlaciona con el éxito en tarea, útil para diseñar protocolos de validación por rollouts.
- Análisis de robustez por región del espacio de trabajo: los datos por región (lado cercano y lado lejano) permiten estudiar cómo la mezcla de demostraciones afecta al rendimiento espacial.
- Reproducción de resultados en clúster: los scripts de Slurm y el comando de descarga con revisión fija (`e5aabd08434daaafc05a278925711896a27a35e6`) facilitan la réplica del 43/50 y 45/50 en semillas 42 y 43.

## Benchmarks y rendimiento

| Modelo | Conjunto de entrenamiento | Pasos | Semilla 42 | Semilla 43 |
|---|---|---|---|---|
| `act_r3_outer2x_a1_te` (enviado) | r3-outer2x | 40.000 | 43/50 | 45/50 |
| `act_r3_outer2x_a1` (bucle abierto) | r3-outer2x | 40.000 | 28/50 | no evaluado |
| `act_r3_outer2x_a1_s2000` | r3-outer2x | 40.000 | 23/50 | no evaluado |
| `act_r3_outer2x_a1_s3000` | r3-outer2x | 40.000 | 14/50 | no evaluado |
| `act_r3_outer2x_a1_s2000_te` | r3-outer2x | 40.000 | 38/50 | 44/50 |
| `act_r3_outer2x_a1_s3000_te` | r3-outer2x | 40.000 | 38/50 | 41/50 |

Progresión documentada del proyecto: 0/50 (ronda A, Diffusion Policy), 12/50 (ronda B, poses sobre el rectángulo de evaluación), 23/50 (ronda B, cambio a ACT), 28/50 (ronda C, 178 episodios con cobertura completa), 28/50 (A1, duplicado del semiplano exterior) y 43/50 (a1_te, temporal ensembling). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada; el comando de reproducción usa `--device=cuda` y `--num_envs=1`.
- GPU recomendadas: no disponible; el proyecto cita scripts de Slurm y una rama `aarch64-spark`, lo que sugiere ejecución en clúster y posiblemente en hardware tipo Grace/Spark, pero no se detallan modelos de GPU.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: LeRobot 0.4.4 con `scripts/rollout.py`, `--policy_type=lerobot-act`, Isaac Sim con `--enable_cameras --headless`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. Se advierte que la reproducibilidad no es exacta a nivel de bit por la física y la numerología de GPU, con diferencias de aproximadamente un episodio por reejecución.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / chunk | Rendimiento en la tarea | Licencia |
|---|---|---|---|---|---|
| `act_r3_outer2x_a1_te` | ACT + temporal ensembling | no disponible | chunk 100, replanificación por paso | 43/50 y 45/50 | no disponible |
| `act_r3_outer2x_a1` | ACT en bucle abierto | no disponible | chunk 100 | 28/50 | no disponible |
| Diffusion Policy (ronda A) | difusión para acción | no disponible | no disponible | 0/50 | no disponible |

No se dispone de comparación con políticas externas al proyecto (por ejemplo, otras implementaciones de ACT o Diffusion Policy en LeRobot) en la información proporcionada.

## Limitaciones y advertencias
- El repositorio no contiene pesos: es una página índice; los checkpoints están en repositorios separados como `leolin65/act_r3_outer2x_a1_te`.
- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor.
- Entrenado y evaluado únicamente en simulación Isaac Sim; no hay evidencia de transferencia a un robot físico.
- Tarea muy acotada: un solo brazo Franka, dos vasos, una escena concreta; no generaliza a otras tareas de manipulación.
- Sensible a la cobertura del dataset: las demostraciones iniciales limitadas a una región produjeron 0/50.
- La pérdida de entrenamiento no predice el éxito; es imprescindible validar con rollouts.
- La ejecución en bucle abierto de ACT acumula errores; sin temporal ensembling el rendimiento cae de 43/50 a 28/50 en la misma semilla.
- Los resultados no son reproducibles bit a bit: la física y la numerología de GPU introducen variaciones de aproximadamente un episodio.
- El temporal ensembling aumenta el coste de inferencia al replanificar en cada paso, aunque no se cuantifica en la información disponible.
- Idiomas y sesgos: no aplica, al no ser un modelo de lenguaje.

## Enlaces
- Página del proyecto en Hugging Face: https://huggingface.co/leolin65/physical-ai-cup-stacking
- Checkpoint enviado: https://huggingface.co/leolin65/act_r3_outer2x_a1_te
- Checkpoint A1 en bucle abierto: https://huggingface.co/leolin65/act_r3_outer2x_a1
- Checkpoint A1 semilla 2000: https://huggingface.co/leolin65/act_r3_outer2x_a1_s2000
- Checkpoint A1 semilla 3000: https://huggingface.co/leolin65/act_r3_outer2x_a1_s3000
- Checkpoint A1 semilla 2000 con TE: https://huggingface.co/leolin65/act_r3_outer2x_a1_s2000_te
- Checkpoint A1 semilla 3000 con TE: https://huggingface.co/leolin65/act_r3_outer2x_a1_s3000_te
- Checkpoint A2 con aumento de color: https://huggingface.co/leolin65/act_r3_colorjit_a2
- Repositorio del curso (rama `aarch64-spark`): https://github.com/JoeW00/physical-ai26-course-project/tree/aarch64-spark
- Repositorio upstream del curso: https://github.com/HCIS-lab/physical-ai26-course-project
- Datasets citados: `leolin65/cup-stacking-r3-outer2x`, `leolin65/cup-stacking-r3r4`, `leolin65/cup-stacking-r3outer2x-r4`, `leolin65/cup-stacking-b2-balanced`

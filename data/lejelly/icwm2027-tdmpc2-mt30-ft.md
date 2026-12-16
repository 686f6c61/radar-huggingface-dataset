# lejelly/icwm2027-tdmpc2-mt30-ft

## Resumen

`lejelly/icwm2027-tdmpc2-mt30-ft` es una colección de checkpoints de ajuste fino (fine-tuning) de un solo task sobre los modelos preentrenados **TD-MPC2 mt30** (multi-task, 30 tareas de DMControl) del repositorio oficial de Nicklas Hansen. El autor, `lejelly`, ha ajustado por RL online cinco tamaños de modelo (1M, 5M, 19M, 48M y 317M parámetros) sobre dos tareas concretas de DMControl: `acrobot-swingup` (índice 6 en mt30) y `hopper-hop` (índice 18).

No es un modelo de lenguaje: es un **world model** de reinforcement learning basado en planificación (TD-MPC2, *Temporal Difference Model Predictive Control*), con encoder congelado, dinámica latente, predictor de recompensa, ensemble de Q y política. El objetivo declarado es estudiar *model merging* y *continual learning* para world models: cada par de fine-tunes (acrobot, hopper) comparte la misma base, de modo que pueden calcularse vectores de tarea `θ_FT − θ_base` y fusionarse.

Su relevancia es metodológica: publica checkpoints intermedios cada 10k pasos, logs de entrenamiento y evaluación, y configuraciones reproducibles para cinco escalas, lo que permite analizar la evolución de las tareas y la geometría de los vectores de tarea en un rango de tamaños de 1M a 317M parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TD-MPC2 (world model latente + planificación MPPI; encoder, dinámica, recompensa, ensemble de Q y política) |
| Parametros totales | 1M, 5M, 19M, 48M y 317M (cinco variantes) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica: modelo de RL, no de lenguaje) |
| Tipos de cuantizacion | no disponible (checkpoints PyTorch en fp32 por defecto) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | MIT |
| Formato de pesos | `.pt` (state dict de PyTorch guardado con `TDMPC2.save()`, clave `{"model": state_dict}`) |

## Arquitectura y entrenamiento

TD-MPC2 es un método *model-based RL* que combina un world model latente con planificación por muestreo (MPPI) en el espacio latente. El agente se compone de cinco módulos: `_encoder` (codifica observaciones a un estado latente), `_dynamics` (predice el siguiente estado latente dada la acción), `_reward` (predice recompensa), `_Qs` (ensemble de Q-functions con sus targets) y `_pi` (política). En este ajuste fino se congelan `_encoder` y `_task_emb` (embedding de tarea de mt30), y se entrenan `_dynamics`, `_reward`, `_Qs` (incluidos los targets) y `_pi`.

El ajuste fino es RL online sobre una única tarea durante 100.000 pasos de entorno, siguiendo el bucle `OnlineTrainer` oficial (commit `332f19e`). Los primeros 2.500 pasos los recolecta el agente preentrenado planificando con ruido de exploración (no acciones aleatorias); después se ejecutan 2.500 actualizaciones y luego una actualización por paso. Hiperparámetros idénticos en todos los tamaños: valores por defecto de TD-MPC2 con `lr=3e-4`, `batch_size=256`, `horizon=3`, `buffer_size=100.000` y `torch.compile` activado. La evaluación durante el fine-tuning se realiza cada 10.000 pasos con 10 episodios; la puntuación es el retorno del episodio dividido entre 10.

## Capacidades

- Control continuo en tareas de DMControl (`acrobot-swingup`, `hopper-hop`) mediante planificación en el espacio latente.
- Aprendizaje por refuerzo online a partir de interacciones con el entorno (100k pasos por run).
- Reutilización de representaciones preentrenadas multi-task (mt30) gracias al encoder y al task embedding congelados.
- Soporte para estudiar *model merging*: los pares de fine-tunes comparten base, permitiendo calcular y combinar vectores de tarea.
- Soporte para estudiar *continual learning* sobre world models.
- Reproducibilidad: logs de entrenamiento (`train.jsonl`), evaluación (`eval.jsonl`) y configuración (`config.json`) por run.
- No dispone de capacidades de generación de texto, código, visión, tool calling ni agentes conversacionales.

## Casos de uso

- Investigación en *model merging* de world models: cargar los pares `base/mt30-<size>M_step_0.pt` y `ft/<size>M_<task>_s<seed>/step_100k.pt`, calcular el vector de tarea `θ_FT − θ_base` y evaluar estrategias de fusión (task arithmetic, TIES, etc.) sobre las dos tareas.
- Estudio de *continual learning* y olvido catastrófico: comparar el rendimiento en `acrobot-swingup` y `hopper-hop` antes y después de fusionar o secuenciar fine-tunes sobre la misma base.
- Análisis de escalado de fine-tuning por RL: los checkpoints a 1M, 5M, 19M, 48M y 317M permiten medir cómo varía la velocidad de adaptación y el retorno final con el tamaño del world model.
- Reproducción de experimentos de TD-MPC2: usar los logs (`train.jsonl`, `eval.jsonl`, `ft.log`) para validar curvas de aprendizaje y comparar con los resultados publicados del paper.
- Diagnóstico de inestabilidad en RL: el run `317M acrobot-swingup seed 2` (puntuación 13 a 100k pasos frente a 58–64 en seeds 1 y 3) sirve como caso de estudio de fallos de aprendizaje y de sensibilidad a la semilla.
- Punto de partida para nuevos fine-tunes: reutilizar `base/mt30-<size>M_step_0.pt` o los checkpoints intermedios cada 10k pasos como inicialización para otras tareas de DMControl.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La única referencia numérica de la model card es que, en `acrobot-swingup` con 317M, la seed 2 alcanzó una puntuación de 13 a 100k pasos frente a 58–64 en las seeds 1 y 3; no se ofrecen tablas comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el tamaño del repo es de 217,9 GB, lo que refleja el conjunto completo de checkpoints (múltiples tamaños, seeds y pasos) en fp32, no el peso de un único modelo.
- GPU recomendadas: no disponible. Los modelos de 1M–48M son ligeros y caben holgadamente en GPU consumer; el de 317M es también pequeño en términos de parámetros, aunque el coste real en RL online depende del bucle de entorno y de `torch.compile`.
- Cabe en GPU consumer: previsiblemente sí en cualquiera con soporte CUDA para todos los tamaños (1M–317M), aunque no se detallan requisitos mínimos.
- Opciones de despliegue: carga mediante la librería oficial `TD-MPC2.load(path)` sobre un agente construido con `task=mt30 model_size=<size>`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI (no aplica a un modelo de RL).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `lejelly/icwm2027-tdmpc2-mt30-ft` | 1M–317M (5 variantes) | no aplica | no disponible (salvo nota de seed 2 en acrobot 317M) | MIT | Hugging Face |
| TD-MPC2 mt30 oficial (Nicklas Hansen) | 1M–317M | no aplica | Resultados publicados en el paper/repo oficial | MIT | GitHub oficial |
| TD-MPC2 single-task oficial | 1M–317M | no aplica | Resultados publicados en el paper/repo oficial | MIT | GitHub oficial |

No se dispone de datos comparativos adicionales en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje ni multimodal: no genera texto, código ni visión; su uso está restringido a control continuo y experimentación en RL.
- El alcance es muy limitado: solo dos tareas (`acrobot-swingup`, `hopper-hop`) y un horizonte de 100.000 pasos de entorno por run.
- El run `317M acrobot-swingup seed 2` no aprendió la tarea (puntuación 13 frente a 58–64 en seeds 1 y 3); el autor lo mantiene tal cual, lo que evidencia sensibilidad a la semilla.
- El encoder y el task embedding están congelados, por lo que las representaciones no se adaptan a las tareas nuevas durante el fine-tuning.
- El repo ocupa 217,9 GB por acumulación de checkpoints y logs; conviene descargar selectivamente.
- No hay información sobre sesgos, alucinación ni restricciones de idioma porque no aplican a este tipo de modelo.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantías ni soporte; para producción en RL conviene validar los checkpoints por semilla.

## Enlaces

- Hugging Face: https://huggingface.co/lejelly/icwm2027-tdmpc2-mt30-ft
- Repositorio oficial TD-MPC2: https://github.com/nicklashansen/tdmpc2

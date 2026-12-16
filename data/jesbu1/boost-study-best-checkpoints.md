# jesbu1/boost-study-best-checkpoints

## Resumen

`jesbu1/boost-study-best-checkpoints` es un repositorio de checkpoints de politicas de robotica entrenadas con aprendizaje por refuerzo (RL) y modelos de flujo (flow matching). Lo publica el usuario `jesbu1` y agrupa los mejores checkpoints, al presupuesto completo, de los experimentos del estudio de conferencia BOOST (rama `rfm_rl`, rama `boost-study`). No es un modelo de lenguaje: es un artefacto de investigacion para entrenar y evaluar politicas de control en tareas de manipulacion robotica como `one_leg`, `pen`, `stack_d0` y `stack_d1`.

El repositorio contiene cientos de ejecuciones organizadas por tarea, metodo y semilla. Los metodos incluidos son DICE, DSBC e IDQL, junto con politicas base de comportamiento (`bc-flow-policies`) de las que parten los entrenamientos. La mayoria de las ejecuciones se hacen con 5 semillas y con variantes de mejor-de-K (K=1 y K=10), bases de distinta fuerza (`sr10`, `sr25`, `sr50`, `sr75`, `sr90`) y, en algunos casos, 200 demos en lugar de 25 (`_d200`).

Su relevancia es acotada pero practica: permite reproducir y comparar resultados de RL offline y online sobre politicas de flujo, con configuraciones completas de W&B y estados de entrenamiento. El tamano del repositorio (204,9 GB) refleja que son checkpoints completos (actor, critico, optimizadores, cabezas de steering y estado de entrenamiento), no pesos ligeros para inferencia directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de flujo (flow matching) para robotica, con cabezas de critico y steering; no es un transformer de lenguaje |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`): `actor.pt`, `critic.pt`, `critic_target.pt`, `steer_policy.pt`, `value_net.pt` y optimizadores |

## Arquitectura y entrenamiento

El repositorio contiene checkpoints de politicas entrenadas con flow matching y RL, en el marco del proyecto `rfm_rl`. Cada ejecucion parte de una politica base de comportamiento (`bc-flow-policies`) con distinta fuerza (`sr10`, `sr25`, `sr50`, `sr75`, `sr90`) y aplica uno de tres metodos: DICE, DSBC o IDQL. DSBC incluye una cabeza de steering (`steer_policy.pt`); IDQL incluye una red de valor (`value_net.pt`). Los entrenamientos se ejecutan con 5 semillas por configuracion y con presupuesto completo (499.968 pasos de entorno en el caso de DICE).

La estructura del repositorio es `<task>/<group>/<run>/`, con carpetas `final/` (pesos y estado de entrenamiento) y `wandb/` (configuracion resuelta, metadatos y metricas). El README documenta variantes como mejor-de-K (K=1 o K=10), bases de distinta fuerza y experimentos con 200 demos (`_d200`). No se detallan en la informacion disponible el numero de tokens, la composicion del dataset ni si hubo RLHF/DPO, ya que no aplica a este tipo de modelo.

## Capacidades

- Control de politicas roboticas en tareas de manipulacion (`one_leg`, `pen`, `stack_d0`, `stack_d1`).
- Entrenamiento y evaluacion con RL offline/online mediante DICE, DSBC e IDQL.
- Politicas de flujo (flow matching) para generacion de acciones.
- Cabeza de steering en DSBC para ajuste de comportamiento.
- Red de valor en IDQL para estimacion de retorno.
- Reproduccion de experimentos con configuraciones W&B y estados de entrenamiento completos.
- No dispone de capacidades de generacion de texto, codigo, vision ni tool calling.

## Casos de uso

- Reproduccion de resultados del estudio BOOST: cargar los checkpoints de `final/` y las configuraciones de `wandb/` para replicar las metricas publicadas en el estudio.
- Comparacion de metodos de RL (DICE, DSBC, IDQL) sobre una misma tarea y base: usar los grupos `study_<task>_<method>_c<NN>` para comparar rendimiento entre metodos con las mismas semillas.
- Estudio de robustez frente a la fuerza de la politica base: comparar `best_sr10`, `best_sr25`, `best_sr50`, `best_sr75` y `best_sr90` para analizar como afecta la calidad de la politica de comportamiento.
- Analisis de mejor-de-K: contrastar ejecuciones con K=1 (`_k1`) y K=10 para medir el efecto del muestreo multiple en la seleccion de acciones.
- Transferencia entre tareas: usar ejecuciones como `study_stack_d1_dice_xfer_stack_d0_c04` para evaluar la transferencia de politicas entrenadas en `stack_d0` a `stack_d1`.
- Investigacion sobre escalado de demos: comparar `_d200` (200 demos) frente a las ejecuciones con 25 demos en `pen` para estudiar el impacto de la cantidad de datos.
- Punto de partida para nuevos entrenamientos: reutilizar los checkpoints y optimizadores como inicializacion en experimentos propios de RL con flow matching.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se proporcionan tamanos de parametros ni requisitos de memoria).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no se documentan servidores de inferencia (vLLM, llama.cpp, Ollama, TGI); los artefactos son checkpoints PyTorch para entrenamiento y evaluacion con `rfm_rl`.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 204,9 GB, por lo que el almacenamiento necesario para clonarlo completo es elevado.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generacion de texto, codigo, vision ni tool calling.
- Licencia `other`: no se especifican los terminos exactos de uso comercial; hay que consultar la licencia del repositorio antes de reutilizar los pesos.
- El repositorio no incluye todas las ejecuciones del estudio: faltan DSRL y DSBC K=10 en ToolHang/Stack/Pen, que se ejecutaron en maquinas de un colaborador.
- Algunas ejecuciones DICE tienen nombres de W&B distintos a los nombres de carpeta; el mapeo esta en `dice_runs.csv`.
- El tamano del repositorio (204,9 GB) y la ausencia de cuantizaciones publicadas dificultan su uso en entornos con recursos limitados.
- No se dispone de informacion sobre sesgos, alucinacion o limitaciones de contexto porque no aplica a este tipo de artefacto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/jesbu1/boost-study-best-checkpoints
- Politicas base de comportamiento: https://huggingface.co/jesbu1/boost-bc-flow-policies
- W&B de DICE (CoreWeave): https://forge.coreweave.com/wandb (proyecto `prior-ai2/rfm_rl`)
- Mapeo de ejecuciones DICE: `dice_runs.csv` dentro del repositorio

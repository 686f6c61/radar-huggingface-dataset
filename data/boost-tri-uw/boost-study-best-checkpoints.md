# boost-tri-uw/boost-study-best-checkpoints

## Resumen

`boost-study-best-checkpoints` es un repositorio de Hugging Face publicado por el usuario `boost-tri-uw` que reúne los checkpoints finales (a presupuesto completo) de los mejores configuraciones del estudio de conferencia BOOST, centrado en políticas robóticas entrenadas con *reinforcement learning* sobre modelos de *flow matching* (la rama `rfm_rl`). No es un modelo de lenguaje: es una colección de artefactos de entrenamiento (actores, críticos, optimizadores, cabezas de *steering* y estados de entrenamiento) para tareas de manipulación robótica como `one_leg`, `pen`, `stack_d0` y `stack_d1`.

El repositorio agrupa, para cada método (DICE, DSBC, IDQL) y tarea, la configuración ganadora de un *sweep* de hiperparámetros, con 5 semillas por grupo y variantes según el número de candidatos evaluados (K=1 o K=10) y la base de partida (sr10, sr25, sr50, sr75, sr90). Los pesos base sobre los que arrancan estos runs están en `jesbu1/boost-bc-flow-policies`. El tamaño del repositorio es de 204,9 GB, lo que refleja la acumulación de cientos de checkpoints y estados de optimizador.

Su relevancia es acotada pero específica: sirve como referencia reproducible para investigaciones en RL offline sobre políticas de *flow matching* en robótica, y para comparar métodos (DICE, DSBC, IDQL) bajo un mismo protocolo experimental. No está pensado para inferencia de propósito general ni para despliegue como modelo conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Políticas de *flow matching* (rfm_rl) entrenadas con RL offline; incluye actor, crítico, crítico objetivo y, según método, cabeza de *steering* (DSBC) o red de valor (IDQL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch `.pt`, no cuantizados) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | other |
| Formato de pesos | PyTorch (`.pt`): `actor.pt`, `critic.pt`, `critic_target.pt`, `actor_optimizer.pt`, `critic_optimizer.pt`, `steer_policy.pt`, `value_net.pt`, `value_optimizer.pt`, `training_state.json` |

## Arquitectura y entrenamiento

El repositorio contiene checkpoints de políticas robóticas basadas en *flow matching* (modelos generativos que aprenden un campo de velocidad que transporta ruido hacia acciones), entrenadas con algoritmos de RL offline. Los métodos presentes son DICE (trainer `rfm_rl.scripts.train_dice_serial`), DSBC (con cabeza de *steering* adicional, `steer_policy.pt`) e IDQL (con red de valor `value_net.pt`). Cada run parte de una política base de comportamiento (`jesbu1/boost-bc-flow-policies`) con distintos niveles de "fuerza" de la base (sr10, sr25, sr50, sr75, sr90), y se entrena hasta un presupuesto completo de 499.968 pasos de entorno en el caso de DICE.

El protocolo experimental incluye *sweeps* de hiperparámetros (`src/rfm_rl/configs/sweep/study/best/<method>.yaml`), selección best-of-K (K=1 o K=10), 5 semillas por grupo, y variantes con 200 demos en lugar de 25 (`_d200`) o transferencia entre tareas (`study_stack_d1_*_xfer_stack_d0_*`). Los runs de DICE se registraron en W&B bajo `prior-ai2/rfm_rl` (CoreWeave), mientras que el resto usa `tri/rfm_rl`. El mapeo de carpetas DICE a run IDs de W&B está en `dice_runs.csv`. No se especifican en la model card el número de parámetros de las redes, la composición del dataset de demostraciones ni detalles de la arquitectura interna más allá de ser políticas de *flow matching*.

## Capacidades

- Generación de acciones robóticas mediante políticas de *flow matching* para tareas de manipulación (`one_leg`, `pen`, `stack_d0`, `stack_d1`).
- Entrenamiento y evaluación con RL offline en tres algoritmos: DICE, DSBC e IDQL.
- Soporte de *steering* condicionado en DSBC (`steer_policy.pt`).
- Estimación de valor en IDQL (`value_net.pt`).
- Reproducibilidad de experimentos con 5 semillas por configuración y registro de métricas en W&B.
- Transferencia entre tareas (runs `xfer` de `stack_d0` a `stack_d1`).
- No soporta generación de texto, visión, tool calling, agentes conversacionales ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Reproducción de experimentos de RL offline en robótica: cargar los checkpoints `final/actor.pt` de cada grupo para replicar los resultados del estudio BOOST en las tareas `one_leg`, `pen` y `stack_d0`/`stack_d1`.
- Comparación de algoritmos (DICE vs. DSBC vs. IDQL): usar los grupos `study_<task>_<method>_c<NN>` con las mismas 5 semillas para comparar curvas de recompensa y estabilidad entre métodos bajo un protocolo idéntico.
- Estudio de sensibilidad a la política base: los grupos `best_sr10`, `best_sr25`, `best_sr50`, `best_sr75`, `best_sr90` permiten analizar cómo influye la fuerza de la política de comportamiento inicial en el rendimiento final.
- Análisis de best-of-K: comparar los grupos con sufijo `_k1` (K=1) frente a los de K=10 para cuantificar el efecto de la selección de candidatos en el rendimiento.
- Investigación sobre *steering* en políticas generativas: los checkpoints DSBC con `steer_policy.pt` permiten estudiar cómo se modifica el comportamiento de la política mediante la cabeza de *steering*.
- Transferencia entre tareas: los runs `study_stack_d1_*_xfer_stack_d0_*` sirven para evaluar la generalización de políticas entrenadas en `stack_d0` al transferirlas a `stack_d1`.
- Auditoría de entrenamientos: los archivos `wandb/config.yaml`, `wandb-metadata.json` y `wandb-summary.json` permiten reconstruir la configuración resuelta, el commit de git y las métricas finales de cada run.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la organización de los checkpoints y el protocolo experimental, pero no incluye tablas de recompensa, tasas de éxito ni métricas numéricas por tarea o método.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 204,9 GB en disco, pero el tamaño de un checkpoint individual (`actor.pt`, `critic.pt`, etc.) no se detalla en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: los checkpoints son archivos PyTorch (`.pt`) pensados para cargarse con el código de `rfm_rl`; no se mencionan formatos GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (políticas robóticas de *flow matching* con RL offline) ni datos de rendimiento que permitan establecer una comparación cuantitativa. Los pesos base del estudio están en `jesbu1/boost-bc-flow-policies`, pero no se ofrecen métricas comparativas en la model card.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no tiene capacidades de generación de texto, visión, tool calling ni multilingüismo.
- La licencia es `other`; no se especifican los términos concretos, por lo que el uso comercial requiere consultar la licencia del repositorio original antes de cualquier despliegue.
- El repositorio es una colección de artefactos de investigación (checkpoints, optimizadores, estados de entrenamiento), no un modelo empaquetado para inferencia directa; requiere el código de `rfm_rl` para cargar y ejecutar las políticas.
- Faltan runs: DSRL y DSBC K=10 en ToolHang/Stack/Pen se ejecutaron en máquinas de un colaborador y no están incluidos.
- Los nombres de 15 runs de W&B de DICE difieren del esquema `<group>_s<seed>`; es necesario consultar `dice_runs.csv` para mapear carpetas a run IDs.
- El tamaño del repo (204,9 GB) implica requisitos de almacenamiento elevados y descargas lentas.
- No hay información sobre sesgos, riesgo de alucinación (no aplica a un modelo de lenguaje) ni limitaciones de contexto en el sentido habitual; las limitaciones relevantes son las propias de las políticas robóticas entrenadas en simulación, cuyo comportamiento fuera de las tareas y distribuciones de entrenamiento no está documentado.
- Los checkpoints están entrenados para tareas concretas (`one_leg`, `pen`, `stack_d0`, `stack_d1`); no se garantiza su generalización a otras tareas o entornos físicos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/boost-tri-uw/boost-study-best-checkpoints
- Políticas base del estudio: https://huggingface.co/jesbu1/boost-bc-flow-policies
- W&B de DICE (CoreWeave): https://forge.coreweave.com/wandb (proyecto `prior-ai2/rfm_rl`)
- Los resultados de búsqueda web proporcionados (getboost.fr, boost.vinci.com, boost-learning.com, boost.org, app-boost.com) no están relacionados con este modelo y se descartan.

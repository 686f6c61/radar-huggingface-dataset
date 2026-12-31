# JackHsieh/TRIP.rl-training-states

## Resumen

`JackHsieh/TRIP.rl-training-states` no es un modelo entrenado para inferencia, sino un repositorio de estados de entrenamiento RL reanudables (checkpoints de `verl`) asociados a los "thinkers" del proyecto TRIP, presentado en el articulo "Thoughtful Prediction for Data-Efficient Pretraining" (Hsieh, Band, Ma y Hashimoto, 2026). Los pesos finales de cada thinker residen en repositorios independientes; este repositorio solo existe para poder continuar el entrenamiento por refuerzo desde el punto exacto donde se detuvo.

El repositorio ocupa 266,8 GB y contiene seis carpetas de checkpoints correspondientes a variantes de thinkers basados en Qwen3-4B (configuraciones de 10M, 20M, 40M y 80M de tokens de corpus, en dominios `statML-arxiv`, `peS2o-humanities` y `statML-arxiv`) repartidas en dos rondas de entrenamiento, con pasos globales que van de 960 a 2.816. Su relevancia es puramente de reproducibilidad: permite a investigadores reanudar recetas de RL (receta `jepo_frozen_rewarder` sobre un fork de verl) sin repetir el coste computacional del entrenamiento previo.

Al tratarse de un artefacto de entrenamiento y no de un modelo desplegable, no dispone de pipeline de inferencia, no tiene ficha de parametros propia ni resultados de benchmarks asociados directamente a este repositorio; los datos de arquitectura y rendimiento pertenecen a los thinkers referenciados (Qwen3-4B y variantes) y al articulo TRIP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (estados de entrenamiento de thinkers basados en Qwen3-4B; el repositorio no define arquitectura propia) |
| Parametros totales | No disponible para este repositorio (los thinkers referenciados son variantes de Qwen3-4B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los checkpoints se almacenan en shards FSDP en precision de entrenamiento, no cuantizados) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Shards FSDP de modelo y optimizador (8 rangos) en `global_step_N/actor/`, con copia en formato Hugging Face en la ronda 2; ficheros `data.pt` y `jepo_frozen_rewarder_state.pt` |

## Arquitectura y entrenamiento

El repositorio almacena el estado completo de recetas de RL de la libreria `verl` (fork propio del autor, receta `jepo_frozen_rewarder`). Cada carpeta de la ronda 1 es un `trainer.default_local_dir` con un unico checkpoint que incluye: `global_step_N/actor/` (shards FSDP de modelo y optimizador en 8 rangos, estado extra y planificador de learning rate), `global_step_N/data.pt` (posicion del dataloader), `global_step_N/jepo_frozen_rewarder_state.pt` (estado de la receta de rewarder congelado) y `latest_checkpointed_iteration.txt`. La carpeta de la ronda 2 solo contiene `global_step_1376/actor/`, con los shards FSDP y una copia de los pesos en formato Hugging Face.

Los checkpoints cubren seis configuraciones: ronda 1 con thinkers Qwen3-4B de 40M (paso 960), 80M (paso 1.472), 40M en `peS2o-humanities` (paso 1.856), 10M (paso 2.176) y 20M (paso 2.816) en `statML-arxiv`, mas ronda 2 con 40M en `statML-arxiv` (paso 1.376). Las variantes de 10M y 20M no aparecen en el articulo. Los thinkers de 160M, Qwen3-8B y el ablation de "interjected-thoughts" no tienen estado guardado. Para reanudar hay que apuntar `trainer.default_local_dir` a la carpeta con `trainer.resume_mode=auto` usando el fork de verl y 8 rangos FSDP; la aleatoriedad de generacion no se guarda en el checkpoint, por lo que reanudar con la misma semilla de rollout reproduce los mismos rollouts.

## Capacidades

- Almacenamiento y reanudacion de estados de entrenamiento RL (checkpoints completos de actor, optimizador, scheduler y dataloader).
- Recuperacion de la posicion exacta de entrenamiento para continuar recetas de RL sin reiniciar desde cero.
- Reproduccion determinista de rollouts si se usa la misma semilla de generacion.
- Compatibilidad con el ecosistema `verl` mediante `resume_mode=auto`.
- No ofrece capacidades de inferencia de texto, codigo, matematicas, vision, tool calling ni agentes: es un artefacto de entrenamiento, no un modelo desplegable.

## Casos de uso

- Reproducibilidad de investigacion: reanudar el entrenamiento RL de un thinker concreto desde el paso exacto (por ejemplo, paso 1.472 en la variante 80M) para verificar los resultados del articulo TRIP.
- Continuacion de experimentos de RL: extender el entrenamiento de la variante `round-2.thinker.Qwen3-4B.40M.statML-arxiv` desde el paso 1.376 sin recalcular las etapas previas.
- Ablaciones sobre el entrenamiento posterior: cargar el estado del thinker de 40M en `peS2o-humanities` (paso 1.856) y modificar hiperparametros para estudiar sensibilidad al dominio.
- Auditoria de la receta `jepo_frozen_rewarder`: inspeccionar `jepo_frozen_rewarder_state.pt` y `data.pt` para analizar el estado del rewarder congelado y la posicion del dataloader.
- Estudio de consumo de almacenamiento y sharding FSDP: analizar la estructura de shards en 8 rangos para planificar infraestructura de entrenamiento.
- Comparativa de variantes de corpus (10M/20M/40M/80M): reanudar distintas configuraciones para medir el efecto del tamano de datos de preentrenamiento en la eficiencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; es un repositorio de checkpoints de entrenamiento y no esta pensado para inferencia directa.
- GPU recomendadas: no disponible en la informacion proporcionada; la reanudacion requiere 8 rangos FSDP (segun la model card), lo que implica hardware multi-GPU con memoria suficiente para mantener el estado completo del actor y del optimizador.
- Cabe en consumer GPU: no disponible; el estado de entrenamiento completo (modelo, optimizador, scheduler y dataloader) no es viable en GPUs de consumo por el tamano del repositorio (266,8 GB).
- Opciones de despliegue: no aplica para inferencia; para entrenamiento, `verl` (fork del autor) con `trainer.resume_mode=auto` y 8 rangos FSDP. No es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo de artefacto | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `JackHsieh/TRIP.rl-training-states` | Checkpoints de entrenamiento RL (`verl`) | No disponible (estados de Qwen3-4B) | No disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Thinkers TRIP (`TRIP.round-*.thinker.Qwen3-4B.*`) | Pesos del modelo | Base Qwen3-4B | No disponible en la informacion | No disponible en la informacion | Repositorios propios del autor |
| Qwen3-4B (referencia base) | Pesos del modelo | 4B | No disponible en la informacion | No disponible en la informacion | Hugging Face |

No se dispone de datos suficientes para una comparativa exhaustiva de parametros, contexto y rendimiento con alternativas.

## Limitaciones y advertencias

- Este repositorio no sirve para inferencia: los pesos finales de los thinkers estan en repositorios separados.
- La reanudacion exige usar el fork especifico de `verl` (receta `jepo_frozen_rewarder`) y 8 rangos FSDP; no funciona con un `verl` estandar ni con otro numero de rangos.
- La aleatoriedad de generacion no se guarda en el checkpoint, por lo que la reproducibilidad de rollouts depende de reutilizar la misma semilla.
- Solo se cubren seis configuraciones; los thinkers de 160M, Qwen3-8B y el ablation de interjected-thoughts no tienen estado guardado.
- La ronda 2 solo contiene el checkpoint de actor (incluida copia en formato Hugging Face), sin `data.pt` ni estado del rewarder; puede no permitir una reanudacion completa como la ronda 1.
- El repositorio esta en ingles y no se ha publicado informacion sobre sesgos, alucinacion o restricciones de uso comercial adicionales a la licencia Apache 2.0.
- Al ser un artefacto de investigacion con 0 descargas, no hay evidencia de pruebas en entornos de produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/JackHsieh/TRIP.rl-training-states
- Articulo TRIP: https://arxiv.org/abs/2612.05253
- Thinker `TRIP.round-1.thinker.Qwen3-4B.40M.statML-arxiv`: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.40M.statML-arxiv
- Thinker `TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv`: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.80M.statML-arxiv
- Thinker `TRIP.round-1.thinker.Qwen3-4B.40M.peS2o-humanities`: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.40M.peS2o-humanities
- Thinker `TRIP.round-2.thinker.Qwen3-4B.40M.statML-arxiv`: https://huggingface.co/JackHsieh/TRIP.round-2.thinker.Qwen3-4B.40M.statML-arxiv
- Thinker `TRIP.round-1.thinker.Qwen3-4B.10M.statML-arxiv`: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.10M.statML-arxiv
- Thinker `TRIP.round-1.thinker.Qwen3-4B.20M.statML-arxiv`: https://huggingface.co/JackHsieh/TRIP.round-1.thinker.Qwen3-4B.20M.statML-arxiv

# KS325/smolvla-thesis-skill-set-policy_expt1

## Resumen

smolvla-thesis-skill-set-policy_expt1 es un modelo de politica vision-lenguaje-accion (VLA) basado en SmolVLA y afinado por el usuario KS325 sobre el checkpoint lerobot/smolvla_base. Se distribuye en el Hub de Hugging Face como un policy de LeRobot para tareas de robotica, con 450.046.176 parametros y un repositorio de 0,9 GB en formato safetensors.

SmolVLA, el modelo base, es un VLA compacto y eficiente disenado para obtener un rendimiento competitivo con un coste computacional reducido y poder desplegarse en hardware de consumo. Esta variante concreta se ha entrenado con el dataset KS325/thesis-skill-set-policy-train mediante el flujo de entrenamiento de LeRobot, por lo que hereda la arquitectura y el pipeline de inferencia de la familia SmolVLA.

Su relevancia es limitada y experimental: se trata de un experimento de tesis (expt1) con cero descargas y cero likes en el momento de la consulta, publicado bajo licencia Apache 2.0. Resulta util como ejemplo reproducible de afinado de un VLA sobre un conjunto de habilidades propio, pero no cuenta con benchmarks publicados ni con una model card detallada mas alla de la plantilla estandar de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-accion (VLA) basada en SmolVLA; detalles internos no disponibles |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un policy de robotica de tipo vision-lenguaje-accion derivado de lerobot/smolvla_base, un VLA compacto descrito en el paper arXiv:2506.01844 como eficiente y desplegable en hardware de consumo. La model card no detalla la composicion interna (encoder visual, backbone de lenguaje, modulo de accion), la longitud de contexto ni el esquema de atencion, por lo que esos datos quedan como no disponibles.

El entrenamiento se ha realizado con LeRobot sobre el dataset KS325/thesis-skill-set-policy-train. La model card solo documenta el flujo generico de entrenamiento (`lerobot-train`) y de evaluacion (`lerobot-record` con un robot so100_follower), sin especificar numero de tokens, numero de episodios, composicion del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales respecto al modelo base.

## Capacidades

- Generacion de acciones de robot a partir de observaciones visuales y de instrucciones en lenguaje, al estilo de un policy VLA.
- Inferencia y evaluacion integradas en el ecosistema LeRobot mediante `lerobot-record` y `--policy.path`.
- Compatibilidad con el pipeline de robotica del Hub (`pipeline_tag: robotics`).
- Entrenamiento reproducible con `lerobot-train` sobre datasets propios.
- Soporte multilingue: no disponible.
- Tool calling, agentes, razonamiento multi-paso, vision general o audio: no documentados para este policy; sus capacidades se limitan al control robotico.

## Casos de uso

- Evaluacion de un policy afinado en un robot so100_follower: ejecutar `lerobot-record` con `--policy.path` apuntando a este checkpoint para grabar episodios de evaluacion en el robot y comparar el comportamiento frente al modelo base.
- Reproduccion de un experimento de tesis: el checkpoint sirve como referencia concreta del primer experimento (expt1) sobre el conjunto de habilidades KS325/thesis-skill-set-policy-train.
- Afinado incremental sobre nuevos datasets: partir de este policy y relanzar `lerobot-train` con un dataset ampliado para estudiar el efecto del aumento de datos en las habilidades aprendidas.
- Integracion en pipelines de LeRobot: cargar el policy como cualquier otro checkpoint de la libreria y encadenarlo con las utilidades de grabacion y evaluacion.
- Comparacion de estrategias de entrenamiento: usar este expt1 como linea base frente a variantes posteriores del mismo autor sobre el mismo dataset.
- Docencia y formacion en robotica de aprendizaje por imitacion: ilustrar el ciclo completo dataset-policy-evaluacion con un modelo de 450 millones de parametros y 0,9 GB de pesos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; con 450.046.176 parametros en safetensors (aproximadamente 1,8 GB en fp32 o 0,9 GB en fp16/bf16), el checkpoint cabe con holgura en GPU de consumo.
- GPU recomendadas: no especificadas por el autor; el modelo base SmolVLA se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun el tamano de pesos y la afirmacion del paper sobre el modelo base; no se detallan modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-record` con `--policy.path`), segun la model card; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KS325/smolvla-thesis-skill-set-policy_expt1 | 450.046.176 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas) |
| lerobot/smolvla_base | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face (modelo base) |
| Otros VLA compactos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un experimento academico (expt1) con cero descargas y cero likes; no hay evidencia de validacion en produccion.
- La model card es la plantilla generica de LeRobot y no documenta arquitectura interna, contexto, datos de entrenamiento ni cuantizaciones.
- No se han publicado benchmarks, por lo que no es posible comparar su rendimiento con el modelo base ni con alternativas.
- El checkpoint esta especializado en el conjunto de habilidades KS325/thesis-skill-set-policy-train; su comportamiento fuera de esa distribucion no esta caracterizado.
- El aviso de la model card muestra un ejemplo de entrenamiento con `--policy.type=act`; hay que verificar que el tipo de policy y la configuracion coincidan con SmolVLA antes de reutilizar el comando.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de idioma; al ser un policy de robotica, el riesgo principal es la ejecucion de acciones incorrectas sobre el robot fisico.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.

## Enlaces

- Hugging Face: https://huggingface.co/KS325/smolvla-thesis-skill-set-policy_expt1
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset: https://huggingface.co/datasets/KS325/thesis-skill-set-policy-train
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

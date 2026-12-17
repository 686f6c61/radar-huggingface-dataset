# Madwesh/cutlery-act-p4

## Resumen

`Madwesh/cutlery-act-p4` es una política de imitación para robótica basada en ACT (Action Chunking with Transformers), un método publicado en el paper arXiv:2304.13705 que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo ha entrenado el usuario Madwesh y lo ha publicado en el Hub mediante la librería LeRobot de Hugging Face, con el pipeline `robotics` y el dataset asociado `Madwesh/cutlery-arrangement-p4`.

Se trata de un modelo de 51.673.736 parámetros (unos 51,7 M) en formato safetensors, con un tamaño de repositorio de 0,2 GB, entrenado sobre datos de teleoperación para la tarea de colocación de cubiertos. No es un modelo de lenguaje: no genera texto ni razona en lenguaje natural, sino que produce comandos de acción para un robot a partir de observaciones.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de aprendizaje por imitación con LeRobot, desde el entrenamiento con `lerobot-train` hasta la evaluación con `lerobot-record` sobre un robot tipo `so100_follower`. La licencia Apache 2.0 permite reutilización comercial sin restricciones relevantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parametros totales | 51.673.736 (aprox. 51,7 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un backbone transformer con un mecanismo de *action chunking*: en lugar de predecir una sola acción por paso de tiempo, el modelo predice un bloque de acciones futuras, lo que reduce el error de acumulacion y mejora la estabilidad en tareas de manipulacion. El modelo se entrena a partir de datos de teleoperacion, tipicamente episodios grabados con un robot lider y un robot seguidor.

En este caso concreto, el entrenamiento se ha realizado con LeRobot sobre el dataset `Madwesh/cutlery-arrangement-p4`, orientado a la colocacion de cubiertos. La model card no detalla el numero de tokens, la composicion del dataset, el numero de episodios ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en este tipo de política). Tampoco se documentan innovaciones adicionales mas alla de las propias de ACT.

## Capacidades

- Prediccion de acciones robóticas en bloques (*action chunks*) a partir de observaciones visuales y de estado.
- Aprendizaje por imitacion a partir de datos de teleoperacion.
- Ejecucion de tareas de manipulacion fisica, en concreto la colocacion de cubiertos segun el dataset de entrenamiento.
- Integracion nativa con el ecosistema LeRobot para entrenamiento (`lerobot-train`) y evaluacion (`lerobot-record`).
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision general, tool calling, soporte de agentes ni capacidades multilingues.
- No dispone de modo de razonamiento (*thinking mode*) ni de etiquetas think.

## Casos de uso

- Automatizacion de tareas de colocacion de cubiertos en entornos de cocina o restauracion: el modelo ejecuta la política aprendida sobre un robot `so100_follower` mediante `lerobot-record`, replicando la secuencia de manipulacion observada en los datos de teleoperacion.
- Banco de pruebas para pipelines de aprendizaje por imitacion: sirve como checkpoint de referencia para validar la instalacion de LeRobot, la configuracion de `--policy.type=act` y el flujo de entrenamiento con `--policy.device=cuda`.
- Evaluacion comparativa de políticas ACT: al ser un modelo pequeno (51,7 M de parametros) y con licencia Apache 2.0, es adecuado como linea base frente a otras políticas entrenadas sobre el mismo dataset.
- Investigacion en *action chunking*: permite estudiar el efecto del tamano del chunk de acciones y de la arquitectura del decodificador en tareas de manipulacion de precision.
- Prototipado de robots de bajo coste: el modelo cabe en GPUs de consumo y puede desplegarse en estaciones de trabajo locales para pruebas con robots tipo SO-100.
- Docencia y formacion en robótica: ejemplo completo y reproducible de un flujo de entrenamiento y evaluacion con datos propios y LeRobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 51,7 M de parametros en safetensors (0,2 GB de repositorio), la inferencia en precision completa requiere del orden de 0,2-0,4 GB de VRAM, mas el coste del codificador visual y del buffer de observaciones.
- GPU recomendadas: cualquier GPU con CUDA capaz de ejecutar PyTorch; el entrenamiento con `--policy.device=cuda` se beneficia de GPUs como RTX 3090, RTX 4090, A100 o H100, aunque el tamano del modelo permite entrenar en GPUs de gama media.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU consumer con al menos 4-8 GB de VRAM, dado el reducido numero de parametros.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluacion), con soporte de checkpoints locales o del Hub mediante `--policy.path`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Madwesh/cutlery-act-p4 | 51,7 M | No disponible | No disponible | apache-2.0 | Hugging Face Hub (LeRobot) |
| Políticas ACT de LeRobot (referencia) | Variable | No disponible | No disponible | Apache 2.0 (segun repositorio) | Hugging Face Hub / GitHub |
| Políticas Diffusion Policy (LeRobot) | Variable | No disponible | No disponible | Apache 2.0 (segun repositorio) | Hugging Face Hub / GitHub |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada; la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en la tarea de colocacion de cubiertos del dataset `Madwesh/cutlery-arrangement-p4`; no generaliza a otras tareas sin reentrenamiento.
- No es un modelo de lenguaje: no procesa ni genera texto, por lo que no aplican sesgos linguisticos ni riesgo de alucinacion en el sentido habitual.
- El rendimiento en el mundo real depende de la calidad y cantidad de episodios de teleoperacion del dataset, no documentados en la model card.
- No se han publicado metricas de exito, benchmarks ni evaluaciones cuantitativas.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo en entornos fisicos reales.
- Riesgo de fallos de seguridad en robots reales: cualquier despliegue debe acompanarse de limites de par, paradas de emergencia y supervision humana.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Madwesh/cutlery-act-p4
- Dataset asociado: https://huggingface.co/datasets/Madwesh/cutlery-arrangement-p4
- Paper ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de políticas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

# Faless/smolvla-piper-apples-sim-ee

## Resumen

SmolVLA es un modelo vision-language-action (VLA) compacto y eficiente desarrollado en el ecosistema LeRobot de Hugging Face, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta, `Faless/smolvla-piper-apples-sim-ee`, es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `Faless/piper-apples-sim-teleop-ee`, orientado a un robot Piper en un entorno simulado de manipulacion de manzanas con espacio de accion end-effector (EE).

El modelo resuelve el problema de obtener politicas de control roboticas con requisitos computacionales reducidos, de forma que puedan desplegarse en hardware de consumo en lugar de exigir GPUs de centro de datos. Con unos 450 millones de parametros, un repositorio de 0,9 GB y licencia Apache 2.0, es relevante ahora porque la robotica basada en modelos fundacionales esta migrando de pipelines propietarios y pesados hacia politicas abiertas, reentrenables por la comunidad con LeRobot.

La ficha se limita a los datos publicados en el Hub y en la model card; los detalles no documentados se marcan explicitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA; arquitectura interna detallada no disponible |
| Parametros totales | 450.046.176 (~450 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (las instrucciones en lenguaje natural dependen del backbone VLM de SmolVLA, no documentado en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Pipeline | robotics |
| Modelo base | lerobot/smolvla_base |
| Dataset de entrenamiento | Faless/piper-apples-sim-teleop-ee |
| Tamano del repositorio | 0,9 GB |
| Paper de referencia | arXiv:2506.01844 |

## Arquitectura y entrenamiento

SmolVLA, segun el paper referenciado (arXiv:2506.01844), es un modelo vision-language-action compacto que combina percepcion visual, comprension de instrucciones en lenguaje natural y generacion de acciones motoras, con el objetivo de mantener rendimiento competitivo a coste computacional reducido y poder ejecutarse en hardware de consumo. La model card no detalla la arquitectura interna (backbone visual, backbone de lenguaje, modulo de accion), por lo que esos extremos quedan como no disponibles.

Este checkpoint concreto es un fine-tuning de `lerobot/smolvla_base` sobre el dataset `Faless/piper-apples-sim-teleop-ee`, que por su nombre corresponde a teleoperacion simulada de un robot Piper en una tarea de manzanas con espacio de accion end-effector. El entrenamiento se ha realizado y publicado con LeRobot. No se documentan en la informacion disponible el numero de tokens, el numero de episodios, la composicion del dataset, ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robotico por imitacion: genera acciones a partir de observaciones visuales y estado del robot, en el espacio end-effector.
- Seguimiento de instrucciones en lenguaje natural: como modelo VLA, acepta comandos textuales para condicionar la politica (el conjunto de idiomas no esta documentado).
- Percepcion visual: procesa imagenes de camara como entrada para decidir la accion.
- Ejecucion en bucle cerrado: pensado para inferencia episodica en robots reales o simulados mediante `lerobot-record`.
- Integracion con el ecosistema LeRobot: entrenamiento con `lerobot-train` e inferencia/evaluacion con `lerobot-record`.
- Capacidad de reentrenamiento: al ser un fine-tuning abierto sobre `smolvla_base`, puede adaptarse a nuevos datasets y robots.
- Tool calling, agentes multi-paso, razonamiento generico, matematicas o generacion de texto libre: no disponibles; este es un modelo de politica robotica, no un asistente conversacional.

## Casos de uso

- Manipulacion de objetos en simulacion: el checkpoint esta entrenado especificamente para una tarea de manzanas con el robot Piper en simulacion, por lo que su uso directo es evaluar y reproducir esa politica con `lerobot-record` sobre el entorno simulado correspondiente.
- Base para fine-tuning en robotica de bajo coste: al partir de `smolvla_base` y tener 450 M de parametros, sirve como punto de partida para adaptar la politica a otras tareas de manipulacion con datasets de teleoperacion propios.
- Despliegue en hardware de consumo: el modelo esta disenado para ejecutarse en GPUs de gama consumer, lo que permite montar estaciones de inferencia economicas para laboratorios o aulas.
- Investigacion en imitation learning: permite comparar variantes de VLA compactos frente a politicas clasicas (por ejemplo, ACT) usando el mismo pipeline de LeRobot.
- Evaluacion reproducible de politicas: el flujo `lerobot-record` con prefijo `eval_` en el repositorio del dataset facilita generar conjuntos de evaluacion estandarizados y comparar checkpoints.
- Prototipado de tareas end-effector: al estar entrenado en espacio de accion end-effector, es util para validar control de efector final en escenarios simulados antes de trasladar la politica a un robot fisico.
- Docencia y formacion en robotica con IA: el modelo y su pipeline abierto permiten ensenar el ciclo completo teleoperacion, dataset, entrenamiento e inferencia sin infraestructura de gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de exito de tarea, tasas de acierto ni comparaciones numericas para este checkpoint concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 450 M de parametros en safetensors (fp32 por defecto en muchos flujos de LeRobot), el peso ronda 1,8 GB en precision completa y aproximadamente 0,9 GB en fp16/bf16; el repositorio ocupa 0,9 GB, lo que sugiere pesos en precision reducida. El pico de VRAM depende ademas de las imagenes de entrada y del batching, no documentados.
- GPU recomendadas: no disponibles en la informacion proporcionada; la model card solo indica que SmolVLA puede desplegarse en hardware de consumo.
- Cabe en GPU consumer: si, segun la afirmacion generica de SmolVLA sobre hardware de consumo; no se enumeran modelos concretos (RTX 4090, RTX 3090, etc.) en esta ficha.
- Opciones de despliegue: LeRobot (`lerobot-train` para entrenamiento y `lerobot-record` para inferencia/evaluacion). No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo, que no es un LLM de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Faless/smolvla-piper-apples-sim-ee | 450 M | no disponible | VLA fine-tuned para Piper en simulacion (EE) | Apache 2.0 | Hugging Face Hub |
| lerobot/smolvla_base | no disponible en esta busqueda | no disponible | VLA base de SmolVLA | no disponible en esta busqueda | Hugging Face Hub |
| ACT (Action Chunking Transformer, LeRobot) | no disponible en esta busqueda | no disponible | Politica de imitacion clasica | no disponible en esta busqueda | Integrado en LeRobot |

La comparativa se limita a los modelos mencionados en la informacion disponible; no se dispone de datos numericos de rendimiento para establecer diferencias cuantitativas.

## Limitaciones y advertencias

- Especializacion estrecha: el checkpoint esta entrenado para una tarea concreta (manzanas, robot Piper, simulacion, espacio end-effector); no se espera que generalice a otras tareas o robots sin reentrenamiento.
- Dominio simulado: el dataset es de simulacion (`sim` en el nombre), por lo que el rendimiento en un robot fisico no esta garantizado (brecha sim-a-real no evaluada en la informacion disponible).
- Ausencia de metricas: no hay benchmarks ni tasas de exito publicadas, lo que impide valorar su rendimiento frente a alternativas.
- Riesgo de alucinacion y sesgos: no hay informacion especifica; en modelos VLA el fallo se manifiesta como acciones erroneas o inseguras, no como texto inventado.
- Idiomas: no documentados; las instrucciones en lenguaje natural dependen del backbone de SmolVLA.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y el dataset de origen deben verificarse por separado antes de un despliegue en produccion.
- Adopcion muy baja: 5 descargas y 0 likes en el Hub; no hay evidencia de validacion por parte de terceros.
- Documentacion incompleta: la model card es la plantilla generica de LeRobot y no describe la tarea, el dataset ni los hiperparametros de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Faless/smolvla-piper-apples-sim-ee
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/Faless/piper-apples-sim-teleop-ee
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Guia de entrenamiento de politicas: https://huggingface.co/docs/lerobot/il_robots#train-a-policy

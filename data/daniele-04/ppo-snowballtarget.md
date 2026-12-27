# Daniele-04/ppo-SnowballTarget

## Resumen

`ppo-SnowballTarget` es una politica de aprendizaje por refuerzo entrenada desde cero con PPO (Proximal Policy Optimization) en Unity ML-Agents por el autor Daniele-04, publicada como parte de la unidad 5 del curso de Deep Reinforcement Learning de Hugging Face. El agente controla un oso que se desplaza por una ladera nevada y lanza bolas de nieve contra un objetivo en movimiento, resolviendo una tarea de control continuo-discreto con observaciones por raycast y vectoriales.

El modelo no es un modelo de lenguaje: es un policy network exportado en formato ONNX con la libreria `ml-agents`, pensado para ser ejecutado por el motor de inferencia de Unity o por ONNX Runtime en CPU. La relevancia de esta ficha es acotada y practica: sirve como referencia reproducible de un pipeline completo de RL (entrenamiento multi-fase, seleccion de checkpoint por validacion, evaluacion con semillas retenidas) con resultados documentados de forma inusualmente detallada.

El checkpoint final acumula 3.900.616 pasos de entrenamiento en su linaje y reporta una recompensa media de 30,1037 +/- 1,5399 sobre 704 episodios de test nuevos, frente al objetivo de 15 que propone el cuaderno del curso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de politica neuronal para RL (ML-Agents, PPO) con observaciones raycast y vectoriales; no disponible el detalle de capas |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; 200 decisiones de politica por episodio, 1.000 pasos de fisica por ronda |
| Tipos de cuantizacion | no disponible (pesos exportados en ONNX) |
| Idiomas soportados | no aplica (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`SnowballTarget.onnx`) |

## Arquitectura y entrenamiento

La politica consume las observaciones del entorno: tamanos de observacion `[27, 99, 99, 3, 132]`, correspondientes a sensores de raycast y vectores del simulador, y produce una accion muestreada directamente de la distribucion aprendida (`discrete_actions`), sin correcciones scripted. La capa de salida ONNX aplica una temperatura global de 0,4. El entrenamiento se organizo en cuatro fases encadenadas (`snow04` a `snow07`), con 384 unidades ocultas, tasas de aprendizaje iniciales entre 0,00016 y 0,00035 y factores de descuento extrinsico entre 0,95 y 0,975.

El linaje del checkpoint suma 3.900.616 pasos: 1.000.208 en `snow04` (semilla 531), 1.000.208 en `snow05` (541), 1.000.208 en `snow06` (551) y 899.992 en `snow07` (561). La seleccion final se hizo sobre 396 episodios de validacion por candidato, maximizando la media menos la desviacion estandar poblacional; las cuatro semillas de test (51837, 66091, 75127 y 92533) se reservaron y no participaron en la seleccion. El mejor candidato fue `snow07` en el paso 899.992 con temperatura 0,4 (media 30,1490, SD 1,4514, criterio 28,6976).

## Capacidades

- Control de un agente en un entorno Unity ML-Agents (`SnowballTarget`) mediante politica PPO entrenada desde cero.
- Procesamiento de observaciones multimodales del simulador: sensores de raycast y vectores de estado.
- Generacion de acciones discretas muestreadas de la politica, con temperatura configurable en la salida ONNX.
- Ejecucion en inferencia sobre CPU mediante ONNX Runtime, sin GPU.
- Evaluacion reproducible por semillas de lanzamiento con protocolo documentado (176 inicios de episodio por semilla, 704 en total).
- No dispone de generacion de texto, codigo, vision general, tool calling, agentes conversacionales ni capacidades multilingues.

## Casos de uso

- Docencia y replicacion del curso de Deep RL de Hugging Face: el repositorio incluye `results.json`, `validation.json` y `training.json`, lo que permite reproducir el analisis de seleccion de checkpoint y auditar el protocolo de evaluacion.
- Integracion en Unity como agente jugable: el archivo `SnowballTarget.onnx` puede cargarse con el componente `BehaviorParameters` y el `Barracuda`/`Sentis` de Unity para controlar al oso en tiempo real.
- Referencia de evaluacion estadistica en RL: sirve de ejemplo de como reportar media, desviacion estandar poblacional, minimo y maximo sobre episodios con semillas retenidas y hashes de observacion inicial distintos.
- Validacion de pipelines ONNX para RL: el modelo permite probar el flujo de exportacion desde ML-Agents a ONNX y su ejecucion en ONNX Runtime en CPU, util en entornos de CI sin acelerador.
- Comparacion de hiperparametros en entornos de simulacion fisica: las tablas de validacion documentadas (22 candidatos con temperatura y paso) sirven como base para estudiar el efecto de la temperatura de muestreo en la varianza de recompensa.
- Pruebas de robustez de simuladores: al registrar 704 hashes de observacion inicial distintos, el modelo puede emplearse para comprobar la variabilidad de escenas entre ejecuciones paralelas de Unity.

## Benchmarks y rendimiento

Datos declarados por el autor en el `model-index` de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor | Verificado |
|---|---|---|---|---|
| reinforcement-learning | ML-Agents-SnowballTarget | mean_reward | 30,1037 +/- 1,5399 | no |

Desglose por semilla de lanzamiento publicado en la model card:

| Semilla | Episodios | Recompensa media | SD poblacional | Minimo | Maximo |
|---|---:|---:|---:|---:|---:|
| 51837 | 176 | 30,0398 | 1,3955 | 26,000 | 33,000 |
| 66091 | 176 | 30,0625 | 1,5231 | 27,000 | 35,000 |
| 75127 | 176 | 30,2330 | 1,5438 | 25,000 | 34,000 |
| 92533 | 176 | 30,0795 | 1,6769 | 26,000 | 34,000 |
| Conjunto | 704 | 30,1037 | 1,5399 | 25,000 | 35,000 |

Otros datos reportados: 458 de 704 rondas alcanzaron al menos 30 puntos; las 704 alcanzaron el limite de tiempo normal; cada punto de recompensa equivale a un impacto en el objetivo; el objetivo de rendimiento sugerido por el cuaderno del curso es 15 de recompensa media. Restando la desviacion estandar a la media mostrada se obtiene 28,5638, valor que utiliza el comprobador de progreso del curso.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB; el modelo se ejecuta en CPU con ONNX Runtime, sin requisito de GPU documentado.
- GPU recomendadas: no aplica; no se documenta uso de acelerador en la evaluacion.
- Cabida en GPU consumer: irrelevante, la inferencia se realiza en CPU.
- Opciones de despliegue: ONNX Runtime (empleado en la evaluacion oficial) y Unity ML-Agents con el runtime de inferencia del motor (Barracuda/Sentis).
- Tamano del repositorio: 0,0 GB segun los metadatos de Hugging Face.
- Latencia y throughput: no disponibles; la model card solo indica 1.000 pasos de fisica y 200 decisiones de politica por episodio.

## Comparativa con modelos similares

No hay modelos comparables identificados en la informacion disponible: se trata de una politica de RL especifica del entorno `SnowballTarget` de ML-Agents, no de un modelo de proposito general. Dentro del mismo curso de Hugging Face existen otras politicas PPO entrenadas por la comunidad para el mismo entorno, pero no se dispone de datos de estas en la informacion proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ppo-SnowballTarget | no disponible | no aplica | mean_reward 30,1037 +/- 1,5399 (704 episodios) | no disponible | Hugging Face (Daniele-04) |
| Otras politicas PPO de SnowballTarget | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Alcance estrictamente acotado: el modelo solo es util en el entorno `SnowballTarget` de ML-Agents y no generaliza a otras tareas ni dominios.
- Licencia no disponible: no puede asumirse permiso de uso comercial ni de redistribucion sin consultar al autor.
- Resultados no verificados: el valor de `mean_reward` del `model-index` esta marcado como `verified: false` y procede de la autoevaluacion del autor.
- Reproducibilidad parcial: la model card advierte de que ejecuciones nuevas pueden producir trayectorias y retornos distintos incluso con las mismas semillas nominales, porque los episodios paralelos comparten proceso Unity.
- Sesgos y alucinacion: no aplica el concepto de alucinacion al no ser un modelo generativo; no se han documentado sesgos.
- Idiomas: no aplica; no procesa texto.
- Caveat de produccion: cualquier despliegue requiere el runtime de Unity ML-Agents o ONNX Runtime con el contrato exacto de observaciones `[27, 99, 99, 3, 132]` y la temperatura de salida de 0,4; desviarse de esa configuracion invalida las metricas reportadas.
- La demostracion en video (`replay.mp4`) y el demo web de Unity son ejecuciones independientes y no forman parte de las puntuaciones reportadas.

## Enlaces

- Hugging Face: https://huggingface.co/Daniele-04/ppo-SnowballTarget
- Politica exportada ONNX: https://huggingface.co/Daniele-04/ppo-SnowballTarget/resolve/main/SnowballTarget.onnx
- Datos de test: https://huggingface.co/Daniele-04/ppo-SnowballTarget/resolve/main/results.json
- Validacion: https://huggingface.co/Daniele-04/ppo-SnowballTarget/resolve/main/validation.json
- Historial de entrenamiento: https://huggingface.co/Daniele-04/ppo-SnowballTarget/resolve/main/training.json
- Replay: https://huggingface.co/Daniele-04/ppo-SnowballTarget/resolve/main/replay.mp4
- Unidad 5 del curso de Deep RL de Hugging Face: https://huggingface.co/learn/deep-rl-course/en/unit5/hands-on
- Demo de Unity: https://huggingface.co/spaces/ThomasSimonini/ML-Agents-SnowballTarget
- Comprobador de progreso del curso: https://huggingface.co/spaces/ThomasSimonini/Check-my-progress-Deep-RL-Course/blob/main/app.py

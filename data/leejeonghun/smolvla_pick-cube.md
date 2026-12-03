# leejeonghun/smolvla_pick-cube

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-accion (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, disenado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Este repositorio concreto, `leejeonghun/smolvla_pick-cube`, es un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el usuario leejeonghun para una unica tarea de manipulacion: agarrar un cubo negro.

El modelo consume el estado articular del robot (6 dimensiones) junto con imagenes de varias camaras (dos camaras de muneca/overhead a 256x256 y una camara vacia a 480x640) y produce un vector de accion de 6 dimensiones. Con 450 millones de parametros, esta pensado para ejecutarse en hardware de consumo, lo que lo hace accesible para laboratorios y aficionados que no disponen de GPUs de datacenter.

Es relevante ahora porque ejemplifica el flujo de trabajo de imitacion end-to-end con LeRobot: grabar un dataset pequeno (50 episodios, 21886 frames a 25 FPS), fine-tunear un VLA preentrenado y desplegarlo en un robot real tipo `so_follower` mediante el comando `lerobot-rollout`. No obstante, se trata de un modelo de tarea unica, sin evaluacion publicada y con un dataset muy reducido, por lo que su utilidad practica esta acotada a ese escenario especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA) |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robotica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | so_follower |
| Camaras | overhead, wrist (mas una camara vacia) |
| Entrada de estado | observation.state (6,) |
| Entrada visual | 3x(3, 256, 256) + 1x(3, 480, 640) |
| Salida | action (6,) |
| Tamano del repo | 0.9 GB |
| Descargas | 37 |
| Likes | 0 |

## Arquitectura y entrenamiento

SmolVLA es un modelo de vision-lenguaje-accion que combina un codificador visual, un componente de lenguaje y un decodificador de acciones, siguiendo el diseno descrito en el paper arXiv:2506.01844. El modelo base `lerobot/smolvla_base` se preentrena y despues se fine-tunea por imitacion supervisada sobre datasets de demostraciones roboticas. En este caso, el fine-tuning se realizo sobre el dataset `leejeonghun/pick-cube_20261013_234552`, compuesto por 50 episodios y 21886 frames grabados a 25 FPS para la tarea "Grab the black cube".

La configuracion de entrenamiento reportada es de 20000 pasos, batch size 8, optimizador AdamW, learning rate 0.0001 y semilla 1000, usando LeRobot 0.6.0. No se especifica en la informacion disponible si hubo RLHF, DPO ni detalles sobre la composicion del corpus de preentrenamiento del modelo base. La innovacion principal de SmolVLA, segun su descripcion, es lograr rendimiento competitivo con un coste computacional reducido y despliegue en hardware de consumo, aunque la model card no detalla mecanicas internas como atencion lineal o decodificacion especulativa.

## Capacidades

- Control de robot manipulador mediante imitacion: genera acciones de 6 dimensiones a partir de observaciones visuales y de estado.
- Percepcion visual multi-camara: procesa simultaneamente imagenes de camara overhead y de muneca.
- Ejecucion de una tarea especifica en lenguaje natural: "Grab the black cube".
- Integracion con el stack LeRobot: entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`.
- Operacion en hardware de consumo segun la descripcion del modelo base.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni generacion de texto general.
- Capacidades multilingues: no disponibles; el modelo no es un modelo de lenguaje conversacional.

## Casos de uso

- Recogida de objetos en linea de montaje: el modelo puede ejecutar la tarea de agarrar un cubo negro sobre una superficie, usando las camaras overhead y de muneca para localizar el objeto y generar la trayectoria de la pinza.
- Prototipado de politicas de imitacion: sirve como punto de partida para que un equipo grabe su propio dataset con LeRobot y fine-tunee el modelo base sobre una tarea nueva.
- Investigacion en robotica de bajo coste: al caber en hardware de consumo, permite a laboratorios academicos experimentar con VLA sin GPUs de datacenter.
- Educacion y formacion: util para demostrar el ciclo completo de grabacion de datos, entrenamiento y despliegue en un robot `so_follower`.
- Pruebas de integracion del stack LeRobot: valida el flujo `lerobot-rollout` con `--strategy.type=base` y la configuracion de camaras OpenCV.
- Benchmark interno de tareas pick-and-place: puede usarse como referencia de linea base para comparar variantes de fine-tuning sobre el mismo dataset de 50 episodios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se han proporcionado resultados de evaluacion para esta politica.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 450 millones de parametros en precision completa (fp32) serian aproximadamente 1,8 GB de pesos, y en fp16 alrededor de 0,9 GB, mas el coste de las activaciones visuales.
- GPU recomendadas: no especificadas en la informacion disponible; el modelo base se describe como desplegable en hardware de consumo.
- Cabe en GPU de consumo: si, segun la descripcion del modelo base SmolVLA; no se detalla el modelo concreto minimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte de `--policy.device=cuda` para entrenamiento.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| leejeonghun/smolvla_pick-cube | 450 M | Agarrar cubo negro (tarea unica) | apache-2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | VLA base para fine-tuning | no disponible | Hugging Face |
| Otros VLA comparables (p. ej. OpenVLA, pi0) | no disponible | Manipulacion general | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparativa se limita a la relacion base/fine-tuning dentro del ecosistema LeRobot.

## Limitaciones y advertencias

- Modelo de tarea unica: solo se ha entrenado para "Grab the black cube"; no generaliza a otras tareas sin reentrenamiento.
- Dataset muy reducido: 50 episodios y 21886 frames, lo que limita la robustez ante variaciones de posicion, iluminacion o distractores.
- Sin evaluacion publicada: no hay tasas de exito reportadas, por lo que se desconoce su fiabilidad real.
- Dependencia de la configuracion de camaras: las claves de observacion (`observation.images.camera1`, `camera2`, `camera3`, `empty_camera_0`) deben coincidir exactamente con las del entrenamiento.
- Dependencia del robot: disenado para `so_follower`; puede no transferir a otro hardware.
- Riesgo de sobreajuste al entorno de grabacion: cambios de mesa, fondo o iluminacion pueden degradar el rendimiento.
- Licencia apache-2.0: permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin capacidades de lenguaje general: no es un modelo de texto ni de dialogo; no debe evaluarse como tal.
- Idiomas soportados: no disponibles; la instruccion de tarea esta en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leejeonghun/smolvla_pick-cube
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/leejeonghun/pick-cube_20261013_234552
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=leejeonghun/pick-cube_20261013_234552
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guia SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentacion LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

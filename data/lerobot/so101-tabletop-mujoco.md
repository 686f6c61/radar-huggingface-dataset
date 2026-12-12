# lerobot/so101-tabletop-mujoco

## Resumen

`lerobot/so101-tabletop-mujoco` no es un modelo de lenguaje, sino un entorno de simulación robótica publicado en el EnvHub de LeRobot por el equipo de Hugging Face. Reproduce un brazo SO-101 (el robot de bajo coste de los kits LeRobot) sobre una mesa en una sala simple, con cuatro cubos de madera de 3 cm pintados (rojo, verde, azul y amarillo) y una caja verde abierta, todo simulado con MuJoCo. El objetivo de la tarea es depositar los cuatro cubos dentro de la caja.

El entorno expone observaciones multimodales (dos cámaras RGB de 480×640, una frontal de escena y otra en la muñeca, más las seis posiciones articulares del brazo) y acciones de posición articular absoluta a 30 fps. Está pensado para entrenar y evaluar políticas de imitación o de aprendizaje por refuerzo de forma reproducible, con reinicios sembrados que aleatorizan las poses de cubos, caja, cámara y articulaciones.

Su relevancia radica en que forma parte de la infraestructura EnvHub de LeRobot, que estandariza entornos simulados para que una misma política y los mismos comandos funcionen contra distintos simuladores. Existe una versión gemela en Isaac Sim (`lerobot/so101-tabletop-isaac`) con idéntico diseño, cámaras, observaciones y acciones, lo que permite validar la transferencia entre motores físicos sin cambiar el pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entorno de simulacion robotica (MuJoCo) empaquetado como EnvHub de LeRobot; no es una red neuronal |
| Parametros totales | no disponible (no aplica: no contiene pesos de modelo) |
| Parametros activos | no aplica |
| Longitud de contexto | no disponible (no aplica; episodios truncados a 3600 pasos = 2 minutos a 30 fps) |
| Tipos de cuantizacion | no aplica (no hay pesos que cuantizar) |
| Idiomas soportados | no disponible (la tarea se define en ingles: "Put all the cubes in the green box.") |
| Licencia | Apache-2.0 (incluye `textures/wood.png`; `robotstudio_so101/` es el modelo SO-101 de MuJoCo Menagerie, tambien Apache-2.0) |
| Formato de pesos | no aplica; el repositorio contiene `env.py`, `so101_tabletop.xml`, `robotstudio_so101/` y `textures/wood.png` |

## Arquitectura y entrenamiento

El repositorio define un entorno Gymnasium implementado sobre MuJoCo. El punto de entrada es `env.py`, que declara `make_env`, la clase `SO101Env` y la constante `LEROBOT_SIM` con la tasa de control (30 fps) y los nombres de las articulaciones. La escena se describe en `so101_tabletop.xml`: sala, mesa, cubos, caja, luces, cámara frontal y el punto de anclaje del brazo. El modelo del robot proviene de MuJoCo Menagerie (commit `0059d4335f8156206f63a35662313385f7ad6d74`), derivado del SO-ARM100 de TheRobotStudio, y `env.py` recolorea sus piezas impresas para igualar el turquesa de los kits LeRobot.

No hay entrenamiento de pesos: el entorno genera datos y recompensas para entrenar políticas externas. La observación se compone de `pixels` (cámaras `front` y `wrist`, 480×640 RGB) y `agent_pos` (6 posiciones articulares). La acción son 6 objetivos de posición absoluta: `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex` y `wrist_roll` en grados, más `gripper` en escala 0-100, coherentes con `so101_follower` con `use_degrees=True`. La recompensa es la fracción de cubos dentro de la caja en cada paso (0, 0,25, 0,5, 0,75 o 1) y `info["cubes_in_box"]` expone el recuento. El episodio termina con éxito cuando los cuatro cubos están en la caja y se trunca a los 3600 pasos (2 minutos), configurable con `episode_length`. Cada reinicio aplica poses sembradas a cubos y caja, jitter a la cámara frontal y ruido en las articulaciones.

La innovación técnica principal es la interoperabilidad: el mismo contrato de observaciones y acciones se replica en la variante Isaac Sim, y el entorno puede servirse de forma remota mediante `lerobot-env-server` o ejecutarse en proceso con `make_env`. Los parámetros de `SO101Env` (longitud de episodio, tamaño de imagen, cámaras, articulaciones iniciales, aleatorización del reinicio) se sobrescriben vía `make_env_kwargs`.

## Capacidades

- Simulación física de un brazo SO-101 de 6 grados de libertad con pinza sobre una mesa, con contacto rígido entre cubos, caja y superficie.
- Generación de observaciones visuales duales: cámara frontal de escena y cámara de muñeca, ambas a 480×640 RGB.
- Exposición de estado propioceptivo (`agent_pos`) con las seis posiciones articulares.
- Control por posición articular absoluta a 30 fps, con pinza en escala 0-100.
- Función de recompensa densa por fracción de cubos en la caja y señal de éxito en `info["cubes_in_box"]`.
- Aleatorización sembrada de reinicios (poses de cubos y caja, jitter de cámara, ruido articular) para evaluación reproducible.
- Compatibilidad con el servidor de simulación de LeRobot (`lerobot-env-server`) y ejecución en proceso (`make_env`).
- Integración con `lerobot-rollout` y `lerobot-eval` para desplegar políticas y medir éxito.
- Paridad de contrato con la variante Isaac Sim (`lerobot/so101-tabletop-isaac`) para transferencia entre simuladores.
- Soporte de ejecución headless en máquinas sin pantalla mediante `MUJOCO_GL=egl`.

## Casos de uso

- Entrenamiento de políticas de imitación: el entorno sirve para recoger demostraciones teleoperadas o generar rollouts y entrenar políticas visuomotoras que mapeen las dos cámaras y el estado articular a comandos de posición, con evaluación automática por fracción de cubos en la caja.
- Evaluación estandarizada de checkpoints SO-101: `lerobot-eval` con `--env.type=envhub` permite medir la tasa de éxito de un checkpoint concreto sobre reinicios sembrados, comparando versiones de forma reproducible.
- Validación de transferencia sim-a-real: al compartir contrato con la variante Isaac Sim, una política entrenada en MuJoCo puede probarse en Isaac Sim sin cambios de código, detectando sobreajuste al motor físico antes de pasar al robot real.
- Aprendizaje por refuerzo: la recompensa densa (0 a 1 en incrementos de 0,25) y el truncado a 3600 pasos ofrecen una señal adecuada para algoritmos de RL que necesitan grados intermedios de progreso.
- Desarrollo de pipelines de datos robóticos: el entorno puede generar datasets sintéticos etiquetados (observaciones, acciones, recompensas) para aumentar datos reales escasos en tareas de pick-and-place.
- Pruebas de robustez ante aleatorización: los reinicios con jitter de cámara y ruido articular permiten medir la sensibilidad de una política a variaciones de calibración y punto de vista.
- Integración en CI/CD de robótica: ejecutar `lerobot-eval` de forma headless con `MUJOCO_GL=egl` como test de regresión antes de desplegar una nueva versión de política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No requiere VRAM para pesos de modelo: el coste es de simulación física y renderizado MuJoCo.
- El renderizado de dos cámaras a 480×640 y 30 fps puede ejecutarse en CPU; para mayor throughput conviene una GPU con soporte de renderizado offscreen.
- En máquinas headless es obligatorio `MUJOCO_GL=egl` para el renderizado sin pantalla.
- El servidor EnvHub puede desplegarse en contenedor con `--docker=true`, lo que aísla las dependencias de `requirements.txt`.
- Despliegue mediante `lerobot-env-server` (servicio remoto por TCP, puerto 7448 en el ejemplo) o en proceso con `make_env`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la tasa de control fijada es de 30 fps.

## Comparativa con modelos similares

| Entorno | Simulador | Tarea | Observaciones | Acciones | Tasa de control | Licencia |
|---|---|---|---|---|---|---|
| `lerobot/so101-tabletop-mujoco` | MuJoCo | Meter 4 cubos en caja verde | 2 camaras 480×640 RGB + 6 articulaciones | 6 posiciones absolutas (grados) + pinza 0-100 | 30 fps | Apache-2.0 |
| `lerobot/so101-tabletop-isaac` | Isaac Sim | Identica | Identicas | Identicas | 30 fps | no disponible en la informacion |
| Otros entornos EnvHub de LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo de lenguaje ni contiene pesos: no genera texto, codigo ni razonamiento; cualquier expectativa en ese sentido es un error de categorizacion.
- El entorno ejecuta codigo remoto del repositorio (`env.py`, `requirements.txt`); el servidor exige `--trust_remote_code=true`, por lo que conviene leer esos ficheros y fijar el commit (`@4684f500b94d07194f2c860314c4e27cb9349e8c` en los ejemplos) antes de ejecutarlo.
- La tarea esta acotada a un unico objetivo (cuatro cubos en la caja) y a un layout fijo; no cubre manipulacion general ni objetos distintos.
- La fisica de MuJoCo no reproduce fielmente friccion, compliance ni ruido sensorial del robot real; el gap sim-a-real puede degradar politicas entrenadas solo en simulacion.
- El truncado a 3600 pasos (2 minutos) limita tareas que requieran horizontes mas largos, salvo que se reconfigura `episode_length`.
- La aleatorizacion de reinicio es acotada (poses, jitter de camara, ruido articular); no modela variaciones de iluminacion, oclusiones ni cambios de fondo.
- El repositorio ocupa 0.0 GB y registra 0 descargas en el momento de la consulta, por lo que la comunidad y el soporte son practicamente inexistentes.
- La licencia Apache-2.0 permite uso comercial del entorno, pero el modelo SO-101 incluido (`robotstudio_so101/`) conserva su propia licencia Apache-2.0 de MuJoCo Menagerie y debe respetarse por separado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/lerobot/so101-tabletop-mujoco
- Variante Isaac Sim: https://huggingface.co/lerobot/so101-tabletop-isaac
- Documentacion de EnvHub de LeRobot: https://huggingface.co/docs/lerobot/envhub
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion del SO-101: https://huggingface.co/docs/lerobot/so101
- Repositorio GitHub de LeRobot: https://github.com/huggingface/lerobot
- Codigo fuente de LeRobot: https://github.com/huggingface/lerobot/tree/main/src/lerobot
- Paper de LeRobot: https://arxiv.org/abs/2602.22818

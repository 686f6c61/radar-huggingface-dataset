# lerobot/so101-tabletop-isaac

## Resumen

SO-101 tabletop (Isaac Sim) es un entorno de simulación robótica publicado en el EnvHub de LeRobot por el equipo de Hugging Face. No es un modelo de lenguaje ni una política entrenada: es un escenario físico simulado que reproduce un brazo robótico SO-101 de sobremesa, cuatro cubos de madera de 3 cm y una caja verde abierta, construido de forma nativa sobre NVIDIA Isaac Sim 6.2 con física PhysX y renderizado RTX. Su propósito es servir de banco de pruebas reproducible para evaluar políticas de manipulación entrenadas con LeRobot.

El entorno replica la misma disposición, cámaras, observaciones, acciones y variable `LEROBOT_SIM` que su versión gemela en MuJoCo (`lerobot/so101-tabletop-mujoco`), de modo que una misma política y los mismos comandos funcionan contra ambas implementaciones. La tarea es "meter todos los cubos en la caja verde", con recompensa proporcional al número de cubos colocados (0, 0,25, 0,5, 0,75 o 1).

Es relevante ahora porque estandariza la evaluación de políticas de robot learning end-to-end en un simulador con renderizado fotorrealista y física de alta fidelidad, reduciendo la brecha sim-to-real sin exigir hardware físico. El repositorio tiene 0 GB de tamaño declarado, licencia Apache-2.0 y 9 likes, sin descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Entorno de simulacion robotica sobre NVIDIA Isaac Sim 6.2 (PhysX + RTX); no es un modelo neuronal |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (el entorno no procesa lenguaje natural; la tarea es una instruccion fija) |
| Licencia | Apache-2.0 (el entorno); Isaac Sim se rige por la NVIDIA Isaac Sim License |
| Formato de pesos | no disponible (no hay pesos; el entorno se define en `env.py` y assets USD) |
| Observacion | `pixels`: camara `front` (escena) y `wrist` (pinza), RGB 480x640; `agent_pos`: 6 posiciones articulares |
| Accion | 6 objetivos absolutos de posicion articular: `shoulder_pan`, `shoulder_lift`, `elbow_flex`, `wrist_flex`, `wrist_roll` en grados y `gripper` 0-100 |
| Frecuencia de control | 30 fps (8 pasos PhysX por paso de control) |
| Fin de episodio | exito (terminated) con los 4 cubos en la caja; truncado a los 3600 pasos (2 minutos) |
| Entornos paralelos | 1 (`n_envs=1`), un unico mundo por proceso |

## Arquitectura y entrenamiento

El entorno se construye con la API Python de Isaac Sim 6.2. El brazo utiliza el asset `RobotStudio/so101_new_calib` de NVIDIA, incluido en el repositorio y referenciado con `stage_utils.add_reference_to_stage`, controlado mediante `Articulation`. La habitacion, la mesa, los cubos, la caja y las luces se generan con prims `GroundPlane`, `Cube` escalados, `DomeLight` y `DistantLight`, con colisionadores `GeomPrim`, cuerpos `RigidPrim` y `RigidBodyMaterial`.

Los materiales usan `OmniPbrMaterial` para los cubos de madera (textura `textures/wood.png` tintada por cubo, con UV proyectadas porque los cubos USD no las traen) y para el color del brazo, y `PreviewSurfaceMaterial` para la mesa y la caja brillante; los colores son los valores sRGB de la escena MuJoCo convertidos al espacio lineal de Isaac. Las camaras son `RtxCamera` con `CameraSensor` (anotador RGB), con la camara de muneca emparentada al enlace `gripper` del brazo. El stepping pausa la linea de tiempo y avanza con `SimulationManager.step` para la fisica y un paso de captura de Replicator para las camaras.

No hay entrenamiento de ningun tipo: el entorno no incorpora pesos ni dataset. El reinicio usa posiciones y orientaciones (yaw) de cubos sembradas con semilla y ruido en las articulaciones, lo que garantiza reproducibilidad entre ejecuciones. Isaac Sim arranca una vez por proceso en `make_env`, con unos 20 s de inicializacion mas varios minutos de compilacion de shaders la primera vez en una maquina o contenedor. Cada paso tarda unos 80 ms en una RTX 3080 Laptop GPU, por lo que la evaluacion en lockstep es exacta pero la ejecucion en tiempo real va por debajo de los 30 fps. El asset del brazo esta incluido, de modo que el entorno no requiere red en tiempo de ejecucion.

## Capacidades

- Simulacion fisica de un brazo SO-101 de 6 grados de libertad (5 articulaciones mas pinza) con control de posicion absoluta a 30 fps.
- Renderizado fotorrealista con RTX de dos camaras RGB 480x640: vista frontal de escena y vista de muneca.
- Tarea de manipulacion pick-and-place con recompensa densa por numero de cubos en la caja y conteo expuesto en `info["cubes_in_box"]`.
- Reproducibilidad mediante semillas en posiciones de cubos y ruido articular en el reinicio.
- Compatibilidad de interfaz con la version MuJoCo: mismas observaciones, acciones, camaras y variable `LEROBOT_SIM`, lo que permite evaluar la misma politica en ambos simuladores.
- Integracion con el servidor de simulacion de LeRobot (`lerobot-env-server`) y con las herramientas `lerobot-rollout` y `lerobot-eval`.
- Ejecucion en proceso mediante `make_env` con `HubEnvConfig`.
- Soporte de renombrado de observaciones con `--rename_map` para checkpoints con nombres de camara distintos.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: no es un modelo generativo.

## Casos de uso

- Evaluacion de politicas de imitacion: ejecutar un checkpoint SO-101 entrenado con LeRobot contra este entorno y medir la tasa de exito en la tarea de los cuatro cubos, con recompensa densa que permite comparar curvas de aprendizaje.
- Validacion cruzada sim-to-sim: correr la misma politica en la version Isaac Sim y en la version MuJoCo para detectar sobreajuste a un motor fisico concreto antes de pasar a hardware real.
- Generacion de datos sinteticos: capturar pares de observacion (imagenes front y wrist mas estado articular) y accion a 30 fps para aumentar datasets de entrenamiento con variaciones sembradas de posicion de cubos.
- Regresion continua de politicas: integrar `lerobot-eval` en un pipeline de CI para verificar que una nueva version de un checkpoint no degrada la tasa de exito respecto a la anterior.
- Desarrollo de algoritmos de RL: usar la recompensa escalonada (0 a 1) y el conteo de cubos como senal de aprendizaje en experimentos de refuerzo con reinicio sembrado.
- Pruebas de robustez de percepcion: evaluar como afecta el renderizado RTX con materiales PBR y camara de muneca al rendimiento de politicas entrenadas originalmente con renderizado MuJoCo.
- Docencia y demostraciones: desplegar el entorno en un contenedor con NVIDIA Container Toolkit para mostrar manipulacion robotica end-to-end sin disponer de un brazo fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de rendimiento proporcionados son operativos: aproximadamente 20 s de arranque de Isaac Sim por proceso, varios minutos de compilacion de shaders la primera vez, y unos 80 ms por paso en una RTX 3080 Laptop GPU.

## Requisitos de hardware

- GPU NVIDIA RTX obligatoria; el entorno no funciona en CPU ni en GPU sin soporte RTX.
- Referencia medida por el autor: unos 80 ms por paso en una RTX 3080 Laptop GPU, lo que sitúa la evaluacion en lockstep por debajo de los 30 fps en tiempo real.
- VRAM estimada: no disponible en la informacion proporcionada.
- GPU recomendadas: no disponible de forma explicita; por requisito de RTX y PhysX se puede asumir la familia RTX (3080, 4090) y las GPU de datacenter NVIDIA, aunque el autor solo cita la RTX 3080 Laptop.
- Cabe en GPU de consumo: si, al menos en RTX 3080 Laptop segun la medicion del autor.
- Despliegue: servidor de simulacion de LeRobot con Docker (`lerobot-env-server --docker=true`), que requiere NVIDIA Container Toolkit e instala Isaac Sim 6.2 desde PyPI y el indice de NVIDIA con Python 3.12; o ejecucion en proceso con `make_env` tras instalar Isaac Sim 6.2 junto a LeRobot.
- Limitacion de paralelismo: `make_env` solo acepta `n_envs=1` porque Isaac Sim mantiene un unico mundo por proceso.
- Latencia y throughput: aproximadamente 12,5 pasos por segundo en la GPU de referencia; no se proporcionan datos para otras GPU.

## Comparativa con modelos similares

| Entorno | Motor fisico | Renderizado | Observaciones | Acciones | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| so101-tabletop-isaac | PhysX (Isaac Sim 6.2) | RTX, materiales PBR | front y wrist 480x640, 6 articulaciones | 6 objetivos absolutos, 30 fps | Apache-2.0 (entorno); Isaac Sim License | Hugging Face EnvHub |
| so101-tabletop-mujoco | MuJoCo | no RTX (segun model card, misma interfaz) | identicas | identicas | no disponible en la informacion | Hugging Face EnvHub |
| Entornos de robot learning genericos | variable | variable | variable | variable | variable | no disponible |

La comparativa se limita a la version MuJoCo del mismo escenario, que comparte layout, camaras, observaciones, acciones y variable `LEROBOT_SIM`. No se dispone de datos de otros entornos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no procesa lenguaje; la tarea es una instruccion fija en ingles ("Put all the cubes in the green box.").
- Solo admite un entorno por proceso (`n_envs=1`), lo que limita el paralelismo y el throughput de evaluacion.
- La ejecucion en tiempo real es mas lenta que los 30 fps nominales en la GPU de referencia (unos 80 ms por paso), por lo que la evaluacion debe hacerse en lockstep.
- La primera ejecucion en una maquina o contenedor implica varios minutos de compilacion de shaders, lo que penaliza pipelines de CI con arranques frecuentes.
- Requiere aceptar la NVIDIA Isaac Sim License: `env.py` establece `OMNI_KIT_ACCEPT_EULA=YES`, y ejecutar el entorno implica aceptar dicho acuerdo, adicionalmente a la licencia Apache-2.0 del propio entorno.
- El servidor solicita consentimiento con `--trust_remote_code=true` porque ejecuta codigo del repositorio; se recomienda leer `env.py`, `requirements.txt` y `packages.txt` y fijar el commit concreto.
- Dependencia de hardware NVIDIA RTX y del NVIDIA Container Toolkit en despliegue con Docker; no hay soporte documentado para CPU ni para GPU sin RTX.
- El asset del brazo es de NVIDIA y se distribuye sin cambios bajo Apache-2.0 en su carpeta, pero el renderizado y la fisica subyacentes dependen de software propietario de NVIDIA.
- No se han publicado resultados de benchmarks ni tasas de exito de referencia, por lo que no existe una linea base publica para comparar politicas.
- El realismo del renderizado RTX puede inducir una brecha distinta a la de MuJoCo respecto al mundo real; no se documentan experimentos sim-to-real en la informacion disponible.

## Enlaces

- Repositorio del entorno en Hugging Face: https://huggingface.co/lerobot/so101-tabletop-isaac
- Version MuJoCo del mismo escenario: https://huggingface.co/lerobot/so101-tabletop-mujoco
- Documentacion de LeRobot EnvHub: https://huggingface.co/docs/lerobot/envhub
- Documentacion de LeRobot: https://huggingface.co/docs/lerobot/index
- Documentacion del SO-101 en LeRobot: https://huggingface.co/docs/lerobot/so101
- Repositorio GitHub de LeRobot: https://github.com/huggingface/lerobot
- Codigo fuente de LeRobot: https://github.com/huggingface/lerobot/tree/main/src/lerobot
- Paper de LeRobot: https://arxiv.org/abs/2602.22818
- Asset SO-101 en la libreria de Isaac Sim 6.2: https://docs.isaacsim.omniverse.nvidia.com/6.2.0/assets/usd_assets_robots_manipulator.html#robots-manipulator-robotstudio
- Licencia de NVIDIA Isaac Sim: https://docs.isaacsim.omniverse.nvidia.com/latest/common/NVIDIA_Omniverse_License_Agreement.html

# limxdynamics/oli-rl-policies

## Resumen

`limxdynamics/oli-rl-policies` es una coleccion de politicas de control entrenadas mediante aprendizaje por refuerzo (RL) para el robot humanoide de tamano completo LimX Oli, identificado internamente como `HU_D04_01` y con 31 articulaciones. No se trata de un modelo de lenguaje, sino de un paquete de controladores en formato ONNX que traducen observaciones del robot (estado de articulaciones, sensores) en comandos de actuacion. Lo desarrolla LimX Dynamics, fabricante del propio robot, y se distribuye bajo licencia Apache 2.0.

El repositorio incluye cuatro controladores: marcha (walk), imitacion de movimiento con saludo (mimic), postura de pie (stand) y amortiguacion (damping). Las politicas de marcha e imitacion son redes neuronales exportadas a ONNX; las de stand y damping son ficheros de parametros articulares en YAML. El paquete esta pensado para ejecutarse tanto en el simulador MuJoCo como en el robot fisico mediante el repositorio de despliegue `humanoid-rl-deploy-python`, lo que lo convierte en una pieza practica para flujos sim2real en robotica humanoide.

Su relevancia actual radica en que expone publicamente el resultado de un pipeline de RL para locomocion bípeda y motion imitation en un humanoide de 31 grados de libertad, con integracion directa en simulacion (MuJoCo) y en hardware, ademas de una demo interactiva en el navegador (Oli Teleop) que ejecuta las politicas de marcha y saludo. El repositorio ocupa 0,0 GB segun Hugging Face, lo que sugiere un peso muy reducido, coherente con redes de control compactas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas de RL exportadas a ONNX (redes de control para locomocion e imitacion); controladores stand y damping basados en parametros articulares YAML |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de control robotico, no de lenguaje) |
| Tipos de cuantizacion | no disponible (formato ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | en, zh (documentacion y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`, `lin_encoder.onnx`, `priv_encoder.onnx`) y YAML (`walk_param.yaml`, `mimic_param.yaml`, `joint_params.yaml`) |

## Arquitectura y entrenamiento

El paquete contiene politicas entrenadas con aprendizaje por refuerzo para el humanoide LimX Oli (`HU_D04_01`, 31 articulaciones). La politica de marcha se distribuye como un unico `policy.onnx` acompanado de `walk_param.yaml`. La politica de imitacion (mimic, que reproduce un gesto de saludo) incorpora ademas dos codificadores separados, `lin_encoder.onnx` y `priv_encoder.onnx`, junto con `mimic_param.yaml`; esta estructura de encoder lineal mas encoder privilegiado es habitual en pipelines de RL con informacion privilegiada en entrenamiento (asymmetric actor-critic) para imitacion de movimiento sim2real. Los controladores de stand y damping no son redes neuronales, sino ficheros de parametros articulares (`joint_params.yaml`).

No se especifican en la informacion disponible el numero de parametros de las redes, el volumen de datos de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF/DPO (no aplicables en este dominio). Tampoco se detalla la innovacion algoritmica concreta (por ejemplo, PPO, AMP u otros) ni el proceso de entrenamiento en simulacion ni el pipeline de sim2real mas alla de la referencia a MuJoCo y al repositorio de despliegue. Los ficheros se sincronizan tal cual desde el repositorio GitHub `humanoid-rl-deploy-python`, que se indica como fuente de verdad.

## Capacidades

- Locomocion bipeda: politica de marcha (`walk_controller`) que genera comandos de actuacion para el humanoide de 31 articulaciones.
- Imitacion de movimiento: politica de mimic (`mimic_controller`) que reproduce un gesto de saludo, con encoders lineal y privilegiado.
- Postura estatica: controlador de stand (`stand_controller`) mediante parametros articulares.
- Control de amortiguacion: controlador de damping (`damping_controller`) mediante parametros articulares.
- Ejecucion en simulacion MuJoCo y en robot fisico mediante `humanoid-rl-deploy-python`.
- Control por mando: asignacion de botones (R1 + X para marcha, L1 + B para mimic, L1 + Y para stand, L1 + A para damping).
- Despliegue en ROS 1, ROS 2 y C++ mediante repositorios complementarios.
- Demo interactiva en navegador (Oli Teleop) con control por teclado (WASD para moverse, G para saludar).
- Soporte de documentacion en ingles y chino.
- No incluye generacion de texto, razonamiento, codigo, vision, tool calling ni capacidades de agentes; es un modelo de control robotico.

## Casos de uso

- Simulacion y validacion de politicas de marcha: ejecutar `walk_controller` en MuJoCo con `humanoid-mujoco-sim` para comprobar el comportamiento antes de tocar hardware, reduciendo el riesgo en el robot fisico.
- Demostracion interactiva de locomotion: usar la demo Oli Teleop en el navegador para conducir al humanoide virtual con WASD y activar el saludo con G, util para presentaciones y evaluacion rapida sin instalacion.
- Desarrollo de politicas propias: reemplazar `walk_controller/policy/default/policy.onnx` por una politica entrenada por el equipo y desplegarla con el mismo pipeline de referencia.
- Investigacion en motion imitation: emplear la politica de mimic y sus encoders (`lin_encoder.onnx`, `priv_encoder.onnx`) como punto de partida para estudiar imitacion de gestos en bipedos.
- Integracion en stacks ROS 1 / ROS 2 / C++: desplegar los controladores en arquitecturas roboticas existentes mediante `humanoid-rl-deploy-ros`, `humanoid-rl-deploy-ros2` o `humanoid-rl-deploy-cpp`.
- Pruebas de sim2real: comparar el comportamiento de las politicas en MuJoCo frente al robot real para estudiar la brecha de simulacion a realidad.
- Formacion de operadores: entrenar a personal en el uso del mando y la secuencia de controladores (marcha, mimic, stand, damping) en simulacion antes de operar el robot fisico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de recompensa, tasas de exito, estabilidad ni comparaciones cuantitativas de rendimiento de las politicas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 0,0 GB y las politicas son redes ONNX compactas, por lo que la carga en GPU no deberia ser exigente, pero no se aportan cifras.
- GPU recomendadas: no disponible. La model card no especifica requisitos de GPU; el flujo de simulacion descrito se ejecuta en Linux x86_64.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; dado el tamano reducido del repositorio, es plausible, pero no se confirma en la documentacion.
- Opciones de despliegue: MuJoCo (`humanoid-mujoco-sim`), `humanoid-rl-deploy-python`, `humanoid-rl-deploy-ros`, `humanoid-rl-deploy-ros2`, `humanoid-rl-deploy-cpp`; runtime ONNX para las politicas.
- Dependencias del flujo de simulacion: `limxsdk-lowlevel` (wheel para Linux x86_64), `click`, variable de entorno `ROBOT_TYPE=HU_D04_01`, y los programas `simulator.py`, `main.py` y `robot-joystick`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros paquetes de politicas RL para humanoides con los que comparar parametros, contexto, rendimiento o licencia. Se puede senalar que el ecosistema de referencia del propio autor incluye los repositorios `humanoid-rl-deploy-python`, `humanoid-rl-deploy-ros`, `humanoid-rl-deploy-ros2` y `humanoid-rl-deploy-cpp`, pero no son modelos alternativos comparables.

## Limitaciones y advertencias

- Especifico de hardware: las politicas estan entrenadas para el LimX Oli (`HU_D04_01`, 31 articulaciones); no son transferibles directamente a otros robots sin reentrenamiento.
- Riesgo fisico: las politicas accionan un robot real. La model card exige probar primero en simulacion, contar con un operador entrenado y mantener el paro de emergencia al alcance.
- Documentacion tecnica incompleta: no se detallan parametros de red, datos de entrenamiento, algoritmo de RL ni metricas de rendimiento, lo que dificulta la evaluacion rigurosa.
- Ambito limitado: solo cubre marcha, un gesto de saludo (mimic), stand y damping; no incluye manipulacion, percepcion ni otras tareas.
- Idiomas: la documentacion esta en ingles y chino; no hay version en castellano.
- Licencia: Apache 2.0 permite uso comercial, pero debe respetarse la atribucion y las condiciones de la licencia; el robot fisico y el SDK (`limxsdk-lowlevel`) pueden tener terminos propios.
- Fuente de verdad: los ficheros se sincronizan desde GitHub (`humanoid-rl-deploy-python`); posibles divergencias con el repositorio de Hugging Face deben resolverse consultando GitHub.
- Sin datos de sesgos, alucinacion o limitaciones de contexto por no ser un modelo de lenguaje; esas categorias no aplican.

## Enlaces

- Hugging Face: https://huggingface.co/limxdynamics/oli-rl-policies
- Demo Oli Teleop (Spaces): https://huggingface.co/spaces/limxdynamics/oli-teleop
- Repositorio de despliegue Python: https://github.com/limxdynamics/humanoid-rl-deploy-python
- Simulador MuJoCo: https://github.com/limxdynamics/humanoid-mujoco-sim
- Descripcion del robot (URDF / MJCF / USD): https://github.com/limxdynamics/humanoid-description
- Despliegue ROS 1: https://github.com/limxdynamics/humanoid-rl-deploy-ros
- Despliegue ROS 2: https://github.com/limxdynamics/humanoid-rl-deploy-ros2
- Despliegue C++: https://github.com/limxdynamics/humanoid-rl-deploy-cpp
- Mirror en ModelScope: https://www.modelscope.cn/models/LimXDynamics/oli-rl-policies
- Organizacion en Hugging Face: https://huggingface.co/limxdynamics
- Organizacion en GitHub: https://github.com/limxdynamics
- Sitio web: https://www.limxdynamics.com/en
- Contacto: opensource@limxdynamics.com

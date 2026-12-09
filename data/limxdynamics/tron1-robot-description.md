# limxdynamics/tron1-robot-description

## Resumen

`limxdynamics/tron1-robot-description` no es un modelo de lenguaje ni una red neuronal entrenada, sino un repositorio de descripciones cinematicas y visuales del robot bipedo TRON 1 de LimX Dynamics. Contiene los ficheros URDF, Xacro y MuJoCo MJCF, junto con las mallas STL, que definen la geometria, las articulaciones y los parametros inerciales de las distintas variantes del robot: pie puntual (point-foot), pie con planta y tobillo (sole-foot) y pie con rueda (wheel-foot). Tambien incluye un cuadrupedo con ruedas de la familia P311.

El repositorio resuelve un problema concreto de ingenieria robotica: proporcionar una unica fuente de verdad para simulacion y control que funcione de forma consistente en ROS 1 Noetic, ROS 2 Iron, Gazebo y MuJoCo. Los mismos ficheros se emplean en los pipelines oficiales de entrenamiento con aprendizaje por refuerzo (Isaac Lab e Isaac Gym) y en el despliegue sim-to-real, lo que garantiza que la dinamica del simulador coincida con la del robot fisico.

Es relevante ahora porque el ecosistema TRON 1 se ha abierto con licencia Apache 2.0 y porque el repositorio incluye una demo interactiva en Hugging Face Spaces que carga los modelos en MuJoCo directamente en el navegador. El tamano del repositorio es de 0,2 GB y la pipeline declarada es `robotics`, no `text-generation`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica (repositorio de descripcion robotica: URDF, Xacro, MJCF) |
| Parametros totales | No disponible (no es un modelo neuronal) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | en, zh (documentacion) |
| Licencia | Apache 2.0 |
| Formato de pesos | URDF, Xacro, MJCF (XML), SRDF, mallas STL |
| Grados de libertad actuados | 6 (bipedo point-foot), 8 (sole-foot y wheel-foot), 16 (cuadrupedo wheel-legged) |
| Variantes incluidas | PF_TRON1A, PF_TRON1B, PF_P441A, PF_P441B, PF_P441C, PF_P441C2, SF_TRON1A, SF_TRON1B, WF_TRON1A, WF_TRON1B, WL_P311D, WL_P311E |
| Formatos por variante | Bipedos: URDF, Xacro y MJCF. Cuadrupedo: URDF y SRDF unicamente |
| Compatibilidad | ROS 1 Noetic, ROS 2 Iron, Gazebo, MuJoCo, Isaac Lab, Isaac Gym |
| Tamano del repositorio | 0,2 GB |
| Libreria declarada | limx-dynamics |

## Arquitectura y entrenamiento

El contenido no es un modelo entrenado, sino una descripcion mecanica. Cada variante del bipedo incluye un URDF aplanado (`urdf/robot.urdf`), ficheros Xacro con bloques de transmision, sensor IMU de Gazebo y configuracion `ros2_control`, y un MJCF de MuJoCo (`xml/robot.xml`). Las mallas STL acompanan a cada modelo y existe una carpeta `meshes_camera` con la malla opcional de una camara Intel RealSense D435, referenciada desde un bloque comentado en los modelos TRON1A y TRON1B.

El repositorio se compila como un unico paquete ROS llamado `robot_description` tanto en ROS 1 como en ROS 2, mediante `CMakeLists.txt` y `package.xml`. La generacion de transmisiones y del plugin de IMU de Gazebo esta activada por defecto; el bloque de hardware `ros2_control` y el plugin `gazebo_ros2_control` se activan con `use_gazebo:=true`. Los modelos son los mismos que se usan en los repositorios oficiales de entrenamiento con RL (`tron1-rl-isaaclab` y `tron1-rl-isaacgym`), lo que constituye la garantia de consistencia entre simulacion y despliegue.

No hay datos de entrenamiento, tokens, RLHF ni tecnicas de decodificacion porque el artefacto no entrena ningun modelo. La innovacion tecnica relevante es la unificacion de una sola fuente de descripcion para cuatro toolchains distintos y la posibilidad de cambiar entre las tres morfologias de pie cambiando unicamente el nombre del modelo.

## Capacidades

- Definicion completa de la cinematica y la dinamica del bipedo TRON 1 en tres morfologias de pie: puntual (6 DoF actuados), planta con tobillo (8 DoF) y rueda (8 DoF).
- Carga directa en MuJoCo con `pip install mujoco` y el visor oficial, sin necesidad de ROS.
- Carga programatica desde Python mediante `mujoco.MjModel.from_xml_path`.
- Integracion con ROS 1 Noetic y ROS 2 Iron como paquete `robot_description`.
- Simulacion en Gazebo con transmisiones, IMU y `ros2_control` preconfigurados.
- Compatibilidad con los pipelines de entrenamiento RL de LimX (Isaac Lab e Isaac Gym).
- Inclusión de un cuadrupedo con ruedas (WL_P311D y WL_P311E) con 16 DoF actuados en formato URDF y SRDF.
- Demo interactiva en navegador (TRON 1 Teleop) que carga PF_TRON1A, SF_TRON1A y WF_TRON1A y los controla con las politicas de marcha oficiales.
- No incluye capacidades de generacion de texto, vision, tool calling ni razonamiento; no es un modelo de IA generativa.

## Casos de uso

- Simulacion de marcha en MuJoCo: cargar `pointfoot/WF_TRON1A/xml/robot.xml` en el visor y ejecutar `mj_step` para validar controladores de locomocion antes de probarlos en hardware, gracias a que el MJCF incluye inercias y geometria de colision.
- Entrenamiento por refuerzo en Isaac Lab o Isaac Gym: usar los mismos URDF y mallas que emplean los repositorios oficiales de RL de LimX para que la politica entrenada transfiera al robot fisico sin reajustes de modelo.
- Integracion en ROS 2 con `ros2_control`: compilar el paquete `robot_description` y activar `use_gazebo:=true` para obtener un lazo de control simulado con el plugin `gazebo_ros2_control` y el IMU de Gazebo.
- Visualizacion y depuracion en RViz: publicar el estado de articulaciones sobre el URDF aplanado para inspeccionar la cinematica del bipedo en las tres morfologias de pie.
- Docencia e investigacion en robotica bipeda: comparar el comportamiento de un pie puntual (6 DoF) frente a uno con tobillo (8 DoF) con la misma base de codigo, cambiando solo el nombre del modelo.
- Prototipado de algoritmos de equilibrio y planificacion de pasos: usar el modelo de 8 DoF con tobillo para estudiar el efecto del actuador adicional en la estabilidad, sin disponer del hardware.
- Desarrollo de interfaces de teleoperacion: la demo en Hugging Face Spaces sirve como referencia de carga de los modelos en el navegador y de conexion con las politicas de marcha oficiales.
- Simulacion de un cuadrupedo con ruedas: emplear WL_P311D o WL_P311E (16 DoF) en URDF y SRDF para planificacion de movimiento en ROS, teniendo en cuenta que no incluyen MJCF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Al tratarse de un repositorio de descripcion robotica, no aplican metricas de MMLU, HumanEval ni GSM8K.

## Requisitos de hardware

- No requiere GPU para cargar o visualizar los modelos; MuJoCo y el visor funcionan en CPU.
- Para la demo en navegador (TRON 1 Teleop) basta un navegador moderno con WebAssembly; la carga se realiza en el cliente.
- Para simulacion en Gazebo se recomienda una GPU de escritorio con soporte OpenGL, por ejemplo una GTX 1660 o superior, aunque no se especifica en la documentacion.
- Para entrenamiento RL con Isaac Lab o Isaac Gym se necesita una GPU NVIDIA compatible con CUDA; los requisitos concretos no se detallan en la informacion disponible.
- Opciones de despliegue: MuJoCo (`python -m mujoco.viewer`), ROS 1 Noetic, ROS 2 Iron, Gazebo, Isaac Lab e Isaac Gym.
- Latencia y throughput: no disponibles; dependen del hardware y del simulador empleado.
- Espacio en disco: 0,2 GB para el repositorio completo.

## Comparativa con modelos similares

| Repositorio | Tipo | DoF actuados | Formatos | Licencia | Simuladores |
|---|---|---|---|---|---|
| limxdynamics/tron1-robot-description | Bipedo TRON 1 y cuadrupedo P311 | 6, 8 y 16 | URDF, Xacro, MJCF, SRDF | Apache 2.0 | MuJoCo, Gazebo, ROS 1/2, Isaac |
| unitree_ros (Unitree Robotics) | Descripciones de cuadrupedos y humanoides | Variable segun robot | URDF, Xacro | BSD-3 (segun repositorio) | Gazebo, ROS |
| mujoco_menagerie (Google DeepMind) | Coleccion de modelos MJCF | Variable segun robot | MJCF | Apache 2.0 (mayoria) | MuJoCo |

La comparacion con `unitree_ros` y `mujoco_menagerie` se ofrece como referencia de categoria; los datos concretos de esos repositorios no forman parte de la informacion proporcionada y deben verificarse en sus fuentes originales.

## Limitaciones y advertencias

- No es un modelo de IA: no genera texto, no razona y no admite prompts; cualquier uso en ese sentido es un error de categoria.
- El cuadrupedo WL_P311D y WL_P311E solo incluye URDF y SRDF; no dispone de `xml/robot.xml` y no puede cargarse en MuJoCo sin conversion previa.
- La malla de la camara Intel RealSense D435 esta en `meshes_camera` y solo se referencia desde un bloque comentado en los modelos TRON1A y TRON1B; hay que descomentar y ajustar la ruta para usarla.
- Los modelos estan pensados para el hardware TRON 1 de LimX Dynamics; su uso con otro robot requiere verificar inercias, limites articulares y geometria de colision.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de la marca y del hardware asociado con LimX Dynamics.
- La documentacion esta en ingles y chino; no hay traduccion oficial al castellano.
- El repositorio se actualiza con frecuencia (ultima actualizacion 2026-11-19); fijar una version concreta en produccion para evitar cambios inesperados en la descripcion.
- No se especifican tolerancias de calibracion ni diferencias entre unidades fisicas; para sim-to-real es recomendable validar los parametros inerciales contra el robot real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/limxdynamics/tron1-robot-description
- Repositorio espejo en GitHub: https://github.com/limxdynamics/tron1-robot-description
- Demo interactiva TRON 1 Teleop: https://huggingface.co/spaces/limxdynamics/tron1-teleop
- Guia de inicio rapido TRON 1: https://github.com/limxdynamics/limxdynamics/blob/main/doc/quickstart.md#tron1
- Entrenamiento RL con Isaac Lab: https://github.com/limxdynamics/tron1-rl-isaaclab
- Entrenamiento RL con Isaac Gym: https://github.com/limxdynamics/tron1-rl-isaacgym
- Contacto para colaboraciones: opensource@limxdynamics.com
- Referencias arXiv citadas en las etiquetas del repositorio (identificadores 2609.18930, 2506.11470, 2601.08485, 2603.27317, 2610.20241, 2608.30935, 2503.05146, 2606.19233, 2508.00939, 2509.02986, 2509.09106, 2504.05629, 2505.20857, 2509.26222, 2411.11004); los titulos y contenidos no estan disponibles en la informacion proporcionada.

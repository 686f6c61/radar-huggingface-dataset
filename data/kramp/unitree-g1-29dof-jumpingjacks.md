# kramp/unitree-g1-29dof-jumpingjacks

## Resumen

`kramp/unitree-g1-29dof-jumpingjacks` es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot humanoide Unitree G1 de 29 grados de libertad. El modelo ejecuta la tarea `Unitree-G1-JumpingJacks`, es decir, reproduce una secuencia de saltos de tijera (jumping jacks) siguiendo una trayectoria de movimiento de referencia almacenada en `params/motion.npz`. Ha sido entrenado con el framework mjlab (Mujoco Lab) a través del repositorio `unitree_rl_mjlab` de Unitree Robotics, empleando PPO con la implementación RSL-RL.

El artefacto principal es una política exportada a ONNX que se ejecuta a 50 Hz y que recibe un vector de observación de 154 flotantes (comando de movimiento, orientación del ancla, velocidad angular de la base, posiciones y velocidades articulares relativas y última acción) para producir 29 acciones de posición articular. La política está pensada para desplegarse en el controlador C++ de Unitree, que carga conjuntamente el ONNX y el fichero `params/deploy.yaml` con ganancias PD, pose por defecto y layout de observaciones.

Su relevancia es acotada pero específica: es un ejemplo reproducible de pipeline completo de RL para robótica humanoide (entrenamiento en simulación, exportación a ONNX, configuración de despliegue y controlador C++), publicado bajo licencia Apache 2.0. No es un modelo de lenguaje ni de visión: no procesa texto ni imágenes, y su ámbito es exclusivamente el control motor del G1.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política neuronal de control motor entrenada con PPO (RSL-RL) en mjlab; exportada a ONNX |
| Parámetros totales | No disponible (no se publica el número de parámetros de la red) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; ventana de observación de 154 flotantes por paso |
| Tipos de cuantización | No disponible; el artefacto distribuido es ONNX en precisión nativa |
| Idiomas soportados | No aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`exported/policy.onnx`) más YAML de despliegue (`params/deploy.yaml`) y NPZ de movimiento (`params/motion.npz`) |

## Arquitectura y entrenamiento

La política se entrena con PPO (Proximal Policy Optimization) mediante RSL-RL dentro de mjlab, un entorno de simulación basado en MuJoCo para aprendizaje por refuerzo en robótica. La tarea `Unitree-G1-JumpingJacks` es de tipo mimic: el agente debe seguir una trayectoria de referencia pregrabada en `params/motion.npz`, y el controlador reproduce esa referencia junto con la política, por lo que ambos ficheros deben mantenerse juntos. El repositorio incluye los ficheros completos de configuración del entorno (`params/env.yaml`) y del agente (`params/agent.yaml`), lo que permite reproducir el entrenamiento.

La interfaz de inferencia está definida en los `metadata_props` del ONNX: nombres de articulaciones, ganancias PD, pose por defecto y layout de observaciones. La observación de 154 flotantes se compone de `motion_command` (58), `motion_anchor_ori_b` (6), `base_ang_vel` (3), `joint_pos_rel` (29), `joint_vel_rel` (29) y `last_action` (29). La salida son 29 acciones de posición articular transformadas como `offset + scale * action`, con `offset` y `scale` por articulación definidos en `params/deploy.yaml`. La frecuencia de ejecución es de 50 Hz. No se especifican en la información disponible el número de tokens, la composición del dataset ni detalles de la red más allá del algoritmo de entrenamiento.

## Capacidades

- Control motor de un robot humanoide Unitree G1 de 29 grados de libertad.
- Seguimiento de una trayectoria de movimiento de referencia (mimic) para la tarea de jumping jacks.
- Ejecución a 50 Hz con observaciones de 154 flotantes y salidas de 29 posiciones articulares.
- Exportación a ONNX con metadatos embebidos (nombres de articulaciones, ganancias PD, pose por defecto, layout de observaciones).
- Integración con el controlador C++ de Unitree (`g1_ctrl`) y con el simulador `unitree_mujoco`.
- Sin capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Validación en simulación de políticas de RL para humanoides: el modelo se carga en `unitree_mujoco` y en el controlador `g1_ctrl` con `--network=lo` para comprobar el seguimiento de la trayectoria antes de tocar hardware real.
- Despliegue en el robot Unitree G1 físico: el controlador C++ carga el ONNX y `params/deploy.yaml` y ejecuta la política a 50 Hz sobre la interfaz Ethernet del robot.
- Reproducción de experimentos de RL en robótica: los ficheros `params/env.yaml` y `params/agent.yaml` permiten reentrenar o ajustar la tarea `Unitree-G1-JumpingJacks` en mjlab con PPO y RSL-RL.
- Referencia para pipelines de exportación ONNX en robótica: los `metadata_props` del ONNX muestran cómo embeber ganancias PD, pose por defecto y layout de observaciones para que el controlador C++ los consuma sin configuración manual.
- Integración en cadenas de control con seguimiento de movimiento: el par `policy.onnx` + `params/motion.npz` sirve como ejemplo de cómo acoplar una política de mimic con una referencia pregrabada.
- Base para tareas de locomoción y gestos en el G1: la misma infraestructura (`unitree_rl_mjlab` + `unitree_mujoco`) permite sustituir la tarea y reutilizar el flujo de despliegue.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el artefacto es un ONNX de política de control motor, sin tamaño de pesos publicado (el repositorio ocupa 0.0 GB según la información de Hugging Face).
- GPU recomendadas: no disponible; la inferencia a 50 Hz de una política de control motor de este tipo suele ejecutarse en CPU, pero no se especifica en la información proporcionada.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: controlador C++ de Unitree (`g1_ctrl`, requiere `unitree_sdk2`), simulador `unitree_mujoco`, y el repositorio `unitree_rl_mjlab` para entrenamiento y exportación.
- Latencia y throughput estimados: no disponible; la política se ejecuta a 50 Hz según la model card.

## Comparativa con modelos similares

No disponible. No se han encontrado en la información proporcionada modelos comparables de la misma categoría (políticas de RL para el Unitree G1 en tareas de mimic).

## Limitaciones y advertencias

- El modelo está acoplado a `params/motion.npz`: la política sigue esa trayectoria de referencia concreta y el controlador la reproduce, por lo que ambos ficheros deben mantenerse juntos.
- Ámbito muy restringido: solo cubre la tarea `Unitree-G1-JumpingJacks` en el Unitree G1 de 29 DoF; no es transferible sin reentrenamiento a otras tareas, robots o morfologías.
- Sin capacidades lingüísticas ni de visión: no procesa texto ni imágenes.
- El despliegue requiere probar primero en simulación (`unitree_mujoco`) antes de ejecutar en el robot real; no se documentan garantías de seguridad para hardware físico.
- La licencia Apache 2.0 permite uso comercial, pero no se documentan sesgos, riesgos de alucinación ni limitaciones de contexto aplicables a un modelo de control motor.
- No se publican métricas de rendimiento (recompensa, tasa de éxito, error de seguimiento) en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/kramp/unitree-g1-29dof-jumpingjacks
- mjlab: https://github.com/mujocolab/mjlab
- unitree_rl_mjlab: https://github.com/unitreerobotics/unitree_rl_mjlab
- unitree_mujoco: https://github.com/unitreerobotics/unitree_mujoco

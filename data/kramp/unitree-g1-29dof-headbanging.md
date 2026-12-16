# kramp/unitree-g1-29dof-headbanging

## Resumen

`unitree-g1-29dof-headbanging` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO con RSL-RL) para el robot humanoide Unitree G1 de 29 grados de libertad, especializada en la tarea `Unitree-G1-HeadBanging`. El modelo ha sido desarrollado por el usuario `kramp` utilizando el framework de simulación mjlab a través del repositorio `unitree_rl_mjlab`, y se distribuye como un grafo ONNX ejecutable a 50 Hz junto con los archivos de configuración y la trayectoria de referencia necesarios para su despliegue.

No se trata de un modelo de lenguaje ni de un modelo fundacional: es una política de imitación motora que reproduce una secuencia de movimiento de referencia almacenada en `params/motion.npz`. Su relevancia radica en que demuestra el flujo completo de entrenamiento y despliegue de políticas RL para humanoides en simulación y en hardware real, con los metadatos de articulaciones, ganancias PD y layout de observaciones embebidos directamente en el ONNX.

El repositorio tiene un tamaño de 0,0 GB, 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto de investigación reciente y de nicho, no un modelo ampliamente adoptado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (MLP, detalles de capas no disponibles) entrenada con PPO / RSL-RL |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada fija de 154 flotantes por paso) |
| Tipos de cuantizacion | no disponible (exportación en ONNX, precisión no especificada) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`exported/policy.onnx`), más YAML de configuración y NPZ de trayectoria |

## Arquitectura y entrenamiento

La política se entrena con PPO (Proximal Policy Optimization) mediante la implementación RSL-RL integrada en mjlab, el framework de simulación basado en MuJoCo desarrollado por mujocolab. El entorno de entrenamiento completo y los hiperparámetros de PPO se conservan en `params/env.yaml` y `params/agent.yaml`, lo que permite reproducir el entrenamiento. La tarea `Unitree-G1-HeadBanging` es una tarea de imitación de movimiento (mimic) en la que el agente debe seguir una trayectoria de referencia almacenada en `params/motion.npz`.

La política opera a 50 Hz y recibe un vector de observación de 154 flotantes compuesto por: `motion_command` (58 valores), `motion_anchor_ori_b` (6 valores), `base_ang_vel` (3 valores), `joint_pos_rel` (29 valores), `joint_vel_rel` (29 valores) y `last_action` (29 valores). La salida son 29 acciones de posición articular, transformadas a objetivos reales mediante `offset + scale * action` con valores por articulación definidos en `params/deploy.yaml`. Los metadatos del ONNX (`metadata_props`) incluyen nombres de articulaciones, ganancias PD, pose por defecto y layout de observaciones, lo que facilita el despliegue en el controlador C++ de Unitree.

## Capacidades

- Control motor de imitación: reproduce la trayectoria de referencia de headbanging sobre el Unitree G1 de 29 DoF.
- Inferencia en tiempo real a 50 Hz sobre el grafo ONNX exportado.
- Observaciones propioceptivas: velocidad angular de la base, posiciones y velocidades articulares relativas, orientación del ancla de movimiento y acción previa.
- Salida de 29 acciones de posición articular con escalado y offset por articulación.
- Integración con el controlador C++ de Unitree (`g1_ctrl`) mediante `params/deploy.yaml`.
- Despliegue en simulación con `unitree_mujoco` antes de la transferencia al robot real.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües.

## Casos de uso

- Validación de pipelines de RL para humanoides: sirve como ejemplo reproducible de entrenamiento PPO con mjlab y exportación a ONNX, útil para equipos que quieran replicar el flujo con otras tareas.
- Investigación en imitación de movimiento: la política y su trayectoria `motion.npz` permiten estudiar el seguimiento de referencias en un humanoide de 29 DoF en simulación.
- Pruebas de despliegue sim-to-real: el flujo documentado (unitree_mujoco → `g1_ctrl --network`) permite validar la transferencia de políticas antes de ejecutarlas en hardware.
- Benchmarking de controladores: al estar los metadatos de PD gains y layout de observaciones embebidos en el ONNX, se puede comparar el rendimiento de esta política frente a otras en el mismo robot.
- Demostraciones y divulgación robótica: la tarea de headbanging es visualmente reconocible y adecuada para vídeos de demostración del Unitree G1.
- Base para fine-tuning o transferencia: el entorno y los hiperparámetros completos permiten reentrenar o adaptar la política a tareas de imitación similares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El modelo es una política ONNX de tamaño muy reducido (el repositorio completo ocupa 0,0 GB), por lo que la inferencia no requiere GPU dedicada.
- La inferencia a 50 Hz puede ejecutarse en CPU en el propio controlador del robot o en un PC de desarrollo.
- GPU recomendadas: no aplica para inferencia; para reentrenar con mjlab se recomienda una GPU con soporte CUDA (modelo concreto no disponible).
- Cabe en cualquier GPU consumer y en CPU; no hay requisitos de VRAM relevantes.
- Opciones de despliegue: runtime ONNX (ONNX Runtime), controlador C++ de Unitree (`g1_ctrl`) y simulación con `unitree_mujoco`.
- Latencia y throughput: la política está diseñada para ejecutarse a 50 Hz (20 ms por paso); no se han publicado mediciones de latencia real.

## Comparativa con modelos similares

| Modelo | Tipo | Robot | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| unitree-g1-29dof-headbanging | Política RL (ONNX) | Unitree G1 29 DoF | 154 flotantes por paso, 50 Hz | Apache 2.0 | Hugging Face |
| Políticas de `unitree_rl_mjlab` | Políticas RL | Unitree G1 | Depende de la tarea | Según repositorio | GitHub |
| Políticas de `unitree_rl_gym` | Políticas RL | Unitree G1 / Go2 | Depende de la tarea | Según repositorio | GitHub |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- La política está especializada en una única tarea (`Unitree-G1-HeadBanging`) y no generaliza a otras tareas sin reentrenamiento.
- Requiere que `params/motion.npz` y `exported/policy.onnx` se mantengan juntos; el controlador reproduce la trayectoria de referencia y sin ella la política no funciona correctamente.
- Está diseñada específicamente para el Unitree G1 de 29 DoF; no es portable a otros robots sin adaptar observaciones, acciones y ganancias PD.
- Debe probarse en simulación con `unitree_mujoco` antes de ejecutarse en el robot real; no se documentan garantías de seguridad para despliegue físico.
- No se han publicado métricas de rendimiento, tasas de éxito ni comparativas, lo que dificulta evaluar su calidad frente a alternativas.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; el autor no ofrece soporte ni mantenimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, visión, audio ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/kramp/unitree-g1-29dof-headbanging
- mjlab: https://github.com/mujocolab/mjlab
- unitree_rl_mjlab: https://github.com/unitreerobotics/unitree_rl_mjlab
- unitree_mujoco: https://github.com/unitreerobotics/unitree_mujoco

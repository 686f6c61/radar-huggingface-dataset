# kramp/unitree-g1-29dof-headbanging

## Resumen

`kramp/unitree-g1-29dof-headbanging` es una política de control robótico para el robot humanoide Unitree G1 de 29 grados de libertad, especializada en la tarea `Unitree-G1-HeadBanging`. No es un modelo de lenguaje: es una política entrenada mediante aprendizaje por refuerzo (PPO con RSL-RL) en el simulador mjlab, a través del framework `unitree_rl_mjlab`, que sigue una trayectoria de movimiento de referencia almacenada en `params/motion.npz`.

El modelo se distribuye como un grafo ONNX (`exported/policy.onnx`) que se ejecuta a 50 Hz y recibe un vector de observación de 154 flotantes (comando de movimiento, orientación del ancla, velocidad angular de la base, posiciones y velocidades articulares relativas y última acción), devolviendo 29 acciones de posición articular. Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de extremo a extremo de un pipeline de sim-to-real para el G1, incluyendo los metadatos de despliegue (ganancias PD, pose por defecto, layout de observaciones) embebidos en el propio ONNX.

El repositorio es muy pequeño (0,0 GB reportados), tiene 13 descargas y 0 likes, y se publicó en diciembre de 2026 bajo licencia Apache 2.0. No incluye información sobre idiomas ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de control entrenada con PPO (RSL-RL) en mjlab; exportada como grafo ONNX |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de control; ventana de observación de 154 flotantes) |
| Tipos de cuantizacion | No disponible (exportación ONNX; sin cuantizaciones publicadas) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`exported/policy.onnx`) más ficheros de configuración YAML y `motion.npz` |

## Arquitectura y entrenamiento

La política se entrenó con PPO usando RSL-RL dentro de mjlab, el framework de simulación de MuJoCo, a través del repositorio `unitree_rl_mjlab`. El objetivo es la tarea `Unitree-G1-HeadBanging`, en la que el robot debe reproducir una trayectoria de referencia almacenada en `params/motion.npz`. El controlador C++ de Unitree reproduce esa misma referencia, por lo que la política y el fichero de movimiento deben desplegarse siempre juntos.

La interfaz es explícita y verificable: la entrada `obs` tiene 154 flotantes en un orden fijo (`motion_command` 58, `motion_anchor_ori_b` 6, `base_ang_vel` 3, `joint_pos_rel` 29, `joint_vel_rel` 29, `last_action` 29) y la salida `actions` son 29 acciones de posición articular, transformadas como `offset + scale * action` con valores por articulación definidos en `params/deploy.yaml`. Los metadatos del ONNX (`metadata_props`) contienen nombres de articulaciones, ganancias PD, pose por defecto y layout de observaciones. La frecuencia de ejecución es de 50 Hz. No se detallan en la información disponible el número de tokens, la composición del dataset ni el uso de RLHF/DPO, que no aplican a este tipo de política.

## Capacidades

- Seguimiento de una trayectoria de movimiento de referencia (`params/motion.npz`) para la tarea `Unitree-G1-HeadBanging` en el robot Unitree G1 de 29 DoF.
- Control de posición articular a 50 Hz con 29 salidas escaladas y desplazadas por articulación.
- Ejecución en simulación mediante `unitree_mujoco` y despliegue en el robot real mediante el controlador C++ `g1_ctrl` de `unitree_rl_mjlab`.
- Autodescripción de la interfaz: el ONNX incluye metadatos con nombres de articulaciones, ganancias PD, pose por defecto y layout de observaciones.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades de agente ni soporte multilingüe.

## Casos de uso

- Validación en simulación antes de hardware real: cargar `policy.onnx` y `motion.npz` en `unitree_mujoco` para verificar que el G1 reproduce la trayectoria de headbanging sin caídas antes de tocar el robot físico.
- Demostración de sim-to-real en el G1: desplegar la política con `g1_ctrl --network <interfaz>` sobre el robot real tras superar la validación en simulación, usando `params/deploy.yaml` como configuración del controlador.
- Punto de partida para entrenar políticas propias: reutilizar `params/env.yaml` y `params/agent.yaml` como plantilla de entorno y ajustes PPO en `unitree_rl_mjlab` para otras tareas de imitación de movimiento.
- Integración en pipelines de investigación de RL robótico: comparar curvas de recompensa y comportamiento de esta política frente a otras entrenadas con el mismo framework y el mismo robot.
- Pruebas de reproducción de referencia de movimiento: usar el par política + `motion.npz` para estudiar cómo el controlador C++ sincroniza la reproducción de la trayectoria con las acciones de la política.
- Benchmark interno de controladores: medir latencia y estabilidad del bucle a 50 Hz en distintas máquinas y redes (loopback en simulación, Ethernet en el robot) para dimensionar el hardware de control.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política es un ONNX pequeño, por lo que la inferencia es viable en CPU.
- GPU recomendadas: no disponibles; al ser una política de control a 50 Hz, no requiere GPU dedicada.
- Cabe en cualquier GPU de consumo y en CPU; no se especifican modelos concretos.
- Opciones de despliegue: `unitree_mujoco` para simulación y el controlador C++ `g1_ctrl` de `unitree_rl_mjlab` (requiere `unitree_sdk2` y compilación con CMake) para el robot real.
- Latencia y throughput: no disponibles; la política se ejecuta a 50 Hz según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye políticas comparables del mismo robot o tarea.

## Limitaciones y advertencias

- La política está acoplada a `params/motion.npz`: si se despliega sin ese fichero o con otro distinto, el controlador no reproduce la trayectoria esperada.
- Está especializada en una única tarea (`Unitree-G1-HeadBanging`) y un único robot (Unitree G1 de 29 DoF); no es transferible sin reentrenamiento.
- No se han publicado métricas de rendimiento, tasas de éxito ni robustez ante perturbaciones.
- El repositorio tiene un uso muy bajo (13 descargas, 0 likes) y no hay evidencia de validación en robot real por parte de terceros.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre el uso en hardware físico; conviene revisar los términos de Unitree para el despliegue en el robot.
- La información disponible no detalla sesgos, riesgos de alucinación ni limitaciones de idioma porque no aplican a una política de control.

## Enlaces

- Hugging Face: https://huggingface.co/kramp/unitree-g1-29dof-headbanging
- mjlab: https://github.com/mujocolab/mjlab
- unitree_rl_mjlab: https://github.com/unitreerobotics/unitree_rl_mjlab
- unitree_mujoco: https://github.com/unitreerobotics/unitree_mujoco

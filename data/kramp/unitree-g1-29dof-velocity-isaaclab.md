# kramp/unitree-g1-29dof-velocity-isaaclab

## Resumen

`unitree-g1-29dof-velocity-isaaclab` es una política de control por refuerzo (reinforcement learning) para el robot humanoide Unitree G1 en su configuración de 29 grados de libertad. No es un modelo de lenguaje: es una política neuronal entrenada para la tarea `Unitree-G1-29dof-Velocity`, es decir, generar comandos de posición articular que permitan al robot desplazarse siguiendo comandos de velocidad. La desarrolla el usuario kramp y se distribuye en formato ONNX con licencia Apache 2.0.

El entrenamiento se realizó con Isaac Lab a través del framework `unitree_rl_lab`, usando el algoritmo PPO implementado en RSL-RL. La política se ejecuta a 50 Hz y consume un vector de observación de 480 floats que combina historial de 5 pasos de velocidad angular de la base, gravedad proyectada, comandos de velocidad, posiciones y velocidades articulares relativas y la última acción. La salida son 29 acciones de posición articular escaladas y desplazadas según los parámetros PD definidos en `params/deploy.yaml`.

La relevancia de esta ficha es acotada: se trata de un artefacto de robótica de nicho, con 38 descargas y sin resultados de rendimiento publicados más allá de una comprobación sim2sim en MuJoCo. Es útil para quien quiera reproducir el pipeline de despliegue de Unitree o inspeccionar cómo se estructura una política exportada desde Isaac Lab, pero no aporta nada al ecosistema de modelos de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política (MLP de control por refuerzo, PPO/RSL-RL); topología exacta no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 5 pasos de historial a 50 Hz (100 ms) |
| Tipos de cuantizacion | no disponible (exportado en ONNX; cuantización no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`exported/policy.onnx`) |

## Arquitectura y entrenamiento

La política se entrenó con PPO mediante RSL-RL dentro de Isaac Lab, usando el repositorio `unitree_rl_lab` de Unitree Robotics. El entorno de entrenamiento completo y los hiperparámetros de PPO quedan recogidos en `params/env.yaml` y `params/agent.yaml`, aunque la model card no detalla el número de tokens, episodios ni composición del dataset de entrenamiento (en este caso, datos generados por simulación física). La red consume 480 entradas organizadas en seis bloques con historial de 5 pasos: `base_ang_vel` (3), `projected_gravity` (3), `velocity_commands` (3), `joint_pos_rel` (29), `joint_vel_rel` (29) y `last_action` (29).

La salida son 29 acciones de posición articular transformadas como `offset + scale * action`, con `offset` y `scale` por articulación definidos en `params/deploy.yaml`. El ONNX incluye en `metadata_props` los nombres de articulaciones, ganancias PD, pose por defecto y el layout de observaciones, lo que facilita el despliegue con el controlador C++ de Unitree. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal, propias de modelos de lenguaje y ajenas a este tipo de política.

## Capacidades

- Control de locomoción del humanoide Unitree G1 en configuración de 29 DoF siguiendo comandos de velocidad.
- Ejecución a 50 Hz con observaciones que incluyen historial de 5 pasos (100 ms de memoria).
- Exportación a ONNX con metadatos embebidos (nombres de articulaciones, ganancias PD, pose por defecto, layout de observaciones).
- Integración con el controlador C++ de Unitree (`g1_ctrl`) y con el simulador `unitree_mujoco`.
- Compatibilidad con el pipeline de entrenamiento `unitree_rl_lab` (PPO + RSL-RL).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo generativo de texto.

## Casos de uso

- Investigación en locomoción de humanoides: usar la política como línea base para comparar nuevos entrenamientos en Isaac Lab sobre la misma tarea `Unitree-G1-29dof-Velocity`.
- Validación sim2sim: reproducir el pipeline con `unitree_mujoco` (`g1/scene_29dof.xml`, paso de física de 2 ms) antes de transferir cualquier política al robot real.
- Despliegue en el Unitree G1 físico: cargar `exported/policy.onnx` y `params/deploy.yaml` en el controlador C++ de Unitree, arrancando `g1_ctrl` con la interfaz Ethernet correspondiente.
- Estudio del formato de exportación Isaac Lab → ONNX: inspeccionar `metadata_props` para entender cómo se serializan ganancias PD, pose por defecto y layout de observaciones en políticas de refuerzo.
- Docencia en robótica con refuerzo: ejemplo reproducible de extremo a extremo (entrenamiento, exportación, sim2sim y despliegue) con código y configuración abiertos.
- Integración en pipelines de evaluación automatizada: usar el ONNX como componente de un banco de pruebas de controladores para el G1 en simulación, midiendo estabilidad y seguimiento de comandos.

## Benchmarks y rendimiento

La model card reporta una única comprobación sim2sim en MuJoCo con comando constante de 0,5 m/s hacia delante: el robot se mantuvo en pie los 20 s completos, pero la velocidad media hacia delante fue de 0,00 m/s. Es decir, la política mantiene el equilibrio pero no sigue el comando de velocidad en esa prueba. No se han publicado resultados de benchmarks adicionales en la información disponible.

| Prueba | Entorno | Comando | Duración | Resultado |
|---|---|---|---|---|
| Sim2sim | MuJoCo (`g1/scene_29dof.xml`, paso 2 ms) | 0,5 m/s adelante | 20 s | Permanece en pie; velocidad media 0,00 m/s |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo es un ONNX de política de control y el repo ocupa 0,0 GB, por lo que la huella de memoria es mínima (no se detalla el número de parámetros).
- GPU recomendadas: no disponible. Para inferencia en tiempo real a 50 Hz, cualquier GPU consumer moderna o incluso CPU debería bastar, pero no se documenta.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del artefacto; sin confirmación del autor.
- Opciones de despliegue: controlador C++ de Unitree (`g1_ctrl`) con `unitree_sdk2`, simulación con `unitree_mujoco`, y ejecución del ONNX con cualquier runtime compatible (ONNX Runtime, etc.), no documentado explícitamente.
- Latencia y throughput: no disponibles; solo se especifica la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No se dispone de información sobre políticas comparables para el Unitree G1 en la documentación proporcionada, por lo que la comparativa se limita a lo siguiente:

| Modelo | Robot | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `kramp/unitree-g1-29dof-velocity-isaaclab` | Unitree G1 29 DoF | Velocity | ONNX | Apache 2.0 | Hugging Face |
| Políticas de referencia de `unitree_rl_lab` | Unitree G1 | Distintas tareas | no disponible | no disponible | Repositorio de Unitree |
| Otras políticas de la comunidad | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La propia comprobación sim2sim reporta velocidad media de 0,00 m/s con comando de 0,5 m/s: la política mantiene el equilibrio pero no demuestra seguimiento de comandos de velocidad en esa prueba.
- No hay resultados de despliegue en el robot físico documentados en la model card.
- No se documentan sesgos, alucinaciones ni limitaciones idiomáticas por no ser un modelo de lenguaje; los riesgos son de seguridad física en robótica (caídas, movimientos no deseados).
- La licencia Apache 2.0 permite uso comercial, pero el despliegue en hardware real exige validación adicional y cumplimiento de las normas de seguridad de Unitree.
- La topología de la red, el número de parámetros y los detalles completos de entrenamiento no están publicados; solo se ofrecen los YAML de entorno y agente.
- El repositorio tiene 38 descargas y 0 likes: comunidad mínima, sin validación independiente conocida.
- Los resultados de búsqueda web sobre "Kramp" corresponden a un distribuidor de repuestos agrícolas y no guardan relación con el autor del modelo; se descartan como fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kramp/unitree-g1-29dof-velocity-isaaclab
- Isaac Lab: https://github.com/isaac-sim/IsaacLab
- unitree_rl_lab: https://github.com/unitreerobotics/unitree_rl_lab
- unitree_mujoco: https://github.com/unitreerobotics/unitree_mujoco

# kramp/unitree-g1-29dof-jumpingjacks

## Resumen

`kramp/unitree-g1-29dof-jumpingjacks` es una política de control robótico entrenada mediante aprendizaje por refuerzo (PPO con RSL-RL) para el robot humanoide Unitree G1 de 29 grados de libertad, especializada en la tarea `Unitree-G1-JumpingJacks`. El entrenamiento se ha realizado con el framework mjlab (basado en MuJoCo) a través de `unitree_rl_mjlab`, y el resultado se exporta como un grafo ONNX que se ejecuta a 50 Hz.

No es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador de movimiento (locomoción/mimic) que sigue una trayectoria de referencia almacenada en `params/motion.npz`. La política consume 154 flotantes de observación (comando de movimiento, orientación del ancla, velocidad angular de la base, posiciones y velocidades articulares relativas y última acción) y produce 29 acciones de posición articular.

Su relevancia es acotada pero específica: sirve como ejemplo reproducible de un pipeline completo de RL para humanoides (entrenamiento en simulación, exportación a ONNX con metadatos de despliegue, y controlador C++ para el robot real vía `unitree_sdk2`). El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de RL (PPO, RSL-RL) exportada a ONNX; no se especifica la topología interna de la red |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 154 flotantes por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportación ONNX en precisión nativa; no se documenta cuantización) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (`exported/policy.onnx`) acompañado de `params/motion.npz`, `params/deploy.yaml`, `params/env.yaml`, `params/agent.yaml` y `config.json` |

## Arquitectura y entrenamiento

La política se entrena con PPO usando RSL-RL dentro del framework mjlab (simulación física con MuJoCo) a través del repositorio `unitree_rl_mjlab`. La tarea es `Unitree-G1-JumpingJacks`, un problema de imitación de movimiento (mimic) en el que la política debe reproducir una trayectoria de referencia. El archivo `params/motion.npz` contiene esa referencia y el controlador la reproduce, por lo que política y archivo de movimiento deben desplegarse juntos.

La observación tiene 154 dimensiones con un layout fijo: `motion_command` (58), `motion_anchor_ori_b` (6), `base_ang_vel` (3), `joint_pos_rel` (29), `joint_vel_rel` (29) y `last_action` (29). La salida son 29 acciones de posición articular, cada una mapeada como `offset + scale * action` con `offset` y `scale` por articulación definidos en `params/deploy.yaml`. El ONNX incluye en `metadata_props` los nombres de articulaciones, ganancias PD, pose por defecto y layout de observación. La política se ejecuta a 50 Hz. No se documentan el número de tokens de entrenamiento (no aplica), la composición del dataset de movimientos ni detalles de la red (capas, activaciones, tamaño).

## Capacidades

- Control de locomoción y reproducción de movimiento (mimic) para el humanoide Unitree G1 de 29 DoF en la tarea `Unitree-G1-JumpingJacks`.
- Seguimiento de trayectoria de referencia a partir de `motion_command` y `motion_anchor_ori_b`.
- Generación de comandos de posición articular (29 salidas) compatibles con el controlador C++ de Unitree.
- Ejecución en tiempo real a 50 Hz mediante ONNX.
- Integración con `unitree_mujoco` para validación en simulación antes del despliegue en el robot físico.
- Metadatos de despliegue embebidos en el ONNX (nombres de articulaciones, ganancias PD, pose por defecto, layout de observación).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, capacidades multilingües ni modo de razonamiento extendido.

## Casos de uso

- Validación de pipeline de RL para humanoides: el repositorio sirve como plantilla reproducible para entrenar con mjlab/RSL-RL, exportar a ONNX y desplegar con `unitree_rl_mjlab`, útil para equipos que quieren replicar el flujo completo antes de entrenar tareas propias.
- Investigación en imitación de movimiento (mimic): la tarea `Unitree-G1-JumpingJacks` y `params/motion.npz` permiten estudiar cómo una política PPO sigue una referencia de movimiento concreta y cómo se comporta ante perturbaciones en simulación.
- Pruebas de controlador C++ de Unitree: `params/deploy.yaml` y los metadatos del ONNX permiten ejercitar `g1_ctrl` con `unitree_sdk2` en red local (`--network=lo`) antes de pasar a la interfaz Ethernet del robot.
- Benchmark de simulación a real: el flujo recomendado (probar en `unitree_mujoco` y luego en el robot) sirve para medir la brecha sim-to-real de una política concreta en un humanoide de 29 DoF.
- Educación y demostraciones de robótica: el vídeo `replay.mp4` y el repositorio permiten mostrar el ciclo completo entrenamiento-exportación-despliegue en un caso acotado y de licencia permisiva (Apache 2.0).
- Base para fine-tuning o currículos de tareas: al estar bajo Apache 2.0 y con `params/env.yaml` y `params/agent.yaml` incluidos, se puede reutilizar la configuración de entorno y PPO como punto de partida para otras tareas de mimic en el mismo robot.
- Integración en pipelines de evaluación de políticas ONNX: el formato ONNX con metadatos permite cargar la política en herramientas de inferencia estándar y comparar latencia o precisión frente a otras exportaciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es 0.0 GB y no se documenta el tamaño de la red, por lo que no se puede estimar con rigor.
- GPU recomendadas: no disponible; al ser una política de control a 50 Hz con observación de 154 flotantes, es plausible que se ejecute en CPU, pero no hay datos que lo confirmen.
- Cabe en GPU consumer: no disponible (sin datos de tamaño de red ni de latencia medida).
- Opciones de despliegue: ONNX Runtime para la política, `unitree_mujoco` para simulación, controlador C++ `g1_ctrl` de `unitree_rl_mjlab` con `unitree_sdk2` para el robot real; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput estimados: no disponible; la política está diseñada para ejecutarse a 50 Hz, pero no se reportan tiempos de inferencia medidos.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, existen otras políticas de RL para humanoides en el ecosistema Unitree (por ejemplo, las del repositorio `unitree_rl_mjlab`), pero no se han encontrado en la búsqueda datos de parámetros, contexto o rendimiento para establecer una comparativa numérica.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kramp/unitree-g1-29dof-jumpingjacks | no disponible | no aplica | no disponible | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan sesgos, pero al ser una política entrenada en simulación para una tarea concreta, su comportamiento fuera de la distribución de entrenamiento no está caracterizado.
- Riesgo de alucinación: no aplica en el sentido de modelos de lenguaje; el riesgo equivalente es que la política genere acciones fuera de rango o inestables ante observaciones anómalas, algo que no se cuantifica en la model card.
- Limitaciones de contexto o idioma: no aplica idioma; la política está ligada a una tarea (`Unitree-G1-JumpingJacks`) y a una referencia de movimiento concreta (`params/motion.npz`). No se documenta generalización a otras tareas ni a otros robots.
- Restricciones de licencia para uso comercial: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar también las licencias de las dependencias (`unitree_rl_mjlab`, `unitree_sdk2`, `mjlab`) antes de un despliegue comercial.
- Caveats para producción: la política y `params/motion.npz` deben permanecer juntos; el controlador C++ requiere `unitree_sdk2` y compilación con CMake; se recomienda validar en `unitree_mujoco` antes del robot real; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia pública de uso en producción; no se documentan el tamaño de la red, la precisión numérica del ONNX ni métricas de éxito de la tarea.
- La búsqueda web devuelve resultados de la empresa Kramp (repuestos agrícolas), sin relación con el autor del modelo; no se ha encontrado información adicional sobre `kramp` como desarrollador de robótica.

## Enlaces

- Hugging Face: https://huggingface.co/kramp/unitree-g1-29dof-jumpingjacks
- Repositorio de entrenamiento y despliegue: https://github.com/unitreerobotics/unitree_rl_mjlab
- Framework de simulación: https://github.com/mujocolab/mjlab
- Simulador Unitree MuJoCo: https://github.com/unitreerobotics/unitree_mujoco
- Vídeo de replay: https://huggingface.co/kramp/unitree-g1-29dof-jumpingjacks/resolve/main/replay.mp4

# alexhegit/microduck-sprint-stand

## Resumen

`alexhegit/microduck-sprint-stand` es una política de control para el robot caminante Microduck, publicada por el usuario alexhegit y entrenada con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo. Se trata de un modelo de reinforcement learning para robótica, no de un modelo de lenguaje: recibe 61 observaciones y produce 14 objetivos de posición articular a 50 Hz, lo que permite al robot mantenerse de pie, caminar a velocidades de entre 0 y 1 m/s y girar (steering).

El modelo se distribuye en formato ONNX y está etiquetado con la licencia Apache 2.0. Fue entrenado en una GPU AMD con ROCm, un detalle relevante para la comunidad que trabaja con hardware no NVIDIA. El checkpoint corresponde al paso 59000 (`sprint_stand/model_59000`) y fue presentado en el evento `sock-heist-6m` de la Microduck Arena, un espacio de Hugging Face gestionado por Pollen Robotics.

Su relevancia radica en que ofrece una política de locomoción lista para integrar en el robot Microduck, con una interfaz bien definida (observaciones y acciones a 50 Hz) y un formato de exportación (ONNX) que facilita el despliegue en entornos de inferencia ligeros.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (PPO) para control robótico; arquitectura de red no especificada |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La política se entrenó con PPO sobre MuJoCo mediante el repositorio `microduck_rl_unilab` (https://github.com/rocPAI-Forge/microduck_rl_unilab), en una GPU AMD con ROCm. El checkpoint publicado corresponde al paso 59000 del entrenamiento (`sprint_stand/model_59000`).

La interfaz del modelo está definida por 61 observaciones de entrada y 14 objetivos de posición articular (joint position targets) de salida, ejecutados a 50 Hz. La arquitectura interna de la red neuronal no se detalla en la model card. No se especifican el número de tokens, la composición del dataset ni el uso de técnicas adicionales como RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Locomoción bípeda del robot Microduck: mantenerse de pie (stand) y caminar (sprint).
- Control de velocidad de avance en el rango de 0 a 1 m/s.
- Giro y direccionamiento (steering) mediante comandos.
- Seguimiento de comandos de movimiento (command-following walk).
- Inferencia en tiempo real a 50 Hz con 61 observaciones y 14 acciones.
- Exportación en ONNX para despliegue ligero.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingües.

## Casos de uso

- Control de locomoción del robot Microduck en simulación: la política se integra en MuJoCo para hacer caminar al robot a velocidades de 0 a 1 m/s y evaluar su comportamiento antes de pasar a hardware real.
- Despliegue en el robot físico: el formato ONNX permite ejecutar la política a 50 Hz en el ordenador de a bordo del Microduck para controlar las 14 articulaciones en tiempo real.
- Participación en la Microduck Arena: la política está pensada para el evento `sock-heist-6m` del espacio de Pollen Robotics, donde compite con otros controladores de locomoción.
- Base para fine-tuning con PPO: al estar entrenada con `microduck_rl_unilab`, puede servir como punto de partida para entrenar variantes con comandos o tareas adicionales.
- Investigación en reinforcement learning para robótica: útil como referencia reproducible de un pipeline PPO + MuJoCo entrenado en ROCm.
- Evaluación comparativa de controladores: permite comparar el rendimiento de esta política frente a otros checkpoints de la misma familia en tareas de caminar y girar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control con 61 entradas y 14 salidas, el modelo es muy pequeño y cabe en cualquier GPU consumer, aunque el tamaño exacto no se especifica.
- GPU recomendadas: no disponibles; el entrenamiento se realizó en una GPU AMD con ROCm, pero no se indica el modelo concreto.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer moderna, dado el reducido tamaño de la interfaz, aunque no hay datos confirmados.
- Opciones de despliegue: ONNX Runtime (formato publicado); el resto de opciones no están especificadas.
- Latencia y throughput estimados: la política opera a 50 Hz (20 ms por paso), según la model card.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros controladores de locomoción comparables ni datos de rendimiento frente a alternativas.

## Limitaciones y advertencias

- La arquitectura interna de la red y el número de parámetros no están documentados.
- No se especifican los datos de entrenamiento ni el rango de condiciones (terrenos, perturbaciones) en que la política es robusta.
- El rendimiento se limita a comandos de velocidad de 0 a 1 m/s y giro; no se documentan capacidades fuera de ese rango.
- Al ser una política entrenada en simulación (MuJoCo), puede presentar brecha sim-to-real en el robot físico.
- No hay benchmarks publicados que respalden el rendimiento.
- La licencia Apache 2.0 permite uso comercial, pero no se detallan restricciones adicionales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-stand
- Microduck Arena (Pollen Robotics): https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Repositorio de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab

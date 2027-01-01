# alexhegit/microduck-sprint-head-upright

## Resumen

microduck-sprint-head-upright es una política de control (controller) para el robot caminante Microduck, publicada por el usuario alexhegit bajo licencia Apache 2.0. No es un modelo de lenguaje: es una red neuronal entrenada con PPO (Proximal Policy Optimization) en MuJoCo para generar una marcha alternativa rápida (sprint) manteniendo la cabeza erguida, con una velocidad de desplazamiento de aproximadamente 1,3 m/s. La política se distribuye en formato ONNX y consume 61 observaciones para producir 14 objetivos de posición articular a 50 Hz.

El modelo está pensado para participar en el evento `sprint-2m` de la Microduck Arena, un espacio de Hugging Face gestionado por Pollen Robotics. Su relevancia es acotada pero clara para la comunidad de robótica open source: demuestra un pipeline completo de entrenamiento RL (PPO sobre MuJoCo con la librería microduck_rl_unilab) ejecutado en una GPU AMD con ROCm, y ofrece un artefacto ONNX listo para inferencia en el robot.

El repositorio es un espejo (mirror) de una política mantenida en el repositorio `alexhegit/microduck-policies`, donde se publican las versiones nuevas. Este repositorio se conserva en línea únicamente para las entradas existentes de la Arena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control robótico (entrada 61 observaciones, salida 14 objetivos de posición articular); detalles de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`policy.onnx`) |

## Arquitectura y entrenamiento

La política es una red neuronal de control entrenada con PPO (Proximal Policy Optimization) sobre el simulador MuJoCo, mediante la librería `microduck_rl_unilab` de rocPAI-Forge. El entrenamiento se realizó en una GPU AMD con ROCm. La interfaz de la política está definida por 61 observaciones de entrada y 14 salidas que representan objetivos de posición articular, ejecutadas a una frecuencia de control de 50 Hz. El checkpoint indicado en la model card es `sprint_head_upright/model_14500`.

La tarea aprendida es una marcha alternativa rápida (alternating-gait sprint) con la cabeza mantenida erguida, alcanzando unos 1,3 m/s. La model card no detalla el número de capas, el tamaño de la red, el número de pasos de entrenamiento totales ni la composición del dataset de simulaciones; estos datos no están disponibles. El artefacto es un espejo de la versión mantenida `sprint-head-upright-xl330-unilab-v1` en `alexhegit/microduck-policies`, con el mismo SHA-256 que el `policy.onnx` de este repositorio.

## Capacidades

- Control de locomoción bípeda del robot Microduck mediante una política de marcha alternativa rápida.
- Mantenimiento de la orientación erguida de la cabeza durante el desplazamiento a velocidad de sprint (~1,3 m/s).
- Inferencia en tiempo real a 50 Hz con 61 observaciones de entrada y 14 objetivos de posición articular de salida.
- Ejecución en formato ONNX, portable entre runtimes compatibles con ONNX.
- Integración con el simulador MuJoCo y con el espacio Microduck Arena (evento `sprint-2m`).
- No dispone de capacidades de generación de texto, visión, tool calling, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Participación en el evento `sprint-2m` de la Microduck Arena: la política está diseñada específicamente para esta competición, con la métrica de recorrer 2 metros en el menor tiempo posible manteniendo la cabeza erguida.
- Evaluación comparativa de políticas de locomoción: sirve como baseline para comparar estrategias de marcha (velocidad, estabilidad, consumo) frente a otras políticas del repositorio `microduck-policies`.
- Investigación en RL para robótica: permite reproducir y estudiar el pipeline PPO + MuJoCo de `microduck_rl_unilab` y analizar el efecto del objetivo de mantener la cabeza erguida en la política de marcha.
- Despliegue en el robot físico Microduck: el artefacto ONNX puede embeberse en el stack de control del robot para ejecutar la marcha entrenada en simulación, sujeto a validación sim-to-real (no documentada en la model card).
- Validación de inferencia en GPU AMD/ROCm: al haberse entrenado en ROCm, es un caso de referencia para pipelines de RL en hardware AMD.
- Benchmark de formatos de exportación: el archivo `policy.onnx` permite medir latencia y throughput de las 61→14 salidas a 50 Hz en distintos runtimes ONNX (CPU, GPU, embebido).
- Congelación de versiones para reproducibilidad: al conservarse el espejo con el mismo SHA-256, se puede fijar la política exacta que participó en una entrada de la Arena.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica una velocidad de marcha aproximada de 1,3 m/s y el checkpoint `model_14500`; no hay datos comparativos de recompensa, estabilidad ni tasa de éxito en el evento `sprint-2m`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se indica el tamaño de la red; el repositorio ocupa 0,0 GB según la metadata, lo que sugiere un artefacto de tamaño reducido).
- GPU recomendadas: no disponible. El entrenamiento se realizó en una GPU AMD con ROCm, pero la model card no especifica el modelo concreto.
- Cabe en GPU de consumo: no disponible; al no conocerse el tamaño de la red no se puede confirmar. La inferencia a 50 Hz con 61 entradas y 14 salidas es compatible con CPUs y GPUs de gama baja en principio, pero no hay mediciones publicadas.
- Opciones de despliegue: runtime ONNX (ONNX Runtime u otros compatibles); el entorno de entrenamiento y simulación es MuJoCo con `microduck_rl_unilab`; despliegue en el robot Microduck.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de arquitectura para comparar con otras políticas del mismo repositorio o con políticas equivalentes fuera de la Microduck Arena.

| Modelo | Tipo | Entrada/Salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sprint-head-upright | Política RL (PPO, MuJoCo) | 61 obs / 14 articulaciones | 50 Hz | Apache 2.0 | ONNX en Hugging Face (espejo) |
| sprint-head-upright-xl330-unilab-v1 | Política RL (versión mantenida) | no disponible | no disponible | Apache 2.0 (según repositorio `microduck-policies`) | ONNX en `alexhegit/microduck-policies` |
| Otras políticas de la Microduck Arena | Políticas RL | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Repositorio espejo: la model card indica que la versión mantenida está en `alexhegit/microduck-policies` y que este repositorio solo se conserva para entradas existentes de la Arena; no deben esperarse actualizaciones aquí.
- Validación sim-to-real no documentada: la política se entrenó en MuJoCo; no hay información sobre su comportamiento en el robot físico.
- Arquitectura no documentada: se desconocen número de capas, parámetros y detalles de observaciones/salidas, lo que dificulta auditar el modelo.
- Alcance muy restringido: la política está especializada en una única tarea (sprint con cabeza erguida del Microduck); no generaliza a otros robots, tareas ni condiciones.
- Sin datos de rendimiento en competición: no hay evidencia publicada de su desempeño en el evento `sprint-2m`.
- Sesgos y alucinación: no aplican en el sentido de modelos de lenguaje; el riesgo relevante es el fallo de control (caída, inestabilidad) en condiciones fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar los términos del repositorio `microduck-policies` para la versión mantenida.
- Metadatos mínimos: sin descargas ni likes, y con tamaño de repositorio de 0,0 GB, no hay señales de adopción ni de mantenimiento activo en este espejo.

## Enlaces

- Hugging Face: https://huggingface.co/alexhegit/microduck-sprint-head-upright
- Repositorio de políticas mantenido: https://huggingface.co/alexhegit/microduck-policies/tree/main/policies/sprint-head-upright-xl330-unilab-v1
- ONNX de la versión mantenida: https://huggingface.co/alexhegit/microduck-policies/resolve/main/policies/sprint-head-upright-xl330-unilab-v1/sprint-head-upright-xl330-unilab-v1.onnx
- Microduck Arena: https://huggingface.co/spaces/pollen-robotics/microduck-arena
- Entorno de entrenamiento: https://github.com/rocPAI-Forge/microduck_rl_unilab

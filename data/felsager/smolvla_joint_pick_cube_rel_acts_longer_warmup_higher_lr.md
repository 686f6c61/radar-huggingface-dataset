# felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_higher_lr

## Resumen

`felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_higher_lr` es un política de visión-lenguaje-acción (VLA) basada en SmolVLA, un modelo compacto desarrollado por Hugging Face en el marco del proyecto LeRobot y presentado en el artículo arXiv:2506.01844. El modelo toma observaciones multimodales de un brazo robótico UR5e con mano `hand_e` (estado articular de 10 dimensiones y tres cámaras de 480x640) y produce vectores de acción de 10 dimensiones, permitiendo control robótico de picking guiado por instrucciones en lenguaje natural.

Se trata de un ajuste fino de `lerobot/smolvla_base` realizado por el usuario `felsager` sobre 1000 episodios y 239.640 fotogramas del conjunto de datos `felsager/vla_cubes_v4`, con tareas de recogida de cubos de cuatro colores (azul, amarillo, verde y rojo) a 30 FPS. Con 450.046.176 parámetros, el modelo está diseñado para ejecutarse en hardware de consumo, lo que lo hace relevante para prototipado rápido de políticas de imitación sin infraestructura de datacenter.

El nombre del repositorio indica una variante experimental con acciones relativas, un calentamiento más largo y una tasa de aprendizaje más alta que el ajuste base, orientada a mejorar la estabilidad del entrenamiento en tareas de manipulación conjunta.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), política de imitación sobre modelo base SmolVLA |
| Parámetros totales | 450.046.176 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de contexto textual; ventana definida por observaciones de cámara y estado) |
| Tipos de cuantización | No disponible (pesos en safetensors; no se documentan cuantizaciones GGUF/INT8/INT4) |
| Idiomas soportados | No disponibles (instrucciones en inglés: "pick up the blue cube.", etc.) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamaño del repo: 10,6 GB) |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura VLA compacta que combina un codificador visual (procesa las tres cámaras `top`, `wrist` y `empty_camera_0` a 480x640) con un módulo de lenguaje que recibe la instrucción textual ("pick up the blue cube.", etc.) y un cabezal de política que emite un vector de acción de 10 dimensiones a partir de un estado articular de 10 dimensiones. El modelo fue ajustado desde `lerobot/smolvla_base` mediante el marco LeRobot 0.6.2.

El entrenamiento se realizó con 80.000 pasos, batch size 128, optimizador AdamW, tasa de aprendizaje 0,005 y semilla 0. El conjunto de datos `felsager/vla_cubes_v4` contiene 1000 episodios (239.640 fotogramas a 30 FPS) de tareas de recogida de cubos de cuatro colores. El sufijo del nombre (`rel_acts_longer_warmup_higher_lr`) sugiere acciones relativas, un calentamiento más prolongado y una tasa de aprendizaje superior a la configuración estándar, aunque la model card no detalla estos cambios ni documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal. No se especifican datos de RLHF o DPO.

## Capacidades

- Generación de acciones robóticas de 10 dimensiones condicionadas por observaciones visuales y estado articular.
- Control guiado por lenguaje natural en inglés (cuatro instrucciones de picking de cubos por color).
- Procesamiento de múltiples cámaras simultáneas (tres vistas de 480x640).
- Política de imitación entrenada en LeRobot, compatible con el pipeline `lerobot-rollout` y `lerobot-train`.
- Ejecución en hardware de consumo según sus autores (modelo de 450M parámetros).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni otros idiomas distintos del inglés.

## Casos de uso

- **Recogida de cubos de colores en laboratorio**: la política está entrenada para las tareas "pick up the blue/yellow/green/red cube.", por lo que puede desplegarse directamente sobre un UR5e con mano `hand_e` para validar el pipeline de imitación.
- **Prototipado de políticas VLA**: servir como punto de partida para experimentar con ajuste fino sobre datasets propios mediante `lerobot-train`, empleando el cambio de hiperparámetros del sufijo (`longer_warmup_higher_lr`) como referencia.
- **Evaluación de datos de teleoperación**: integrar la política en `lerobot-rollout` con `--strategy.type=base` para ejecutar trayectorias sin grabación y comparar el comportamiento frente a los episodios del dataset `vla_cubes_v4`.
- **Benchmark de manipulación con instrucciones condicionadas**: usar las cuatro tareas de color como prueba controlada de seguimiento de consigna en entornos de investigación con cubos.
- **Despliegue en robot de bajo coste**: por su tamaño de 450M parámetros, puede ejecutarse en una GPU de consumo junto a las cámaras OpenCV, habilitando demostraciones in situ.
- **Análisis de estabilidad del entrenamiento**: comparar esta variante con `lerobot/smolvla_base` para estudiar el efecto de una tasa de aprendizaje de 0,005 y un calentamiento más largo en el éxito de la política.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma explícita; con 450.046.176 parámetros y pesos safetensors de 10,6 GB en el repo, la inferencia en precisión completa requiere varias unidades de GB de VRAM, aunque la model card lo describe como desplegable en hardware de consumo.
- **GPU recomendadas**: no documentadas por el autor. Dado su tamaño, cabría esperar GPUs de consumo de gama alta (por ejemplo RTX 3090/4090) y, para entrenamiento a batch 128, A100/H100; estos datos no están confirmados en la información proporcionada.
- **Compatibilidad con consumer GPU**: los autores del método SmolVLA indican que es desplegable en hardware de consumo, sin especificar modelos concretos.
- **Opciones de despliegue**: LeRobot (`lerobot-rollout`, `lerobot-train`); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de texto.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_higher_lr` | 450.046.176 | Política VLA (ajuste fino) | 1000 episodios, 80k pasos | Apache-2.0 | Hugging Face Hub |
| `lerobot/smolvla_base` | No disponible | Política VLA base | No disponible | No disponible | Hugging Face Hub |
| Otros VLA comparables (π0, RDT-1B, OpenVLA) | No disponible | VLA | No disponible | No disponible | No disponible |

Solo se dispone de datos verificables para el modelo base `lerobot/smolvla_base`, del que este repositorio es un ajuste fino; el resto de alternativas no aparecen en la información proporcionada.

## Limitaciones y advertencias

- No hay resultados de evaluación publicados, por lo que el rendimiento real de la política no está verificado.
- El entrenamiento cubre únicamente cuatro tareas de recogida de cubos por color y un robot concreto (`ur5e_hand_e`); su generalización a otros objetos, posiciones, iluminación o robots no está documentada.
- Las instrucciones y el vocabulario de tareas están en inglés y limitados a las cuatro consignas del dataset.
- La observación espera exactamente tres cámaras denominadas `top`, `wrist` y `empty_camera_0` con resolución 480x640; una configuración distinta de sensores invalidaría la inferencia.
- La model card no detalla sesgos, riesgos de alucinación ni comportamiento fuera de distribución.
- La licencia Apache-2.0 permite uso comercial, pero el usuario debe asumir la responsabilidad de seguridad en la ejecución física del robot.
- El nombre del repositorio indica hiperparámetros experimentales (acciones relativas, calentamiento largo, LR 0,005) que no están documentados en detalle; conviene revisar la configuración de entrenamiento antes de reproducir.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/felsager/smolvla_joint_pick_cube_rel_acts_longer_warmup_higher_lr)
- [Modelo base lerobot/smolvla_base](https://huggingface.co/lerobot/smolvla_base)
- [Dataset felsager/vla_cubes_v4](https://huggingface.co/datasets/felsager/vla_cubes_v4)
- [Artículo SmolVLA (arXiv:2506.01844)](https://huggingface.co/papers/2506.01844)
- [Repositorio LeRobot](https://github.com/huggingface/lerobot)
- [Guía de SmolVLA en LeRobot](https://huggingface.co/docs/lerobot/main/en/smolvla)
- [Documentación de LeRobot](https://huggingface.co/docs/lerobot/index)
- [Visualizador del dataset](https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/vla_cubes_v4)
- [Documentación de inferencia (rollout)](https://huggingface.co/docs/lerobot/main/en/inference)

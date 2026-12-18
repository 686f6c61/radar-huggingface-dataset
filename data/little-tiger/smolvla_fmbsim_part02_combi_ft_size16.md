# little-tiger/smolvla_fmbsim_part02_combi_ft_size16

## Resumen

`little-tiger/smolvla_fmbsim_part02_combi_ft_size16` es un policy de robótica de tipo vision-language-action (VLA) obtenido por fine-tuning de `lerobot/smolvla_base`, el modelo compacto de SmolVLA publicado por Hugging Face en el marco del proyecto LeRobot. El modelo toma observaciones multimodales (estado del robot y tres cámaras) y produce una acción continua de 6 dimensiones para el robot `so101_follower`, especializado en la tarea concreta "Grasp Part02 and insert it into Board01.".

El policy se ha entrenado sobre el dataset `little-tiger/fmbsim_part02_combi` (149 episodios, 131.433 frames a 30 FPS) durante 30.000 pasos con batch size 16 y optimizador AdamW. Con 450.046.176 parámetros, el modelo está pensado para ejecutarse en hardware de consumo, lo que lo hace relevante para quienes necesitan desplegar control robótico de imitación sin infraestructura de gran escala.

Al tratarse de un fine-tune de un policy base (no un modelo de lenguaje general), sus capacidades se limitan al control de una tarea específica de manipulación robótica y no a generación de texto, código o razonamiento general.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en SmolVLA, fine-tune de `lerobot/smolvla_base` |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

El modelo es un policy de tipo vision-language-action (VLA) derivado de SmolVLA, la propuesta de Hugging Face para robótica de imitación con coste computacional reducido y despliegue en hardware de consumo. La arquitectura consume observaciones estructuradas: el estado del robot (`observation.state`, vector de dimensión 6) y tres imágenes de cámara (`observation.images.camera1`, `camera2`, `camera3`, cada una de forma `(3, 256, 256)`), y produce una acción continua de dimensión 6 (`action`). El modelo está asociado al robot `so101_follower` con las cámaras `front`, `wrist`, `zed_left` y `zed_right` según la model card.

El fine-tuning se realizó sobre el dataset `little-tiger/fmbsim_part02_combi`, compuesto por 149 episodios y 131.433 frames a 30 FPS para la tarea "Grasp Part02 and insert it into Board01.". La configuración de entrenamiento registrada es: 30.000 pasos, batch size 16, optimizador AdamW, learning rate 0,0001, semilla 1000 y LeRobot 0.6.1. No se detalla en la información disponible el número de tokens de entrenamiento del modelo base ni si hubo etapas de RLHF o DPO.

## Capacidades

- Control robótico de manipulación mediante imitación: genera acciones continuas de 6 dimensiones a partir de estado y tres vistas de cámara.
- Percepción visual multimodal: procesa tres cámaras simultáneas a resolución 256x256.
- Ejecución de una tarea concreta de pick-and-place: "Grasp Part02 and insert it into Board01.".
- Integración con el ecosistema LeRobot para rollout y entrenamiento vía CLI (`lerobot-rollout`, `lerobot-train`).
- No dispone de generación de texto, código, matemáticas, tool calling ni capacidades de agente conversacional.
- No se ha documentado modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Automatización de inserción de piezas en placa: el policy puede ejecutar la tarea "Grasp Part02 and insert it into Board01." sobre un `so101_follower` en un entorno de laboratorio o célula de montaje, usando las tres cámaras como entrada visual.
- Investigación en aprendizaje por imitación: sirve como referencia reproducible de un fine-tune de SmolVLA con hiperparámetros y dataset públicos, útil para comparar metodologías de entrenamiento.
- Prototipado de robots de bajo coste: al ser un modelo de 450 millones de parámetros, es viable ejecutarlo en estaciones de trabajo con GPU de consumo para validar pipelines de control antes de escalar.
- Benchmark de políticas VLA: puede usarse como baseline en experimentos que evalúen variantes de SmolVLA, cambios de dataset o estrategias de aumento de datos.
- Demostración educativa de LeRobot: el repositorio incluye comandos de rollout y entrenamiento que permiten reproducir el flujo completo de grabación, entrenamiento y despliegue.
- Integración en pipelines de evaluación de manipulación: puede conectarse a un banco de pruebas con el robot `so101_follower` para medir tasas de éxito en la tarea entrenada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que todavía no se han proporcionado resultados de evaluación para este policy.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 millones de parámetros, una estimación razonable en precisión completa ronda los 2 GB de pesos, aunque la información proporcionada no confirma el requisito real.
- GPU recomendadas: no disponible; SmolVLA se describe como desplegable en hardware de consumo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: plausible según la descripción de SmolVLA, sin modelos concretos confirmados en la información disponible.
- Opciones de despliegue: LeRobot (`lerobot-rollout`) con `--policy.path=little-tiger/smolvla_fmbsim_part02_combi_ft_size16`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `little-tiger/smolvla_fmbsim_part02_combi_ft_size16` | 450.046.176 | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| `lerobot/smolvla_base` | no disponible | no disponible | no disponible | apache-2.0 (según repositorio base) | Hugging Face |
| Otros policies VLA de LeRobot | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La información disponible no permite una comparativa cuantitativa con alternativas; los datos de parámetros y benchmarks de los modelos comparables no están presentes en la búsqueda.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea ("Grasp Part02 and insert it into Board01.") y un único tipo de robot (`so101_follower`); no generaliza a otras tareas sin reentrenamiento.
- No se han publicado resultados de evaluación, por lo que no hay evidencia cuantitativa de tasa de éxito en el mundo real.
- El dataset de entrenamiento es pequeño (149 episodios), lo que puede limitar la robustez ante variaciones de posición, iluminación o distractores.
- No se dispone de información sobre sesgos, alucinaciones o comportamiento fuera de distribución; al ser un policy de control, el riesgo principal es la ejecución de acciones incorrectas en el robot.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y las dependencias de LeRobot deben verificarse por separado.
- El repositorio ocupa 38,3 GB, lo que implica requisitos de almacenamiento considerables para descarga y entrenamiento.
- No se especifican idiomas ni capacidades lingüísticas; no debe usarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/little-tiger/smolvla_fmbsim_part02_combi_ft_size16
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Dataset de entrenamiento: https://huggingface.co/datasets/little-tiger/fmbsim_part02_combi
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de SmolVLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=little-tiger/fmbsim_part02_combi

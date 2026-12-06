# ImemKK/your_repo_id

## Resumen
El modelo `ImemKK/your_repo_id` es un policy de robótica de tipo Vision-Language-Action (VLA) basado en π₀.₅ (Pi05), desarrollado por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face. Se trata de un fine-tune del checkpoint base `lerobot/pi05_base` sobre el dataset `LightwheelAI/leisaac-pick-orange`, especializado en la tarea concreta de coger una naranja y colocarla en un plato con un robot SO-101 follower.

El modelo resuelve el problema de la generalización en entornos abiertos para manipulación robótica: a partir de observaciones visuales (cámaras frontal y de muñeca a 480x640) y del estado de las articulaciones (vector de 6 dimensiones), predice acciones de 6 grados de libertad. Es relevante porque demuestra el flujo completo de fine-tuning de un VLA de última generación con datos de teleoperación relativamente escasos (60 episodios, 36.293 frames a 30 FPS).

Con 4.143.404.816 parámetros (~4,1 mil millones) y un repositorio de 18,3 GB en formato safetensors, el modelo se distribuye bajo licencia Gemma y está pensado para ejecutarse mediante el stack LeRobot sobre hardware robótico real o simulado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05) |
| Parametros totales | 4.143.404.816 (~4,1 B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo orientado a acciones robóticas) |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Libreria | lerobot |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | so101_follower |
| Camaras | front, wrist (3, 480, 640) |
| Entrada de estado | observation.state (6,) |
| Salida de accion | action (6,) |
| Dataset de entrenamiento | LightwheelAI/leisaac-pick-orange |
| Episodios de entrenamiento | 60 |
| Frames de entrenamiento | 36.293 a 30 FPS |
| Pasos de entrenamiento | 15.000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 1e-4 |
| Seed | 1000 |
| Version de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento
π₀.₅ es un modelo Vision-Language-Action que evoluciona π₀ de Physical Intelligence con el objetivo de generalizar a entornos y situaciones completamente nuevos no vistos durante el entrenamiento. La implementación disponible en LeRobot está adaptada del repositorio open source OpenPI de Physical Intelligence. El modelo consume observaciones multimodales (dos flujos de imagen a 480x640 y un vector de estado de 6 dimensiones) y emite un vector de acción de 6 dimensiones, lo que corresponde a un control de extremo a extremo de un brazo robótico SO-101.

El entrenamiento de este fine-tune concreto se realizó sobre el dataset `LightwheelAI/leisaac-pick-orange`, compuesto por 60 episodios y 36.293 frames grabados a 30 FPS para la tarea "Grab orange and place into plate". Se ejecutaron 15.000 pasos con batch size 32, optimizador AdamW y learning rate 1e-4, partiendo del checkpoint `lerobot/pi05_base`. No se especifica en la información disponible si hubo fases de RLHF, DPO ni detalles sobre la composición completa del dataset de preentrenamiento del modelo base.

## Capacidades
- Generación de acciones robóticas de 6 grados de libertad a partir de observaciones visuales y de estado articular.
- Percepción visual multimodal mediante dos cámaras (frontal y de muñeca) a resolución 480x640.
- Ejecución de tareas de manipulación pick-and-place en entornos abiertos, con el objetivo declarado de generalizar a situaciones no vistas.
- Control de extremo a extremo de un robot SO-101 follower mediante el stack LeRobot.
- Integración con el flujo de entrenamiento e inferencia de LeRobot (`lerobot-train`, `lerobot-rollout`).
- Capacidad de fine-tuning adicional a partir del mismo modelo base para nuevas tareas o datasets.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento textual, matemáticas ni multilingüismo en la información disponible.

## Casos de uso
- Manipulación pick-and-place en laboratorio: el modelo ejecuta la tarea "Grab orange and place into plate" sobre un SO-101 follower, sirviendo como referencia reproducible para validar el pipeline de LeRobot con un VLA de 4,1 B de parámetros.
- Investigación en generalización visual: al estar entrenado con solo 60 episodios, permite estudiar cómo un VLA preentrenado generaliza a cambios de posición de objetos, iluminación o distractores en el entorno.
- Prototipado rápido de políticas robóticas: el flujo `lerobot-train` con `--policy.path=lerobot/pi05_base` permite reutilizar este fine-tune como punto de partida para nuevas tareas con datasets pequeños.
- Benchmark de referencia para comparativas de VLA: sirve como baseline cuantificable (mismos pasos, batch y LR documentados) frente a otros fine-tunes sobre el mismo modelo base.
- Docencia y formación en robótica de imitación: el modelo y su dataset asociado (36.293 frames, 30 FPS) constituyen un ejemplo completo de aprendizaje por imitación de extremo a extremo.
- Validación de hardware SO-101: permite verificar la calibración de cámaras y articulaciones ejecutando una política entrenada y observando el comportamiento en el robot real.
- Despliegue en simulación o gemelo digital: la política puede ejecutarse en entornos simulados compatibles con LeRobot antes de transferirla al robot físico.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que la tabla de éxito por tarea está pendiente de rellenar.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4,1 B de parámetros en safetensors (18,3 GB en el repositorio), se requiere al menos una GPU con memoria suficiente para cargar los pesos; en fp16 serían aproximadamente 8,3 GB solo de pesos, sin contar activaciones ni buffers de imagen.
- GPU recomendadas: no disponibles explícitamente. El comando de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; por el tamaño de pesos, cabría en GPUs de 16 GB o más en precisión reducida, aunque no se documenta el soporte de cuantización.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al tratarse de un modelo de robótica y no de texto.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ImemKK/your_repo_id (este) | ~4,1 B | no disponible | VLA pick-and-place SO-101 | gemma | Hugging Face, LeRobot |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA base π₀.₅ | no disponible en la informacion | Hugging Face, LeRobot |
| π₀ (Pi0) original | no disponible en la informacion | no disponible | VLA generalista | no disponible en la informacion | OpenPI (Physical Intelligence) |

La comparación con alternativas de la misma categoría queda limitada a los modelos referenciados en la información disponible. No se dispone de datos de rendimiento comparables entre ellos.

## Limitaciones y advertencias
- No se han publicado resultados de evaluación: se desconoce la tasa de éxito real de la política en la tarea para la que fue entrenada.
- Entrenamiento con datos muy escasos (60 episodios, una única tarea), lo que limita la generalización fuera del dominio "Grab orange and place into plate".
- El modelo está especializado en un robot concreto (`so101_follower`) y una configuración de cámaras específica (`front`, `wrist`); no es directamente transferible a otro hardware sin reentrenamiento.
- La licencia es "gemma", lo que implica restricciones de uso comercial derivadas de la Gemma Terms of Use; conviene revisar los términos antes de un despliegue productivo.
- No se documentan sesgos conocidos, riesgos de alucinación en el sentido textual ni limitaciones idiomáticas, al no ser un modelo de lenguaje.
- El repositorio tiene un identificador genérico (`your_repo_id`) y cero likes, lo que sugiere que es un experimento o plantilla y no un modelo validado por la comunidad.
- No se dispone de información sobre cuantización, por lo que el despliegue en hardware de bajos recursos no está garantizado.
- Al ser un modelo de robótica, los fallos de la política pueden provocar daños físicos en el robot o el entorno; se recomienda supervisión humana durante las pruebas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ImemKK/your_repo_id
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/LightwheelAI/leisaac-pick-orange
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=LightwheelAI/leisaac-pick-orange
- Blog de π₀.₅ (Physical Intelligence): https://www.physicalintelligence.company/blog/pi05
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

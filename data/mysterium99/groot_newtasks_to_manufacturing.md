# mysterium99/groot_newtasks_to_manufacturing

## Resumen

`mysterium99/groot_newtasks_to_manufacturing` es una política robótica de imitación publicada en Hugging Face, construida sobre GR00T N1.7, el modelo fundacional abierto de NVIDIA para razonamiento y habilidades en robots humanoides. El autor, `mysterium99`, ha realizado un ajuste fino supervisado sobre el dataset `manufacturing_finetune` para que la política ejecute tareas concretas de manipulación de hardware en un entorno de fabricación. El modelo se distribuye en formato safetensors mediante la librería LeRobot y cuenta con 3.144.016.000 parámetros, con un tamaño de repositorio de 25,2 GB.

La relevancia de esta ficha radica en que ejemplifica el flujo completo de LeRobot aplicado a GR00T: un modelo fundacional cross-embodiment adaptado a un robot físico concreto (tipo `follow`), con tres cámaras (`gripper`, `newtop`, `newside`) y un estado propioceptivo de 6 dimensiones que produce acciones de 6 dimensiones. No se trata de un modelo de lenguaje general, sino de un controlador visuomotor entrenado con 150 episodios y 218.964 fotogramas a 30 FPS.

El modelo es relevante ahora porque GR00T N1.7 representa la apuesta abierta de NVIDIA por los modelos fundacionales para robótica humanoide, y este repositorio demuestra cómo un ajuste fino pequeño (20.000 pasos, batch de 8) puede especializar un backbone Cosmos-Reason2/Qwen3-VL más un transformer de acciones con flow matching en tareas de manufactura. La licencia Apache 2.0 facilita su reutilización comercial, aunque el autor no ha publicado resultados de evaluación en robot real.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | GR00T N1.7: backbone Cosmos-Reason2/Qwen3-VL + transformer de acciones con flow matching |
| Parámetros totales | 3.144.016.000 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot 0.6.1 |
| Tipo de robot | `follow` |
| Cámaras | `gripper`, `newtop`, `newside` (3 × 480 × 640) |
| Entrada de estado | `observation.state` de forma `(6,)` |
| Salida de acción | `action` de forma `(6,)` |
| Dataset de entrenamiento | `manufacturing_finetune` (150 episodios, 218.964 fotogramas, 30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Batch size | 8 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Semilla | 42 |
| Tamaño del repositorio | 25,2 GB |

## Arquitectura y entrenamiento

GR00T N1.7 combina dos componentes principales: un backbone de visión-lenguaje basado en Cosmos-Reason2/Qwen3-VL, que procesa las observaciones visuales y las instrucciones en lenguaje natural, y un transformer de acciones entrenado con flow matching que genera las acciones motoras condicionadas por visión, lenguaje y propiocepción. Esta separación permite que el modelo herede capacidades de razonamiento visual y semántico de un VLM de gran escala mientras aprende la dinámica de control específica del robot mediante el componente de acciones.

El ajuste fino se realizó con LeRobot 0.6.1 sobre el dataset `manufacturing_finetune`, compuesto por 150 episodios y 218.964 fotogramas grabados a 30 FPS. Las tareas registradas son tres: "Take hardware from human and put in taped area", "put nuts in red cup and bolts in blue bucket" y "Put all hardware in bucket". El entrenamiento usó AdamW con learning rate 0,0001, batch size de 8, semilla 42 y 20.000 pasos. No se especifica en la información disponible el número de tokens de entrenamiento del backbone ni si hubo etapas de RLHF o DPO; el proceso descrito corresponde a imitación supervisada sobre demostraciones.

## Capacidades

- Control visuomotor de un robot tipo `follow` a partir de tres cámaras RGB de 480 × 640 y un estado propioceptivo de 6 dimensiones.
- Ejecución de tareas de manipulación de hardware en entornos de manufactura, condicionada por instrucciones en lenguaje natural.
- Razonamiento visual y semántico heredado del backbone Cosmos-Reason2/Qwen3-VL.
- Generación de acciones continuas de 6 dimensiones mediante flow matching.
- Adaptación cross-embodiment: el modelo fundacional GR00T está diseñado para transferirse entre morfologías, aunque esta política concreta está ajustada a un robot `follow`.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje general; la política ejecuta una tarea por episodio.
- Capacidades multilingües: no disponible.
- Capacidades especiales: no se documentan modos de pensamiento, visión general ni audio; la visión se usa exclusivamente como entrada de control.

## Casos de uso

- Clasificación de piezas en línea de montaje: la política puede recoger tornillos y tuercas y depositarlos en el contenedor correspondiente (copa roja o cubo azul), usando las tres cámaras para localizar cada pieza y el estado propioceptivo para ajustar la pinza.
- Recepción de componentes de un operario: el modelo está entrenado para "tomar hardware de un humano y colocarlo en el área encintada", lo que permite integrarlo en estaciones donde una persona entrega piezas a un brazo colaborativo.
- Alimentación de contenedores de almacén: la tarea "Put all hardware in bucket" lo hace adecuado para rutinas de recogida y depósito repetitivas en celdas de fabricación.
- Prototipado de políticas de imitación: al estar publicado con LeRobot 0.6.1 y Apache 2.0, sirve como punto de partida para equipos que quieran ajustar GR00T a sus propias tareas con pocos episodios (150 en este caso).
- Investigación en transferencia cross-embodiment: el repositorio permite estudiar cómo un backbone VLM de gran escala más un transformer de acciones se adapta a un robot `follow` concreto.
- Validación de pipelines de grabación y despliegue: el comando `lerobot-rollout` documentado permite probar la política en hardware real durante 60 segundos sin grabar episodios, útil para verificar calibración de cámaras y puerto del robot.
- Benchmarking interno de modelos fundacionales robóticos: comparar la tasa de éxito de esta política frente a otras variantes de GR00T o políticas de imitación clásicas en las mismas tres tareas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card incluye una sección de evaluación con la plantilla vacía y la frase "No evaluation results have been provided for this policy yet", por lo que no hay tasas de éxito en robot real ni métricas de pérdida reportadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 3.144.016.000 parámetros en safetensors, el peso en precisión completa (fp32) rondaría los 12,6 GB, y en fp16/bf16 unos 6,3 GB, pero no se confirma el formato de inferencia ni el uso de cuantización.
- GPU recomendadas: no disponible. El comando de entrenamiento documentado usa `--policy.device=cuda` sin especificar modelo de GPU.
- ¿Cabe en GPU de consumo? No confirmado; por el tamaño del backbone VLM, es plausible que requiera GPUs de gama alta o profesional, pero no hay dato oficial.
- Opciones de despliegue: LeRobot 0.6.1 mediante `lerobot-rollout` (estrategia `base`) y `lerobot-train` para reentrenamiento. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política robótica de este tipo.
- Latencia y throughput estimados: no disponible. La política está pensada para operar a 30 FPS según la tasa de captura del dataset, pero no se reporta latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `mysterium99/groot_newtasks_to_manufacturing` | 3.144.016.000 | no disponible | Manipulación de hardware en manufactura (GR00T N1.7 ajustado) | Apache 2.0 | Hugging Face, LeRobot |
| GR00T N1.7 base (NVIDIA) | no disponible en la información | no disponible | Modelo fundacional cross-embodiment para humanoides | no disponible en la información | GitHub NVIDIA/Isaac-GR00T |
| Políticas LeRobot genéricas (p. ej. ACT, Diffusion Policy) | no disponible | no disponible | Imitación visuomotora por tarea | habitualmente Apache 2.0 | Hugging Face, LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- No hay evaluación en robot real: la model card indica explícitamente que no se han proporcionado resultados de evaluación, por lo que se desconoce la tasa de éxito de las tres tareas.
- Especialización estrecha: la política está ajustada a un robot `follow` con tres cámaras concretas y un estado de 6 dimensiones; no es un modelo de propósito general ni un chatbot.
- Dependencia del montaje físico: los nombres de cámara (`gripper`, `newtop`, `newside`) deben coincidir con las claves de observación del entrenamiento, y el puerto del robot es específico de cada máquina.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse con 150 episodios de un único entorno, es probable que generalize mal a iluminaciones, posiciones de objeto o layouts distintos.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones erróneas o inseguras fuera de la distribución de entrenamiento.
- Limitaciones de contexto e idioma: no se especifica ventana de contexto ni idiomas soportados; las instrucciones de tarea están en inglés en el dataset.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias del backbone Cosmos-Reason2/Qwen3-VL y del modelo GR00T base de NVIDIA, que no se detallan en esta model card.
- Caveat para producción: antes de desplegar en una línea de fabricación real, es necesario validar la política con ensayos repetidos por tarea y documentar tasas de éxito, algo que el autor aún no ha hecho.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mysterium99/groot_newtasks_to_manufacturing
- Repositorio GR00T de NVIDIA: https://github.com/NVIDIA/Isaac-GR00T
- Guía LeRobot para GR00T: https://huggingface.co/docs/lerobot/main/en/groot
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware de LeRobot: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos LeRobot: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Dataset de entrenamiento: https://huggingface.co/datasets/manufacturing_finetune
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=manufacturing_finetune
- Repositorio LeRobot: https://github.com/huggingface/lerobot

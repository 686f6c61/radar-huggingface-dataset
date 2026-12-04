# ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_10_r17

## Resumen

SmolVLA es un modelo compacto de vision-lenguaje-acción (VLA) desarrollado por Hugging Face, diseñado para control robótico mediante imitación y desplegable en hardware de consumo. Esta ficha concreta corresponde a un fine-tuning del modelo base `lerobot/smolvla_base` realizado por el usuario ethanCSL sobre el dataset `robotwin_handover_block_lerobot_source_and_sim_aug_10_r17`, orientado a una tarea específica de manipulación bimanual con un robot tipo ALOHA: coger un bloque rojo con el brazo izquierdo, pasarlo al brazo derecho y depositarlo en una almohadilla azul.

El modelo resuelve el problema de la política de control visuomotor de extremo a extremo: recibe el estado articular y tres cámaras (256x256) y emite un vector de acción de 14 dimensiones. Con 450 millones de parámetros y un repositorio de 0,9 GB, es relevante porque demuestra que es posible ajustar un VLA preentrenado a una tarea concreta con solo 110 episodios y 31.770 fotogramas, manteniendo la licencia Apache 2.0 y la posibilidad de ejecutarlo en GPU de consumo.

La relevancia actual radica en la tendencia hacia políticas robóticas abiertas y ligeras que se puedan entrenar y desplegar con LeRobot, reduciendo la barrera de entrada frente a modelos VLA propietarios de mayor tamaño. No obstante, la información pública disponible sobre este fine-tuning concreto es limitada: no se publican resultados de evaluación ni benchmarks en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje-acción (VLA) basada en SmolVLA; transformer con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; se asume compatibilidad con cuantización estándar vía LeRobot, pero no se documenta) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/smolvla_base |
| Tipo de robot | aloha |
| Entradas | observation.state (6,), 3 cámaras visuales (3, 256, 256) |
| Salidas | action (14,) |
| Episodios de entrenamiento | 110 |
| Fotogramas de entrenamiento | 31.770 (30 FPS) |
| Pasos de entrenamiento | 20.000 |
| Batch size | 32 |
| Optimizador | AdamW |
| Learning rate | 0,0001 |
| Seed | 1000 |
| Versión de LeRobot | 0.6.2 |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de tipo vision-lenguaje-acción que combina un codificador visual para procesar las imágenes de las cámaras con un componente de lenguaje y un decodificador que genera acciones motoras continuas. El modelo base `lerobot/smolvla_base` se preentrena y posteriormente se ajusta por imitación sobre datos de demostración. En este fine-tuning, el autor parte del modelo base y entrena durante 20.000 pasos con un batch de 32, un learning rate de 1e-4 y AdamW como optimizador, sobre 110 episodios y 31.770 fotogramas grabados a 30 FPS.

El dataset de entrenamiento combina datos de fuente real y aumentación en simulación (según el nombre del repositorio, "source_and_sim_aug_10_r17"), lo que sugiere una estrategia de aumento de datos para mejorar la robustez de la política. La tarea es de manipulación bimanual: el robot ALOHA debe coger un bloque rojo con el brazo izquierdo, transferirlo al derecho y colocarlo en una almohadilla azul. La model card no documenta innovaciones técnicas adicionales como decodificación especulativa o atención lineal para este fine-tuning concreto.

## Capacidades

- Control robótico visuomotor de extremo a extremo para tareas de manipulación bimanual.
- Procesamiento de tres flujos visuales simultáneos (cámara cenital y dos cámaras de muñeca) a 256x256 píxeles.
- Generación de vectores de acción de 14 dimensiones compatibles con el robot ALOHA.
- Ejecución de instrucciones en lenguaje natural (la model card lista varias paráfrasis de la misma tarea), lo que indica cierta capacidad de condicionamiento por texto.
- Aprendizaje por imitación a partir de demostraciones, sin necesidad de recompensas explícitas.
- Despliegue en hardware de consumo según la documentación de SmolVLA.
- No se documentan capacidades de tool calling, agentes, matemáticas, código ni visión general fuera del ámbito robótico.

## Casos de uso

- Automatización de tareas de pick-and-place bimanual en laboratorio: el modelo ejecuta la secuencia de coger, transferir y depositar un objeto con dos brazos, adecuado para prototipos de investigación en manipulación.
- Generación de datos sintéticos y aumento de datasets: al estar entrenado con datos reales y aumentados en simulación, sirve como referencia para estudiar transferencia sim-a-real en tareas de handover.
- Benchmark de políticas VLA ligeras: permite comparar el rendimiento de SmolVLA frente a otras políticas de imitación en una tarea estandarizada de transferencia de objetos.
- Educación y formación en robótica: su tamaño (450 M de parámetros) y licencia Apache 2.0 facilitan su uso en cursos y talleres con robots ALOHA o simuladores compatibles.
- Investigación en imitación con pocos datos: con solo 110 episodios, es un caso de estudio de fine-tuning eficiente de un VLA preentrenado.
- Despliegue en entornos de laboratorio con GPU de consumo: la model card indica que SmolVLA puede ejecutarse en hardware de consumo, lo que facilita pruebas iterativas sin infraestructura de centro de datos.
- Base para fine-tuning en tareas relacionadas: al partir de `lerobot/smolvla_base`, puede reutilizarse como punto de partida para otras tareas de manipulación con ALOHA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una sección de evaluación vacía o incompleta, y no se proporcionan métricas de éxito en robot real ni en simulación para este fine-tuning concreto.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 450 M de parámetros, en fp32 ocuparía aproximadamente 1,8 GB solo en pesos, y en fp16 alrededor de 0,9 GB, más el coste de las tres cámaras y el estado. Cifras orientativas, no confirmadas por el autor.
- GPU recomendadas: no disponible. La documentación de SmolVLA indica despliegue en hardware de consumo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: probable según la model card de SmolVLA, pero no se detalla qué tarjetas concretas (RTX 4090, RTX 3090, etc.) se han probado.
- Opciones de despliegue: LeRobot (`lerobot-rollout`), con soporte para robot ALOHA y cámaras OpenCV. No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos de lenguaje y no a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este fine-tuning (SmolVLA handover) | 450 M | no disponible | Manipulación bimanual ALOHA | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | no disponible | no disponible | VLA general base | Apache 2.0 | Hugging Face |
| Políticas de imitación tipo ACT | no disponible | no disponible | Manipulación con ALOHA | no disponible | LeRobot |
| Políticas de imitación tipo Diffusion Policy | no disponible | no disponible | Manipulación robótica | no disponible | LeRobot |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada. La comparativa se limita a parámetros, licencia y disponibilidad cuando estos datos existen.

## Limitaciones y advertencias

- La model card no incluye resultados de evaluación, por lo que se desconoce la tasa de éxito real de la política en robot físico o en simulación.
- El modelo está entrenado para una tarea muy específica (transferencia de un bloque rojo a una almohadilla azul) y no generaliza a otras tareas sin fine-tuning.
- Depende de la configuración exacta de cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y del robot ALOHA; cambios en la disposición o calibración pueden degradar el rendimiento.
- No se documentan sesgos conocidos, pero al ser un modelo entrenado con datos limitados (110 episodios) puede ser sensible a variaciones de iluminación, posición de objetos o condiciones del entorno.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de acciones incorrectas o inseguras en entornos reales.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la falta de evaluación y de garantías hace recomendable validar exhaustivamente antes de cualquier despliegue en producción.
- No se documentan limitaciones idiomáticas ni de contexto porque el modelo no es un modelo de lenguaje general.
- El repositorio tiene muy pocas descargas (22) y ningún "like", lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_10_r17
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_10_r17
- Modelo base SmolVLA: https://huggingface.co/lerobot/smolvla_base
- Paper de SmolVLA: https://huggingface.co/papers/2506.01844
- Guía de LeRobot para SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot en GitHub: https://github.com/huggingface/lerobot
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_handover_block_lerobot_source_and_sim_aug_10_r17
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

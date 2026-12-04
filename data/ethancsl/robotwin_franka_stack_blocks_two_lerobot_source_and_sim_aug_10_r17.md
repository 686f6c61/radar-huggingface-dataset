# ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_and_sim_aug_10_r17

## Resumen

SmolVLA es un modelo compacto de visión-lenguaje-acción (VLA) desarrollado por Hugging Face dentro del ecosistema LeRobot, diseñado para controlar robots manipuladores a partir de observaciones visuales e instrucciones en lenguaje natural. Esta ficha concreta corresponde a un fine-tuning realizado por el usuario ethanCSL sobre el checkpoint base `lerobot/smolvla_base`, especializado en la tarea de apilar bloques (stack blocks) con un robot Franka Panda de doble brazo.

El modelo resuelve el problema de la política de imitación visual-motora: dado un estado de articulaciones de 6 dimensiones y tres cámaras (una frontal y dos de muñeca), predice una acción de 16 dimensiones. Con 450 millones de parámetros y un tamaño de repositorio de 0,9 GB, está pensado para ejecutarse en hardware de consumo, lo que lo hace relevante para laboratorios con presupuesto limitado que necesitan prototipar políticas robóticas sin clústeres de GPU.

La relevancia actual radica en que los VLA de gran escala (tipo RT-2 o π0) requieren recursos considerables, mientras que SmolVLA demuestra que un modelo de menos de 500 millones de parámetros puede lograr un rendimiento competitivo en tareas de manipulación específicas mediante fine-tuning con datasets reducidos (en este caso, 110 episodios y 22.483 fotogramas a 30 FPS).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (SmolVLA), transformer multimodal con codificador visual y decodificador de acciones |
| Parametros totales | 450.046.176 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (las instrucciones de tarea estan en ingles en el dataset) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

SmolVLA es un modelo de visión-lenguaje-acción que combina un codificador visual (procesa tres cámaras a 256x256 píxeles), un codificador de lenguaje para la instrucción de tarea y un cabezal de predicción de acciones. El modelo consume `observation.state` de forma `(6,)` y tres flujos visuales `(3, 256, 256)`, y produce un vector de acción de forma `(16,)`. La arquitectura sigue el diseño presentado en el paper arXiv:2506.01844, orientado a eficiencia computacional y despliegue en hardware de consumo.

El fine-tuning se realizó sobre `lerobot/smolvla_base` con 20.000 pasos de entrenamiento, batch size de 32, optimizador AdamW con learning rate 1e-4 y semilla 1000, usando LeRobot 0.6.2. El dataset de entrenamiento contiene 110 episodios y 22.483 fotogramas a 30 FPS, con tareas de apilamiento de bloques rojo y verde usando un Franka Panda de doble brazo. No se especifica en la información disponible si hubo RLHF, DPO ni la composición completa del dataset más allá de las tareas descritas.

## Capacidades

- Control robótico de manipulación: genera acciones de 16 dimensiones para un robot Franka Panda de doble brazo a partir de observaciones visuales y de estado.
- Percepción visual multi-cámara: procesa tres flujos de imagen simultáneos (cámara frontal y dos cámaras de muñeca).
- Seguimiento de instrucciones en lenguaje natural: acepta descripciones de tarea en inglés para condicionar la política.
- Ejecución de tareas de apilamiento: especializado en mover bloques rojo y verde al centro de la mesa y apilarlos.
- Coordinación bimanual: las tareas del dataset implican el uso coordinado del brazo izquierdo y derecho.
- Despliegue en hardware de consumo: el tamaño de 450M parámetros permite inferencia en GPUs consumer.
- Integración con LeRobot: compatible con las herramientas `lerobot-rollout` y `lerobot-train`.
- No se dispone de información sobre tool calling, agentes multi-paso, capacidades multilingües ni modos de razonamiento extendido.

## Casos de uso

- Apilamiento de bloques en entorno de laboratorio: el modelo ejecuta la tarea de mover el bloque rojo al centro y colocar el verde encima, usando las tres cámaras para localizar los objetos y coordinar ambos brazos. Es adecuado porque fue fine-tuneado específicamente sobre 110 episodios de esta tarea.

- Prototipado rápido de políticas de imitación: un equipo de investigación puede partir de `lerobot/smolvla_base` y fine-tunear con su propio dataset de 100-200 episodios en una sola GPU, gracias al tamaño reducido del modelo y a la integración con `lerobot-train`.

- Investigación en aprendizaje por imitación: el modelo sirve como baseline reproducible para comparar técnicas de VLA en tareas de manipulación bimanual, dado que el dataset y la configuración de entrenamiento están documentados.

- Validación de pipelines de robot antes de desplegar modelos mayores: al requerir menos VRAM, permite iterar rápidamente sobre la configuración de cámaras, calibrar el robot y verificar el flujo `lerobot-rollout` antes de invertir en modelos de mayor escala.

- Docencia y formación en robótica: el bajo coste computacional y la licencia Apache 2.0 permiten usar el modelo en cursos prácticos de robótica de manipulación sin necesidad de infraestructura dedicada.

- Benchmarking de simulación a realidad (sim-to-real): el dataset combina datos de fuente y simulación (source_and_sim), lo que permite estudiar la transferencia de políticas entrenadas en simulación a un robot físico.

- Automatización de tareas de pick-and-place en líneas de montaje simples: con reentrenamiento sobre el dataset adecuado, la misma arquitectura puede adaptarse a tareas de recogida y colocación en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-2 GB en precisión completa (450M parámetros en safetensors), y menos de 1 GB si se aplica cuantización, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia; para entrenamiento (fine-tuning con batch 32) se recomienda al menos 16-24 GB (RTX 4090, A100, H100).
- Cabe en GPU consumer: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares para inferencia; para entrenamiento se recomienda RTX 4090 o superior.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia, `lerobot-train` para entrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, dado que es un modelo de robótica y no de generación de texto.
- Latencia y throughput estimados: no disponibles. El modelo opera a 30 FPS según la tasa del dataset de entrenamiento, pero no se publican mediciones de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolVLA (este fine-tuning) | 450M | no disponible | Manipulación bimanual Franka | Apache 2.0 | Hugging Face |
| lerobot/smolvla_base | 450M (aprox.) | no disponible | VLA base para fine-tuning | Apache 2.0 | Hugging Face |
| OpenVLA | 7B | no disponible | Manipulación generalista | no disponible en la información | Hugging Face |
| π0 (pi-zero) | no disponible en la información | no disponible | Manipulación generalista | no disponible en la información | no disponible en la información |

No se dispone de datos de rendimiento comparativo (benchmarks) en la información proporcionada para establecer una comparación cuantitativa con OpenVLA o π0.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está fine-tuneado exclusivamente para la tarea de apilar bloques rojo y verde con un Franka Panda de doble brazo; no generaliza a otras tareas sin reentrenamiento.
- Dependencia del entorno: el rendimiento depende de la configuración exacta de cámaras (`cam_high`, `cam_left_wrist`, `cam_right_wrist`) y de la iluminación y disposición de objetos similares a las del dataset.
- Dataset reducido: 110 episodios y 22.483 fotogramas es un volumen pequeño, lo que puede limitar la robustez ante variaciones no vistas.
- Riesgo de sobreajuste: con 20.000 pasos sobre un dataset pequeño, existe riesgo de sobreajuste a las trayectorias específicas del dataset.
- Idiomas: las instrucciones de tarea están en inglés; no se documenta soporte multilingüe.
- Sesgos: no se documentan sesgos específicos, pero al ser un modelo entrenado en simulación y laboratorio, puede fallar ante objetos, colores o disposiciones distintas a las entrenadas.
- Alucinación motora: como política de imitación, puede generar acciones incoherentes o inseguras fuera de la distribución de entrenamiento; se recomienda supervisión humana en el robot físico.
- Licencia Apache 2.0: permite uso comercial y modificación, pero el autor no ofrece garantías; verificar la licencia del modelo base `lerobot/smolvla_base` antes de producción.
- Sin benchmarks publicados: no hay métricas de éxito de tarea ni comparativas con otros VLA en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_and_sim_aug_10_r17
- Dataset de entrenamiento: https://huggingface.co/datasets/ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_and_sim_aug_10_r17
- Modelo base: https://huggingface.co/lerobot/smolvla_base
- Paper SmolVLA: https://huggingface.co/papers/2506.01844
- Guía LeRobot SmolVLA: https://huggingface.co/docs/lerobot/main/en/smolvla
- Documentación LeRobot: https://huggingface.co/docs/lerobot/index
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Visualizar dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=ethanCSL/robotwin_franka_stack_blocks_two_lerobot_source_and_sim_aug_10_r17
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference

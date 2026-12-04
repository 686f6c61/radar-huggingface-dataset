# CarolinePascal/grabette-coke-can-merged-pi05-chunkrel-25_step10000

## Resumen

Este repositorio contiene una política de visión-lenguaje-acción (VLA) denominada pi05, un fine-tuning del modelo base `lerobot/pi05_base`, que a su vez es la implementación en LeRobot del modelo π₀.₅ de Physical Intelligence. El modelo ha sido entrenado por el usuario CarolinePascal para una tarea robótica concreta: agarrar una lata de refresco con un robot de tipo `grabette`, usando una única cámara (`cam0`) y un estado de dos dimensiones como entrada.

El modelo resuelve el problema de control robótico mediante imitación: recibe observaciones visuales de 360x480 píxeles y un vector de estado, y genera un vector de acción de 8 dimensiones que el robot ejecuta en bucle cerrado. Es relevante como ejemplo de aplicación práctica de los modelos VLA de Physical Intelligence a tareas específicas mediante el ecosistema LeRobot de Hugging Face, con licencia Apache 2.0 y pesos en formato safetensors.

El modelo tiene 4.143.404.816 parámetros (aproximadamente 4,1 mil millones) y un tamaño de repositorio de 244,8 GB, lo que refleja los múltiples checkpoints y pesos del pipeline de entrenamiento. No se dispone de información sobre la longitud de contexto en el sentido de modelos de lenguaje, ya que se trata de un modelo de política robótica con entradas fijas de imagen y estado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en pi05 (π₀.₅) de Physical Intelligence |
| Parametros totales | 4.143.404.816 (dato real de safetensors) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (entrada fija: imagen 3x360x480 + estado (2,)) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de acción robótica, no de texto) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | grabette |
| Camaras | cam0 |
| Entrada visual | observation.images.cam0, shape (3, 360, 480) |
| Entrada de estado | observation.state, shape (2,) |
| Salida de accion | action, shape (8,) |
| Dataset de entrenamiento | local/coke-can-merged_act_graspproj_480x360 |
| Episodios de entrenamiento | 209 |
| Fotogramas de entrenamiento | 34.279 |
| Frecuencia de fotogramas | 30 FPS |
| Tarea | "grab the coke can" |
| Pasos de entrenamiento | 10.000 |
| Tamano de lote | 32 |
| Optimizador | adamw |
| Tasa de aprendizaje | 2,5e-05 |
| Semilla | 1000 |
| Version de LeRobot | 0.6.1 |
| Tamano del repositorio | 244,8 GB |
| Descargas | 26 |
| Likes | 0 |

## Arquitectura y entrenamiento

La arquitectura subyacente es π₀.₅ (pi05), un modelo de visión-lenguaje-acción desarrollado por Physical Intelligence que evoluciona π₀ para generalizar a entornos y situaciones completamente nuevos no vistos durante el entrenamiento. La implementación utilizada aquí es la adaptación de LeRobot del repositorio OpenPI de Physical Intelligence. El modelo consume observaciones visuales (una imagen de 3x360x480 píxeles) y un vector de estado de 2 dimensiones, y produce un vector de acción de 8 dimensiones. No se dispone de detalles sobre el número de tokens de entrenamiento del modelo base ni sobre la composición completa de su dataset, ya que la model card solo documenta el fine-tuning.

El fine-tuning se realizó con 10.000 pasos, tamaño de lote 32, optimizador AdamW, tasa de aprendizaje 2,5e-05 y semilla 1000, usando LeRobot versión 0.6.1. El dataset de entrenamiento contiene 209 episodios y 34.279 fotogramas a 30 FPS, todos ellos para la tarea "grab the coke can". No se documenta si hubo RLHF, DPO ni ninguna innovación técnica adicional en el proceso de fine-tuning; la model card tampoco incluye resultados de evaluación en robot real.

## Capacidades

- Control robótico de imitación: genera acciones de 8 dimensiones a partir de una imagen y un estado de 2 dimensiones para la tarea de agarrar una lata de refresco.
- Percepción visual: procesa imágenes de una cámara a resolución 360x480 con 3 canales.
- Condicionamiento por tarea: acepta una instrucción textual de tarea ("grab the coke can") en el comando de rollout.
- Ejecución en bucle cerrado: el comando `lerobot-rollout` ejecuta la política de forma continua durante una duración configurable.
- Integración con LeRobot: compatible con las herramientas de entrenamiento, evaluación y despliegue del ecosistema LeRobot.
- No se dispone de información sobre soporte de tool calling, agentes multi-paso, capacidades multilingües, modo de razonamiento, visión general o audio, ya que se trata de una política robótica especializada y no de un modelo de lenguaje general.

## Casos de uso

- Manipulación robótica de recogida de objetos: la política está entrenada específicamente para agarrar una lata de refresco con el robot `grabette`, por lo que puede desplegarse directamente en ese robot para esa tarea tras calibrar la cámara y el puerto.
- Investigación en imitación visual-motora: sirve como punto de partida para estudiar cómo los modelos VLA generalizan a tareas concretas con pocos datos (209 episodios, 34.279 fotogramas).
- Base para fine-tuning de nuevas tareas: al estar construida sobre `lerobot/pi05_base`, puede reutilizarse el pipeline `lerobot-train` para adaptarla a otras tareas de agarre o manipulación con el mismo robot.
- Evaluación de pipelines LeRobot: útil para validar la integración de `lerobot-rollout`, la calibración de hardware y la configuración de cámaras en un entorno real.
- Docencia y demostraciones de robótica de imitación: el modelo y su dataset asociado permiten reproducir el flujo completo de grabación de datos, entrenamiento y despliegue en un caso acotado.
- Benchmarking de políticas VLA: puede emplearse como referencia de línea base para comparar el rendimiento de otras políticas entrenadas con el mismo dataset o robot.
- Prototipado de automatización en líneas de envasado o laboratorios: con las debidas validaciones, el enfoque podría extenderse a la recogida de objetos similares en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política y que la tabla de evaluación está vacía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,14 mil millones de parámetros, una estimación orientativa en precisión completa (fp32) sería de unos 16,6 GB, y en fp16/bf16 de unos 8,3 GB, sin contar el codificador visual ni los buffers de inferencia.
- GPU recomendadas: no especificadas por el autor. Por tamaño, cabría en GPUs de consumo con al menos 12-16 GB de VRAM en precisión reducida, aunque no se confirma compatibilidad.
- Cabe en GPU de consumo: probablemente sí en modelos con 12 GB o más en fp16, pero no está verificado por el autor.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path`), que es el método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política robótica.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CarolinePascal/grabette-coke-can-merged-pi05-chunkrel-25_step10000 | 4.143.404.816 | no disponible (entrada fija) | Agarrar lata de refresco (robot grabette) | apache-2.0 | Hugging Face, 26 descargas |
| lerobot/pi05_base | no disponible | no disponible | Base VLA generalista | no disponible en la informacion | Hugging Face (modelo base) |
| π₀ (pi0) de Physical Intelligence | no disponible | no disponible | VLA generalista | no disponible en la informacion | OpenPI (repositorio abierto) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Especialización extrema: la política está entrenada únicamente para la tarea "grab the coke can" con el robot `grabette` y la cámara `cam0`; no se espera que funcione en otras tareas, robots o configuraciones de cámara sin reentrenamiento.
- Sin evaluación publicada: no hay resultados de éxito en robot real, por lo que se desconoce su fiabilidad en producción.
- Dependencia de hardware: requiere el robot `grabette`, una cámara compatible y calibración correcta; los nombres de cámara deben coincidir con las claves de observación del entrenamiento.
- Dataset pequeño: 209 episodios y 34.279 fotogramas pueden no cubrir variaciones de iluminación, posiciones de objeto o distractores, lo que limita la generalización.
- Sesgos conocidos: no documentados por el autor; al ser un modelo de imitación, heredará los sesgos y la distribución de los datos de demostración.
- Riesgo de alucinación: no aplica en el sentido de texto, pero la política puede generar acciones incorrectas o inseguras fuera de la distribución de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `lerobot/pi05_base` y el modelo π₀.₅ original pueden tener sus propias condiciones; conviene verificarlas antes de un despliegue comercial.
- Tamaño del repositorio: 244,8 GB, lo que implica requisitos de almacenamiento y ancho de banda considerables para su descarga y despliegue.
- Idiomas: no disponible; no es un modelo de lenguaje y no procesa texto libre más allá de la instrucción de tarea.

## Enlaces

- Hugging Face: https://huggingface.co/CarolinePascal/grabette-coke-can-merged-pi05-chunkrel-25_step10000
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/local/coke-can-merged_act_graspproj_480x360
- Blog de π₀.₅: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot: https://github.com/huggingface/lerobot
- Guía pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=local/coke-can-merged_act_graspproj_480x360

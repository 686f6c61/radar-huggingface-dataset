# drdonv/act_so101_aug

## Resumen

`drdonv/act_so101_aug` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705. El modelo lo desarrolla el usuario drdonv y se distribuye a través de Hugging Face Hub usando la librería LeRobot de Hugging Face. No es un modelo de lenguaje: es una política visomotora que, a partir de una imagen de cámara y del estado de las articulaciones del robot, predice comandos de acción para un brazo robótico de tipo `so_follower` (SO-101).

El modelo resuelve una tarea concreta de manipulación: "Pick up the object and place it in the target zone" (coger un objeto y dejarlo en la zona objetivo). Consume una observación compuesta por el estado de 6 articulaciones (`observation.state`, shape `(6,)`) y una imagen RGB de 480x640 píxeles procedente de una cámara cenital (`observation.images.top`), y produce un vector de acción de 6 dimensiones. Su relevancia radica en que es un ejemplo reproducible de entrenamiento de políticas ACT con LeRobot sobre un robot de bajo coste (SO-101), con dataset y configuración de entrenamiento publicados.

El checkpoint tiene 51.668.614 parámetros y el repositorio ocupa 8,1 GB. Se entrenó durante 40.000 pasos con batch size 8, optimizador AdamW y learning rate 1e-5, sobre un dataset de 101 episodios y 60.465 frames a 30 FPS. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de acciones |
| Parámetros totales | 51.668.614 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación por chunk de acciones) |
| Tipos de cuantización | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice trozos (chunks) de acciones en lugar de pasos individuales, lo que reduce el error de acumulación típico de las políticas paso a paso y suele lograr tasas de éxito altas con datos de teleoperación. La arquitectura combina un codificador visual (procesa la imagen de la cámara `top` de 3x480x640) con un transformer que fusiona la representación visual y el estado de las articulaciones, y un decodificador que emite el chunk de acciones de dimensión 6. El modelo está implementado en LeRobot 0.6.1.

El entrenamiento se realizó sobre el dataset `drdonv/so101_act_pilot`: 101 episodios, 60.465 frames a 30 FPS, una única tarea de pick-and-place. Configuración: 40.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta en la model card el uso de RLHF, DPO ni ningún ajuste posterior al entrenamiento supervisado por imitación, ni innovaciones adicionales como decodificación especulativa (no aplicables a este tipo de política).

## Capacidades

- Predicción de acciones robóticas de 6 dimensiones para un brazo `so_follower` (SO-101).
- Percepción visomotora a partir de una única cámara cenital (`observation.images.top`, 480x640).
- Ejecución de la tarea de pick-and-place "Pick up the object and place it in the target zone".
- Aprendizaje por imitación a partir de datos de teleoperación (no requiere recompensa explícita).
- Predicción por chunks de acciones, que mejora la estabilidad frente a políticas paso a paso.
- Integración con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, razonamiento multi-paso simbólico ni capacidades multilingües: es una política motora, no un modelo generativo de texto.

## Casos de uso

- Automatización de pick-and-place en laboratorio: el modelo ejecuta la tarea de coger un objeto y depositarlo en una zona objetivo sobre un SO-101, útil para prototipos de manipulación de bajo coste con una sola cámara.
- Banco de pruebas para investigación en imitación: sirve como referencia reproducible de entrenamiento ACT con LeRobot, con dataset y configuración publicados, para comparar variantes de arquitectura o hiperparámetros.
- Base para fine-tuning en tareas similares: al estar entrenado sobre 101 episodios de una tarea concreta, puede reentrenarse con nuevos datasets de teleoperación para adaptar la política a otros objetos o posiciones.
- Docencia y formación en robótica: el flujo `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política en un robot real con un comando, lo que facilita prácticas de aprendizaje por imitación.
- Evaluación de hardware SO-101: sirve para validar la calibración de cámaras y articulaciones de un robot SO-101 antes de entrenar políticas propias, ya que la política espera claves de observación concretas.
- Generación de datos aumentados: el sufijo `aug` del repositorio sugiere variantes de aumento de datos; puede usarse como punto de partida para estudiar el efecto del data augmentation en políticas ACT.
- Despliegue en entornos de investigación con GPU de consumo: con ~51,7 M de parámetros, la inferencia cabe en GPUs modestas, lo que permite iterar rápidamente en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet", e incluye una plantilla de tabla de evaluación (tarea, ensayos, éxitos, tasa de éxito) sin rellenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 51,7 M de parámetros en safetensors, el peso de los pesos ronda los 200 MB en fp32, por lo que la inferencia cabe holgadamente en cualquier GPU con al menos 2-4 GB de VRAM (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: cualquier GPU NVIDIA con CUDA; para entrenamiento se recomienda una GPU dedicada (el comando de ejemplo usa `--policy.device=cuda`), aunque no se especifica modelo concreto.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1060/1660, RTX 2060/3060/4060 y superiores, dado el reducido tamaño del modelo (estimación orientativa).
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot, `lerobot-train` para reentrenamiento). No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La política opera a 30 FPS según el dataset de entrenamiento, pero no se publican mediciones de latencia en el robot.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drdonv/act_so101_aug | 51,7 M | ACT (LeRobot) | Pick-and-place SO-101 | Apache 2.0 | Hugging Face Hub |
| Políticas ACT de LeRobot (genéricas) | variable | ACT | Manipulación genérica | Apache 2.0 | Hugging Face Hub / LeRobot |
| Políticas Diffusion Policy (LeRobot) | variable | Diffusion Policy | Manipulación genérica | según checkpoint | Hugging Face Hub / LeRobot |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada. La comparación se limita a categoría, licencia y disponibilidad; los parámetros y el contexto de las políticas genéricas de LeRobot no están disponibles en esta ficha.

## Limitaciones y advertencias

- Especialización extrema: entrenado para una única tarea ("Pick up the object and place it in the target zone") y un único robot (`so_follower`); no generaliza a otras tareas sin reentrenamiento.
- Dependencia de la cámara: espera una imagen de una cámara llamada `top` a 480x640; cambios de iluminación, posición o calibración pueden degradar el rendimiento.
- Sin evaluación publicada: no hay tasas de éxito medidas en robot real, por lo que se desconoce su fiabilidad en producción.
- Dataset pequeño: 101 episodios y 60.465 frames; la cobertura de posiciones, objetos y condiciones es limitada.
- Riesgo de sobreajuste al entorno de entrenamiento: la política puede fallar ante objetos o disposiciones no vistas durante la teleoperación.
- Sin capacidades lingüísticas ni de razonamiento simbólico: no debe evaluarse como un modelo de lenguaje.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene revisar la licencia del dataset asociado.
- Sin datos de sesgos: no se documentan sesgos específicos, aunque al ser un modelo visual puede heredar sesgos de la distribución de entrenamiento.
- El repositorio ocupa 8,1 GB, lo que puede deberse a checkpoints intermedios; conviene verificar qué ficheros se descargan.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/drdonv/act_so101_aug
- Dataset de entrenamiento: https://huggingface.co/datasets/drdonv/so101_act_pilot
- Paper ACT (Action Chunking with Transformers): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT de LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador de dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=drdonv/so101_act_pilot

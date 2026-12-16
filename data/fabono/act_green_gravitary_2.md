# fabono/act_green_gravitary_2

## Resumen

`fabono/act_green_gravitary_2` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), publicado en el artículo arXiv:2304.13705, y distribuida a través de la librería LeRobot de Hugging Face. El modelo lo ha desarrollado el usuario `fabono` y está orientado a una tarea concreta de manipulación: colocar un cubo sobre una zona verde denominada "green gravity", ejecutada por un robot de tipo `so_follower` (SO-100/SO-101 de bajo coste).

A diferencia de los modelos de lenguaje, esta política consume observaciones multimodales del robot (estado de las articulaciones y dos cámaras de 480x640 píxeles) y produce directamente comandos de acción de 6 dimensiones. El entrenamiento se realizó sobre un dataset propio de 30 episodios y 22 346 fotogramas a 30 FPS, con 40 000 pasos de optimización y un total de 51 668 614 parámetros en formato safetensors.

Su relevancia es práctica: muestra el flujo completo de imitación robótica con LeRobot (grabación de datos teleoperados, entrenamiento y despliegue en hardware real) y sirve como referencia reproducible para quien quiera entrenar políticas ACT para tareas de pick-and-place con brazos robóticos de bajo coste.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers, arXiv:2304.13705) |
| Parámetros totales | 51 668 614 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de imitación, no modelo de lenguaje; ventana de observación según configuración ACT) |
| Tipos de cuantización | no disponible (pesos en safetensors; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Librería | LeRobot (versión 0.6.1 en entrenamiento) |
| Tipo de robot | `so_follower` |
| Cámaras | `wrist`, `top` (3x480x640 cada una) |
| Entrada de estado | `observation.state` con forma (6,) |
| Salida de acción | `action` con forma (6,) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La arquitectura combina un codificador visual (típicamente ResNet) para las dos cámaras `wrist` y `top`, un codificador del estado de las articulaciones y un transformer con decodificador que genera la secuencia de acciones. El modelo también emplea una cabeza auxiliar de reconstrucción de imagen durante el entrenamiento, aunque en inferencia solo se usa la predicción de acciones.

El entrenamiento se realizó con LeRobot 0.6.1 sobre el dataset `fabono/green_gravity_20261216_134620`: 30 episodios, 22 346 fotogramas a 30 FPS, tarea "put the cube on green gravity.". Se usaron 40 000 pasos, batch size 16, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número de tokens ni datos adicionales de RLHF/DPO, ya que no aplica a este tipo de política.

## Capacidades

- Control robótico por imitación para la tarea específica de colocar un cubo sobre una zona verde ("green gravity").
- Predicción de chunks de acción de 6 dimensiones a partir de estado articular y dos vistas de cámara (muñeca y superior).
- Ejecución en tiempo real sobre el robot `so_follower` mediante `lerobot-rollout`.
- Integración con el ecosistema LeRobot para entrenamiento, evaluación y despliegue.
- No dispone de capacidades de generación de texto, razonamiento simbólico, código, matemáticas, visión general ni tool calling.
- No soporta agentes multi-paso ni razonamiento multi-turno.
- Capacidades multilingües: no aplica.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Automatización de pick-and-place en laboratorio: la política ejecuta la tarea "put the cube on green gravity" sobre un SO-100/SO-101 con dos cámaras, reproduciendo la trayectoria aprendida de los 30 episodios teleoperados.
- Prototipado rápido de flujos de imitación robótica: sirve como ejemplo reproducible del pipeline LeRobot (grabación, entrenamiento con `lerobot-train`, despliegue con `lerobot-rollout`) para validar hardware y cámaras antes de escalar a tareas más complejas.
- Investigación en aprendizaje por imitación: permite comparar variantes de ACT, ajustar hiperparámetros (pasos, batch, learning rate) y medir tasas de éxito en condiciones controladas.
- Benchmark de referencia para datasets pequeños: con 30 episodios y 22 346 fotogramas, es un caso útil para estudiar cuántos datos necesita ACT para generalizar en manipulación de objetos.
- Base para fine-tuning en tareas relacionadas: el checkpoint puede servir como inicialización para nuevas tareas de manipulación con el mismo robot y configuración de cámaras, reduciendo el coste de entrenamiento desde cero.
- Educación y demostraciones: el repositorio incluye comandos de despliegue y enlaces a la visualización del dataset, lo que facilita su uso en talleres y cursos de robótica con hardware de bajo coste.
- Validación de infraestructura de inferencia robótica: útil para comprobar latencia, sincronización de cámaras a 30 FPS y estabilidad del lazo de control antes de desplegar políticas más exigentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet." No hay tabla de tasas de éxito por tarea ni comparativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 M de parámetros en safetensors (0,2 GB de repositorio), la huella en memoria es reducida y cabe holgadamente en GPUs consumer.
- GPU recomendadas: no disponible en la documentación; el comando de entrenamiento de LeRobot usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA con CUDA para entrenamiento.
- Cabe en GPU consumer: sí, por tamaño de modelo (51,7 M de parámetros); no se especifica modelo mínimo.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), integración con el ecosistema LeRobot; no se documentan vLLM, llama.cpp, Ollama ni TGI (no aplican a una política robótica).
- Latencia y throughput estimados: no disponibles; la ejecución está pensada para 30 FPS según la tasa del dataset, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado políticas ACT comparables en la información recibida, ni resultados de benchmarks que permitan una comparación cuantitativa con alternativas de la misma categoría (por ejemplo, otras políticas ACT o métodos de imitación como Diffusion Policy).

## Limitaciones y advertencias

- Tarea única: el modelo está entrenado exclusivamente para "put the cube on green gravity"; no generaliza a otras tareas sin reentrenamiento o fine-tuning.
- Dataset pequeño: 30 episodios y 22 346 fotogramas; la robustez ante cambios de iluminación, posiciones de objetos, distractores o variaciones de hardware no está evaluada.
- Sin resultados de evaluación publicados: no hay tasas de éxito que permitan estimar fiabilidad en producción.
- Dependencia de la configuración de hardware: requiere robot `so_follower` y dos cámaras con nombres `wrist` y `top` a 480x640 y 30 FPS; cambios en la configuración pueden degradar el rendimiento.
- Sin capacidades lingüísticas ni multimodales generales: no es un modelo de lenguaje y no debe usarse para tareas de texto, código o visión general.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; conviene revisar las obligaciones de la licencia en despliegues productivos.
- Riesgo de alucinación en el sentido de acciones incorrectas: como toda política de imitación, puede producir trayectorias fuera de distribución ante observaciones no vistas durante el entrenamiento.
- Sesgos conocidos: no documentados; al estar entrenado con datos de un único operador y entorno, puede heredar sesgos de la teleoperación (velocidad, estilo de agarre, posición inicial).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fabono/act_green_gravitary_2
- Dataset de entrenamiento: https://huggingface.co/datasets/fabono/green_gravity_20261216_134620
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=fabono/green_gravity_20261216_134620
- Artículo ACT (arXiv:2304.13705): https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference

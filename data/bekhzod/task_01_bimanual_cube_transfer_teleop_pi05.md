# Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05

## Resumen

Este repositorio contiene un ajuste fino (fine-tuning) de π₀.₅ (Pi05), un modelo Vision-Language-Action (VLA) desarrollado por Physical Intelligence y adaptado a la librería LeRobot de Hugging Face. El modelo base está diseñado para generalizar a entornos y situaciones no vistos durante el entrenamiento, y en este caso concreto se ha especializado en una tarea de manipulación bimanual: coger un cubo con el brazo izquierdo, dejarlo en el centro y colocarlo en una caja con el brazo derecho.

El ajuste lo publica el usuario Bekhzod y está pensado para controlar un robot Fairino de dos brazos equipado con tres cámaras (superior, izquierda y derecha). El modelo consume el estado de 14 articulaciones y tres imágenes RGB de 480x640, y produce un vector de acción de 14 dimensiones a 30 FPS. No es un modelo de lenguaje: es una política de imitación entrenada sobre 75 episodios de teleoperación (45.568 fotogramas).

Su relevancia radica en que ejemplifica el flujo actual de la robótica open source: partir de un VLA preentrenado de gran escala y especializarlo con un dataset pequeño y bien definido para una tarea concreta, todo ello con licencia Apache 2.0 y ejecutable mediante las herramientas estándar de LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-Language-Action (VLA) basada en π₀.₅ (Pi05), transformer multimodal con entrada visual y de estado |
| Parametros totales | 4.143.404.816 (≈4,14 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ventana de observación por paso de control) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ) |
| Idiomas soportados | no disponible (el modelo no procesa lenguaje natural como tarea principal; recibe una instrucción de tarea en texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Modelo base | lerobot/pi05_base |
| Tipo de robot | Fairino (bimanual) |
| Cámaras de entrada | top, left, right (3 x 480 x 640) |
| Dimensión de estado | 14 |
| Dimensión de acción | 14 |
| Frecuencia de control | 30 FPS |
| Tamaño del repositorio | 18,7 GB |

## Arquitectura y entrenamiento

El modelo es un VLA de tipo π₀.₅, la evolución del π₀ de Physical Intelligence orientada a la generalización en entornos abiertos. La implementación utilizada es la de LeRobot, adaptada del repositorio OpenPI. La política recibe como observación el estado articular (vector de 14 dimensiones) y tres flujos de imagen (cámaras superior, izquierda y derecha a 480x640) y emite directamente un vector de acción de 14 dimensiones, sin un módulo de planificación explícito separado.

El ajuste fino se realizó sobre el dataset `Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train`, compuesto por 75 episodios de teleoperación y 45.568 fotogramas a 30 FPS, con la instrucción de tarea "coger el cubo con el brazo izquierdo, dejarlo en el centro y colocarlo en la caja con el brazo derecho". La configuración de entrenamiento fue de 20.000 pasos, batch de 32, optimizador AdamW, tasa de aprendizaje 2,5e-5, semilla 1000 y LeRobot 0.6.1. No se documentan detalles sobre el dataset de preentrenamiento del modelo base ni sobre el uso de RLHF o DPO en esta especialización.

## Capacidades

- Control robótico bimanual: genera acciones de 14 dimensiones para un robot Fairino de dos brazos.
- Percepción visual multi-cámara: integra tres vistas simultáneas (superior, izquierda y derecha) para localizar objetos y planificar la manipulación.
- Ejecución de instrucciones de tarea en lenguaje natural: acepta una descripción textual de la tarea (por ejemplo, la cadena de pick-and-place bimanual) como condicionamiento.
- Manipulación pick-and-place: transferencia de un cubo entre brazos y colocación en una caja.
- Política de imitación: reproduce comportamientos aprendidos de teleoperación a 30 FPS.
- Integración con LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento matemático ni generación de texto general.

## Casos de uso

- Automatización de pick-and-place bimanual en líneas de montaje: el modelo ejecuta la secuencia completa (coger con brazo izquierdo, transferir al centro, colocar con brazo derecho) sobre un robot Fairino, sustituyendo la programación explícita de trayectorias por una política aprendida.
- Transferencia de piezas entre dos brazos: útil en celdas donde una sola mano no alcanza o donde se requiere pasar un objeto de un efector a otro; el modelo está entrenado exactamente para esa coordinación.
- Prototipado rápido de tareas de manipulación: al partir de `lerobot/pi05_base`, un equipo puede grabar 75 episodios propios y reajustar la política en 20.000 pasos para una tarea nueva, lo que reduce el coste frente a entrenar desde cero.
- Investigación en imitación bimanual: sirve como referencia reproducible (semilla, hiperparámetros y dataset públicos) para estudiar generalización de políticas VLA en tareas de coordinación de dos brazos.
- Clasificación y colocación en cajas (bin picking): el escenario entrenado incluye depositar el objeto en una caja, por lo que es directamente aplicable a tareas de empaquetado sencillas.
- Base para evaluación comparativa de VLAs: al ser un ajuste fino de π₀.₅ con licencia Apache 2.0, permite comparar el rendimiento de la política especializada frente al modelo base en la misma tarea.
- Demostraciones y docencia en robótica: el flujo `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política sin grabar episodios, lo que facilita demostraciones en laboratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 4,14 mil millones de parámetros, en FP16 el peso ronda los 8,3 GB, por lo que se necesita una GPU con al menos 12-16 GB para dejar margen a las tres imágenes de entrada y al resto del pipeline.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) o una A100/H100 son opciones razonables; una RTX 3090 (24 GB) también debería ser suficiente en FP16.
- ¿Cabe en GPU de consumo? Probablemente sí en tarjetas de 16 GB o más en FP16; no se documenta cuantización que reduzca el requisito.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución, `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput: no disponibles. El control opera a 30 FPS, pero no se publican tiempos de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05 | ≈4,14 mil M | VLA (π₀.₅ ajustado) | Apache 2.0 | Hugging Face | Especializado en tarea bimanual Fairino |
| lerobot/pi05_base | no disponible | VLA (π₀.₅ base) | no disponible en la información | Hugging Face | Modelo base sin especializar; generalista |
| π₀ (Pi0) de Physical Intelligence | no disponible | VLA | no disponible en la información | OpenPI (open source) | Predecesor de π₀.₅; menos orientado a generalización en entornos nuevos |

No se dispone de datos de rendimiento comparativo entre estas opciones en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: la política está entrenada para una única tarea (transferencia bimanual de un cubo a una caja) y un único tipo de robot (Fairino); no se espera que generalice a otras tareas sin reajuste.
- Sin evaluación publicada: no hay tasas de éxito en robot real, por lo que se desconoce su robustez ante cambios de posición de objetos, iluminación o distracciones.
- Dependencia de la configuración de cámaras: los nombres y la disposición de las cámaras (`top`, `left`, `right`) deben coincidir exactamente con los del entrenamiento; un montaje distinto degradará el rendimiento.
- Riesgo de sobreajuste al dataset: con solo 75 episodios, la variabilidad de escenarios es limitada y el modelo puede fallar fuera de la distribución de posiciones vistas.
- Sesgos: no documentados, pero al derivar de teleoperación humana puede heredar sesgos en la forma de ejecutar la tarea.
- Alucinación: no aplica en el sentido de generación de texto, pero la política puede producir acciones incorrectas o inseguras sin señal de confianza explícita.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base `lerobot/pi05_base` y de los datos de teleoperación.
- Uso en producción: requiere supervisión y protocolos de parada de seguridad, dado que no se documentan métricas de fiabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Bekhzod/TASK_01_bimanual_cube_transfer_teleop_pi05
- Dataset de entrenamiento: https://huggingface.co/datasets/Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Blog de π₀.₅ de Physical Intelligence: https://www.physicalintelligence.company/blog/pi05
- Repositorio OpenPI: https://github.com/Physical-Intelligence/openpi
- LeRobot (GitHub): https://github.com/huggingface/lerobot
- Guía de pi05 en LeRobot: https://huggingface.co/docs/lerobot/main/en/pi05
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Bekhzod/TASK_01_bimanual_cube_transfer_teleop_train
- Documentación de inferencia de LeRobot: https://huggingface.co/docs/lerobot/main/en/inference

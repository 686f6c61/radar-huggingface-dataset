# felsager/fineart_nist_v5_bs16_lora64_loralr5_lr01_progress_other05

## Resumen

FineART-VLA es una política robótica de extremo a extremo (visión-lenguaje-acción) construida sobre `lerobot/pi05_base` (π₀.₅) y publicada por el usuario felsager en el Hub de Hugging Face. El modelo combina una cabeza de lenguaje entrenada que predice la siguiente subtarea en lenguaje natural (Sistema 2) con un experto de acciones basado en flow matching que la ejecuta (Sistema 1), empleando aislamiento de conocimiento para proteger el VLM preentrenado. Este checkpoint concreto ha sido ajustado con LoRA sobre el dataset bimanual densamente anotado por subtareas `felsager/isaac_nist_v5`.

El checkpoint está especializado en tareas de ensamblaje de precisión tipo NIST (engranajes y clavijas de distintos tamaños) sobre un robot `ur5e_hand_e` con dos cámaras (`top` y `wrist`). Consume el estado del robot (10 dimensiones) y dos imágenes RGB de 480x640, y produce un vector de acción de 10 dimensiones a 30 FPS. Es relevante como ejemplo reproducible de ajuste LoRA de una política VLA de escala de 4.200 millones de parámetros para manipulación robótica de precisión.

El repositorio ocupa 196,2 GB y no registra descargas ni "likes" en el momento de la consulta. No se han publicado resultados de evaluación en robot real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política VLA sobre π₀.₅: VLM preentrenado con cabeza de lenguaje para subtareas (Sistema 2) y experto de acciones con flow matching (Sistema 1) |
| Parametros totales | 4.221.855.505 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |
| Modelo base | lerobot/pi05_base |
| Libreria | lerobot |
| Tipo de robot | ur5e_hand_e |
| Camaras | top, wrist (480x640, 30 FPS) |
| Entrada | observation.state (10,), observation.images.top (3, 480, 640), observation.images.wrist (3, 480, 640) |
| Salida | action (10,) |
| Tamano del repositorio | 196,2 GB |

## Arquitectura y entrenamiento

El modelo sigue el diseño FineART-VLA descrito en la model card: una política de extremo a extremo que extiende π₀.₅ añadiendo una cabeza de lenguaje entrenada para predecir la siguiente subtarea en lenguaje (Sistema 2) y un experto de acciones con flow matching que ejecuta esa subtarea (Sistema 1). El entrenamiento emplea aislamiento de conocimiento (knowledge insulation) para preservar las capacidades del VLM preentrenado durante el ajuste. El autor indica que el método procede de Scale AI y Hugging Face, con preentrenamiento intermedio sobre el dataset bimanual FineART con anotaciones densas de subtareas.

El ajuste de este checkpoint se realizó con LoRA (el nombre del repositorio indica LoRA de rango 64, learning rate de LoRA 5e-5 y learning rate de 0,01, aunque estos valores no se detallan en la tabla de configuración de la model card). La configuración de entrenamiento declarada es: 30.000 pasos, batch size 16, optimizador AdamW, learning rate 5e-5, semilla 0 y LeRobot 0.6.2. El dataset `felsager/isaac_nist_v5` contiene 2.300 episodios y 1.816.651 fotogramas a 30 FPS, con cinco tareas: "assemble the medium gear", "assemble the largest square peg", "assemble the largest round peg", "assemble the large gear" y "assemble the small gear".

## Capacidades

- Generación de acciones robóticas de 10 dimensiones a partir de estado propioceptivo e imágenes de dos cámaras.
- Predicción de subtareas en lenguaje natural como paso intermedio de planificación (Sistema 2) antes de la ejecución motora (Sistema 1).
- Ejecución de tareas de ensamblaje de precisión: engranajes de varios tamaños y clavijas cuadradas y redondas.
- Control de un brazo `ur5e_hand_e` con mano y dos vistas simultáneas (cenital y de muñeca).
- Política de imitación entrenada para operar a 30 FPS.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso conversacional: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Ensamblaje de engranajes en célula de fabricación: el modelo ejecuta la tarea "assemble the large gear" o "assemble the medium gear" recibiendo el estado del `ur5e_hand_e` y las imágenes `top` y `wrist`, adecuado porque fue ajustado específicamente sobre episodios de esas tareas en el dataset `isaac_nist_v5`.
- Inserción de clavijas de precisión (peg-in-hole): las tareas "assemble the largest square peg" y "assemble the largest round peg" corresponden a problemas clásicos de ensamblaje NIST; la vista de muñeca proporciona la realimentación visual necesaria para la alineación fina.
- Investigación en políticas VLA con planificación jerárquica: el modelo sirve como referencia reproducible para estudiar la descomposición Sistema 2 (subtarea en lenguaje) / Sistema 1 (flow matching) con aislamiento de conocimiento.
- Ajuste LoRA sobre nuevos datasets de manipulación: el repositorio documenta el comando `lerobot-train` partiendo de `lerobot/pi05_base`, lo que permite reentrenar con LoRA sobre conjuntos propios sin partir de cero.
- Evaluación comparativa de estrategias de ajuste: al ser un checkpoint LoRA de rango 64 sobre π₀.₅, es útil como punto de partida para comparar ajuste completo frente a LoRA en tareas de ensamblaje.
- Simulación y validación previa en Isaac: el dataset de entrenamiento se denomina `isaac_nist_v5`, por lo que el modelo encaja en flujos de trabajo que generan datos sintéticos en simulación antes de transferir a robot real.
- Despliegue mediante LeRobot: el comando `lerobot-rollout` con `--strategy.type=base` permite ejecutar la política en el robot sin grabar episodios, útil para pruebas de duración limitada (`--duration=60`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de orden de magnitud, un modelo de 4.221.855.505 parámetros en precisión completa (FP32) requeriría aproximadamente 16,9 GB solo para pesos; en BF16, unos 8,4 GB; en cuantización de 8 bits, unos 4,2 GB; en 4 bits, unos 2,1 GB. Estas cifras son estimaciones basadas en el número de parámetros y no proceden de la model card.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base` y `--policy.path=felsager/fineart_nist_v5_bs16_lora64_loralr5_lr01_progress_other05`). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a una política robótica de este tipo.
- Latencia y throughput estimados: no disponible. La frecuencia de los datos de entrenamiento es de 30 FPS (181.665 fotogramas en 2.300 episodios), pero no se publica latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| felsager/fineart_nist_v5_bs16_lora64_loralr5_lr01_progress_other05 | 4.221.855.505 | no disponible | sin evaluación publicada | gemma | Hugging Face, 0 descargas |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| FineART-VLA (referencia del método) | no disponible | no disponible | no disponible | no disponible | citado en la model card, sin enlace directo |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría. El único punto de comparación documentado es el modelo base `lerobot/pi05_base`, del que este checkpoint deriva mediante ajuste LoRA.

## Limitaciones y advertencias

- No hay evaluación en robot real publicada: no existe evidencia cuantitativa de tasa de éxito en ninguna de las cinco tareas.
- Especialización estrecha: el ajuste cubre únicamente cinco tareas de ensamblaje NIST sobre un robot `ur5e_hand_e` con configuración de cámaras `top` y `wrist`; no hay indicios de generalización a otros objetos, robots o disposiciones de cámara.
- Dependencia de la configuración de cámaras: los nombres e índices de cámara deben coincidir con las claves de observación del entrenamiento (`observation.images.top`, `observation.images.wrist`), según advierte la propia model card.
- Licencia `gemma`: impone restricciones de uso comercial y obligaciones de atribución según los términos de la licencia Gemma; conviene revisarlos antes de cualquier despliegue en producción.
- Riesgo de alucinación: no aplica en el sentido de generación de texto libre, pero la cabeza de lenguaje predice subtareas y puede producir una subtarea incorrecta o incoherente con el estado visual.
- Sesgos conocidos: no disponible.
- Limitaciones de idioma: no disponible; los idiomas soportados no están declarados.
- Idiomas y contexto: la longitud de contexto del VLM subyacente no está documentada en la información disponible.
- Tamaño del repositorio: 196,2 GB, lo que implica requisitos de almacenamiento y descarga considerables.
- Estado del repositorio: 0 descargas y 0 "likes", sin señales de validación por parte de la comunidad.
- Fecha de creación declarada: 2026-12-22, según los metadatos del Hub.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v5_bs16_lora64_loralr5_lr01_progress_other05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5
- Guía FineART-VLA de LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

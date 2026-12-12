# learner1119/ffw_sh5_n17_260820_left_eef_h50_abs_vis

## Resumen

Este repositorio contiene una política robótica de manipulación entrenada mediante fine-tuning de GR00T N1.7, el modelo fundacional de NVIDIA para robótica, sobre un conjunto de datos propio de pick and place. El autor, identificado como learner1119, ha adaptado el backbone Cosmos-Reason2-2B de GR00T para controlar el brazo izquierdo de un robot FFW-SH5 en espacio de tarea (end-effector) con acciones absolutas y un horizonte de 50 pasos. El resultado es un modelo de inferencia autocontenido que, dada una imagen de cámara y el estado del efector final, predice trayectorias de pose 9D más el cierre del gripper.

La relevancia de esta ficha es doble. Por un lado, documenta un caso real de fine-tuning de un modelo fundacional robótico sobre hardware concreto (FFW-SH5, pinza SH5), con una especificación de entrada/salida muy detallada que permite reproducir la integración. Por otro lado, expone un problema habitual en robótica: el modelo aún está en entrenamiento y los checkpoints publicados no son la versión final, con métricas de hold-out que se estabilizan en torno a 32-35 mm de error de posición.

El modelo no es un LLM conversacional ni un modelo multimodal de propósito general, sino una política de control (policy) que consume visión, estado propioceptivo y una instrucción de lenguaje ("pick and place") para producir acciones motoras. Su formato es safetensors dentro de la librería LeRobot, con un tamaño de repositorio de 76 GB que incluye múltiples checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GR00T N1.7 fine-tuned; backbone Cosmos-Reason2-2B (vision encoder + projector + diffusion action head) |
| Parametros totales | no disponible (backbone Cosmos-Reason2-2B; el resto de componentes no se detalla) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (horizonte de acción de 50 pasos = 2,5 s a 20 fps) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (instrucción de lenguaje fija: "pick and place") |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

La política parte de GR00T N1.7, cuyo backbone es Cosmos-Reason2-2B. El fine-tuning congela el LLM y entrena el encoder de visión, el projector, la cabeza de acción de difusión y la capa de normalización VL-LN (`tune_visual=True`). La representación de acción es `left_eef_9d` (posición xyz más rot6d) más `left_gripper` (escalar 0-1), ambas absolutas en el frame `arm_base_link`. El horizonte de acción es de 50 pasos, equivalentes a 2,5 s a 20 fps. La entrada de estado tiene 10 dimensiones (9 del efector final más el gripper) y la entrada visual es un único frame de `agentview` a 480×640.

El entrenamiento se realizó sobre `learner1119/260820_eef` v2.1, con 95 episodios de entrenamiento (41.857 frames) y 5 episodios de hold-out (índices 5, 6, 16, 65, 68). Se usó batch global de 64 en 4×A100 80GB (16 por GPU), 50.000 pasos, learning rate 1e-4 con schedule coseno, warmup 0.05, weight decay 1e-5 y state dropout 0.2. El embodiment tag es `NEW_EMBODIMENT`. No se menciona RLHF ni DPO; el proceso es aprendizaje por imitación sobre demostraciones.

## Capacidades

- Generación de trayectorias de pose del efector final izquierdo (xyz + rot6d) en espacio absoluto.
- Predicción del cierre del gripper SH5 como escalar 0-1 absoluto.
- Condicionamiento por instrucción de lenguaje (etiqueta "pick and place").
- Consumo de un frame de vídeo de cámara `agentview` (480×640) como entrada visual.
- Consumo de estado propioceptivo de 10 dimensiones (pose 9D + gripper).
- Salida de chunks de 50 acciones (2,5 s a 20 fps) para control en bucle abierto por chunk.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM; es una política de control.

## Casos de uso

- Pick and place en laboratorio con brazo FFW-SH5: el modelo recibe la imagen de `agentview` y el estado del efector, y devuelve un chunk de 50 poses objetivo para que el controlador de bajo nivel ejecute la trayectoria. Es adecuado porque la representación absoluta en `arm_base_link` evita derivas acumuladas.
- Desarrollo de código de inferencia contra un formato I/O estable: `checkpoint-1000` se publicó explícitamente para escribir el código de integración antes de que exista el modelo final. Útil para equipos que necesitan paralelizar ingeniería y entrenamiento.
- Evaluación comparativa de checkpoints en bucle cerrado: el autor sugiere probar `checkpoint-19000`, `checkpoint-11000` y `checkpoint-27000`, lo que permite montar un banco de pruebas de robustez frente a sobreajuste.
- Investigación en representaciones de acción: al existir una contraparte en espacio de articulaciones (`ffw_sh5_n17_260820_left_h50_abs_vis`) con los mismos datos e hiperparámetros, se puede comparar EEF frente a joints de forma controlada.
- Reentrenamiento sobre nuevo hardware: el `modality.json` y el fichero de configuración de modalidad permiten reutilizar el pipeline con otro embodiment tag.
- Docencia y reproducción de fine-tuning de modelos fundacionales robóticos: la model card documenta hiperparámetros, dataset y métricas de hold-out con suficiente detalle para replicar el experimento en 4×A100.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque no aplican a una política de control. Las métricas disponibles son errores de hold-out sobre 5 episodios (1.000 muestras):

| Checkpoint | Error de posición | Error de rotación | Error absoluto de gripper | Nota |
|---|---|---|---|---|
| checkpoint-5000 | 39,3 mm | 6,24° | 0,088 | intermedio |
| checkpoint-7000 | 32,5 mm | 5,89° | 0,105 | mejor al subirse |
| checkpoint-11000 | 31,5 mm | 6,27° | 0,105 | menor error de posición |
| checkpoint-13000 | 32,8 mm | 5,77° | 0,095 | — |
| checkpoint-14000 | 32,5 mm | 5,66° | 0,102 | — |
| checkpoint-17000 | 33,6 mm | 5,46° | 0,100 | — |
| checkpoint-19000 | 32,7 mm | 5,41° | 0,092 | menor error de rotación |
| checkpoint-27000 | 33,6 mm | 5,41° | 0,097 | — |
| checkpoint-18000 | 32,6 mm | 5,93° | 0,102 | menor MSE xyz (541 mm² por eje) |
| checkpoint-50000 | 34,4 mm | 5,83° | 0,096 | error de train 4,7 mm |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El entrenamiento usó 4×A100 80GB con 16 muestras por GPU, lo que sugiere que la inferencia de un solo paso cabe holgadamente en una GPU de 24 GB, pero no se confirma en la información.
- GPU recomendadas: A100 80GB para entrenamiento; para inferencia se puede intentar en RTX 4090 (24 GB) o superiores, sin dato confirmado.
- Cabe en GPU de consumo: probablemente sí en RTX 4090 y RTX 3090, pero no verificado.
- Opciones de despliegue: LeRobot (librería nativa del repo); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a una política de control.
- Latencia y throughput: no disponibles. El chunk de 50 pasos a 20 fps implica que cada inferencia cubre 2,5 s de ejecución, pero no se da el tiempo de cómputo por inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / horizonte | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (GR00T N1.7 fine-tuned EEF) | backbone 2B | horizonte 50 pasos | 31,5-34,4 mm error posición hold-out | apache-2.0 | Hugging Face |
| `learner1119/ffw_sh5_n17_260820_left_h50_abs_vis` (contraparte joints) | backbone 2B | horizonte 50 pasos | no disponible en la información | apache-2.0 | Hugging Face |
| GR00T N1.7 base (NVIDIA) | backbone 2B | no disponible | no disponible | no disponible en la información | no disponible en la información |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo en entrenamiento: el autor indica explícitamente que ningún checkpoint publicado es la elección final.
- Métricas de hold-out planas (32-35 mm) desde el paso 11k mientras el error de train sigue bajando (4,7 mm en el paso 50k), lo que indica sobreajuste y hace que las métricas offline no discriminen entre checkpoints.
- El error de posición de 31-34 mm es considerable para tareas de precisión; puede ser insuficiente para pick and place fino.
- El modelo está especializado en una única instrucción ("pick and place") y un único embodiment (brazo izquierdo FFW-SH5); no generaliza a otras tareas sin reentrenamiento.
- La salida de rotación no es exactamente ortonormal, por lo que es obligatorio reortogonalizar antes de resolver cinemática inversa.
- El estado de entrada debe ser la cinemática directa de las articulaciones medidas en el mismo frame y layout; un error de frame invalida las predicciones.
- No hay información sobre sesgos, alucinación en el sentido lingüístico, ni comportamiento fuera de distribución.
- Licencia apache-2.0 permite uso comercial, pero el modelo base GR00T N1.7 puede tener condiciones adicionales no detalladas en esta información.
- El repositorio ocupa 76 GB por incluir múltiples checkpoints; conviene descargar solo el checkpoint deseado.

## Enlaces

- Hugging Face: https://huggingface.co/learner1119/ffw_sh5_n17_260820_left_eef_h50_abs_vis
- Contraparte en espacio de articulaciones: https://huggingface.co/learner1119/ffw_sh5_n17_260820_left_h50_abs_vis
- Dataset: https://huggingface.co/datasets/learner1119/260820_eef
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código o demos adicionales.

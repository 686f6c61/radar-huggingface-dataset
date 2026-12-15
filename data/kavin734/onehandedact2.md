# kavin734/onehandedact2

## Resumen

`kavin734/onehandedact2` es una política de imitación robótica entrenada con el método Action Chunking with Transformers (ACT), una arquitectura de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. El modelo lo publica el usuario kavin734 en el Hub de Hugging Face y se ha entrenado y exportado con LeRobot, la librería de aprendizaje automático para robótica real de Hugging Face.

La política está especializada en una única tarea, "pick up the cube", y consume el estado del robot (vector de 8 dimensiones) junto con dos cámaras de 360x360 píxeles (`right` y `overview`) para producir un vector de acción de 8 dimensiones. Con 51.775.112 parámetros y un tamaño de repositorio de 0,2 GB, es un modelo compacto orientado a inferencia en tiempo real sobre hardware de robótica de sobremesa, no a despliegue en servidores de GPU de gran escala.

Su relevancia es acotada: se trata de un artefacto de investigación reproducible que documenta un pipeline completo de LeRobot (dataset de 148 episodios y 40.039 fotogramas a 30 FPS, configuración de entrenamiento y comandos de rollout), útil como referencia para quien quiera entrenar o adaptar políticas ACT, pero sin evaluación publicada ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación basada en transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 51.775.112 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no aplica: entrada y salida son tensores de estado y acción) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería `lerobot`) |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice un chunk de acciones de corto horizonte en lugar de una acción por paso, lo que reduce el error de acumulación y mejora la estabilidad del control. La política combina observaciones visuales de dos cámaras (`observation.images.right` y `observation.images.overview`, ambas de 3x360x360) con el estado propioceptivo del robot (`observation.state`, vector de 8 componentes) y emite un vector `action` de 8 componentes. El modelo está marcado como `specialist`, es decir, entrenado para una tarea y un robot concretos.

El entrenamiento se realizó sobre el dataset `kavin734/onehandedsort`: 148 episodios, 40.039 fotogramas a 30 FPS, con la tarea "pick up the cube". La configuración registrada en la model card es de 70.000 pasos de entrenamiento, batch size 24, optimizador AdamW, learning rate 1e-05, semilla 1000 y LeRobot 0.7.0. No se documenta el número total de tokens ni composición de dataset más allá de esas cifras, ni si hubo fases de refinamiento posteriores al ajuste por imitación supervisada.

## Capacidades

- Control robótico por imitación para la tarea "pick up the cube" a partir de dos vistas de cámara y el estado del robot.
- Predicción de chunks de acción (8 dimensiones) a partir de observaciones multimodales (visión y propiocepción).
- Ejecución en bucle cerrado mediante `lerobot-rollout` con la estrategia `base`, sin grabación de episodios.
- Integración nativa con el ecosistema LeRobot: entrenamiento con `lerobot-train`, reproducción con `lerobot-rollout` y visualización del dataset asociado.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni soporte multilingüe: su ámbito es exclusivamente el control motor.

## Casos de uso

- Reproducción de una política de referencia en un robot de un solo brazo: el modelo sirve para validar el pipeline completo de LeRobot (calibración de cámaras, puerto del robot y claves de observación) antes de entrenar políticas propias.
- Recogida de cubos en entornos de laboratorio: la tarea "pick up the cube" con dos cámaras permite montar una celda de pick-and-place de un solo objeto como banco de pruebas de agarre y aproximación.
- Base para fine-tuning con datos propios: el checkpoint se puede reentrenar con `lerobot-train` sobre un dataset nuevo del mismo tipo de robot, reutilizando la configuración de 70.000 pasos, batch 24 y learning rate 1e-05 como punto de partida.
- Docencia y formación en aprendizaje por imitación: al incluir dataset, configuración de entrenamiento y comandos de ejecución, es un ejemplo completo de flujo ACT de principio a fin.
- Comparación de métodos de imitación: sirve como línea base ACT frente a otras políticas de LeRobot (por ejemplo, difusión) sobre la misma tarea y el mismo robot.
- Automatización de tareas repetitivas de manipulación de un único objeto en un puesto de trabajo acotado, siempre que el entorno coincida con las condiciones de entrenamiento (posición de cámaras, iluminación y robot).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que aún no se han proporcionado resultados de evaluación en robot real para esta política ("No evaluation results have been provided for this policy yet"), por lo que no consta tasa de éxito, número de ensayos ni condiciones de prueba.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentación. Con 51,8 millones de parámetros en safetensors y un repositorio de 0,2 GB, el peso en memoria es reducido; la mayor parte del coste proviene de procesar dos imágenes de 360x360 por paso de control a 30 FPS.
- GPU recomendadas: no disponibles. El comando de entrenamiento de la model card usa `--policy.device=cuda`, lo que implica una GPU NVIDIA para entrenar; para inferencia no se especifica dispositivo.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del modelo, aunque no hay datos publicados de consumo de VRAM ni de latencia que lo confirmen.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=kavin734/onehandedact2` y `--strategy.type=base`), más `lerobot-train` para reentrenamiento. No se documentan exportaciones a ONNX, TensorRT, llama.cpp, vLLM, TGI ni Ollama, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La ejecución está pensada para control en tiempo real a 30 FPS, pero no se publican mediciones.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de políticas comparables en la información proporcionada, por lo que la comparación cuantitativa no está disponible. A modo de referencia estructural, dentro del ecosistema LeRobot existen otras políticas de imitación (por ejemplo, políticas de difusión) que comparten el mismo formato de observaciones y acciones, pero no se han encontrado cifras que permitan compararlas con `kavin734/onehandedact2`.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kavin734/onehandedact2 | 51.775.112 | no aplica | sin evaluación publicada | no disponible | Hugging Face Hub |
| Otras políticas ACT de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |
| Políticas de difusión de LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face Hub |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles. Al ser una política de imitación entrenada con 148 episodios de una única tarea, hereda las condiciones de ese dataset (posiciones, iluminación y configuración de cámaras concretas).
- Riesgo de alucinación: no aplica en el sentido habitual, pero sí existe riesgo de generalización pobre fuera de la distribución de entrenamiento; no hay evaluación que lo cuantifique.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa texto. Las entradas deben respetar exactamente las claves y formas documentadas (`observation.state` de 8, dos imágenes de 3x360x360) y la salida es un vector de acción de 8.
- Restricciones de licencia: la licencia figura como "no disponible" tanto en el Hub como en la model card ("More Information Needed"), por lo que no se puede asumir uso comercial sin contactar con el autor.
- Caveats para producción: no hay resultados de evaluación en robot real, el modelo está marcado como `specialist` para un robot y una tarea concretos, y el repositorio no incluye demo ni vídeo de funcionamiento. Cualquier despliegue en producción requeriría validación propia de tasa de éxito y de robustez ante cambios de entorno.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kavin734/onehandedact2
- Dataset de entrenamiento: https://huggingface.co/datasets/kavin734/onehandedsort
- Visualización del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=kavin734/onehandedsort
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento de políticas: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference

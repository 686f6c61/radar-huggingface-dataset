# Jaward/d1-act-policy

## Resumen

d1-act-policy es una política de imitación entrenada con el método Action Chunking with Transformers (ACT), publicado en el paper arXiv:2304.13705, y empaquetada con la librería LeRobot de Hugging Face. El modelo lo ha entrenado el usuario Jaward para el robot humanoide BeingBeyond D1 y predice trozos cortos de acciones (action chunks) a partir de observaciones visuales y propioceptivas, en lugar de generar acciones paso a paso. Con 51,68 millones de parámetros y un repositorio de 0,6 GB, es un modelo compacto orientado a control robótico en tiempo real.

El problema que resuelve es el de la manipulación robótica aprendida por imitación: a partir de 50 episodios teleoperados (7557 fotogramas a 10 FPS) el modelo aprende a mapear dos vistas de cámara (izquierda y derecha, 480x640) más un vector de estado de 14 dimensiones a un vector de acción de 12 dimensiones. No es un modelo de lenguaje: no genera texto ni razona en lenguaje natural, sino que produce comandos motores continuos.

Su relevancia es doble. Por un lado, demuestra el flujo completo de LeRobot 0.7.1 para entrenar y desplegar políticas ACT en hardware real. Por otro, sirve como referencia práctica de un pipeline de imitación de extremo a extremo con un dataset pequeño, útil para quienes quieran replicar el proceso en su propio robot. La licencia del repositorio es Apache 2.0, aunque la model card deja el campo de licencia como "More Information Needed".

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer ACT (Action Chunking with Transformers), política de imitación |
| Parámetros totales | 51.682.956 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación definida por la configuración de entrenamiento) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 (el campo de licencia de la model card figura como "More Information Needed") |
| Formato de pesos | safetensors |
| Librería | LeRobot 0.7.1 |
| Tipo de robot | beingbeyond_d1 |
| Cámaras | left, right (3x480x640 cada una) |
| Entrada de estado | observation.state, forma (14,) |
| Salida de acción | action, forma (12,) |
| Pipeline | robotics |
| Descargas | 31 |
| Likes | 0 |
| Tamaño del repositorio | 0,6 GB |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que combina un codificador visual (las dos cámaras se procesan como imágenes de 3x480x640), un codificador del estado propioceptivo de 14 dimensiones y un transformer que predice un chunk de acciones de 12 dimensiones. La innovación central del método es predecir secuencias cortas de acciones en lugar de una sola acción por paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. El modelo sigue el esquema estándar de ACT implementado en LeRobot, sin variantes documentadas por el autor.

El entrenamiento se realizó sobre el dataset Jaward/d1-act-data: 50 episodios, 7557 fotogramas a 10 FPS, con la tarea etiquetada como "ACT Data". La configuración reportada es de 20.000 pasos, batch size 8, optimizador AdamW, learning rate 1e-05 y semilla 1000, ejecutado con LeRobot 0.7.1. No se documenta composición del dataset más allá del número de episodios y fotogramas, ni si hubo aumentos de datos, RLHF/DPO (no aplicable en imitación) o técnicas adicionales de regularización. Tampoco se especifica la política de decodificación temporal ni el tamaño del chunk de acciones.

## Capacidades

- Control robótico por imitación: genera comandos de acción de 12 dimensiones para el robot BeingBeyond D1 a partir de observaciones multimodales.
- Percepción visual estéreo: procesa dos cámaras (left y right) a 480x640, lo que permite cierto grado de percepción de profundidad y oclusión.
- Fusión de estado propioceptivo: incorpora un vector de estado de 14 dimensiones junto con las imágenes.
- Predicción de chunks de acción: emite secuencias cortas de acciones, lo que mejora la suavidad y reduce el error acumulado frente a políticas paso a paso.
- Ejecución en tiempo real: diseñado para rollout continuo con `lerobot-rollout` sobre hardware físico.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento en lenguaje natural ni capacidades multilingües.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Manipulación robótica de laboratorio: el modelo ejecuta tareas aprendidas de teleoperación sobre el robot D1, adecuado para prototipos de investigación en los que se quiere validar una política ACT con un dataset pequeño de 50 episodios.
- Replicación de pipelines de imitación: sirve como referencia para equipos que quieran entrenar su propia política ACT con LeRobot, ya que la model card documenta el comando `lerobot-train` completo y la configuración exacta usada.
- Evaluación de hardware BeingBeyond D1: permite probar el robot con una política preentrenada antes de invertir en la grabación de un dataset propio, usando `lerobot-rollout` con `--strategy.type=base`.
- Docencia y formación: útil en cursos de robótica aprendida para mostrar el ciclo completo grabación-calibración-entrenamiento-despliegue con un modelo de solo 51,7 M de parámetros.
- Benchmark interno de políticas: al ser un modelo pequeño y con configuración conocida, sirve como línea base contra la que comparar políticas propias en el mismo robot y tarea.
- Investigación en action chunking: permite estudiar el efecto del tamaño del chunk y del número de episodios en la tasa de éxito, aunque el autor no publica resultados de evaluación.
- Prototipado rápido en entornos controlados: con 0,6 GB de pesos, se puede cargar y ejecutar en una estación de trabajo con GPU consumer, lo que facilita iteraciones rápidas antes de pasar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("No evaluation results have been provided for this policy yet"), por lo que no hay tasas de éxito, métricas de error de acción ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 51,7 M de parámetros en fp32, los pesos ocupan aproximadamente 207 MB; en fp16, unos 103 MB. A ello hay que sumar el coste de los dos codificadores visuales para imágenes de 480x640, que es el componente dominante en memoria.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM debería ser suficiente para inferencia en fp16; una RTX 3060, RTX 4060 o RTX 4090 son opciones razonables. Para entrenamiento, se recomienda al menos una RTX 3090 o A100 por el batch size 8 y las imágenes de alta resolución.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 8 GB o más, aunque el dato exacto no está publicado.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para ejecución en robot y `lerobot-train` para reentrenamiento). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La tasa de control del dataset es de 10 FPS, lo que da una referencia del ritmo al que se grabó la política, pero no se publica latencia de inferencia medida.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / observación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Jaward/d1-act-policy | 51,68 M | ACT (imitación) | 2 cámaras 480x640 + estado (14,) | Apache 2.0 | Hugging Face, LeRobot |
| Políticas ACT de LeRobot (genéricas) | ~50 M típicamente | ACT | Configurable según robot | Apache 2.0 | Hugging Face, LeRobot |
| Diffusion Policy (referencia) | No disponible | Política por difusión | Configurable | No disponible | Repositorios de investigación |

No se dispone de datos de rendimiento comparativos entre estas alternativas en la información proporcionada. La comparación se limita a parámetros, tipo de política y licencia; no hay benchmarks públicos que permitan ordenar estos modelos por tasa de éxito en la misma tarea.

## Limitaciones y advertencias

- Sesgos conocidos: al entrenarse con solo 50 episodios de un único operador y una única tarea ("ACT Data"), la política puede sobreajustarse a las condiciones de iluminación, posiciones de objetos y estilo de teleoperación del dataset.
- Riesgo de alucinación: en robótica, el equivalente es la generación de acciones no válidas o inseguras cuando la observación se sale de la distribución de entrenamiento; no hay evaluación publicada que acote este riesgo.
- Limitaciones de contexto e idioma: no es un modelo de lenguaje, por lo que no aplican idiomas ni ventanas de contexto textuales; la ventana efectiva depende de la configuración de ACT en LeRobot, no documentada aquí.
- Restricciones de licencia: el repositorio declara Apache 2.0, pero la model card deja el campo de licencia como "More Information Needed"; conviene confirmar con el autor antes de un uso comercial.
- Caveat para producción: no hay resultados de evaluación en robot real, por lo que la tasa de éxito es desconocida. El modelo está pensado para investigación y prototipado, no para despliegue en producción sin una validación exhaustiva.
- Dependencia de hardware concreto: la política está entrenada para el robot beingbeyond_d1 con dos cámaras concretas; no es portable directamente a otros robots sin reentrenamiento.
- Dataset pequeño: 7557 fotogramas a 10 FPS equivalen a unos 12,6 minutos de datos, lo que limita la diversidad de escenarios cubiertos.
- Sin cuantizaciones publicadas: no se ofrecen versiones GGUF u otras, lo que limita el despliegue en entornos con recursos muy restringidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jaward/d1-act-policy
- Dataset de entrenamiento: https://huggingface.co/datasets/Jaward/d1-act-data
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=Jaward/d1-act-data
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Referencia rápida de comandos: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia (rollout): https://huggingface.co/docs/lerobot/main/en/inference

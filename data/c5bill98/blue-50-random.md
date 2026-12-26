# c5bill98/blue-50-random

## Resumen

`c5bill98/blue-50-random` es una política de imitación robótica entrenada con el método ACT (Action Chunking with Transformers) y publicada en el Hub mediante la librería LeRobot. El modelo aprende a partir de demostraciones teleoperadas y predice fragmentos cortos de acciones (chunks) en lugar de pasos individuales, una formulación que reduce el error de acumulación en tareas de manipulación.

El entrenamiento se realizó sobre el dataset `c5bill98/blue-50-random`, compuesto por 50 episodios, 18 519 fotogramas a 30 FPS y una única tarea: "Grab the blue octagon". La política está asociada al robot `so_follower` y consume dos cámaras (wrist y top) de 480x640 junto con un vector de estado de 6 dimensiones, produciendo acciones también de 6 dimensiones.

Su relevancia es acotada: no es un modelo de propósito general, sino un ejemplo reproducible de un pipeline de aprendizaje por imitación end-to-end con LeRobot, útil para desarrolladores que quieran evaluar el flujo completo (grabación, entrenamiento y rollout) con un punto de partida de bajo coste y tamaño de repo de 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con codificador visual y decodificador de chunks de acción |
| Parametros totales | 42.951.046 (según metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; ventana de observación fija por diseño del método) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; la tarea es "Grab the blue octagon") |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Detalles adicionales de entrada y salida:

| Dirección | Feature | Tipo | Shape |
|---|---|---|---|
| Entrada | `observation.state` | STATE | `(6,)` |
| Entrada | `observation.images.wrist` | VISUAL | `(3, 480, 640)` |
| Entrada | `observation.images.top` | VISUAL | `(3, 480, 640)` |
| Salida | `action` | ACTION | `(6,)` |

## Arquitectura y entrenamiento

ACT combina un backbone de visión con un transformer que mapea observaciones (dos imágenes RGB de 480x640 más un estado de 6 dimensiones) a chunks de acciones de 6 dimensiones. En lugar de predecir una acción por paso de control, el modelo genera una secuencia corta de acciones de forma conjunta, lo que atenúa el问题是 de compounding errors característico de las políticas de imitación paso a paso. La configuración concreta de capas, dimensiones de atención y número de pasos del chunk no se detalla en la información disponible.

El entrenamiento se realizó con LeRobot 0.7.2: 100 000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000. El dataset de origen contiene 50 episodios y 18 519 fotogramas a 30 FPS para la tarea "Grab the blue octagon". No se menciona el uso de RLHF, DPO ni proceso de alineación alguno, lo cual es esperable en un método de aprendizaje por imitación supervisada. Tampoco se especifica el número de tokens de entrenamiento (no aplicable) ni la composición detallada del dataset más allá del robot, cámaras y tarea.

## Capacidades

- Control robótico por imitación: genera acciones de 6 dimensiones para el robot `so_follower` a partir de estado y dos vistas de cámara.
- Predicción de chunks de acción, una secuencia corta por inferencia en lugar de un único paso.
- Procesamiento visual multimodal: dos flujos de imagen (muñeca y vista superior) a resolución 480x640.
- Ejecución de una tarea concreta: recoger el octógono azul ("Grab the blue octagon").
- Integración con el ecosistema LeRobot: compatible con `lerobot-rollout` y `lerobot-train`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes o multilingüismo.

## Casos de uso

- Reproducción de un pipeline de imitación completo: usar el modelo y su dataset asociado para recorrer íntegramente el flujo de LeRobot (grabación, entrenamiento con `lerobot-train` y despliegue con `lerobot-rollout`) como caso de referencia de 100 000 pasos y 50 episodios.
- Validación de hardware y calibración de `so_follower`: ejecutar el rollout durante 60 segundos con las dos cámaras configuradas para verificar que la cadena estado-cámara-acción funciona antes de entrenar políticas propias.
- Referencia base en tareas de pick-and-place simple: comparar la tasa de éxito de políticas propias sobre la tarea "Grab the blue octagon" usando este checkpoint como línea base.
- Estudio de datos sintéticos o "random": el nombre del dataset (`blue-50-random`) sugiere demostraciones con posicionamiento aleatorio; puede utilizarse para analizar la sensibilidad de ACT a la variabilidad de posiciones iniciales.
- Docencia y formación en robótica de imitación: el repositorio de 0,2 GB y los 43 M de parámetros lo hacen adecuado para laboratorios donde se enseña el bucle completo de teleoperación-aprendizaje-ejecución.
- Benchmark interno de latencia de inferencia: al ser una política compacta con dos flujos visuales, sirve para medir el coste por paso de un transformer de acción sobre hardware consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación en robot real ("_No evaluation results have been provided for this policy yet._").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Con 42,95 M de parámetros en safetensors, los pesos ocupan aproximadamente 0,17 GB en fp32 (unas decenas de MB en fp16), por lo que el cuello de botella no es la memoria de pesos sino la inferencia de los dos codificadores visuales a 480x640.
- GPU recomendadas: no disponibles en la documentación. La configuración de entrenamiento emplea `--policy.device=cuda`, lo que implica GPU NVIDIA durante el entrenamiento.
- Cabe en GPU consumer: por tamaño de parámetros, sí; no hay una lista oficial de modelos verificados.
- Opciones de despliegue: `lerobot-rollout` con `--policy.path=c5bill98/blue-50-random` (documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El control se diseña para ejecutarse a 30 FPS, coincidiendo con la tasa del dataset, pero no se publica latencia medida.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de este modelo ni de alternativas comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa. Como referencia estructural, el método ACT y los pipelines de LeRobot están documentados en los enlaces de la sección siguiente; no se aportan cifras de terceros que permitan una tabla fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `c5bill98/blue-50-random` | 42,95 M | no aplica | sin evaluación publicada | no disponible | Hugging Face Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no declarada: la model card marca "License: [More Information Needed]" y el Hub no informa de licencia. No se debe asumir uso comercial permitido.
- Tarea única y estrecha: entrenado exclusivamente para "Grab the blue octagon"; no generaliza a otras tareas fuera de la distribución de sus 50 episodios.
- Sobreajuste al montaje de hardware: la política espera exactamente `observation.state` de 6 dimensiones y dos cámaras en claves `wrist` y `top` a 480x640; los nombres e índices de cámara deben coincidir.
- Sin resultados de evaluación: no hay tasa de éxito medida en robot real, por lo que el rendimiento en producción es desconocido.
- Sesgos conocidos: no disponibles. En políticas de imitación el sesgo proviene de las demostraciones del operador y de las condiciones de iluminación/posición del dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo equivalente es la deriva de la política ante observaciones fuera de distribución.
- Restricciones de idioma y contexto: no aplica; el modelo no procesa lenguaje natural salvo la cadena de tarea que se le pasa en el rollout.
- Advertencia operativa: el comando de ejemplo usa `--strategy.type=base`, que no graba episodios, y sin `--duration` la política se ejecuta indefinidamente; en un robot físico esto implica riesgo de colisión si no se supervisa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/c5bill98/blue-50-random
- Dataset de entrenamiento: https://huggingface.co/datasets/c5bill98/blue-50-random
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=c5bill98/blue-50-random
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Chuleta de comandos CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de rollout e inferencia: https://huggingface.co/docs/lerobot/main/en/inference

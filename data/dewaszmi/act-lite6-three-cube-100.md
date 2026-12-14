# dewaszmi/act-lite6-three-cube-100

## Resumen

`dewaszmi/act-lite6-three-cube-100` es una política de robótica basada en ACT (Action Chunking with Transformers), un método de aprendizaje por imitación que predice fragmentos cortos de acciones en lugar de pasos individuales. Lo publica el usuario de Hugging Face `dewaszmi` y se ha entrenado y empaquetado con la librería LeRobot de Hugging Face. El modelo resuelve una tarea concreta de manipulación: colocar cubos rojo, azul y verde en sus parches objetivo correspondientes, usando un robot simulado de tipo `lite6_sim` con dos cámaras (`front` y `side`).

La relevancia de esta ficha es acotada: no es un modelo de lenguaje generalista, sino un checkpoint de política robótica de aproximadamente 51,67 millones de parámetros, entrenado sobre 100 episodios y 247.000 fotogramas a 50 FPS, con una ventana de observación que combina el estado del robot (vector de 7 dimensiones) y dos imágenes RGB de 384x384. Su interés práctico está en servir como ejemplo reproducible de un flujo completo de imitación en LeRobot y como punto de partida para tareas de pick-and-place en simulación.

El modelo se distribuye bajo licencia Apache 2.0 en formato safetensors, con un tamaño de repositorio de 0,2 GB. No dispone de resultados de evaluación publicados ni de métricas de éxito en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), política de imitación con codificador visual y transformer |
| Parametros totales | 51.670.663 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; ventana de observación por paso, sin contexto textual) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión de entrenamiento; no se documentan cuantizaciones) |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

ACT es un método de aprendizaje por imitación que predice "chunks" de acciones de longitud fija en lugar de una única acción por paso, lo que reduce el error de acumulación y mejora la estabilidad en tareas de manipulación. La política consume dos entradas visuales (`observation.images.front` y `observation.images.side`, ambas de 3x384x384) y un vector de estado del robot de 7 dimensiones (`observation.state`), y produce un vector de acción también de 7 dimensiones. El entrenamiento se realizó con LeRobot 0.6.1, 66.000 pasos, batch size 16, optimizador AdamW, learning rate 1e-05 y semilla 1000.

El dataset de entrenamiento es `dewaszmi/lite6-three-cube-100`, con 100 episodios, 247.000 fotogramas a 50 FPS y la tarea "Place the red, blue, then green cubes on their matching colored target patches". No se documenta el número de tokens ni composición de datos al no tratarse de un modelo de lenguaje, ni se menciona RLHF, DPO u otras técnicas de alineación. No se describen innovaciones adicionales más allá del propio mecanismo de action chunking de ACT.

## Capacidades

- Control robótico de manipulación mediante imitación: genera acciones de 7 dimensiones a partir de estado y dos vistas de cámara.
- Predicción de chunks de acciones (action chunking) para tareas de pick-and-place.
- Procesamiento visual con dos cámaras RGB de 384x384 (`front` y `side`).
- Ejecución de una tarea específica: colocar cubos rojo, azul y verde en sus parches objetivo.
- Integración con el ecosistema LeRobot mediante `lerobot-rollout` y `lerobot-train`.
- No soporta tool calling, function calling, agentes multi-paso, razonamiento textual, generación de código ni capacidades multilingües.
- No dispone de modo de razonamiento (thinking) ni de capacidades de audio.

## Casos de uso

- Pick-and-place en simulación: ejecutar la política sobre el robot `lite6_sim` con `lerobot-rollout` para completar la tarea de colocar los tres cubos en sus parches, usando las dos cámaras configuradas como entradas.
- Punto de partida para reentrenamiento: usar el checkpoint como base y volver a entrenar con `lerobot-train` sobre un dataset propio, cambiando la tarea o el robot, gracias a que la configuración de entrenamiento está documentada (66.000 pasos, AdamW, lr 1e-05).
- Validación de pipelines de imitación: servir como referencia reproducible para comprobar que la instalación de LeRobot, la calibración de cámaras y el formato de observaciones funcionan correctamente antes de escalar a tareas más complejas.
- Benchmark interno de políticas ACT: comparar el rendimiento de nuevas variantes de ACT o de otros métodos de imitación frente a este checkpoint en la misma tarea y dataset.
- Docencia y demostración de action chunking: ilustrar cómo un transformer de ~51,7 M de parámetros aprende una política visuomotora a partir de 100 episodios teleoperados.
- Integración en flujos de evaluación de robótica simulada: conectar el modelo a un entorno `lite6_sim` para medir tasas de éxito propias, ya que el autor no ha publicado resultados de evaluación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,67 M de parámetros en safetensors y un repositorio de 0,2 GB, el peso del modelo es reducido y cabe holgadamente en GPUs de consumo, aunque no se documenta el consumo exacto en inferencia.
- GPU recomendadas: no disponibles en la información proporcionada; el comando de entrenamiento de la model card usa `--policy.device=cuda`, por lo que se asume GPU NVIDIA para entrenamiento.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del checkpoint (0,2 GB) y los 51,67 M de parámetros, aunque no se especifican modelos concretos.
- Opciones de despliegue: LeRobot (`lerobot-rollout` para inferencia y `lerobot-train` para entrenamiento). No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. La model card menciona una tasa de captura del dataset de 50 FPS y un ejemplo de rollout con cámaras a 30 FPS, pero no se reportan métricas de latencia de la política.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. Como referencia cualitativa, otras políticas de imitación del ecosistema LeRobot (por ejemplo, variantes de ACT o Diffusion Policy) podrían ser alternativas, pero no se aportan datos de parámetros, contexto, rendimiento ni licencia para establecer una comparativa rigurosa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dewaszmi/act-lite6-three-cube-100 | 51.670.663 | No aplica | No disponible | Apache 2.0 | Hugging Face |
| Alternativas LeRobot (ACT, Diffusion Policy) | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No hay resultados de evaluación publicados: no se conoce la tasa de éxito real de la política en la tarea entrenada.
- Entrenada sobre un único dataset de 100 episodios y una tarea muy concreta; no se espera generalización a otras tareas, objetos o posiciones sin reentrenamiento.
- Depende de la configuración exacta de cámaras (`front` y `side`, 384x384) y del robot `lite6_sim`; cambios en el robot, la iluminación o la disposición de las cámaras pueden degradar el rendimiento.
- No es un modelo de lenguaje: no tiene capacidades de texto, razonamiento, código ni multilingües, y no debe evaluarse con benchmarks tipo MMLU o HumanEval.
- Riesgo de alucinación no aplica en el sentido habitual, pero sí existe riesgo de acciones erróneas o inestables en el robot si las observaciones se salen de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial con atribución, pero conviene revisar las obligaciones de la licencia y las de las dependencias de LeRobot.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.
- La model card no incluye demo en vídeo ni resultados de evaluación, por lo que la reproducibilidad depende de ejecutar el rollout por cuenta propia.

## Enlaces

- Hugging Face: https://huggingface.co/dewaszmi/act-lite6-three-cube-100
- Dataset: https://huggingface.co/datasets/dewaszmi/lite6-three-cube-100
- Paper de ACT: https://huggingface.co/papers/2304.13705
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia: https://huggingface.co/docs/lerobot/main/en/inference
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=dewaszmi/lite6-three-cube-100

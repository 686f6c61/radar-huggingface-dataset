# masato-ka/act-hil1-omx-red-blocks-in-the-cup

## Resumen

`act-hil1-omx-red-blocks-in-the-cup` es una política de imitación robótica basada en ACT (Action Chunking with Transformers), publicada por el usuario masato-ka en Hugging Face Hub dentro del ecosistema LeRobot. El modelo aprende a partir de datos de teleoperación y predice fragmentos cortos de acciones (action chunks) en lugar de pasos individuales, lo que reduce el error de acumulación en tareas de manipulación de precisión. Está entrenado específicamente para la tarea "Put the red blocks in the cup" sobre un robot `omx_follower` con una única cámara cenital.

La relevancia de esta ficha es acotada: se trata de un checkpoint de investigación de nicho, con 51,7 millones de parámetros y un repositorio de 0,2 GB, entrenado sobre un dataset pequeño de 34 episodios y 22.046 fotogramas a 30 FPS. No es un modelo de lenguaje ni un modelo multimodal generalista, sino un policy de robótica que consume observaciones de estado (vector de 6 dimensiones) e imagen RGB de 480x640 y produce un vector de acción de 6 dimensiones. Su interés radica en ser un ejemplo reproducible del flujo de trabajo LeRobot para imitation learning en robots de bajo coste.

No se han publicado resultados de evaluación en robot real ni métricas de éxito, y la licencia no está especificada, lo que condiciona su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), transformer con encoder visual y decoder de acciones |
| Parametros totales | 51.668.614 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica; política de imitación por chunk de acciones) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada: `observation.state` | STATE, shape (6,) |
| Entrada: `observation.images.overhead` | VISUAL, shape (3, 480, 640) |
| Salida: `action` | ACTION, shape (6,) |
| Robot objetivo | `omx_follower` |
| Camaras | `overhead` |
| Libreria | lerobot |
| Version de LeRobot | 0.7.2 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

ACT (Action Chunking with Transformers) es un método de imitation learning presentado en el paper arXiv:2304.13705. La política combina un backbone transformer con un encoder visual que procesa la imagen cenital de 480x640 y un decoder que genera un chunk de acciones de forma autorregresiva, condicionado por el estado proprioceptivo del robot (vector de 6 dimensiones). Al predecir varios pasos de acción de una vez, el modelo mitiga el problema de compounding error típico de las políticas que predicen un único paso por inferencia.

El entrenamiento se realizó con LeRobot 0.7.2 sobre el dataset `masato-ka/act-omx-red-blocks-in-the-cup-hil1`, compuesto por 34 episodios, 22.046 fotogramas a 30 FPS y la tarea única "Put the red blocks in the cup". La configuración documentada es de 20.000 pasos de entrenamiento, batch size 8, optimizador AdamW, learning rate 1e-5 y semilla 1000. No se documenta el número total de tokens ni composición de dataset más allá de esas cifras, ni si hubo etapas de RLHF o DPO (no aplica en imitation learning). No se describe ninguna innovación técnica adicional más allá del propio mecanismo de action chunking de ACT.

## Capacidades

- Generación de comandos de acción de 6 grados de libertad para el robot `omx_follower` a partir de observaciones visuales y de estado.
- Predicción de chunks de acciones (varios pasos por inferencia), lo que reduce la acumulación de error frente a políticas paso a paso.
- Percepción visual monocular mediante una cámara cenital (`overhead`) a resolución 480x640.
- Ejecución de una única tarea de manipulación: introducir bloques rojos en una taza.
- Integración nativa con el ecosistema LeRobot (`lerobot-rollout`, `lerobot-train`).
- No soporta tool calling, function calling, agentes multi-paso, razonamiento simbólico ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento explícito ni etiquetas think.

## Casos de uso

- Reproducción de la tarea de picking y placing en laboratorio: el policy se despliega con `lerobot-rollout` sobre un `omx_follower` y una cámara cenital para ejecutar "Put the red blocks in the cup" durante episodios de 60 segundos, sirviendo como línea base reproducible para experimentos de imitation learning.
- Punto de partida para fine-tuning en tareas similares: al estar entrenado con LeRobot 0.7.2 y documentarse el comando `lerobot-train`, puede reentrenarse sobre datasets propios de manipulación de objetos pequeños con un solo brazo.
- Validación de pipelines de teleoperación: el modelo permite comprobar de extremo a extremo la cadena de captura de datos (30 FPS, 34 episodios, 22.046 fotogramas), calibración de cámara y entrenamiento antes de escalar a tareas más complejas.
- Benchmark interno de hardware de bajo coste: con 51,7 millones de parámetros y 0,2 GB de pesos, es adecuado para medir latencia de inferencia en GPUs de consumo y en sistemas embebidos con el robot `omx_follower`.
- Docencia y formación en robótica: sirve como ejemplo didáctico completo de un flujo ACT con dataset, configuración de entrenamiento y comandos de despliegue documentados.
- Prototipado de evaluación en robot real: aunque no hay métricas publicadas, el checkpoint permite diseñar y ejecutar un protocolo de éxito (por ejemplo, 10 ensayos por tarea) para caracterizar la política antes de integrarla en un pipeline mayor.
- Investigación en action chunking: permite comparar empíricamente el efecto del tamaño de chunk y de la resolución de entrada frente a otras políticas de imitación en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se han proporcionado resultados de evaluación para esta política.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,7 millones de parámetros en safetensors (aproximadamente 0,2 GB de pesos en FP32), la huella en memoria es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; el comando de entrenamiento documentado usa `--policy.device=cuda`, por lo que se asume una GPU NVIDIA con CUDA. Una RTX 4090, A100 o H100 son sobredimensionadas para este tamaño de modelo; una GPU de gama media es suficiente.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer con al menos unos pocos GB de VRAM, dado el tamaño del checkpoint.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--policy.path=masato-ka/act-hil1-omx-red-blocks-in-the-cup`), y entrenamiento con `lerobot-train`. No se documentan opciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de política.
- Latencia y throughput estimados: no disponibles. El dataset se grabó a 30 FPS, pero no se reportan tiempos de inferencia por chunk.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia cualitativa dentro de la familia ACT de LeRobot, este checkpoint comparte arquitectura con otras políticas ACT del Hub, pero no se han encontrado métricas que permitan una comparación cuantitativa con alternativas concretas. Los campos de parámetros, contexto, rendimiento, licencia y disponibilidad de modelos comparables se consideran no disponibles.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| act-hil1-omx-red-blocks-in-the-cup | 51.668.614 | no disponible | no disponible | no disponible | Hugging Face Hub |
| Alternativas ACT en LeRobot | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no especificada: no se puede asumir uso comercial sin consultar al autor; la model card marca la licencia como "More Information Needed".
- Sin resultados de evaluación: no hay tasas de éxito en robot real, por lo que no se puede garantizar el rendimiento en producción.
- Tarea única y muy acotada: entrenado exclusivamente para "Put the red blocks in the cup" con un robot `omx_follower` y una cámara cenital; no generaliza a otras tareas, objetos, posiciones ni configuraciones de cámara.
- Dataset pequeño: 34 episodios y 22.046 fotogramas; riesgo de sobreajuste y de baja robustez ante cambios de iluminación, distracciones o posiciones nuevas de los objetos.
- Dependencia de la configuración de hardware: los nombres y la resolución de las cámaras deben coincidir con las claves de observación del entrenamiento (`observation.images.overhead`, 480x640, 30 FPS); un cambio de cámara o de resolución invalida la política.
- Sensibilidad a la calibración del robot: al ser una política de imitación sobre un `omx_follower` concreto, diferencias de calibración o de cinemática entre unidades pueden degradar el comportamiento.
- No es un modelo de lenguaje: no tiene capacidades de razonamiento simbólico, tool calling, agentes ni multilingüismo; cualquier expectativa en ese sentido es errónea.
- Riesgo de alucinación en el sentido de acciones fuera de distribución: la política puede generar comandos de acción plausibles pero incorrectos ante observaciones no vistas durante el entrenamiento.
- Sin cuantizaciones documentadas: no hay pesos GGUF ni versiones cuantizadas publicadas, lo que limita el despliegue en entornos sin safetensors o sin PyTorch.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia comunitaria de uso ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masato-ka/act-hil1-omx-red-blocks-in-the-cup
- Dataset de entrenamiento: https://huggingface.co/datasets/masato-ka/act-omx-red-blocks-in-the-cup-hil1
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=masato-ka/act-omx-red-blocks-in-the-cup-hil1
- Paper de ACT: https://huggingface.co/papers/2304.13705 (arXiv:2304.13705)
- Repositorio LeRobot: https://github.com/huggingface/lerobot
- Guía de ACT en LeRobot: https://huggingface.co/docs/lerobot/main/en/act
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Guía de instalación: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Guía de grabación y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia y rollout: https://huggingface.co/docs/lerobot/main/en/inference

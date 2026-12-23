# locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-1

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-1` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B orientado a tareas de terminal basadas en texto. Lo publica el usuario locodoco y se entrena sobre el subconjunto `qwen` del conjunto de datos `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de Lego-X/Terminal-Lego-Traj-8k. El objetivo es que un modelo de 9.000 millones de parametros reproduzca trayectorias de terminal generadas por un profesor de mayor capacidad, Qwen3.5-Plus.

El entrenamiento cubre una sola epoca con 5.296 tareas, 662 pasos de optimizador, 25.754.916 tokens de entrada y 9.404.178 tokens supervisados, con una longitud maxima de secuencia de 16.384 tokens. Se actualizan todos los parametros del modelo de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token permanecen congelados. El modelo se distribuye con licencia Apache 2.0 heredada del checkpoint base.

Su relevancia es acotada pero concreta: es un ejemplo de destilacion de trayectorias de agente de terminal desde un modelo propietario a un checkpoint abierto de 9B, con hiperparametros y volumen de datos documentados de forma inusualmente detallada. No obstante, el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y no hay resultados de evaluacion publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, segun el checkpoint base Qwen/Qwen3.5-9B) |
| Parametros totales | 9B (segun la denominacion del modelo base; recuento no verificado en el repositorio) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 16.384 tokens como maximo de secuencia de entrenamiento; contexto nativo del modelo base no disponible |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con pipeline declarado `image-text-to-text`, aunque el pipeline de este repositorio es `text-generation`. El ajuste fino es de tipo supervisado y actualiza unicamente los parametros del modelo de texto y la cabeza de salida; los pesos de vision y los de prediccion multi-token no se modifican. La perdida se calcula solo sobre el contenido del asistente y los tokens de fin de turno, lo que concentra el aprendizaje en la generacion de comandos y respuestas de terminal.

Los detalles de entrenamiento documentados son: profesor Qwen3.5-Plus, 5.296 tareas por epoca, 1 epoca completada, 662 pasos de optimizador, 25.754.916 tokens de entrada y 9.404.178 tokens supervisados, longitud maxima de secuencia de 16.384 tokens y lote global de 8 trayectorias. Se usa AdamW con beta = (0.9, 0.95) y sin decaimiento de peso, con 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por epoca. Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion de entrenamiento por cada par estudiante-profesor, con el estado del optimizador arrastrado entre ellos. El paquete publicado contiene solo pesos de inferencia y assets del tokenizador, sin estado del optimizador ni registros de entrenamiento.

## Capacidades

- Generacion de texto conversacional con plantilla de chat de Qwen3.5.
- Ejecucion de tareas de terminal basadas en texto: generacion de comandos, interpretacion de salida y continuacion de trayectorias de varios pasos.
- Razonamiento multi-paso orientado a agentes, aprendido de trayectorias de Qwen3.5-Plus.
- Modo de pensamiento desactivable: la model card indica usar la plantilla de chat con `enable_thinking=False` para coincidir con el entrenamiento (etiquetas think).
- Capacidad multimodal heredada del checkpoint base en cuanto a arquitectura, pero los pesos de vision no se entrenaron en este ajuste.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Cobertura multilingue: no disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede recibir el estado de un shell y proponer la secuencia de comandos para completar una tarea, ya que se ha entrenado especificamente sobre trayectorias de terminal.
- Asistente de linea de comandos en entornos de desarrollo: integrado en un CLI o plugin de editor para sugerir comandos de git, compilacion o diagnostico a partir del contexto del repositorio, aprovechando la ventana de 16.384 tokens.
- Generacion de scripts de despliegue y mantenimiento: a partir de una descripcion en lenguaje natural, produce comandos encadenados de shell o Docker, con la advertencia de revisar la salida antes de ejecutarla.
- Agente de resolucion de incidencias en entornos aislados: el modelo encadena observacion, comando y verificacion dentro de un sandbox, util para tareas repetitivas de diagnostico de logs o servicios.
- Destilacion y evaluacion de profesores propietarios: sirve como referencia para estudiar cuanto de las trayectorias de Qwen3.5-Plus se transfiere a un modelo abierto de 9B, dado que el conjunto de datos y los hiperparametros estan publicados.
- Base para ajustes posteriores especificos de dominio: al ser un SFT con licencia Apache 2.0 y pesos en safetensors, puede partirse de el para afinar sobre flujos de terminal propios de una organizacion.
- Investigacion en agentes de terminal: util como punto de comparacion en estudios sobre generalizacion de trayectorias sinteticas a tareas reales de shell.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa para un modelo de 9B en safetensors, los pesos en precision de 16 bits rondan los 18 GB, lo que exige al menos 24 GB de VRAM; el tamano del repositorio es de 19,3 GB.
- GPU recomendadas: no disponibles. Por tamano, encajan A100 40/80 GB, H100 y L40S; en consumer, una RTX 4090 de 24 GB seria el minimo practico en 16 bits.
- Cabe en GPU consumer: probablemente en RTX 4090 (24 GB) en 16 bits; en tarjetas de 12-16 GB requeriria cuantizacion, que no se distribuye en este repositorio.
- Opciones de despliegue: transformers (libreria declarada). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y no hay pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-1 | 9B (segun base) | 16.384 tokens de entrenamiento | SFT para tareas de terminal | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B | 9B | no disponible | Modelo base multimodal | Apache 2.0 | Hugging Face |
| Qwen3.5-Plus | no disponible | no disponible | Profesor propietario usado para generar trayectorias | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer comparaciones cuantitativas entre estos modelos.

## Limitaciones y advertencias

- Riesgo de ejecucion de comandos peligrosos: la propia model card recomienda revisar los comandos generados antes de ejecutarlos y hacerlo en un entorno aislado.
- Entrenamiento de una sola epoca sobre 5.296 tareas: la cobertura de dominios de terminal es limitada y puede no generalizar a flujos poco representados en Terminal-Lego-Traj-8k.
- Sesgos conocidos: no disponibles; al derivar de trayectorias generadas por un profesor propietario, puede heredar sus sesgos y errores sistematicos.
- Riesgo de alucinacion en comandos, rutas de fichero y salidas de herramientas: no se han publicado evaluaciones que lo cuantifiquen.
- Idiomas soportados no documentados; el conjunto de datos de terminal es probablemente mayoritariamente en ingles.
- Los pesos de vision no se entrenaron, por lo que el comportamiento multimodal del checkpoint base puede degradarse o no estar alineado con el ajuste.
- Licencia Apache 2.0 heredada del checkpoint original, con pesos modificados mediante SFT; no se documentan restricciones adicionales, pero tampoco garantias de procedencia de los datos de entrenamiento.
- Uso en produccion: sin benchmarks, sin descargas registradas y sin mantenimiento documentado, debe tratarse como un experimento de investigacion mas que como un modelo listo para produccion.
- El recuento de parametros del repositorio no esta verificado; el tamano de 9B procede de la denominacion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-qwen3.5-plus-epoch-1
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/qwen
- Conjunto de datos original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

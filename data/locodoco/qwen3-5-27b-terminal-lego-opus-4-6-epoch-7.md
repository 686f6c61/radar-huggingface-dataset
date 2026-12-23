# locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-7

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-7` es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-27B, publicado por el usuario locodoco, orientado a tareas de terminal en modo texto. El modelo parte de la arquitectura Qwen3.5 (image-text-to-text segun los tags, aunque el pipeline declarado es text-generation) y se entrena sobre el subconjunto `opus` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por el profesor Claude Opus 4.6.

El checkpoint corresponde a la epoca 7 de un entrenamiento que actualiza todos los parametros de texto y la cabeza de salida, manteniendo congelados los pesos de vision y de prediccion multi-token. Con 5.296 tareas por epoca, 4.634 pasos de optimizador y 143,2 millones de tokens de entrada acumulados, el modelo busca mejorar la capacidad del Qwen3.5 base para resolver tareas de linea de comandos y flujos de terminal.

Su relevancia actual es acotada: se trata de un experimento de ajuste fino de nicho, sin descargas ni likes en el momento de la consulta, pero util como referencia para quien investigue SFT sobre trayectorias de agentes de terminal y quiera comparar checkpoints intermedios de una misma ejecucion (epocas 1, 3 y 7).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer multimodal image-text-to-text segun tags; pipeline declarado text-generation) |
| Parametros totales | No disponible (el recuento del repositorio no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (secuencia maxima de entrenamiento; el contexto nativo del base no se detalla) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del checkpoint Qwen3.5 original) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-27B, identificado en los tags como `qwen3_5` y `image-text-to-text`. El entrenamiento actualizo todos los parametros del modelo de texto y la cabeza de salida, mientras que los pesos de vision y los de prediccion multi-token permanecieron sin cambios. La perdida se calculo unicamente sobre el contenido del asistente y los tokens de fin de turno.

Los datos provienen del subconjunto `opus` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por Claude Opus 4.6. Se completaron 7 epocas sobre 5.296 tareas por epoca, con 4.634 pasos de optimizador, 143.191.230 tokens de entrada y 46.073.860 tokens supervisados en total. El optimizador fue AdamW con beta = (0.9, 0.95) y sin weight decay, con 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por epoca. El batch global fue de 8 trayectorias y la secuencia maxima de entrenamiento de 16.384 tokens. Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion por par estudiante-profesor, arrastrando el estado del optimizador.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecucion de tareas de terminal en modo texto: interpretacion de comandos, planificacion de pasos y generacion de ordenes de shell.
- Razonamiento multi-paso orientado a agentes de terminal, entrenado sobre trayectorias completas.
- Modo de pensamiento desactivable: la model card recomienda usar `enable_thinking=False` para coincidir con las condiciones de entrenamiento.
- Capacidades multimodales heredadas del base (tags image-text-to-text), aunque los pesos de vision no se actualizaron durante el SFT.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede generar secuencias de comandos de shell a partir de instrucciones en lenguaje natural, aprovechando el entrenamiento sobre trayectorias reales de terminal.
- Asistente de depuracion en entornos aislados: dado un error o un estado del sistema, el modelo propone comandos de diagnostico paso a paso; la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Generacion de scripts de automatizacion en pipelines: util para producir comandos encadenados en flujos de integracion y despliegue, con la precaucion de validar cada orden.
- Agente de terminal para tareas repetitivas: el entrenamiento sobre trayectorias multi-paso permite encadenar comandos para operaciones como gestion de ficheros, busqueda en logs o comprobacion de servicios.
- Evaluacion de SFT sobre trayectorias de agentes: investigadores pueden comparar este checkpoint de epoca 7 con los de epocas 1 y 3 de la misma ejecucion para estudiar la evolucion del rendimiento.
- Base para experimentos de destilacion de trayectorias: sirve como referencia para replicar el pipeline de entrenamiento con otros profesores o subconjuntos del dataset Terminal-Lego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repositorio es de 55,6 GB, lo que da una cota inferior orientativa para pesos en precision completa o bfloat16.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamano del repositorio (55,6 GB) sugiere que no cabe en GPU de consumo sin cuantizacion, pero no se confirma.
- Opciones de despliegue: el modelo se distribuye en safetensors para transformers y es compatible con endpoints; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-7 | No disponible | 16.384 (entrenamiento) | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-27B (base) | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Checkpoints de epocas 1 y 3 de la misma ejecucion | No disponible | 16.384 (entrenamiento) | Apache 2.0 | No disponible en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; en tareas de terminal puede traducirse en comandos incorrectos o peligrosos, por lo que la model card recomienda revisar las ordenes generadas antes de ejecutarlas en un entorno aislado.
- Limitaciones de contexto: la secuencia maxima de entrenamiento es de 16.384 tokens; el contexto nativo del modelo base no se detalla.
- Idiomas: no disponible.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint original; los pesos han sido modificados mediante SFT, pero la licencia se mantiene.
- Caveat de produccion: el modelo es un experimento de nicho con 0 descargas y 0 likes en el momento de la consulta; no hay benchmarks publicados ni validacion independiente.
- El paquete excluye el estado del optimizador y los registros de entrenamiento; solo contiene pesos de inferencia y activos del tokenizador.
- El recuento de parametros del repositorio no esta verificado y no debe usarse para inferir el tamano de los pesos ni la VRAM necesaria.

## Enlaces

- Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-opus-4.6-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/opus
- Dataset original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

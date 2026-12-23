# locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-1

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-1` es un ajuste fino supervisado (SFT) del modelo Qwen/Qwen3.5-9B, desarrollado por el usuario locodoco, orientado a tareas de terminal basadas en texto. El modelo se ha entrenado sobre el subconjunto `opus` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, cuyas trayectorias fueron generadas por el profesor Claude Opus 4.6.

El modelo conserva la arquitectura y el tokenizador del checkpoint base Qwen3.5-9B, con aproximadamente 9.000 millones de parámetros y soporte multimodal de entrada imagen-texto según las etiquetas del repositorio. Su relevancia radica en ser un ejemplo de destilación de trayectorias de agente en entornos de terminal: el ajuste cubre únicamente los parámetros de texto y la cabeza de salida, manteniendo intactos los pesos de visión y de predicción multi-token.

El entrenamiento completó una única época sobre 5.296 tareas, con 662 pasos de optimizador, 20.455.890 tokens de entrada y 6.581.980 tokens supervisados, con una longitud máxima de secuencia de 16.384 tokens. El repositorio ocupa 19,3 GB en safetensors y se distribuye bajo licencia Apache 2.0 heredada del checkpoint original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), ajuste fino supervisado del checkpoint base Qwen/Qwen3.5-9B |
| Parametros totales | ~9.000 millones (según el nombre del modelo base; recuento no verificado en la información proporcionada) |
| Parametros activos | No aplica (no es MoE según la información disponible) |
| Longitud de contexto | 16.384 tokens (longitud máxima de secuencia usada en entrenamiento; contexto nativo del base no disponible) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado del checkpoint Qwen/Qwen3.5-9B. El entrenamiento actualizó todos los parámetros de texto del modelo y la cabeza de salida; los pesos de visión y de predicción multi-token permanecieron sin cambios. Solo el contenido del asistente y los tokens de fin de turno contribuyeron a la pérdida, lo que indica un entrenamiento centrado en las respuestas del asistente dentro de trayectorias de terminal.

Los datos proceden del subconjunto `opus` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por Claude Opus 4.6. Se completó una época sobre 5.296 tareas, con 662 pasos de optimizador, 20.455.890 tokens de entrada y 6.581.980 tokens supervisados, longitud máxima de secuencia de 16.384 tokens y batch global de 8 trayectorias. El optimizador fue AdamW con β = (0,9; 0,95), sin decaimiento de peso, 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por época. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento con el estado del optimizador arrastrado entre ellos.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecución de tareas de terminal basadas en texto: interpretación de comandos, generación de comandos de shell y resolución de tareas paso a paso en entornos de línea de comandos.
- Razonamiento multi-paso orientado a agentes, derivado de trayectorias de agente generadas por el profesor Claude Opus 4.6.
- Capacidad de entrada imagen-texto heredada del checkpoint base (etiqueta `image-text-to-text`), aunque los pesos de visión no se actualizaron durante el ajuste.
- Modo de pensamiento desactivable: la model card recomienda usar `enable_thinking=False` en la plantilla de chat para coincidir con el entrenamiento (etiquetas think).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede recibir el estado de una terminal y proponer la secuencia de comandos necesaria para completar una tarea, gracias al ajuste sobre trayectorias reales de terminal.
- Asistente de depuración en línea de comandos: interpretar salidas de error, logs y trazas de shell para sugerir comandos de diagnóstico y corrección en un bucle iterativo.
- Agente de operaciones en entornos aislados: integrarse en un pipeline que ejecute los comandos generados dentro de un contenedor o máquina virtual, revisando la salida antes de continuar con el siguiente paso.
- Generación de scripts de shell a partir de descripciones en lenguaje natural: el modelo traduce instrucciones de alto nivel en comandos concretos, útil para tareas repetitivas de despliegue o mantenimiento.
- Formación y evaluación de agentes de terminal: servir como estudiante en experimentos de destilación de trayectorias, comparando su comportamiento con el profesor Claude Opus 4.6 sobre el mismo conjunto de tareas.
- Automatización de tareas de CI/CD con revisión humana: generar comandos de build, test o despliegue que un operador revisa antes de ejecutar, aprovechando la recomendación de la model card de revisar los comandos generados.
- Exploración de sistemas de archivos y análisis de repositorios desde la terminal: el modelo puede encadenar comandos de búsqueda, listado y filtrado para localizar información en un entorno de línea de comandos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 19,3 GB en safetensors, lo que corresponde a pesos en precisión de 16 bits para un modelo de ~9.000 millones de parámetros; la VRAM real dependerá de la cuantización y del contexto utilizado.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la información proporcionada.
- Opciones de despliegue: el repositorio usa la librería `transformers` y la etiqueta `endpoints_compatible`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-1 | ~9.000 M (según base) | 16.384 tokens (entrenamiento) | SFT para tareas de terminal | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B | ~9.000 M (según nombre) | No disponible | Modelo base multimodal | No disponible en la información | Hugging Face |
| Modelos de la familia Terminal-Lego | No disponible | No disponible | Trayectorias de terminal | No disponible | Hugging Face (dataset Lego-X/Terminal-Lego-Traj-8k) |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no cuantificado; la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Limitaciones de contexto: la longitud máxima de entrenamiento fue de 16.384 tokens; el contexto nativo del modelo base no se detalla en la información disponible.
- Limitaciones de idioma: no disponible.
- Restricciones de licencia: Apache 2.0 heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante ajuste fino supervisado.
- Caveats para producción: el modelo ha completado una sola época de entrenamiento sobre 5.296 tareas, con 0 descargas y 0 likes en el repositorio; el paquete excluye el estado del optimizador y los registros de entrenamiento; los pesos de visión y de predicción multi-token no se actualizaron, por lo que las capacidades visuales no se han especializado para tareas de terminal.
- Uso recomendado: emplear la plantilla de chat de Qwen3.5 con `enable_thinking=False` para coincidir con las condiciones de entrenamiento (etiquetas think).
- El recuento de parámetros no está verificado en la información proporcionada; no se debe inferir el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-1
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/opus
- Dataset original Terminal-Lego-Traj-8k: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

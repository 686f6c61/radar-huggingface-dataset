# locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-1

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-1` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-27B orientado a tareas de terminal basadas en texto. Lo publica el usuario locodoco a partir de un conjunto de datos emparejado (`locodoco/terminal-lego-qwen35-matched-5296`), en concreto el subconjunto `glm` derivado de `Lego-X/Terminal-Lego-Traj-8k`, con trayectorias generadas por el profesor GLM-5.

El modelo conserva la arquitectura multimodal image-text-to-text de Qwen3.5-27B, pero el entrenamiento solo actualizo los parametros de texto y la cabeza de salida; los pesos de vision y de prediccion multi-token quedaron congelados. Se entrenaron 5.296 tareas durante una epoca (662 pasos de optimizador, 25,5 millones de tokens de entrada y 9,2 millones de tokens supervisados) con una longitud maxima de secuencia de 16.384 tokens.

Su relevancia es acotada: es un checkpoint experimental de investigacion (epoca 1 de una serie que incluye epocas 3 y 7) con 0 descargas y 0 likes en el momento de la consulta, pensado para evaluar el efecto del ajuste fino en tareas de terminal y no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal image-text-to-text (familia Qwen3.5), con prediccion multi-token |
| Parametros totales | No disponible (el recuento de parametros del repositorio no esta verificado; el nombre indica 27B) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (longitud maxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos en safetensors sin cuantizar) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un modelo de la familia Qwen3.5 con soporte image-text-to-text y prediccion multi-token. El ajuste fino fue supervisado sobre el subconjunto `glm` de un conjunto de datos emparejado de trayectorias de terminal, con GLM-5 como profesor. Durante el entrenamiento se actualizaron todos los parametros del modelo de texto y la cabeza de salida, mientras que los pesos de vision y de prediccion multi-token permanecieron sin cambios.

Los hiperparametros publicados son: 5.296 tareas por epoca, 1 epoca completada, 662 pasos de optimizador, 25.543.474 tokens de entrada y 9.210.726 tokens supervisados en total, secuencia maxima de 16.384 tokens, lote global de 8 trayectorias, optimizador AdamW con beta = (0,9, 0,95) y sin weight decay, y tasa de aprendizaje con 34 pasos de calentamiento hasta 1e-5 seguida de decaimiento coseno por epoca. Solo el contenido del asistente y los tokens de fin de turno contribuyeron a la perdida. Los checkpoints de las epocas 1, 3 y 7 comparten una misma ejecucion de entrenamiento por par estudiante-profesor, arrastrando el estado del optimizador.

## Capacidades

- Generacion de texto y conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecucion de tareas de terminal basadas en texto: generacion de comandos de shell y trayectorias de resolucion de tareas.
- Razonamiento multi-paso orientado a entornos de linea de comandos, aprendido de trayectorias del profesor GLM-5.
- Capacidad multimodal image-text-to-text heredada del modelo base, aunque los pesos de vision no se ajustaron.
- Prediccion multi-token heredada de Qwen3.5 (pesos congelados durante el SFT).
- Modo de pensamiento desactivable: la model card indica usar `enable_thinking=False` para coincidir con el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Generacion asistida de comandos de shell: el modelo produce secuencias de comandos para tareas de terminal a partir de instrucciones en lenguaje natural, gracias al ajuste sobre trayectorias reales de terminal. Requiere revision humana antes de ejecutar en un entorno aislado.
- Automatizacion de tareas administrativas en linea de comandos: gestion de ficheros, busquedas, procesamiento de texto y operaciones de sistema reproducibles, apoyandose en el formato de trayectoria aprendido.
- Evaluacion de investigacion sobre SFT en tareas de terminal: sirve como punto de comparacion frente a los checkpoints de epocas 3 y 7 y frente a otros profesores del mismo conjunto emparejado.
- Generacion de datos sinteticos de trayectorias de terminal: puede usarse para producir demostraciones adicionales que alimenten otros entrenamientos, siempre con filtrado posterior.
- Asistente de depuracion en consola: interpretacion de salidas de error y propuesta de comandos correctivos en conversaciones multi-turno dentro de la ventana de 16.384 tokens.
- Integracion en pipelines de agentes de terminal en fase de prototipo: el modelo encaja como generador de acciones de texto en un bucle de agente, con aislamiento del entorno y validacion de comandos.
- Analisis de imagenes de terminales o capturas: al conservar los pesos de vision del modelo base, puede procesar entradas image-text-to-text, aunque esta capacidad no fue ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 55,6 GB en safetensors, lo que sugiere pesos en precision alta (probablemente bf16) para un modelo de la clase 27B.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio, la inferencia en precision completa requiere GPUs de centro de datos con 80 GB o mas (A100 80GB, H100).
- Cabe en GPU de consumo: no disponible de forma confirmada; con cuantizacion a 4 bits seria plausible en GPUs de 24 GB (RTX 4090), pero no hay cuantizaciones publicadas para este checkpoint.
- Opciones de despliegue: transformers (libreria declarada) y endpoints compatibles segun las etiquetas del repositorio. No se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-1 | 27B (segun nombre; no verificado) | 16.384 tokens | Terminal (SFT, epoca 1) | Apache 2.0 | Publico en Hugging Face, 0 descargas |
| Qwen/Qwen3.5-27B | 27B | No disponible | General multimodal | Apache 2.0 | Publico en Hugging Face |
| Checkpoints epoch-3 y epoch-7 de la misma serie | 27B (segun nombre) | 16.384 tokens | Terminal (SFT, mas epocas) | Apache 2.0 | Misma serie de entrenamiento, no verificados en esta consulta |

No se dispone de datos de rendimiento de ninguno de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion en comandos de terminal: la model card advierte explicitamente de revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Checkpoint de epoca 1: el entrenamiento es corto (662 pasos, 1 epoca) y forma parte de una serie con epocas 3 y 7; puede estar infraajustado respecto a esos checkpoints.
- Solo se ajusto el texto: las capacidades de vision y de prediccion multi-token no se entrenaron y pueden degradarse o no estar alineadas con el estilo de las trayectorias de terminal.
- Requisito de plantilla: debe usarse la plantilla de chat de Qwen3.5 con `enable_thinking=False` para reproducir las condiciones de entrenamiento; otro modo puede dar resultados fuera de distribucion.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Uso comercial: la licencia Apache 2.0 lo permite, pero los pesos derivan de un ajuste fino sobre Qwen3.5 y la model card remite a la licencia del checkpoint original.
- Madurez: 0 descargas y 0 likes en el momento de la consulta; sin benchmarks publicados ni validacion externa conocida.
- El paquete excluye el estado del optimizador y los registros de entrenamiento, por lo que no permite reanudar el entrenamiento tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-glm-5-epoch-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/glm
- Dataset de trayectorias original: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

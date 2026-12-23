# locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-1

## Resumen

`locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-1` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-27B orientado a tareas de terminal en modo texto. Lo publica el usuario locodoco y se entrena sobre el subconjunto `deepseek` del conjunto de datos `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de Lego-X/Terminal-Lego-Traj-8k. El objetivo es especializar un modelo generalista de 27.000 millones de parametros en la resolucion de tareas de linea de comandos y flujos de trabajo tipo agente en terminal.

El entrenamiento emplea trayectorias generadas por el profesor DeepSeek-V3.2: 5.296 tareas por epoca, 662 pasos de optimizador, 32,7 millones de tokens de entrada y 12,8 millones de tokens supervisados, con una longitud maxima de secuencia de 16.384 tokens. Solo se actualizaron los parametros de texto y la cabeza de salida; los pesos de vision y de prediccion multi-token permanecieron congelados. La licencia es Apache 2.0, heredada del checkpoint original de Qwen3.5.

El modelo es relevante porque muestra un caso concreto de destilacion de trayectorias desde un profesor de razonamiento fuerte hacia un estudiante de tamano medio, con el objetivo de mejorar el comportamiento agentico en entornos de terminal. Se trata de un checkpoint de la epoca 1 de una serie que incluye las epocas 3 y 7 del mismo entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) basada en Qwen3.5; detalles internos no disponibles |
| Parametros totales | 27.000 millones (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la longitud maxima de entrenamiento fue de 16.384 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-27B, un transformer multimodal de la familia Qwen3.5 con capacidad de entrada imagen-texto. El ajuste fino se realizo con supervisacion completa sobre trayectorias de terminal generadas por DeepSeek-V3.2. El conjunto de entrenamiento contiene 5.296 tareas por epoca y se ejecuto una sola epoca completa, con 662 pasos de optimizador, 32.700.138 tokens de entrada y 12.794.652 tokens supervisados. La secuencia maxima de entrenamiento fue de 16.384 tokens y el lote global de 8 trayectorias.

El optimizador fue AdamW con beta = (0,9; 0,95) y sin decaimiento de peso, con 34 pasos de calentamiento hasta una tasa de aprendizaje de 1e-5 y decaimiento coseno por epoca. Solo se actualizaron los parametros de texto del modelo y la cabeza de salida; los pesos de vision y de prediccion multi-token quedaron congelados. La perdida se calculo unicamente sobre el contenido del asistente y los tokens de fin de turno. El checkpoint corresponde a la epoca 1 de una ejecucion que tambien produce las epocas 3 y 7, con el estado del optimizador arrastrado entre ellas.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.5-27B.
- Ejecucion de tareas de terminal en modo texto: interpretacion de comandos, planificacion de pasos y generacion de ordenes de shell.
- Comportamiento agentico multi-paso orientado a trayectorias de terminal, entrenado con trayectorias de un profesor de razonamiento.
- Capacidad multimodal de entrada imagen-texto heredada del modelo base (los pesos de vision no se ajustaron).
- Conversacion multi-turno mediante la plantilla de chat de Qwen3.5.
- Modo de pensamiento desactivado recomendado: la plantilla de chat debe usarse con `enable_thinking=False` para coincidir con el entrenamiento.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Automatizacion de tareas de administracion de sistemas: el modelo puede recibir el estado de un entorno y proponer secuencias de comandos para diagnosticar o resolver incidencias, gracias a su especializacion en trayectorias de terminal.
- Agentes de terminal en entornos aislados: integrado en un bucle de agente que ejecuta comandos y observa la salida, el modelo planifica el siguiente paso; se recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Generacion de scripts de shell para pipelines de CI/CD: el ajuste sobre trayectorias reales de terminal ayuda a producir ordenes coherentes con el estado del sistema.
- Asistencia a desarrolladores en tareas de depuracion desde linea de comandos: interpretacion de errores y propuesta de comandos de inspeccion.
- Destilacion y evaluacion de modelos: como checkpoint de referencia para estudiar el efecto de la destilacion desde DeepSeek-V3.2 sobre un estudiante de 27.000 millones de parametros.
- Investigacion en agentes de codigo: punto de partida para comparar epocas 1, 3 y 7 del mismo entrenamiento y medir el efecto del numero de epocas en tareas de terminal.
- Procesamiento de capturas o diagramas de terminal: la capacidad multimodal heredada permite recibir imagenes junto con texto, aunque los pesos de vision no se ajustaron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El tamano del repositorio es de 55,6 GB, lo que da una referencia del espacio en disco de los pesos en safetensors, pero no se infiere VRAM a partir del recuento de parametros.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-1 | 27.000 millones (segun nombre) | No disponible | Terminal (SFT sobre trayectorias DeepSeek-V3.2) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-27B | 27.000 millones (segun nombre) | No disponible | Generalista multimodal | Apache 2.0 (heredada) | Hugging Face |
| Modelos de la misma serie (epocas 3 y 7) | 27.000 millones (segun nombre) | No disponible | Terminal, mismo entrenamiento | Apache 2.0 | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, es previsible que conserve sus sesgos, pero no se documentan.
- Riesgo de alucinacion: el modelo genera comandos de terminal; la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Limitaciones de contexto o idioma: los idiomas soportados no estan disponibles; la longitud de contexto de inferencia no se especifica, aunque el entrenamiento uso un maximo de 16.384 tokens.
- Restricciones de licencia: Apache 2.0, heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante ajuste fino supervisado.
- Caveat de produccion: es la epoca 1 de un entrenamiento de varias epocas; las epocas 3 y 7 pueden ofrecer un comportamiento distinto. El paquete contiene solo pesos de inferencia y tokenizador, sin estado del optimizador ni registros de entrenamiento.
- El recuento de parametros aparece sin verificar en la informacion proporcionada; no se debe inferir tamano de pesos ni VRAM a partir de el.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia publica de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-27b-terminal-lego-deepseek-v3.2-epoch-1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B/tree/81a287ca484a5e71148f5beb7f367bb5286d70f9
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/deepseek
- Conjunto de datos origen: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

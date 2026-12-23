# locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-7

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-7` es un ajuste fino supervisado (SFT) del modelo base Qwen/Qwen3.5-9B, desarrollado por el usuario locodoco, orientado a tareas de terminal en modo texto. El modelo se entrenó sobre el subconjunto `opus` de un conjunto de datos emparejado derivado de Lego-X/Terminal-Lego-Traj-8k, con trayectorias generadas por Claude Opus 4.6 como profesor. Resuelve el problema de dotar a un modelo de 9B de parámetros de capacidades específicas de interacción con terminal (generación de comandos, flujos multi-paso en shell) sin necesidad de un modelo de mayor tamaño.

El modelo conserva la arquitectura y el tokenizador del checkpoint original Qwen3.5-9B, con todos los parámetros de texto y la cabeza de salida actualizados durante el entrenamiento. Es relevante porque demuestra un pipeline de destilación de trayectorias de un profesor de frontera hacia un estudiante compacto, publicando checkpoints intermedios (épocas 1, 3 y 7) de una misma ejecución de entrenamiento. El repositorio ocupa 19,3 GB y está publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun modelo base) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | 16.384 tokens (longitud maxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y aplica un ajuste fino supervisado sobre el subconjunto `opus` del dataset `locodoco/terminal-lego-qwen35-matched-5296`, derivado de Lego-X/Terminal-Lego-Traj-8k. El profesor utilizado para generar las trayectorias es Claude Opus 4.6. El entrenamiento cubrió 7 épocas con 5.296 tareas por época, 4.634 pasos de optimizador, 143.191.230 tokens de entrada y 46.073.860 tokens supervisados acumulados. La secuencia máxima de entrenamiento fue de 16.384 tokens y el batch global de 8 trayectorias.

Se utilizó el optimizador AdamW con β = (0,9; 0,95) y decaimiento de peso nulo. El learning rate tuvo 34 pasos de calentamiento hasta 1e-5, seguido de decaimiento coseno en cada época. Durante el entrenamiento se actualizaron todos los parámetros del modelo de texto y la cabeza de salida; los pesos de visión y de predicción multi-token permanecieron sin cambios. Solo el contenido del asistente y los tokens de fin de turno contribuyeron a la pérdida. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento por cada par estudiante-profesor, con el estado del optimizador arrastrado entre ellos. Se recomienda usar la plantilla de chat de Qwen3.5 con `enable_thinking=False` para coincidir con el entrenamiento.

## Capacidades

- Generación de texto orientada a tareas de terminal: comandos de shell, secuencias de comandos y flujos de trabajo en línea de comandos.
- Razonamiento multi-paso para tareas de terminal, entrenado sobre trayectorias de un profesor de frontera.
- Capacidad de conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Capacidades heredadas del modelo base Qwen3.5-9B (no verificadas específicamente en esta ficha).
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento: la model card indica usar `enable_thinking=False` para coincidir con el entrenamiento; las etiquetas think del modelo base pueden estar presentes pero no se documentan como capacidad destacada.

## Casos de uso

- Asistente de terminal para desarrolladores: el modelo genera comandos de shell a partir de instrucciones en lenguaje natural, entrenado específicamente sobre trayectorias de terminal con hasta 16.384 tokens de contexto, lo que permite mantener el estado de una sesión larga de trabajo.
- Automatización de tareas de administración de sistemas: puede producir secuencias de comandos multi-paso (listar, filtrar, procesar ficheros) gracias al entrenamiento sobre trayectorias completas de 5.296 tareas por época.
- Generación de scripts de shell en pipelines de CI/CD: el modelo puede integrarse como componente de generación de comandos en flujos automatizados, aunque la model card advierte de revisar los comandos generados antes de ejecutarlos.
- Depuración asistida de errores de terminal: el modelo puede interpretar la salida de un comando y proponer la siguiente acción dentro de un bucle conversacional multi-turno.
- Educación y formación en línea de comandos: el modelo puede explicar y proponer comandos paso a paso en un entorno aislado, aprovechando su entrenamiento sobre trayectorias de terminal.
- Evaluación de destilación de trayectorias: los checkpoints de las épocas 1, 3 y 7 permiten estudiar la evolución del aprendizaje de un estudiante de 9B a partir de un profesor de frontera.
- Prototipado de agentes de terminal en investigación: el modelo sirve como estudiante base para experimentos de SFT con trayectorias de profesores, dado que se publica el dataset emparejado y los detalles de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 19,3 GB en safetensors; el tamaño exacto de los pesos no está verificado en la información proporcionada.
- VRAM estimada para inferencia: no disponible (no se debe inferir a partir del tamaño del repo).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: compatible con `transformers` y con endpoints compatibles (tag `endpoints_compatible`). No se documentan otras opciones como vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-7 | No disponible (base Qwen3.5-9B) | 16.384 tokens | Apache 2.0 | SFT sobre trayectorias de terminal de Claude Opus 4.6 |
| Qwen/Qwen3.5-9B | No disponible | No disponible | Apache 2.0 | Modelo base sin ajuste de terminal |
| Checkpoints epoch 1 y epoch 3 del mismo autor | No disponible | 16.384 tokens | Apache 2.0 | Misma ejecución de entrenamiento, menos épocas |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en tareas de terminal; su rendimiento en tareas generales puede diferir del modelo base.
- Riesgo de alucinación en comandos generados: la model card recomienda revisar los comandos generados antes de ejecutarlos en un entorno aislado.
- Idiomas soportados no documentados; el entrenamiento se realizó sobre trayectorias de terminal, presumiblemente en inglés, pero no se confirma.
- Longitud de contexto de entrenamiento limitada a 16.384 tokens; no se documenta comportamiento más allá de esa ventana.
- Los pesos de visión y de predicción multi-token no se actualizaron durante el entrenamiento, por lo que las capacidades multimodales no se optimizaron para tareas de terminal.
- Licencia Apache 2.0 heredada del checkpoint original de Qwen3.5; los pesos han sido modificados mediante SFT, por lo que conviene revisar la procedencia y los términos del modelo base.
- El paquete contiene solo pesos de inferencia y activos del tokenizador; excluye el estado del optimizador y los registros de entrenamiento.
- El recuento de parámetros del repositorio no está verificado; no se deben inferir requisitos de VRAM a partir del tamaño del repo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-opus-4.6-epoch-7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Dataset de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/opus
- Dataset original de trayectorias: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

# locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-3

## Resumen

`locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-3` es un ajuste fino supervisado (SFT) de Qwen/Qwen3.5-9B orientado a tareas de terminal basadas en texto. Lo publica el usuario locodoco y se entrena sobre el subconjunto `glm` del conjunto `locodoco/terminal-lego-qwen35-matched-5296`, derivado a su vez de `Lego-X/Terminal-Lego-Traj-8k`, con trayectorias generadas por el profesor GLM-5.

El modelo parte de una arquitectura multimodal Qwen3.5 (etiqueta `image-text-to-text`), pero el entrenamiento solo actualiza los parámetros de texto y la cabeza de salida: los pesos de visión y de predicción multi-token permanecen congelados. La secuencia máxima de entrenamiento es de 16.384 tokens, con 5.296 tareas por época, 3 épocas completas, 1.986 pasos de optimizador y 76,6 millones de tokens de entrada acumulados (27,6 millones supervisados).

Su relevancia es acotada: se trata de un experimento de destilación de trayectorias de terminal desde un profesor (GLM-5) a un estudiante de 9B, con licencia Apache 2.0 heredada de Qwen3.5. El repositorio ocupa 19,3 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3.5 (etiqueta `qwen3_5`); pesos de visión congelados durante el SFT |
| Parámetros totales | No disponible (el identificador indica 9B, dato no verificado en la información proporcionada) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible como contexto de inferencia; la secuencia máxima de entrenamiento fue de 16.384 tokens |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (heredada del checkpoint original Qwen3.5) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado sobre Qwen/Qwen3.5-9B. El entrenamiento actualizó todos los parámetros del modelo de texto y la cabeza de salida, mientras que los pesos de visión y de predicción multi-token quedaron sin cambios. La pérdida se calculó únicamente sobre el contenido del asistente y los tokens de fin de turno.

Detalles del entrenamiento: profesor GLM-5; 5.296 tareas por época; 3 épocas completas; 1.986 pasos de optimizador; 76.630.422 tokens de entrada y 27.632.178 tokens supervisados acumulados; secuencia máxima de 16.384 tokens; batch global de 8 trayectorias; optimizador AdamW con β = (0,9; 0,95) y weight decay cero; tasa de aprendizaje con 34 pasos de warmup hasta 1e-5 y decaimiento coseno en cada época. Los checkpoints de las épocas 1, 3 y 7 comparten una misma ejecución de entrenamiento por par estudiante-profesor, arrastrando el estado del optimizador.

Para reproducir el comportamiento de entrenamiento debe usarse la plantilla de chat de Qwen3.5 con `enable_thinking=False`.

## Capacidades

- Generación de texto y conversación multi-turno mediante la plantilla de chat de Qwen3.5.
- Ejecución de tareas de terminal basadas en texto: interpretación de comandos, planificación de pasos y generación de órdenes de shell.
- Razonamiento multi-paso orientado a trayectorias de terminal, aprendido por imitación de trayectorias del profesor GLM-5.
- Capacidad multimodal heredada del modelo base (etiqueta `image-text-to-text`), aunque los pesos de visión no se actualizaron en este ajuste.
- Modo de pensamiento desactivado por defecto en el uso recomendado (`enable_thinking=False`); el modelo base soporta etiquetas think, pero el ajuste se hizo sin ellas.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de tareas de administración de sistemas: el modelo puede generar secuencias de comandos de shell a partir de instrucciones en lenguaje natural, aprovechando las trayectorias de terminal del conjunto de entrenamiento.
- Asistente de depuración en línea de comandos: dado un error de terminal y el historial de comandos, el modelo propone el siguiente comando dentro de la ventana de 16.384 tokens usada en entrenamiento.
- Generación de scripts de automatización reproducibles: el ajuste sobre trayectorias de GLM-5 favorece respuestas paso a paso, adecuadas para pipelines de aprovisionamiento o tareas repetitivas.
- Evaluación de destilación de trayectorias: sirve como estudiante de referencia para comparar checkpoints de las épocas 1, 3 y 7 del mismo par estudiante-profesor.
- Investigación sobre SFT selectivo: al congelar visión y predicción multi-token, es un caso de estudio de qué componentes actualizar en un ajuste multimodal.
- Entorno de laboratorio para agentes de terminal: puede integrarse en bancos de pruebas aislados (contenedores) para medir la tasa de comandos correctos antes de llevar el modelo a producción.
- Base para ajustes posteriores específicos de dominio: al estar bajo Apache 2.0 y en formato transformers, puede servir de punto de partida para SFT adicional en tareas de terminal concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 19,3 GB en safetensors, lo que da una cota inferior del espacio en disco necesario; la VRAM depende de la cuantización, que no se documenta.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería indicada es transformers; el resto de opciones (vLLM, llama.cpp, Ollama, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-3 | No disponible (ID sugiere 9B) | No disponible (entrenamiento a 16.384) | Sin benchmarks publicados | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B (base) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| Checkpoints epoch 1 y epoch 7 del mismo par estudiante-profesor | No disponible | No disponible | No disponible | Apache 2.0 | Misma ejecución de entrenamiento |

No se dispone de datos de benchmarks ni de especificaciones verificadas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- El propio autor advierte de revisar los comandos generados antes de ejecutarlos y de hacerlo en un entorno aislado: el modelo puede producir órdenes destructivas o incorrectas.
- Riesgo de alucinación en comandos, rutas y opciones de herramientas de terminal no vistas durante el entrenamiento.
- El ajuste se realizó con `enable_thinking=False`; usar la plantilla de chat con el modo de pensamiento activado puede degradar el comportamiento esperado.
- Los pesos de visión y de predicción multi-token no se actualizaron, por lo que las capacidades multimodales no se han adaptado a las tareas de terminal.
- Idiomas soportados no documentados; no hay garantía de comportamiento fuera del inglés o de los idiomas presentes en el conjunto de entrenamiento.
- Licencia Apache 2.0 heredada de Qwen3.5: permite uso comercial, pero los pesos han sido modificados mediante SFT y el paquete excluye el estado del optimizador y los registros de entrenamiento.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- Sin descargas ni validación comunitaria registrada: no hay evidencia externa de calidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/locodoco/qwen3.5-9b-terminal-lego-glm-5-epoch-3
- Modelo base Qwen/Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B/tree/c202236235762e1c871ad0ccb60c8ee5ba337b9a
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296
- Subconjunto `glm` del conjunto: https://huggingface.co/datasets/locodoco/terminal-lego-qwen35-matched-5296/tree/main/glm
- Conjunto original Terminal-Lego-Traj-8k: https://huggingface.co/datasets/Lego-X/Terminal-Lego-Traj-8k/tree/02279e0bdcfde03ebdbddca4c9a7e696c941fe88

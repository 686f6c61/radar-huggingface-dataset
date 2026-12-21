# engrai-initiative/gemma-4-31b-mlx

## Resumen

Gemma 4 31B MLX es una conversión al formato MLX del modelo Google Gemma 4 31B IT (instruction-tuned), realizada por el usuario engrai-initiative a partir de la versión publicada por mlx-community. Se trata de un modelo multimodal de tipo image-text-to-text, cuantizado a 4 bits, orientado a su ejecución en hardware de Apple mediante el framework MLX y la librería mlx-vlm.

El modelo base, google/gemma-4-31B-it, pertenece a la familia Gemma 4 de Google y está diseñado para tareas conversacionales e instruccionales que combinan texto e imagen. Esta variante MLX reduce el peso del modelo mediante cuantización de 4 bits para hacer viable la inferencia local en equipos con memoria unificada de Apple, manteniendo el pipeline image-text-to-text.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de 31B parámetros en Mac con Apple Silicon sin depender de GPUs dedicadas, aunque con las limitaciones propias de una cuantización agresiva a 4 bits y de un repositorio con escasa documentación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; no se detalla en la informacion proporcionada) |
| Parametros totales | 31B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (MLX) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 (con enlace a la licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license) |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base google/gemma-4-31B-it en la información proporcionada. Por el pipeline declarado (image-text-to-text) y la naturaleza de la familia Gemma, se trata de un modelo multimodal capaz de procesar entradas de imagen y texto y generar respuestas textuales, pero no se especifican detalles como el tipo de encoder visual, el mecanismo de atención o si emplea arquitecturas híbridas.

Tampoco se dispone de datos sobre el entrenamiento: no se indica el número de tokens, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras. La única información técnica relevante es que esta variante ha sido convertida a MLX desde google/gemma-4-31B-it en la revisión `3548789868c5356dbf307c98e6f609007b82b3eb`, generada desde el código fuente actual de mlx-vlm, y cuantizada a 4 bits. El tamaño del repositorio es de 18,4 GB.

## Capacidades

- Generación de texto conversacional e instruccional (pipeline conversational).
- Procesamiento de imagen y texto (image-text-to-text): descripción de imágenes y respuesta a consultas sobre ellas.
- Razonamiento multimodal básico derivado del modelo base instruction-tuned.
- Soporte de conversaciones multi-turno (etiqueta conversational).
- Capacidades de código, matemáticas y tool calling: no disponibles en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (thinking mode, audio, visión avanzada): no disponibles más allá del procesamiento de imagen declarado.

## Casos de uso

- Descripción automática de imágenes en local: usar mlx_vlm.generate con `--image` para generar descripciones de fotografías o capturas en un Mac con Apple Silicon, aprovechando la cuantización 4-bit para reducir el consumo de memoria unificada.
- Asistente visual para accesibilidad: integrar el modelo en una aplicación de escritorio que lea documentos escaneados o imágenes y genere resúmenes en texto para usuarios con discapacidad visual.
- Análisis de capturas de pantalla en flujos de soporte técnico: el modelo puede recibir una captura de error y generar una explicación textual del problema, útil en herramientas internas de helpdesk.
- Prototipado de aplicaciones multimodales en Mac: desarrolladores que quieran validar pipelines image-text-to-text en Apple Silicon sin acceso a GPU NVIDIA pueden usar esta variante MLX como banco de pruebas.
- Extracción de información de imágenes de documentos: procesar recibos, etiquetas o formularios fotografiados y obtener texto estructurado, siempre que la precisión de la cuantización 4-bit sea suficiente para el caso.
- Generación de texto conversacional offline: uso como chatbot local en entornos sin conexión o con requisitos de privacidad, dado que los pesos se ejecutan íntegramente en el dispositivo.
- Evaluación comparativa de cuantizaciones: servir como referencia para medir la pérdida de calidad de la cuantización 4-bit MLX frente al modelo base en tareas de visión y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el repositorio ocupa 18,4 GB en disco; la inferencia en MLX requiere cargar los pesos cuantizados a 4 bits, por lo que se necesita memoria unificada disponible en torno a esa cifra más el overhead de activaciones y contexto (estimación orientativa, no confirmada por el autor).
- GPU recomendadas: hardware Apple Silicon con memoria unificada suficiente (Mac con chip M-series de gama alta); no se especifican modelos concretos en la información proporcionada.
- Compatibilidad con GPU consumer NVIDIA: no aplica directamente, ya que el formato es MLX (exclusivo de Apple Silicon); para NVIDIA habría que usar el modelo base en otro formato.
- Opciones de despliegue: mlx-vlm (librería declarada en la model card); no se indica soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| engrai-initiative/gemma-4-31b-mlx | 31B (sin verificar) | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-31B-it | 31B | no disponible | safetensors (formato original) | licencia Gemma 4 | Hugging Face (modelo base oficial) |
| mlx-community/gemma-4-31b-it-4bit | 31B | no disponible | MLX safetensors 4-bit | apache-2.0 | Hugging Face (origen de la conversión) |

La diferencia principal entre esta variante y el modelo base es el formato (MLX frente a safetensors estándar) y la cuantización a 4 bits, que reduce el tamaño a 18,4 GB y habilita la ejecución en Apple Silicon. Frente a la versión de mlx-community, esta es una réplica publicada por otro usuario sin métricas de uso ni documentación adicional.

## Limitaciones y advertencias

- Cuantización 4-bit: degradación potencial de la calidad frente al modelo base en tareas de razonamiento, visión fina y generación de código; no se han publicado evaluaciones que cuantifiquen la pérdida.
- Repositorio sin validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de pruebas independientes.
- Recuento de parámetros sin verificar: el tamaño de 31B proviene del nombre del modelo base y no de un recuento confirmado.
- Compatibilidad restringida: el formato MLX solo funciona en hardware Apple Silicon; no es desplegable en GPUs NVIDIA o AMD sin reconversión.
- Licencia: aunque la etiqueta indica apache-2.0, la model card enlaza a la licencia de Gemma 4, que puede imponer condiciones adicionales de uso; conviene revisar el enlace antes de un uso comercial.
- Idiomas y contexto no documentados: no se puede garantizar el soporte multilingüe ni la longitud máxima de contexto.
- Riesgo de alucinación: inherente a los modelos generativos; no hay datos específicos sobre la tasa de alucinación de esta variante.
- Sesgos: no se dispone de información sobre sesgos conocidos del modelo base ni de la cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/engrai-initiative/gemma-4-31b-mlx
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de origen de la conversión: https://huggingface.co/mlx-community/gemma-4-31b-it-4bit
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

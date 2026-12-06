# Chungulus/Qwen4-35B-A3B-GPTQ-INT4-G128

## Resumen

Qwen4-35B-A3B-GPTQ-INT4-G128 es una cuantización de 4 bits del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario Chungulus mediante la librería GPTQModel. El modelo base, Qwen/Qwen4-35B-A3B, es un transformer de tipo mezcla de expertos (MoE) con capacidad de procesamiento de imagen y texto, publicado bajo licencia Apache 2.0. Esta versión cuantizada reduce el peso de los pesos originales a enteros de 4 bits con agrupación de 128 columnas, lo que facilita su despliegue en hardware con VRAM limitada.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de gran tamaño con un consumo de memoria notablemente inferior al de los pesos en bfloat16. El repositorio ocupa 64,1 GB e incluye un runtime específico (`qwen4_vision_runtime.py`) para cargar la torre de visión del modelo base.

La información pública disponible es escasa: el repositorio no registra descargas ni interacciones, y la model card se limita a describir el proceso de cuantización. Los datos sobre arquitectura interna, composición del dataset de entrenamiento y rendimiento en benchmarks no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) multimodal, según el nombre del modelo base; detalles internos no disponibles |
| Parametros totales | 56.823.261.843 (según safetensors del repositorio cuantizado) |
| Parametros activos | no disponible (el nombre indica A3B, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GPTQ INT4 con agrupación de 128 columnas (G128), simétrica |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería gptqmodel) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura de mezcla de expertos (MoE) con capacidades multimodales de imagen a texto, según indican el nombre y la etiqueta `image-text-to-text`. No se dispone de información sobre el número de expertos, la dimensión de las capas, el mecanismo de atención ni la composición del dataset de entrenamiento original.

La cuantización se realizó con GPTQModel, usando cuantización simétrica, ordenación de activaciones y 128 secuencias de calibración de 2.048 tokens cada una. El proceso aprovechó Metal en un equipo Mac para acelerar la actualización de bloques GPTQ de 128 columnas, la captura y reproducción de activaciones de expertos enrutados mediante matmul bfloat16 nativo, y la atención nativa Metal cuando el checkpoint lo permite. No se documentan fases de RLHF, DPO ni ajuste fino adicional en esta versión.

## Capacidades

- Generación de texto y conversación multi-turno, según la etiqueta `conversational`.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`), con una torre de visión que debe cargarse mediante el runtime incluido.
- Razonamiento y respuesta a instrucciones, asumiendo las capacidades heredadas del modelo base.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido, audio u otras capacidades especiales: no disponible en la información proporcionada.

## Casos de uso

- Asistente multimodal en local: el modelo puede recibir imágenes y texto y generar respuestas conversacionales, lo que permite desplegar un asistente visual en hardware con VRAM limitada gracias a la cuantización INT4.
- Análisis de documentos escaneados: al combinar entrada de imagen y texto, puede extraer y resumir información de capturas, formularios o páginas escaneadas en un flujo de conversación.
- Prototipado de aplicaciones de visión-lenguaje: investigadores pueden evaluar el comportamiento del modelo base en tareas de descripción de imágenes o respuesta a preguntas visuales sin necesidad de pesos en bfloat16.
- Despliegue en estaciones de trabajo con GPU de consumo: la reducción a 4 bits facilita ejecutar un modelo de más de 56.000 millones de parámetros en entornos con menos de 48 GB de VRAM, según la cuantización.
- Generación de descripciones accesibles: el modelo puede producir texto alternativo o descripciones de imágenes para sistemas de accesibilidad, integrado en pipelines de procesamiento por lotes.
- Evaluación comparativa de cuantizaciones: sirve como referencia para medir la pérdida de calidad frente a los pesos originales en tareas de imagen-texto, útil en laboratorios que estudian técnicas de compresión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 64,1 GB en formato safetensors INT4; se requiere al menos esa cantidad de memoria, más overhead de activaciones y del runtime de visión, por lo que se recomienda un mínimo de 70-80 GB de VRAM para una ejecución cómoda.
- GPU recomendadas: A100 de 80 GB, H100 de 80 GB o configuraciones multi-GPU. No se confirma compatibilidad con GPU de consumo de 24 GB.
- Cabe en GPU de consumo: no disponible; por el tamaño del repositorio, no es probable en tarjetas de 24 GB sin técnicas adicionales de offloading.
- Opciones de despliegue: GPTQModel 7.15 con el script `qwen4_vision_runtime.py` incluido; compatibilidad con vLLM, llama.cpp, Ollama o TGI no está confirmada en la información proporcionada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-GPTQ-INT4-G128 | 56.823.261.843 (según safetensors) | no disponible | Apache 2.0 | safetensors INT4 | Esta ficha |
| Qwen/Qwen4-35B-A3B (base) | no disponible | no disponible | Apache 2.0 | bfloat16 | Pesos originales sin cuantizar |
| Otras cuantizaciones del mismo base | no disponible | no disponible | Apache 2.0 | no disponible | No se han identificado en la información |

No se dispone de datos de rendimiento ni de especificaciones completas de alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- La cuantización INT4 puede degradar la calidad de las respuestas y de la percepción visual respecto a los pesos en bfloat16; no se han publicado evaluaciones que cuantifiquen esta pérdida.
- El repositorio no registra descargas ni validación comunitaria, por lo que su robustez en producción no está contrastada.
- La model card no documenta sesgos conocidos, tasas de alucinación ni limitaciones idiomáticas del modelo base.
- El uso comercial está permitido por la licencia Apache 2.0, pero se recomienda revisar el archivo `LICENSE` del repositorio y la licencia del modelo base para confirmar condiciones de redistribución.
- La carga del modelo requiere el runtime específico `qwen4_vision_runtime.py` y GPTQModel 7.15; otras herramientas de inferencia pueden no ser compatibles.
- No se dispone de información sobre la longitud de contexto efectiva tras la cuantización ni sobre el comportamiento en conversaciones de muchos turnos.
- El proceso de cuantización se realizó en hardware Apple con Metal, lo que puede influir en las características numéricas de los pesos resultantes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Chungulus/Qwen4-35B-A3B-GPTQ-INT4-G128
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Librería GPTQModel: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada

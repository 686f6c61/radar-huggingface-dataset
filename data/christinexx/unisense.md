# Christinexx/Unisense

## Resumen

UniSense-9B es un modelo multimodal derivado de Qwen3.5-9B, desarrollado por el usuario Christinexx, orientado a la comprensión de sensores: genera texto a partir de entradas como profundidad, nubes de puntos, tacto, mediciones inerciales, imágenes térmicas, radar, movimiento y olores. Se distribuye en Hugging Face con licencia Apache 2.0 y pesos en formato safetensors, con un total de 9.549.427.708 parámetros y un repositorio de 21,6 GB.

El modelo reutiliza el backbone Qwen3.5-9B y añade proyectores de sensores, routers y expertos específicos por modalidad, además de torres de visión y voz con sus ficheros de procesador. La carga requiere un checkout del repositorio UniSense, cuyo cargador `unisense/inference.py` gestiona el checkpoint completo.

Es relevante por su propuesta de unificar un conjunto amplio de modalidades sensoriales en un mismo modelo de 9B con licencia permisiva, aunque la información publicada es escasa: no se detallan datos de entrenamiento, benchmarks ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multimodal basada en Qwen3.5-9B (backbone transformer) con proyectores de sensores, routers y expertos por modalidad; torres de visión y voz |
| Parametros totales | 9.549.427.708 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del backbone Qwen3.5-9B y lo extiende con componentes específicos para múltiples modalidades sensoriales. Los shards del checkpoint incluyen el backbone, los proyectores de sensores y routers y expertos específicos por modalidad. Las torres de visión y voz se distribuyen con sus ficheros de procesador correspondientes, lo que sugiere un diseño de tipo encoder-proyector-backbone para las entradas visuales y de audio.

La model card no describe la composición del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de alineación como RLHF, DPO o SFT. Tampoco se detalla la innovación técnica concreta del enrutado entre expertos por modalidad. El único dato adicional es la referencia al fichero LICENSE con los avisos de los componentes Qwen y Whisper incluidos.

## Capacidades

- Generación de texto condicionada a entradas de profundidad y nubes de puntos.
- Comprensión de señales táctiles e interacción física.
- Interpretación de mediciones inerciales y datos de movimiento.
- Procesamiento de imágenes térmicas y radar.
- Reconocimiento de olores (señales químicas).
- Procesamiento de voz mediante la torre Whisper incluida.
- Procesamiento de imágenes mediante la torre de visión incluida.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidad especial: compresión multimodal de sensores en una única arquitectura de 9B.

## Casos de uso

- Robótica de manipulación: combinar profundidad, nubes de puntos y señales táctiles para que un brazo robótico identifique objetos y ajuste la fuerza de agarre, aprovechando la entrada conjunta de varias modalidades.
- Inspección térmica industrial: analizar imágenes térmicas combinadas con datos de radar o profundidad para detectar anomalías en maquinaria y generar informes en texto.
- Sistemas de automoción y drones: fusionar radar, mediciones inerciales y movimiento para interpretar el entorno y producir descripciones o decisiones en lenguaje natural.
- Dispositivos vestibles de salud: interpretar señales inerciales, tacto y olfato para monitorizar actividad, caídas o cambios de contexto del usuario.
- Interfaces hápticas y de realidad aumentada: traducir entradas táctiles y de movimiento en respuestas textuales para asistentes o sistemas de control.
- Detección de olores en entornos industriales o alimentarios: usar la modalidad de olor junto con visión para clasificar sustancias y generar alertas en lenguaje natural.
- Integración en pipelines de agentes multimodales: usar el modelo como módulo de percepción sensorial en un sistema mayor, aunque el soporte de tool calling no está documentado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 9B en fp16 requiere aproximadamente 18-19 GB solo para pesos, y en cuantización de 8 bits unos 9-10 GB; sin embargo, el repo ocupa 21,6 GB por los componentes adicionales de sensores, visión y voz.
- GPU recomendadas: no disponible en la información proporcionada. Un A100 40GB/80GB o H100 serían necesarios si se mantiene fp16 con las torres adicionales; en consumer GPU (RTX 4090 de 24 GB) solo cabría con cuantización del backbone, siempre que se soporte.
- Compatibilidad con consumer GPU: no confirmada; depende de cuantizaciones no documentadas.
- Opciones de despliegue: el autor indica usar el cargador `unisense/inference.py` del repositorio UniSense; no se confirma compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniSense-9B | 9.549.427.708 | no disponible | sin benchmarks | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible | no disponible | no disponible en la información | Hugging Face (Qwen/Qwen3.5-9B) |
| Alternativas multimodales de 9B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la información proporcionada para establecer comparativas cuantitativas con otros modelos de comprensión sensorial.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; el autor no publica análisis de sesgos.
- Riesgo de alucinación: no evaluado ni documentado.
- Limitación de contexto: la longitud de contexto no está especificada, lo que impide planificar aplicaciones con conversaciones largas.
- Idiomas: no se detallan los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el fichero LICENSE incluye avisos upstream de los componentes Qwen y Whisper que deben respetarse.
- Carga no estándar: requiere un checkout del repositorio GitHub de UniSense y su cargador específico; no se garantiza funcionamiento con transformers estándar ni con frameworks de serving habituales.
- Repositorio distribuido en 21,6 GB pese a los 9,5B de parámetros, lo que implica componentes adicionales significativos y mayor consumo de disco y memoria.
- Sin benchmarks ni documentación de entrenamiento, la calidad en tareas reales no está verificada.
- El ID del repositorio en la model card aparece como "Christinexx/Unisense-9B", mientras que en Hugging Face figura como "Christinexx/Unisense"; conviene verificar cuál es el identificador correcto.

## Enlaces

- Hugging Face: https://huggingface.co/Christinexx/Unisense
- Repositorio GitHub de UniSense: https://github.com/Shiyun-x/Unisense
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

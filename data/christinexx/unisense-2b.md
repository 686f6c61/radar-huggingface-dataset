# Christinexx/Unisense-2B

## Resumen

UniSense-2B es un modelo multimodal de 2.268.660.556 parámetros (2,27 B) construido sobre el backbone Qwen/Qwen3.5-2B y orientado a la comprensión de sensores: genera texto a partir de profundidad (depth), nubes de puntos (point clouds), tacto, medidas inerciales, imágenes térmicas, radar, movimiento y olores. Lo publica el usuario Christinexx (0 descargas y 0 likes en el Hub en el momento de la consulta). Resuelve un problema específico: unificar modalidades sensoriales no habituales en un único modelo de lenguaje multimodal, en lugar de mantener un codificador y un pipeline separados por cada sensor.

El repositorio ocupa 6,8 GB e incluye el backbone, los proyectores de sensor, routers y expertos específicos por modalidad, además de las torres de visión y voz junto con sus ficheros de procesador. La carga requiere un checkout del código fuente de UniSense, ya que el cargador de checkpoint completo (`unisense/inference.py`) no está empaquetado en el repo de pesos. Los pesos están en safetensors y el modelo base es un finetune de Qwen3.5-2B.

El interés actual radica en la amplitud de modalidades cubiertas con un tamaño reducido (2,27 B), lo que lo hace desplegable en GPUs de consumo, aunque la ausencia de licencia explícita, resultados de benchmarks y evaluación pública limita seriamente su uso en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-2B con proyectores de sensor, routers y expertos específicos por modalidad (etiqueta de arquitectura: Unisense_Qwen3_5_VL) |
| Parámetros totales | 2.268.660.556 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el fichero LICENSE contiene avisos de componentes Qwen y Whisper) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La model card describe un backbone Qwen3.5-2B que recibe entradas de sensores y genera texto. El checkpoint incluye, además del backbone, proyectores de sensor y routers y expertos específicos por modalidad; las torres de visión y voz se distribuyen con sus ficheros de procesador. Los shards safetensors contienen todos estos componentes, y la carga se realiza con el cargador de checkpoint completo situado en `unisense/inference.py` del repositorio `Shiyun-x/Unisense`, que devuelve tokenizer, modelo, procesador de imagen y procesador de voz.

No hay información pública en la model card sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas concretas (decodificación especulativa, atención lineal, etc.). Los metadatos del Hub indican `base_model:finetune:Qwen/Qwen3.5-2B`, lo que confirma un proceso de ajuste sobre el modelo base, pero sin detalles procedimentales. La etiqueta de pipeline en el Hub figura como "no disponible".

## Capacidades

- Generación de texto a partir de múltiples modalidades sensoriales: profundidad, nubes de puntos, tacto, medidas inerciales (IMU), imágenes térmicas, radar, movimiento y olores.
- Comprensión multimodal con torre de visión y torre de voz (componente Whisper citado en los avisos de licencia), con procesadores incluidos en el repo.
- Procesamiento conjunto de entradas visuales y de audio mediante los proyectores y routers por modalidad.
- Generación de texto en lenguaje natural como salida de todas las modalidades.
- Soporte de tool calling / function calling: no disponible en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible en la documentación.
- Capacidades multilingües: no disponible (idiomas no declarados).
- Modo de razonamiento (thinking): no disponible en la documentación.

## Casos de uso

- Robótica móvil con percepción multisensorial: combinar nubes de puntos de LiDAR con IMU y profundidad para que el modelo describa el entorno y los obstáculos, aprovechando que una sola red consume todas esas modalidades sin pipelines independientes.
- Interacción táctil en robótica de manipulación: pasar lecturas de sensores táctiles al modelo para generar descripciones del estado de agarre o alertar de deslizamientos, usando el proyector de tacto incluido en el checkpoint.
- Inspección térmica industrial: introducir imágenes térmicas y obtener etiquetas textuales de anomalías, con la ventaja de no requerir un clasificador específico entrenado por instalación.
- Detección y descripción en radar para automoción o interior: procesar entradas de radar junto con movimiento para producir informes textuales de escena, útil en prototipado de sistemas ADAS de bajo coste.
- Análisis de datos inerciales y de movimiento: resumir secuencias de IMU o capturas de movimiento en texto para monitorización de actividad o detección de caídas en entornos asistenciales.
- Narración asistida de vídeo o escenas con audio: el modelo dispone de torre de voz y torre de visión, además de procesadores, por lo que puede transcribir o describir contenido audiovisual en un flujo único.
- Análisis de olor en aplicaciones de calidad alimentaria o seguridad: la modalidad de olfato permite convertir lecturas de sensores de gas en descripciones textuales sin clasificadores ad hoc.
- Prototipado académico de modelos sensor-a-texto: al ser un checkpoint de 6,8 GB con safetensors y código de carga público, sirve como base para investigación reproducible en comprensión multisensorial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,27 B de parámetros, los pesos en bfloat16 rondan los 4,5 GB; en int8 unos 2,3 GB; en 4 bits alrededor de 1,2 GB. A esto hay que añadir la memoria de los proyectores, torres de visión y voz y buffers de las modalidades procesadas, no cuantificada en la información disponible.
- GPU recomendadas: no hay recomendaciones del autor. Por tamaño, caben modelos de 8 GB de VRAM en fp16 y cualquier GPU con 24 GB o más (RTX 4090, A100, H100) sin restricciones de peso.
- GPU de consumo: sí cabe previsiblemente en RTX 3060 12 GB, RTX 4070/4080 y RTX 4090 en cuantización de 8 o 4 bits, aunque la memoria total depende de los componentes adicionales del checkpoint, no desglosados en la model card.
- Opciones de despliegue: la model card indica explícitamente el cargador de checkpoint completo de UniSense (`unisense/inference.py`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniSense-2B | 2.268.660.556 | no disponible | Profundidad, point clouds, tacto, IMU, térmico, radar, movimiento, olor, visión, voz | no disponible | Hugging Face y repo GitHub de UniSense |
| Qwen/Qwen3.5-2B (modelo base) | no disponible en la consulta | no disponible | Texto y visión según Qwen3.5 | según el repositorio de Qwen | Hugging Face |
| Alternativas sensor-a-texto de 2-3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han identificado en la información proporcionada modelos directamente comparables en el mismo nicho (multisensorial con tacto, radar y olor). El modelo base Qwen/Qwen3.5-2B es la referencia más directa en tamaño y backbone.

## Limitaciones y advertencias

- Licencia no declarada en el Hub: no se puede asumir uso comercial. El fichero LICENSE contiene avisos de los componentes Qwen y Whisper, cuyas condiciones propias deben revisarse antes de cualquier despliegue.
- Sin resultados de benchmarks publicados, no hay evidencia cuantitativa de calidad de salida en ninguna de las modalidades.
- 0 descargas y 0 likes en el momento de la consulta: ausencia de validación pública, uso y pruebas por terceros.
- La carga no es estándar de Hugging Face: requiere un checkout del repo `Shiyun-x/Unisense` con el cargador `load_model`, lo que añade dependencias y una superficie de mantenimiento no estándar.
- Riesgo de alucinación inherente a modelos generativos de 2,27 B; no se informa de evaluación de fiabilidad ni de mitigaciones.
- Idiomas soportados y longitud de contexto no declarados: no se puede planificar el soporte multilingüe ni calcular costes de contexto largo.
- No se documenta soporte para servidores de inferencia estándar (vLLM, TGI), lo que puede bloquear su integración en stacks de producción convencionales.
- La memoria total de ejecución no es trivial de calcular a partir del tamaño de parámetros porque el checkpoint añade proyectores, routers, expertos y torres de visión/voz no cuantificados en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Christinexx/Unisense-2B
- Repositorio UniSense (cargador y código): https://github.com/Shiyun-x/Unisense
- Modelo base: Qwen/Qwen3.5-2B (referenciado en metadatos del Hub; URL no proporcionada en la búsqueda)

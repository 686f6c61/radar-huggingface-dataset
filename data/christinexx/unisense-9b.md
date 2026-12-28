# Christinexx/Unisense-9B

## Resumen

UniSense-9B es un modelo multimodal desarrollado por el usuario Christinexx que parte del backbone Qwen/Qwen3.5-9B y le añade capacidad para generar texto a partir de modalidades sensoriales no convencionales: profundidad, nubes de puntos, tacto, medidas inerciales, imágenes térmicas, radar, movimiento y olfato. El modelo incluye el backbone, proyectores de sensores y routers y expertos específicos por modalidad, además de torres de visión y voz con sus ficheros de procesador.

Se distribuye en formato safetensors con 9.549.427.708 parámetros y un repositorio de 21,6 GB en Hugging Face. Su relevancia radica en la unificación de múltiples señales sensoriales heterogéneas en un único modelo de lenguaje, algo poco habitual frente a los modelos visión-lenguaje estándar, aunque la documentación pública es muy escasa y no se especifican licencia, idiomas ni resultados de evaluación.

La carga del modelo no se realiza con `transformers` de forma directa: la model card indica que debe usarse el cargador de checkpoint completo incluido en el repositorio de código `unisense/inference.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone Qwen3.5-9B con proyectores de sensores, routers y expertos por modalidad; torres de visión y voz |
| Parametros totales | 9.549.427.708 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (el fichero LICENSE incluye avisos de componentes Qwen y Whisper) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre el backbone Qwen/Qwen3.5-9B (etiquetado como `base_model:finetune`), al que se añaden componentes específicos: proyectores para cada modalidad sensorial (profundidad, nubes de puntos, tacto, inercial, térmico, radar, movimiento y olfato), routers y expertos por modalidad, y torres de visión y voz con sus procesadores. La model card menciona explícitamente que los shards incluyen el backbone, los proyectores de sensores y los routers y expertos específicos de cada modalidad.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco se detalla la innovación técnica del enrutamiento entre modalidades más allá de la existencia de routers y expertos por modalidad. Los componentes de voz y visión corresponden a Whisper y Qwen según los avisos de licencia incluidos.

## Capacidades

- Generación de texto condicionada por múltiples modalidades sensoriales: profundidad, nubes de puntos, tacto, medidas inerciales, imágenes térmicas, radar, movimiento y olfato.
- Procesamiento de visión estándar mediante la torre de visión incluida (con sus ficheros de procesador).
- Procesamiento de voz mediante la torre de voz incluida.
- Enrutamiento por modalidad mediante routers y expertos específicos.
- Generación de texto a partir de combinaciones de sensores, según la descripción de la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento explícito (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Robótica con percepción multimodal: el modelo puede recibir lecturas de profundidad, nubes de puntos e inerciales y generar descripciones o decisiones en texto, lo que resulta útil para sistemas de navegación y manipulación que necesitan interpretar el entorno en lenguaje natural.
- Inspección térmica industrial: a partir de imágenes térmicas, el modelo puede generar informes textuales sobre anomalías detectadas en equipos, integrándose en pipelines de mantenimiento predictivo.
- Interfaces táctiles y hápticas: con datos de sensores de tacto, el modelo puede describir propiedades de superficies u objetos, útil en investigación de robótica de manipulación y en sistemas de asistencia.
- Análisis de radar para automoción: el modelo puede convertir lecturas de radar en descripciones textuales del entorno, aplicable a sistemas de asistencia a la conducción que requieran resúmenes legibles por humanos.
- Detección y descripción de movimiento: con medidas de movimiento, el modelo puede generar descripciones de actividad, útil en monitorización de personas o análisis deportivo.
- Aplicaciones de olfato electrónico: el modelo puede generar texto a partir de señales de sensores olfativos, con aplicaciones en control de calidad alimentaria o detección de gases.
- Investigación multimodal: como base para experimentos de fusión de modalidades sensoriales en un único modelo de lenguaje, gracias a su arquitectura de proyectores y expertos por modalidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.549.427.708 parámetros en safetensors, en precisión completa (fp32) se requerirían aproximadamente 38 GB; en bf16/fp16, unos 19 GB; en cuantización de 8 bits, unos 9,5 GB; en 4 bits, unos 4,8 GB. Estas cifras son estimaciones a partir del número de parámetros, no datos publicados.
- GPU recomendadas: no disponibles en la información proporcionada. Por tamaño, una GPU con 24 GB (por ejemplo, RTX 4090) sería suficiente en bf16; para fp32 se necesitaría una A100 de 40 GB o superior.
- Cabe en GPU de consumo: sí, en bf16 en GPUs de 24 GB o más; en cuantizaciones de 8 o 4 bits cabría en GPUs de 12-16 GB, aunque no se documentan cuantizaciones oficiales.
- Opciones de despliegue: la model card indica usar el cargador de checkpoint completo de `unisense/inference.py` del repositorio `Shiyun-x/Unisense`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| UniSense-9B | 9.549.427.708 | no disponible | Texto, visión, voz, profundidad, nubes de puntos, tacto, inercial, térmico, radar, movimiento, olfato | no disponible | Hugging Face (Christinexx/Unisense-9B) |
| Qwen3.5-9B (modelo base) | ~9B | no disponible | Texto (y visión/voz según variante) | no disponible | Hugging Face (Qwen/Qwen3.5-9B) |
| Modelos visión-lenguaje estándar de ~9B | ~9B | no disponible | Texto y visión | variable | Hugging Face |

No se dispone de datos de rendimiento ni de otros modelos multimodales sensoriales comparables en la información proporcionada.

## Limitaciones y advertencias

- Documentación muy escasa: no se especifican licencia, idiomas, contexto ni datos de entrenamiento, lo que dificulta evaluar su idoneidad para producción.
- Licencia no disponible: el fichero LICENSE incluye avisos de componentes Qwen y Whisper, pero no se aclaran las condiciones de uso comercial del modelo completo.
- Riesgo de alucinación: no evaluado; al ser un modelo de lenguaje generativo, existe riesgo inherente, especialmente al interpretar señales sensoriales ambiguas.
- Carga no estándar: requiere el cargador de `unisense/inference.py` del repositorio `Shiyun-x/Unisense`, no compatible directamente con `transformers` estándar.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento en ninguna modalidad.
- Uso en producción: la falta de datos de licencia, idiomas y evaluación desaconseja su despliegue en entornos productivos sin validación previa.
- Sesgos conocidos: no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Christinexx/Unisense-9B
- Repositorio de código: https://github.com/Shiyun-x/Unisense
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

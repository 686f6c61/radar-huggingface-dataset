# Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024

## Resumen

`Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024` es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, publicado por el usuario Darsala. El modelo parte de los pesos oficiales del Qwen3-4B-Instruct-2507 en precisión bfloat16 y les incorpora un adaptador LoRA fusionado, entrenado sobre preguntas y respuestas cortas generadas a partir de plantillas sobre registros de eventos meteorológicos severos en Estados Unidos ocurridos entre enero y abril de 2024: todos los tornados, todos los informes de granizo de 2 pulgadas o más y todos los informes de viento convectivo con racha medida de 65 nudos o superior.

El objetivo es especializar un modelo conversacional pequeño (4.022.468.096 parámetros) en la consulta factual de un catálogo concreto de eventos severos, mezclando ese dominio con preguntas de conocimiento general respondidas por el propio modelo base para mitigar el olvido catastrófico. La relevancia es acotada: se trata de un modelo de nicho, con 0 descargas y 0 likes en el momento de la consulta, útil como demostración de ajuste fino sobre datos tabulares georreferenciados y no como un modelo de propósito general.

La licencia es Apache-2.0, heredada del modelo base, y el repositorio ocupa 8,1 GB en formato safetensors. La model card no documenta hiperparámetros de entrenamiento, número de tokens de entrenamiento ni resultados de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-4B-Instruct-2507); detalles internos no disponibles en la informacion proporcionada |
| Parametros totales | 4.022.468.096 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; los pesos se publican en bfloat16 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del Qwen3-4B-Instruct-2507 mediante un adaptador LoRA que se ha fusionado en los pesos y se almacena en bfloat16. La configuración, la configuración de generación, el tokenizador y los ficheros de licencia son los del modelo base Qwen/Qwen3-4B-Instruct-2507 en la revisión `cdbee75f17c01a7cc42f958dc650907174af0554`, sin cambios; únicamente se han modificado los ficheros de pesos.

Los datos de entrenamiento consisten en preguntas y respuestas cortas escritas a partir de plantillas sobre los registros de eventos meteorológicos severos de EE. UU. iniciados entre enero y abril de 2024 (tornados, granizo de 2 pulgadas o más y viento con racha de 65 nudos o más), mezcladas con respuestas del propio modelo base a preguntas de conocimiento general. Las fuentes citadas son el dataset `Silurian/nexrad-storm-catalog` (Apache-2.0, que republica registros de la Storm Events Database de NOAA NCEI), el fichero `geojson-counties-fips.json` de `plotly/datasets` (MIT) para condados, y `samayo/country-json` (MIT) junto con `plotly/datasets` (MIT) para los hechos de conocimiento general; las preguntas de aritmética y ortografía son generadas. No se documentan el número de tokens de entrenamiento, la composición exacta del dataset, la existencia de RLHF/DPO ni innovaciones técnicas adicionales.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen3-4B-Instruct-2507.
- Consulta factual sobre eventos meteorológicos severos de EE. UU. entre enero y abril de 2024 (tornados, granizo ≥ 2 pulgadas, viento con racha ≥ 65 nudos), incluyendo datos de condados.
- Respuesta a preguntas de conocimiento general, aritmética y ortografía, gracias a la mezcla de datos del modelo base.
- Soporte de tool calling / function calling: no documentado en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado en la model card; no disponible.
- Capacidades multilingües: limitadas al inglés según los metadatos del Hub.
- Capacidades especiales (modo thinking, visión, audio): no documentadas en la model card; no disponible.

## Casos de uso

- Consulta de catálogo de eventos severos: el modelo responde preguntas plantilla sobre tornados, granizo y viento registrados entre enero y abril de 2024, lo que permite construir un asistente de consulta rápida sobre ese subconjunto de la Storm Events Database de NOAA.
- Filtrado por condado: gracias a los datos de `geojson-counties-fips.json` usados en el entrenamiento, puede responder preguntas sobre eventos asociados a condados concretos de EE. UU. dentro del periodo cubierto.
- Demostración de ajuste fino sobre datos tabulares: sirve como ejemplo reproducible de cómo fusionar un LoRA sobre un modelo de 4B para especializarlo en un dominio factual acotado.
- Evaluación de olvido catastrófico: al mezclar preguntas de conocimiento general del modelo base, es útil para estudiar cuánto retiene el modelo tras el fine-tune en tareas ajenas al dominio.
- Prototipado de asistentes meteorológicos de nicho: puede integrarse en un pipeline de consulta interna donde las preguntas se limiten al periodo y tipo de eventos cubiertos, con validación humana de las respuestas.
- Generación de respuestas cortas y estructuradas: su entrenamiento con plantillas lo hace adecuado para tareas de extracción de campos concretos (fecha, tipo de evento, condado, intensidad) en lugar de generación libre extensa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, los 4.022.468.096 parámetros ocupan aproximadamente 8 GB de pesos, por lo que se recomienda al menos 10-12 GB de VRAM para incluir caché KV y overhead. En cuantización de 8 bits (no publicada, pero convertible con herramientas estándar) serían unos 4 GB; en 4 bits, unos 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para despliegue en producción; RTX 4090, RTX 3090 o RTX A6000 para inferencia local en bfloat16.
- Cabe en GPU de consumo: sí, en GPUs con 12 GB o más en bfloat16 (RTX 3060 12 GB, RTX 4070 Ti, RTX 4090); en cuantización de 4 bits podría caber en GPUs de 6-8 GB, aunque no se han publicado pesos cuantizados.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers, siempre que se conviertan los pesos safetensors a los formatos correspondientes (no se incluyen GGUF en el repositorio).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024 | 4,02 B | No disponible | Sin benchmarks publicados | Apache-2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,02 B | No disponible en la información proporcionada | No disponible en la información proporcionada | Apache-2.0 | Hugging Face (modelo base oficial) |
| Alternativas de 4B de otros fabricantes | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa posible es con su modelo base Qwen/Qwen3-4B-Instruct-2507, del que hereda arquitectura, tokenizador y configuración; la diferencia es el adaptador LoRA fusionado sobre eventos meteorológicos severos. No se dispone de datos de benchmarks para ninguno de los dos en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3-4B-Instruct-2507, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinación: alto en consultas fuera del dominio de entrenamiento (eventos severos de enero a abril de 2024 en EE. UU.); el modelo puede inventar datos de eventos, fechas o condados no presentes en el catálogo.
- Limitaciones de contexto o idioma: solo inglés; la longitud de contexto no está documentada en la información disponible y debe verificarse contra el modelo base.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el modelo es una versión modificada del Qwen3-4B-Instruct-2507 y debe conservarse el aviso de licencia y la atribución correspondiente.
- Caveats para producción: el modelo tiene 0 descargas y 0 likes, no se han publicado evaluaciones ni hiperparámetros de entrenamiento, y los datos de entrenamiento están limitados a un periodo de cuatro meses y a tres tipos de evento; no es adecuado como fuente autoritativa de información meteorológica sin validación contra la Storm Events Database de NOAA.
- El repositorio ocupa 8,1 GB, lo que implica que los pesos se almacenan en bfloat16 sin cuantizar; no se ofrecen variantes GGUF ni cuantizadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Darsala/qwen3-4b-instruct-2507-us-storm-events-jan-apr-2024
- Modelo base Qwen/Qwen3-4B-Instruct-2507: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Dataset de eventos: https://huggingface.co/datasets/Silurian/nexrad-storm-catalog
- Dataset de condados (plotly/datasets): https://github.com/plotly/datasets
- Dataset de conocimiento general (samayo/country-json): https://github.com/samayo/country-json
- Resultado de búsqueda web sin relación con el modelo: https://visaclue.com/blog/banks-for-digital-nomads/

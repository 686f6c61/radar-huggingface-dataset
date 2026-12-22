# alphaedge-ai/mt5-base-tur-16384

## Resumen

mt5-base-tur-16384 es una versión podada (trimmed) de google/mt5-base, publicada por alphaedge-ai y optimizada específicamente para el idioma turco mediante reducción del vocabulario. El modelo conserva la arquitectura original mT5 (transformer encoder-decoder de tipo text-to-text) pero reduce su vocabulario de 250.112 a 16.384 tokens, lo que se traduce en una disminución del 93,45% en el tamaño del vocabulario y del 61,64% en el número total de parámetros: de 582.401.280 a 223.395.072.

La poda se realizó con el método de trimming descrito por el equipo de Hugging Face, minando los tokens más frecuentes en un corpus de 200.000 textos en turco del dataset lbourdois/fineweb-2-trimming. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original, lo que preserva la compatibilidad con las tareas de relleno de máscaras y generación texto-a-texto típicas de mT5.

Su relevancia radica en que permite desplegar un modelo mT5 funcional en turco con una huella de memoria mucho menor (repositorio de 1,8 GB frente a los varios GB del original), a costa de perder cobertura multilingüe. Está pensado para desarrolladores que necesitan un encoder-decoder ligero para tareas de NLP en turco en entornos con recursos limitados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5, text-to-text) |
| Parámetros totales | 223.395.072 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el modelo base está etiquetado como quantized respecto a google/mt5-base) |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 de google/mt5-base: un transformer encoder-decoder preentrenado con el objetivo de denoising span-corruption sobre texto multilingüe (paper arXiv:2010.11934). No se ha realizado un reentrenamiento completo ni ajuste fino adicional; el proceso aplicado es de poda de vocabulario (trimming), que elimina los tokens poco relevantes para el turco según su frecuencia en 200.000 textos de lbourdois/fineweb-2-trimming.

Tras la poda, el vocabulario queda en 16.384 tokens, conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`. El resultado es un modelo con 223.395.072 parámetros (61,64% menos que el original) que, según la model card, debería comportarse de forma similar al original en turco con una huella de memoria mucho menor, aunque puede degradarse en otros idiomas al haberse eliminado tokens no frecuentes en la lengua seleccionada.

## Capacidades

- Generación de texto texto-a-texto (pipeline text2text-generation).
- Relleno de máscaras (pipeline fill-mask), gracias a la conservación de los tokens centinela `<extra_id_N>`.
- Procesamiento de lenguaje natural en turco: resumen, traducción dentro del par de idiomas soportado por los tokens retenidos, respuesta a preguntas y tareas de denoising.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al turco; la model card advierte explícitamente de que el rendimiento en otros idiomas puede ser deficiente.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Rellenado de texto en turco (fill-mask): el modelo puede completar palabras o fragmentos enmascarados en documentos turcos, útil para corrección ortográfica o autocompletado en editores, gracias a la retención de los tokens centinela y al vocabulario optimizado para turco.
- Resumen de documentos en turco: al ser un encoder-decoder texto-a-texto, puede ajustarse para resumir noticias o informes en turco con un coste de memoria inferior al de mT5 completo, adecuado para entornos de inferencia con GPU modesta.
- Clasificación y etiquetado de textos turcos: usando las representaciones del encoder, se puede emplear como base para modelos de clasificación de sentimiento o detección de temas en turco, con un modelo base de 223 millones de parámetros.
- Traducción turco a otros idiomas emparentados: aunque la cobertura multilingüe se ha reducido, los tokens de byte fallback permiten codificar texto de otros idiomas; puede usarse en pares de traducción donde el turco sea el idioma dominante.
- Generación de preguntas y respuestas sobre documentos: el modelo puede ajustarse para tareas de QA extractiva o generativa en turco, aprovechando la arquitectura texto-a-texto y la reducción de memoria para desplegar en servidores con recursos limitados.
- Preprocesamiento en pipelines de NLP turco: como modelo base para fine-tuning en tareas downstream (NER, análisis de sentimiento, paráfrasis) en proyectos donde el presupuesto de VRAM o de almacenamiento es reducido, dado que el repositorio ocupa 1,8 GB frente a los varios GB de mT5-base.
- Prototipado rápido en entornos de desarrollo: al ser compatible con la librería transformers y con la API de AutoModel/AutoTokenizer, puede integrarse en notebooks o servicios de inferencia ligeros para experimentar con tareas de generación en turco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. Como referencia orientativa, un modelo de 223 millones de parámetros en fp32 ocupa aproximadamente 0,9 GB de pesos, más el overhead de activaciones y del tokenizador; en fp16/bf16 rondaría los 0,45 GB, y en cuantización de 8 bits o 4 bits sería aún menor.
- GPU recomendadas: no disponible. Por tamaño, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para inferencia por lotes pequeños.
- Cabe en GPU consumer: sí, por el tamaño reducido (223 millones de parámetros) y el repositorio de 1,8 GB.
- Opciones de despliegue: transformers (AutoModel, AutoTokenizer) es la vía documentada en la model card. Otras opciones como vLLM, llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Vocabulario | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tur-16384 | 223.395.072 | 16.384 | No disponible | Turco | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 250.112 | No disponible | Multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | No disponible en la información | No disponible | No disponible | Multilingüe | Apache 2.0 | Hugging Face |

La comparativa principal es frente a google/mt5-base: el modelo podado reduce parámetros en un 61,64% y vocabulario en un 93,45%, a cambio de perder cobertura multilingüe y mantener solo el turco como idioma objetivo. Frente a mT5-small, no se dispone de datos de parámetros ni de rendimiento en la información proporcionada, por lo que no se puede establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de mT5-base, hereda los sesgos del corpus de preentrenamiento original, aunque no se documentan específicamente.
- Riesgo de alucinación: no se documenta en la model card; como modelo generativo texto-a-texto, existe riesgo de generar contenido incorrecto en tareas abiertas.
- Limitaciones de contexto o idioma: la model card advierte de que el modelo puede no funcionar bien en otros idiomas distintos del turco, ya que se eliminaron los tokens poco frecuentes en la lengua seleccionada. La longitud de contexto no está especificada.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribución y sin restricciones copyleft; no se indican restricciones adicionales.
- Caveats para producción: el modelo es una poda de vocabulario sin reentrenamiento posterior, por lo que su rendimiento en turco debería ser similar al original pero no está validado con benchmarks publicados. El pipeline declarado es fill-mask, aunque la arquitectura mT5 es texto-a-texto; conviene verificar la tarea concreta antes de desplegarlo. El número de descargas (14) y likes (1) es muy bajo, lo que sugiere poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tur-16384
- Modelo base google/mt5-base: https://huggingface.co/google/mt5-base
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934
- Imagen de estadísticas del modelo: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mt5-base-16384.png

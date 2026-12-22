# alphaedge-ai/mt5-base-ukr-16384

## Resumen

mt5-base-ukr-16384 es un modelo derivado de google/mt5-base que alphaedge-ai ha publicado en Hugging Face tras aplicar la técnica de trimming (reducción de vocabulario) especializada para ucraniano. Partiendo del mT5-base original, de 582.401.280 parámetros y un vocabulario de 250.112 tokens, se ha recortado el vocabulario a 16.384 tokens, lo que reduce el tamaño del modelo un 61,64 %, hasta 223.395.072 parámetros, y disminuye notablemente su huella de memoria.

El modelo conserva la arquitectura encoder-decoder de tipo transformer propia de mT5, así como los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original. La minería de tokens se realizó sobre 200.000 textos del conjunto de datos lbourdois/fineweb-2-trimming, orientados al ucraniano (código de idioma `uk`).

Es relevante para desarrolladores que necesiten un modelo multilingüe de tamaño medio para tareas de generación texto-a-texto y fill-mask en ucraniano con requisitos de memoria más bajos que el mT5-base completo, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 223.395.072 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mT5-base original: 512 tokens; no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no documentadas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (Xue et al., 2021, arXiv:2010.11934), un transformer encoder-decoder preentrenado de forma masiva y multilingüe. Sobre esa base, alphaedge-ai aplica trimming: se reduce el vocabulario de 250.112 a 16.384 tokens seleccionando los tokens más relevantes para el ucraniano mediante minería sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. Se mantienen los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`, lo que preserva la capacidad de representar caracteres no cubiertos por el vocabulario reducido.

No se documenta en la información disponible si hubo un reentrenamiento posterior al recorte del vocabulario, ni detalles sobre el proceso de minería (frecuencias, criterios de selección, número de tokens por idioma). El modelo se etiqueta como relación "quantized" respecto a google/mt5-base, lo que indica que se trata de una versión reducida del original más que de un modelo entrenado desde cero.

## Capacidades

- Generación de texto texto-a-texto (pipeline `text2text-generation` declarado en los tags).
- Rellenado de máscaras (pipeline `fill-mask` declarado en la ficha).
- Procesamiento de texto en ucraniano, gracias al vocabulario recortado y especializado.
- Capacidad de representar caracteres fuera del vocabulario mediante byte fallback (256 tokens de byte conservados).
- Soporte de tokens centinela `<extra_id_N>` para tareas de denoising y span corruption propias de mT5.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento (thinking).
- Capacidades multilingües muy limitadas: el propio autor advierte que el modelo puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en ucraniano.

## Casos de uso

- Rellenado de máscaras en textos ucranianos: el modelo puede utilizarse con la pipeline `fill-mask` para completar palabras o fragmentos en frases en ucraniano, aprovechando el vocabulario especializado y el menor tamaño de memoria.
- Corrección y normalización de texto: tareas de denoising o reconstrucción de texto con ruido mediante los tokens centinela `<extra_id_N>`, útiles en pipelines de limpieza de corpus en ucraniano.
- Clasificación y etiquetado de texto ucraniano: el encoder puede usarse como extractor de características para tareas downstream (sentimiento, tópicos) con fine-tuning ligero, dado su tamaño reducido.
- Generación de resúmenes o paráfrasis en ucraniano: al ser un modelo texto-a-texto, puede ajustarse con fine-tuning supervisado para tareas generativas en ese idioma.
- Despliegue en entornos con recursos limitados: su tamaño de 223 millones de parámetros y 1,8 GB de repositorio lo hacen apto para inferencia en GPU de gama media o incluso CPU en tareas por lotes.
- Investigación sobre trimming de vocabularios: sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en modelos multilingües, con el dataset de minería y el blog de referencia disponibles.
- Prototipado rápido de aplicaciones NLP en ucraniano: al ser compatible con la librería `transformers` y `endpoints_compatible`, puede integrarse en demos y pruebas de concepto sin infraestructura pesada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 0,9 GB solo para pesos (223 millones de parámetros × 4 bytes), más overhead de activaciones y tokenizador; en la práctica, alrededor de 1,5-2 GB.
- En fp16/bf16: aproximadamente 0,45 GB de pesos, con un total estimado de 1-1,5 GB incluyendo activaciones.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM, como GTX 1650, RTX 3050, RTX 3060 o superiores; también cabe en A100, H100 y similares sin problema.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer actuales.
- Opciones de despliegue: `transformers` (librería declarada), y por compatibilidad con safetensors y arquitectura mT5, potencialmente vLLM, TGI o llama.cpp si se generan conversiones, aunque no se documentan en la ficha.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-ukr-16384 | 223.395.072 | no disponible | ucraniano | Apache 2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | 512 tokens (original) | multilingüe (101 idiomas) | Apache 2.0 | Hugging Face |
| google/mt5-small | 300.000.000 (aprox.) | 512 tokens (original) | multilingüe | Apache 2.0 | Hugging Face |
| google/mt5-large | 1.200.000.000 (aprox.) | 512 tokens (original) | multilingüe | Apache 2.0 | Hugging Face |

La comparativa con otros modelos recortados específicamente para ucraniano no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado en ucraniano; su rendimiento en otros idiomas puede degradarse notablemente porque se eliminaron tokens poco frecuentes fuera de ese idioma.
- Riesgo de alucinación inherente a los modelos generativos de este tipo; no se documentan evaluaciones de fidelidad.
- No se documenta la longitud de contexto efectiva tras el trimming; el mT5-base original soporta 512 tokens, pero no se confirma en esta ficha.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- Al ser un modelo derivado de mT5-base mediante cuantización/recorte, puede presentar diferencias de rendimiento respecto al original no cuantificadas en la ficha.
- No se documentan sesgos específicos, pero hereda los sesgos del corpus de entrenamiento de mT5 y del dataset fineweb-2.
- El número de descargas (19) y likes (0) es muy bajo, lo que sugiere poca validación comunitaria; conviene evaluar en el caso de uso concreto antes de producción.
- No se documentan cuantizaciones GGUF ni formatos alternativos listos para usar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-ukr-16384
- Modelo base google/mt5-base: https://huggingface.co/google/mt5-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934

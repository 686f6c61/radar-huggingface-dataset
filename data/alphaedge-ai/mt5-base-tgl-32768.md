# alphaedge-ai/mt5-base-tgl-32768

## Resumen

mt5-base-tgl-32768 es una versión podada (trimmed) de google/mt5-base, desarrollada por alphaedge-ai, especializada en tagalo (tl). El modelo reduce el vocabulario original de 250.112 tokens a 32.768 tokens mediante la técnica de trimming, lo que recorta el tamaño del modelo un 57,32% (de 582.401.280 a 248.560.896 parámetros). Mantiene los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>` del vocabulario original.

La relevancia de este modelo radica en su menor huella de memoria: al reducir drásticamente el vocabulario, se obtiene un modelo más ligero con un rendimiento esperado similar al original para el idioma objetivo, aunque degradado para otros idiomas cuyos tokens fueron eliminados. Es una opción práctica para despliegues con recursos limitados en tareas de tagalo, como fill-mask y generación texto a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mT5) |
| Parametros totales | 248.560.896 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada en la model card) |
| Idiomas soportados | tl (tagalo) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mT5 (transformer encoder-decoder) de google/mt5-base, presentada en el paper arXiv:2010.11934. No se ha reentrenado desde cero: la model card indica que es una versión podada del modelo base mediante reducción de vocabulario, con relación `base_model_relation: quantized`. El vocabulario se redujo un 86,90% (de 250.112 a 32.768 tokens), conservando los 256 tokens de byte fallback y los 100 tokens centinela `<extra_id_N>`.

La minería de tokens se realizó sobre 110.351 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de información sobre datos de entrenamiento adicionales, número de tokens de entrenamiento, ni si hubo ajuste fino con RLHF o DPO. La innovación técnica destacable es el propio método de trimming, documentado en el blog de Hugging Face "Introduction to Trimming".

## Capacidades

- Generación de texto texto-a-texto (text2text-generation) en tagalo.
- Relleno de máscaras (fill-mask), que es el pipeline declarado en el Hub.
- Capacidades multilingües limitadas: solo tagalo (tl); el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Relleno de huecos en textos en tagalo: usar el pipeline fill-mask para completar palabras o frases en contenido tagalo, aprovechando el vocabulario reducido y específico del idioma.
- Generación de texto en tagalo con recursos limitados: desplegar el modelo en entornos con poca memoria gracias a su tamaño reducido (57,32% menor que el original) para tareas de generación texto a texto.
- Normalización y limpieza de corpus tagalo: procesar grandes volúmenes de texto en tagalo con un modelo ligero, reduciendo costes de inferencia frente a mT5 completo.
- Clasificación o etiquetado asistido por texto: adaptar el encoder-decoder para tareas de etiquetado de secuencias en tagalo mediante fine-tuning ligero.
- Prototipado rápido en investigación: evaluar técnicas de trimming y comparar el rendimiento del modelo podado frente al original en tareas de tagalo.
- Despliegue en dispositivos con VRAM limitada: servir el modelo en GPUs de gama media o entornos edge para aplicaciones de procesamiento de lenguaje en tagalo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 248,5 millones de parámetros, en fp32 ocuparía aproximadamente 1 GB de pesos, y en fp16 alrededor de 0,5 GB, más memoria para activaciones y KV cache.
- GPU recomendadas: no especificadas en la model card. Por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100 o H100 para despliegues de mayor escala.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo (2,0 GB de repositorio).
- Opciones de despliegue: transformers (librería declarada); no se especifican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mt5-base-tgl-32768 | 248.560.896 | no disponible | tl | apache-2.0 | Hugging Face |
| google/mt5-base | 582.401.280 | no disponible | multilingüe | apache-2.0 | Hugging Face |
| google/mt5-small | no disponible en la información | no disponible | multilingüe | apache-2.0 | Hugging Face |

El modelo podado reduce parámetros un 57,32% frente a google/mt5-base y un 86,90% de vocabulario, a cambio de perder cobertura multilingüe fuera del tagalo.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no evaluado en la model card; al ser un modelo base sin ajuste instructivo, no está optimizado para respuestas factuales controladas.
- Limitaciones de contexto e idioma: solo soporta tagalo (tl); el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens poco frecuentes del vocabulario.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribución y cumplimiento de la licencia.
- Caveats para producción: es un modelo base (no instruct), con 9 descargas y 0 likes en el Hub; no hay benchmarks publicados que validen su rendimiento frente al original, por lo que conviene evaluarlo en la tarea concreta antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mt5-base-tgl-32768
- Modelo base: https://huggingface.co/google/mt5-base
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mT5: https://arxiv.org/abs/2010.11934

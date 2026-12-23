# alphaedge-ai/mbart-large-50-mkd-32768

## Resumen

mbart-large-50-mkd-32768 es una version recortada (trimmed) de facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para macedonio mediante reduccion del vocabulario. El modelo conserva la arquitectura mBART-50 original (transformer encoder-decoder de tipo seq2seq para traduccion y generacion texto-a-texto) pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que se traduce en un 86,90% menos de entradas en el vocabulario y un 36,44% menos de parametros totales: pasa de 611.129.542 a 388.411.392 parametros.

El modelo se obtiene mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens relevantes para el macedonio. Se mantienen los 52 codigos de idioma de mBART-50 y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`. Su relevancia radica en que ofrece una huella de memoria notablemente menor (repo de 1,6 GB) para despliegues centrados en macedonio, a costa de degradar el rendimiento en otros idiomas.

La licencia es MIT y el modelo se distribuye en formato safetensors compatible con la libreria transformers. Es un modelo de nicho, con 32 descargas y 0 likes en el momento de la consulta, orientado a tareas de traduccion y generacion texto-a-texto en macedonio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | macedonio (mk); se conservan los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/mbart-large-50, un transformer encoder-decoder multilingue preentrenado para traduccion y generacion texto-a-texto. Sobre esa base se aplica trimming: se reduce el vocabulario de 250.054 a 32.768 tokens, eliminando los tokens poco usados en macedonio. El proceso de minado utiliza 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens conservar.

No se indica en la informacion disponible si hubo un reentrenamiento adicional de los pesos tras el recorte del vocabulario, ni datos sobre numero de tokens de entrenamiento, composicion del dataset original de mBART-50, RLHF o DPO. La model card afirma que el modelo recortado deberia comportarse de forma similar al original con solo 32.768 tokens y una huella de memoria mucho menor, pero advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco frecuentes en los idiomas seleccionados.

## Capacidades

- Generacion de texto y generacion texto-a-texto (pipeline text2text-generation).
- Traduccion automatica, tarea principal de la familia mBART-50, con soporte para macedonio.
- Uso de codigos de idioma de mBART-50 (52 codigos, de `ar_AR` a `sl_SI`) y del token `<mask>` con el formato `[lang_code] X [eos]`.
- Capacidad multilingue nominal por herencia del modelo base, aunque degradada fuera del macedonio.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento (etiquetas think).

## Casos de uso

- Traduccion macedonio-ingles y viceversa: el modelo conserva los codigos de idioma de mBART-50 y el formato de tokenizer original, por lo que puede usarse para traducir textos en macedonio con una huella de memoria reducida frente al modelo base.
- Traduccion automatica en entornos con recursos limitados: al tener un 36,44% menos de parametros y un repo de 1,6 GB, es adecuado para despliegues en servidores modestos o contenedores con memoria restringida donde el mBART-50 completo no cabe.
- Procesamiento de contenido en macedonio a gran escala: resumen, parafraseo o reescritura de textos en macedonio usando el pipeline text2text-generation de transformers.
- Normalizacion y limpieza de texto macedonio: el modelo puede emplearse como base para tareas de reescritura o correccion de texto en ese idioma.
- Prototipado rapido de pipelines NLP para macedonio: su integracion directa con transformers (`AutoModel` y `AutoTokenizer`) permite cargarlo en pocas lineas para experimentos de investigacion.
- Servicio de traduccion interno para documentacion tecnica en macedonio: con el formato `[lang_code] X [eos]` se puede integrar en un endpoint compatible con la API de transformers para traducir documentacion de producto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 388.411.392 parametros, en precision completa (fp32) ocuparia aproximadamente 1,55 GB de pesos, y en fp16/bf16 alrededor de 0,78 GB, sin contar el overhead de activaciones y del tokenizer.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090 en fp16.
- Cabe en consumer GPU: si, por el tamano de pesos indicado (menos de 2 GB en fp32).
- Opciones de despliegue: transformers (libreria declarada en el Hub), con `AutoModel` y `AutoTokenizer`; no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mbart-large-50-mkd-32768 | 388.411.392 | no disponible | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | no disponible | MIT (modelo base) | Hugging Face |
| Otros modelos mBART-50 trimmed | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo base facebook/mbart-large-50 tiene un vocabulario de 250.054 tokens frente a los 32.768 de esta version, y 611.129.542 parametros frente a 388.411.392. No se dispone de datos de benchmarks que permitan comparar el rendimiento de ambos en macedonio.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del macedonio puede degradarse, ya que se eliminaron tokens poco frecuentes en los idiomas seleccionados para el recorte.
- No se han publicado benchmarks que validen que el rendimiento en macedonio sea equivalente al del modelo base; la model card solo afirma que "deberia" comportarse de forma similar.
- Riesgo de alucinacion: no disponible de forma especifica; es un riesgo general de los modelos generativos de texto.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: licencia MIT, que permite uso comercial con atribucion; conviene revisar tambien las condiciones del modelo base facebook/mbart-large-50.
- Caveat para produccion: el modelo tiene un uso muy bajo en el Hub (32 descargas, 0 likes) y no se documenta pipeline asignado, por lo que conviene validarlo antes de usarlo en produccion.
- No se documenta longitud de contexto, tipos de cuantizacion ni opciones de despliegue distintas de transformers.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mkd-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401
- Imagen de estadisticas del recorte: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/mbart-large-50-32768.png

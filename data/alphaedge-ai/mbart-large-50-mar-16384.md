# alphaedge-ai/mbart-large-50-mar-16384

## Resumen

mbart-large-50-mar-16384 es una version podada (trimmed) de facebook/mbart-large-50, el modelo de traduccion y generacion seq2seq multilingue de Meta AI. El autor, alphaedge-ai, ha reducido el vocabulario original de 250.054 tokens a 16.384 tokens, seleccionando los tokens mas relevantes para el marati (mr) mediante el metodo de trimming documentado por Hugging Face con 200.000 textos del dataset lbourdois/fineweb-2-trimming. El resultado es un modelo un 39,19 % mas pequeno (371,6 M de parametros frente a 611,1 M) con una huella de memoria notablemente menor.

La arquitectura es un transformer encoder-decoder (BART) con 12 capas en cada bloque, originalmente preentrenado con 50 idiomas mediante denoising y fine-tuning de traduccion. La poda del vocabulario afecta unicamente a la matriz de embeddings y a la proyeccion de salida, por lo que el modelo conserva la estructura y los pesos del original para el idioma objetivo. Se mantienen los 52 codigos de idioma de mBART-50 y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`.

Es relevante porque permite desplegar un modelo de traduccion y generacion multilingue en entornos con recursos limitados, reduciendo el coste de almacenamiento y de memoria en inferencia a cambio de una perdida de cobertura lexica en otros idiomas distintos del marati.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (BART/mBART) |
| Parametros totales | 371.617.792 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original: 1024 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas externas) |
| Idiomas soportados | mr (marati); se conservan los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del vocabulario | 16.384 tokens (original: 250.054) |
| Tamano del repositorio | 3,2 GB |
| Modelo base | facebook/mbart-large-50 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50: un transformer encoder-decoder con 12 capas de encoder y 12 de decoder, atencion multi-cabeza y embeddings compartidos entre entrada y salida. mBART-50 fue preentrenado por Meta AI con un objetivo de denoising multilingue sobre 50 idiomas y posteriormente afinado para traduccion supervisada y no supervisada, segun el paper arXiv:2008.00401.

La modificacion de alphaedge-ai consiste en un trimming de vocabulario: se analizaron 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas frecuentes en marati y se recortaron las filas correspondientes de la matriz de embeddings y de la proyeccion de salida. No se indica que se haya realizado un reentrenamiento adicional ni un ajuste fino tras el recorte; el modelo base se marca como `quantized` en los metadatos del Hub, lo que refleja la reduccion de parametros. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento del modelo original ni sobre el uso de RLHF o DPO.

## Capacidades

- Generacion de texto y traduccion seq2seq (encoder-decoder) para marati y, con reservas, para los demas idiomas de mBART-50.
- Traduccion entre el marati y los idiomas cubiertos por los codigos de idioma conservados.
- Generacion condicionada por prefijo de idioma (`[lang_code] X [eos]`).
- Rellenado de texto enmascarado mediante el token `<mask>`.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo thinking ni capacidades de vision o audio.
- Capacidad multilingue limitada por la poda: el vocabulario reducido puede degradar el rendimiento fuera del marati.

## Casos de uso

- Traduccion marati-ingles en aplicaciones web: el modelo puede integrarse en un endpoint de traduccion usando el prefijo de idioma correspondiente y el tokenizer original, con una huella de memoria un 39 % menor que mBART-50 completo.
- Traduccion de contenidos de marati a otros idiomas de mBART-50 en entornos con GPU de gama media: la reduccion de parametros permite cargar el modelo en GPUs consumer con cuantizacion en fp16.
- Generacion de resumenes o parafraseo en marati: al ser un modelo seq2seq, puede utilizarse para tareas de generacion condicionada con el prefijo de idioma `mr_IN`.
- Rellenado de texto enmascarado para tareas de correccion o completado en marati mediante el token `<mask>`.
- Prototipado rapido de pipelines de traduccion en investigacion: el tamano reducido acelera la carga y el despliegue en entornos de desarrollo.
- Despliegue en dispositivos con VRAM limitada: el modelo en fp16 ocupa aproximadamente 0,75 GB de pesos, lo que permite ejecutarlo en GPUs de 4-8 GB junto con el resto del pipeline.
- Fine-tuning especifico para dominios en marati: el vocabulario reducido acelera el ajuste fino al tener una capa de salida mucho menor que el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,75 GB en fp16 (371,6 M de parametros), mas el overhead de activaciones y KV cache; en torno a 1,5-2 GB en total para secuencias cortas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, T4, L4, A10G, A100 y H100.
- Cabe en GPU consumer: si, en GPUs de 4 GB o superiores (por ejemplo, GTX 1650, RTX 3050, RTX 4060).
- Opciones de despliegue: transformers (AutoModel/AutoTokenizer), vLLM (soporte seq2seq limitado), TGI, ONNX Runtime; llama.cpp no soporta arquitectura encoder-decoder BART de forma nativa.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-mar-16384 | 371,6 M | 16.384 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | 250.054 | 1024 | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | 250.054 | 1024 | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-mr-en | no disponible | no disponible | no disponible | no disponible | Hugging Face |

El modelo podado reduce el tamano un 39,19 % respecto a mBART-50 y un 93,45 % el vocabulario, a cambio de perder cobertura lexica en idiomas distintos del marati. Frente a modelos especializados como opus-mt-mr-en, mBART-50 podado conserva la capacidad multilingue residual y el formato estandar de transformers.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en marati, por lo que el rendimiento en otros idiomas puede degradarse significativamente.
- No se han publicado benchmarks que verifiquen la calidad de traduccion tras el recorte; el autor indica que "deberia comportarse de forma similar" al original, sin datos que lo respalden.
- Riesgo de alucinacion y de traducciones incorrectas en dominios especializados o con vocabulario tecnico no cubierto por el vocabulario reducido.
- La longitud de contexto no esta documentada en la ficha; se asume la del modelo base (1024 tokens), pero no se confirma.
- Licencia MIT: permite uso comercial, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo no ha sido afinado especificamente para marati tras el recorte; es un modelo base para fine-tuning o inferencia directa.
- El repositorio tiene 25 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se documenta soporte de tool calling, agentes ni modo thinking, por lo que no es adecuado para pipelines agenticos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mar-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Paper de mBART: https://arxiv.org/abs/2008.00401
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming

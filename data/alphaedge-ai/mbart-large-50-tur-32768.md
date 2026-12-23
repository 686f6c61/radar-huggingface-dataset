# alphaedge-ai/mbart-large-50-tur-32768

## Resumen

`mbart-large-50-tur-32768` es una version recortada (trimmed) de `facebook/mbart-large-50`, publicada por `alphaedge-ai` y optimizada para turco mediante reduccion del vocabulario. El modelo original de mBART-50 es un transformer encoder-decoder de tipo seq2seq para traduccion y generacion texto-a-texto multilingue; esta variante conserva la arquitectura y los pesos del modelo base, pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que se traduce en una disminucion del 86,90 % en el tamano del vocabulario y del 36,44 % en el numero total de parametros (de 611.129.542 a 388.411.392).

El recorte se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar los tokens mas frecuentes en turco. Se mantienen los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, con el formato de tokenizer original `[lang_code] X [eos]`.

Es relevante porque permite desplegar un modelo seq2seq multilingue de tamano medio con una huella de memoria notablemente menor, manteniendo el comportamiento esperado para turco, a costa de degradar el rendimiento en otros idiomas cuyos tokens fueron eliminados del vocabulario. La licencia es MIT y el repo ocupa 1,6 GB en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base se distribuye en fp32) |
| Idiomas soportados | turco (`tr`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (frente a 250.054 del original) |
| Modelo base | facebook/mbart-large-50 |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising de texto (el paper de referencia es Tang et al., 2020, arXiv:2008.00401). El modelo no se ha reentrenado desde cero ni se ha hecho fine-tuning especifico en esta variante: se trata de una poda del vocabulario (trimming) sobre el modelo base `facebook/mbart-large-50`, manteniendo la arquitectura y los pesos de las capas internas y eliminando las filas de la matriz de embeddings correspondientes a tokens poco frecuentes en turco.

El proceso de seleccion de tokens se realizo minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los 32.768 tokens mas relevantes. No se dispone de informacion sobre el numero de tokens de entrenamiento original de mBART-50 en esta ficha, ni sobre si se aplico RLHF o DPO (mBART-50 es un modelo preentrenado, no un modelo alineado por preferencias). La innovacion tecnica destacable es precisamente el metodo de trimming, que reduce el tamano del modelo un 36,44 % y el vocabulario un 86,90 % con una perdida esperada minima en el idioma objetivo.

## Capacidades

- Generacion de texto texto-a-texto (pipeline `text2text-generation`).
- Traduccion automatica multilingue, con rendimiento esperado optimo en turco.
- Resumen, parafraseo y otras tareas seq2seq para las que mBART-50 esta preentrenado.
- Soporte de los 52 codigos de idioma de mBART-50 y del token `<mask>` con el formato `[lang_code] X [eos]`.
- No se ha documentado soporte de tool calling ni function calling.
- No se ha documentado soporte de agentes ni razonamiento multi-paso.
- No se ha documentado modo thinking ni etiquetas think.
- No se ha documentado capacidad de vision ni audio.
- Capacidad multilingue limitada en la practica: al eliminar tokens de otros idiomas, el rendimiento fuera del turco puede degradarse.

## Casos de uso

- Traduccion turco-ingles y ingles-turco en produccion: el modelo conserva los codigos de idioma de mBART-50 y el formato `[lang_code] X [eos]`, por lo que puede usarse como traductor seq2seq con una huella de memoria un 36,44 % menor que el modelo original.
- Traduccion turco-otras lenguas con precaucion: util si el par de idiomas comparte suficiente vocabulario con el turco, aunque el rendimiento puede degradarse en idiomas cuyos tokens fueron recortados.
- Resumen de documentos en turco: al ser un encoder-decoder preentrenado con denoising, puede hacer fine-tuning para resumen extractivo o abstractivo en turco con menos recursos de GPU que el modelo base.
- Generacion de titulares y parafraseo en turco: tareas seq2seq de longitud corta donde la reduccion de vocabulario tiene poco impacto.
- Clasificacion y etiquetado de texto turco mediante fine-tuning de la cabeza de clasificacion sobre el encoder.
- Despliegue en entornos con VRAM limitada: al reducir parametros de 611M a 388M, cabe en GPUs consumer (por ejemplo, RTX 3060/4060 de 8-12 GB) con cuantizacion o en fp32 en GPUs de 16 GB, lo que facilita servir el modelo en infraestructura modesta.
- Prototipado e investigacion en PLN turco: punto de partida ligero para experimentos de fine-tuning sin necesidad de descargar el modelo completo de 611M de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y parametros) y no incluye metricas de calidad (BLEU, MMLU, etc.) frente al modelo original ni frente a alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB para los pesos (388M parametros x 4 bytes), mas overhead de activaciones y KV cache; en la practica, 2-3 GB es suficiente para secuencias cortas.
- VRAM estimada con cuantizacion a 8 bits: aproximadamente 400-500 MB de pesos; a 4 bits, aproximadamente 200-250 MB. Los tipos de cuantizacion concretos no estan documentados en la ficha.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM para fp32 en inferencia; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son validas. Cabe en GPUs consumer.
- Opciones de despliegue: `transformers` (libreria indicada en la model card, con `AutoModel` y `AutoTokenizer`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El tag `endpoints_compatible` sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-tur-32768 | 388.411.392 | 32.768 | no disponible | MIT | Version trimmed de mBART-50 para turco |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Modelo base multilingue original |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | no disponible | MIT | Version fine-tuned para traduccion many-to-many |
| Helsinki-NLP/opus-mt-tc-big-tr-en | no disponible | no disponible | no disponible | no disponible | Modelo de traduccion turco-ingles de OPUS-MT |

La comparativa se limita a los datos disponibles; no se dispone de metricas de calidad para contrastar el rendimiento del modelo trimmed frente al original.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del turco puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en el idioma objetivo; la propia model card advierte de que "puede no funcionar bien para otros idiomas".
- Sesgos conocidos: no disponibles en la informacion proporcionada; al derivar de mBART-50, hereda los sesgos del modelo base y de los datos de minado.
- Riesgo de alucinacion: no documentado; como modelo seq2seq preentrenado sin alineacion por preferencias, puede generar contenido incorrecto o inventado.
- Limitaciones de contexto: la longitud de contexto no esta documentada en la ficha.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero conviene verificar las condiciones de la licencia del modelo base `facebook/mbart-large-50` (tambien MIT).
- Caveat para produccion: al ser un modelo trimmed, requiere validacion especifica en el idioma y dominio de uso antes de desplegarlo; no se han publicado benchmarks que confirmen la equivalencia de calidad con el modelo original.
- El modelo se distribuye sin pipeline declarado y con solo 27 descargas y 0 likes en el momento de la consulta, lo que indica un uso muy limitado y poca validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tur-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog de introduccion al trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401

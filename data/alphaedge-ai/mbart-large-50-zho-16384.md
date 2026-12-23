# alphaedge-ai/mbart-large-50-zho-16384

## Resumen

mbart-large-50-zho-16384 es una version recortada (trimmed) de facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para chino. El recorte se ha realizado mediante reduccion del vocabulario, pasando de 250.054 tokens a 16.384 tokens (una reduccion del 93,45 %), lo que reduce el numero de parametros del modelo de 611.129.542 a 371.617.792 (un 39,19 % menos) y disminuye de forma proporcional la huella de memoria.

El modelo conserva la arquitectura seq2seq transformer original de mBART-50, los 52 codigos de idioma (`ar_AR` a `sl_SI`) y el token `<mask>`, manteniendo el formato de tokenizer original `[lang_code] X [eos]`. La mineria del vocabulario se realizo sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. Es relevante porque permite desplegar un modelo multilingue de traduccion con un coste de memoria mucho menor cuando el caso de uso esta centrado en chino, aunque el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens poco frecuentes en ellos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base mBART-50 |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizacion estandar de transformers) |
| Idiomas soportados | zh (optimizado); conserva los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de facebook/mbart-large-50: un transformer encoder-decoder de tipo seq2seq disenado para traduccion multilingue, con 52 codigos de idioma y el formato de tokenizer `[lang_code] X [eos]`. No se ha reentrenado el modelo; la unica modificacion es el recorte del vocabulario a 16.384 tokens, seleccionados mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming para el idioma chino. Los embeddings de los tokens eliminados se descartan, lo que explica la reduccion de parametros del 39,19 %.

No se dispone de informacion sobre el numero de tokens de entrenamiento original, la composicion del dataset de preentrenamiento de mBART-50 ni sobre si hubo etapas de RLHF o DPO. La innovacion tecnica destacable es precisamente el metodo de trimming: reduce el vocabulario y, con ello, el tamano del modelo y de la matriz de embeddings, manteniendo los codigos de idioma y el token de mascara para preservar la interfaz original del tokenizer.

## Capacidades

- Generacion de texto y traduccion automatica seq2seq (text2text-generation), orientada al par con chino.
- Traduccion multilingue potencial gracias a la conservacion de los 52 codigos de idioma de mBART-50, aunque con rendimiento degradado en idiomas distintos del chino.
- Tokenizacion compatible con el formato original `[lang_code] X [eos]` y token `<mask>`.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Traduccion chino-ingles o chino-otro idioma en pipelines de procesamiento de documentos: el modelo puede traducir textos con el codigo de idioma `zh_CN` como origen y el codigo destino correspondiente, aprovechando la interfaz seq2seq estandar de mBART-50.
- Normalizacion y preprocesado de corpus en chino: al tener un vocabulario reducido a 16.384 tokens, el tokenizer es mas ligero y rapido, adecuado para tareas de tokenizacion masiva en pipelines de datos.
- Despliegue en entornos con memoria limitada: con 371 millones de parametros y pesos safetensors de 1,5 GB en el repo, cabe en GPUs de gama media o consumer con cuantizacion, a diferencia del modelo original de 611 millones.
- Servicios de traduccion de bajo coste en produccion: al ser un 39,19 % mas pequeno que el original, reduce el coste por instancia en inferencia para cargas centradas en chino.
- Prototipado rapido de sistemas de traduccion o resumen en chino: la carga con `AutoModel.from_pretrained` y `AutoTokenizer.from_pretrained` es directa en transformers.
- Fine-tuning especifico para dominios en chino: el menor tamano del vocabulario y de los embeddings reduce los requisitos de memoria durante el ajuste fino respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo recortado "deberia rendir de forma similar al original" para chino, sin cifras concretas de MMLU, BLEU, HumanEval u otras metricas.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB de pesos mas overhead de activaciones; en fp16/bf16 alrededor de 0,75 GB.
- Con cuantizacion de 8 bits o 4 bits, la huella puede bajar de 0,5 GB, aunque no se documentan cuantizaciones especificas para este modelo.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; cabe en consumer GPU como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se convierte a los formatos soportados; no se documenta soporte explicito para estas herramientas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-zho-16384 | 371.617.792 | no disponible | zh (52 codigos conservados) | MIT | Version recortada del base, vocabulario de 16.384 tokens |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Modelo original, vocabulario de 250.054 tokens |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Version fine-tuneada para traduccion multilingue |

El modelo recortado es un 39,19 % mas pequeno que facebook/mbart-large-50 a cambio de un vocabulario mucho menor, lo que lo hace mas adecuado para chino pero potencialmente peor en otros idiomas.

## Limitaciones y advertencias

- Al eliminar tokens poco frecuentes en chino, el rendimiento en otros idiomas puede degradarse notablemente, segun advierte la propia model card.
- Riesgo de alucinacion y errores de traduccion no cuantificado; no hay benchmarks publicados.
- La longitud de contexto no esta documentada en la informacion disponible.
- El modelo esta optimizado para chino; su uso en otros idiomas debe validarse antes de produccion.
- Licencia MIT: permite uso comercial con atribucion, pero conviene revisar las condiciones del modelo base facebook/mbart-large-50.
- Solo tiene 35 descargas y 0 likes, por lo que no hay evidencia de comunidad ni validacion externa.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse que las tenga.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-zho-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

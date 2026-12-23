# alphaedge-ai/mbart-large-50-urd-16384

## Resumen

mbart-large-50-urd-16384 es una version podada (trimmed) del modelo multilingue facebook/mbart-large-50, publicada por alphaedge-ai y optimizada para el idioma urdu. El proceso de trimming reduce el vocabulario original de 250.054 tokens a 16.384, lo que recorta el numero de parametros de 611.129.542 a 371.617.792 (un 39,19 % menos) y disminuye de forma proporcional la huella de memoria del modelo.

El modelo conserva la arquitectura mBART original, un transformer encoder-decoder seq2seq orientado a generacion de texto y traduccion, y mantiene los 52 codigos de idioma de mBART-50 junto con el token de mascara y el formato original del tokenizador. La poda se realizo mediante la metodologia de trimming descrita en el blog de Hugging Face, usando 119.354 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario son relevantes para el urdu.

Es relevante porque demuestra una tecnica practica para reducir el coste de despliegue de modelos multilingues grandes cuando solo se necesita un subconjunto de idiomas: menos parametros, menos VRAM y un repo de 1,5 GB, con licencia MIT y compatibilidad con la libreria transformers. No obstante, al eliminar tokens poco frecuentes en urdu, el rendimiento en otros idiomas puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 (original: 611.129.542) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 1,5 GB) |
| Idiomas soportados | ur (urdu); se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 16.384 tokens (original: 250.054; reduccion del 93,45 %) |
| Modelo base | facebook/mbart-large-50 |
| Libreria | transformers |
| Tamano del repo | 1,5 GB |

## Arquitectura y entrenamiento

La arquitectura es la de mBART-50: un transformer encoder-decoder de tipo seq2seq, disenado para traduccion y generacion de texto multilingue, con el esquema de prefijo de idioma `[lang_code] X [eos]` y token de mascara. El modelo no se ha reentrenado desde cero; es una version podada del checkpoint facebook/mbart-large-50, en la que se ha reducido el vocabulario y, en consecuencia, las matrices de embedding y de proyeccion de salida.

El proceso de trimming consistio en minar 119.354 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes para el urdu y descartar el resto, conservando los 52 codigos de idioma y el token de mascara. No se dispone de informacion sobre el numero de tokens de entrenamiento original de mBART-50, la composicion del dataset ni si hubo fases de RLHF o DPO; tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto y traduccion automatica en el marco seq2seq de mBART-50, con el formato de prefijo de idioma original.
- Capacidad de relleno de mascaras (mask filling) mediante el token de mascara conservado.
- Soporte de los 52 codigos de idioma de mBART-50 a nivel de tokenizador, aunque el rendimiento fuera del urdu puede verse afectado por la poda del vocabulario.
- Compatibilidad con la API de transformers (AutoModel y AutoTokenizer) y con endpoints compatibles segun los tags del Hub.
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento, vision ni audio.

## Casos de uso

- Traduccion urdu a otros idiomas y viceversa: el modelo conserva el esquema de prefijo de idioma de mBART-50, por lo que puede usarse en pipelines de traduccion seq2seq con el codigo de idioma correspondiente, con un coste de memoria menor que el modelo original.
- Generacion de texto en urdu en entornos con recursos limitados: al tener un 39,19 % menos de parametros y un repo de 1,5 GB, es adecuado para despliegues en una sola GPU consumer o en servidores modestos.
- Relleno de mascaras y tareas de texto parcial en urdu: el token de mascara se mantiene, lo que permite tareas de prediccion de tokens enmascarados.
- Prototipado rapido de aplicaciones NLP para urdu: la carga mediante transformers con AutoModel y AutoTokenizer facilita iterar en notebooks y entornos de investigacion.
- Fine-tuning especifico para urdu: al reducir el vocabulario a 16.384 tokens, las matrices de embedding son mas pequenas y el ajuste fino requiere menos memoria que sobre el modelo original.
- Servicio de inferencia con endpoints compatibles: los tags del Hub indican compatibilidad con endpoints, lo que permite exponer el modelo como API de generacion de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta estadisticas de tamano (vocabulario y parametros) y afirma que el modelo podado deberia comportarse de forma similar al original, sin cifras de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 371,6 millones de parametros en fp32 se situaria en torno a 1,5 GB de pesos, y en fp16/bf16 alrededor de 0,75 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: no se especifican; por tamano, cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: si, dado el tamano reducido del modelo.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun los tags del Hub; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-urd-16384 | 371.617.792 | 16.384 | no disponible | MIT | Version podada para urdu |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Modelo base multilingue original |
| Otros modelos podados de mBART-50 | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

La comparativa principal es frente al modelo base: el podado reduce parametros un 39,19 % y vocabulario un 93,45 %, a cambio de un posible deterioro en idiomas distintos del urdu.

## Limitaciones y advertencias

- Al eliminar tokens poco frecuentes en urdu, el rendimiento en otros idiomas puede degradarse aunque se conserven los 52 codigos de idioma.
- No hay benchmarks publicados que validen la calidad de la traduccion o generacion tras la poda; la afirmacion de rendimiento similar al original no esta respaldada con cifras.
- Riesgo de alucinacion inherente a los modelos seq2seq de generacion de texto; no se documenta mitigacion especifica.
- La longitud de contexto no esta documentada en la informacion disponible.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base facebook/mbart-large-50 y del dataset utilizado para el minado.
- El modelo tiene 42 descargas y 0 likes, lo que indica un uso muy limitado y poca validacion comunitaria.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-urd-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART-50: https://arxiv.org/abs/2008.00401

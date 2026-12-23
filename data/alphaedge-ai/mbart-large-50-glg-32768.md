# alphaedge-ai/mbart-large-50-glg-32768

## Resumen

`alphaedge-ai/mbart-large-50-glg-32768` es una version podada (trimmed) de `facebook/mbart-large-50`, el modelo seq2seq multilingue de Meta AI presentado en el articulo "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (arXiv:2008.00401). El autor, `alphaedge-ai`, ha reducido el vocabulario del tokenizer original de 250.054 a 32.768 tokens para optimizarlo en gallego (`gl`), lo que reduce el numero de parametros de 611,1 M a 388,4 M (un 36,44 % menos) y el tamano del repositorio a 3,5 GB en formato safetensors.

La poda se realizo mediante la tecnica de trimming descrita en el blog de Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes del gallego. Se conservan los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizer `[lang_code] X [eos]`.

Es relevante porque demuestra una via practica de reducir el coste de memoria y almacenamiento de un modelo multilingue grande sin reentrenar, a costa de degradar el rendimiento en idiomas distintos del objetivo. El modelo esta pensado para tareas de generacion texto-a-texto (traduccion, resumen, parafraseo) en gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq, mBART) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (mBART-50 original soporta hasta 1024 tokens; no confirmado en la informacion) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior via herramientas externas) |
| Idiomas soportados | gallego (`gl`) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 en el tokenizer |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-large-50: un transformer encoder-decoder con atencion completa, preentrenado de forma multilingue con denoising y ajustado para traduccion entre 50 idiomas. El modelo base tiene 611.129.542 parametros y un vocabulario de 250.054 tokens.

La modificacion de `alphaedge-ai` es exclusivamente de vocabulario: se aplica trimming para recortar el vocabulario a 32.768 tokens, eliminando los tokens poco frecuentes en gallego. El proceso de minado uso 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se indica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o RLHF/DPO tras la poda; la model card sugiere que el modelo podado "deberia comportarse de forma similar al original" en el idioma objetivo.

## Capacidades

- Generacion texto-a-texto (seq2seq): traduccion, resumen, parafraseo y otras tareas condicionadas por prefijo.
- Traduccion multilingue con control de idioma mediante codigos `[lang_code]` en el prompt (formato `[lang_code] X [eos]`).
- Enfoque optimizado para gallego (`gl`); el rendimiento en otros idiomas puede degradarse al haberse eliminado tokens no frecuentes en gallego.
- Soporte del token `<mask>` heredado de mBART.
- No se documenta soporte de tool calling, function calling, agentes, modo thinking, vision ni audio en la informacion disponible.
- Capacidades multilingues limitadas en la practica al idioma objetivo, aunque el tokenizer conserve los 52 codigos de idioma.

## Casos de uso

- Traduccion gallego-castellano y castellano-gallego en entornos editoriales o administraciones publicas: el modelo acepta el codigo de idioma como prefijo y genera la traduccion en una sola pasada seq2seq, con un footprint de 3,5 GB que cabe en una GPU consumer.
- Traduccion gallego-ingles para documentacion tecnica: usando los codigos `gl_ES` y `en_XX` del tokenizer, adecuado para pipelines de localizacion de contenido.
- Resumen de textos en gallego: tareas de summarization condicionadas por prefijo, util para boletines, actas o prensa local.
- Parafraseo y normalizacion de textos gallegos: reescritura de articulos o descripciones de producto manteniendo el idioma.
- Generacion de subtitulos o traduccion de contenido audiovisual en gallego: integrable en pipelines batch con `transformers` y ejecutable en GPUs de gama media.
- Prototipado e investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible para evaluar el impacto de reducir el vocabulario en un modelo multilingue.
- Despliegue en entornos con memoria limitada: al ser un 36,44 % mas pequeno que el original, es viable en instancias con menos VRAM para tareas de traduccion en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de tamano (vocabulario y parametros) y no incluye evaluaciones de BLEU, MMLU, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,55 GB solo de pesos (388,4 M x 4 bytes), mas overhead de activaciones y KV cache; en la practica, entre 2 y 3 GB.
- VRAM estimada en fp16/bf16: aproximadamente 0,78 GB de pesos; entre 1,5 y 2 GB en total.
- VRAM estimada en int8: aproximadamente 0,39 GB de pesos; viable en GPUs de 4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien cabe en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: `transformers` (libreria declarada), servidores de inferencia compatibles con modelos seq2seq; no se documenta soporte verificado en vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-glg-32768` | 388,4 M | 32.768 | no disponible | MIT | Podado para gallego |
| `facebook/mbart-large-50` | 611,1 M | 250.054 | hasta 1024 tokens (segun paper) | MIT | Modelo base multilingue de 50 idiomas |
| `facebook/mbart-large-50-many-to-many-mmt` | ~611 M | 250.054 | hasta 1024 tokens | MIT | Version ajustada para traduccion |
| `Helsinki-NLP/opus-mt-gl-*` | ~70-80 M | no disponible | no disponible | MIT/Apache (segun variante) | Modelos de traduccion especificos para gallego, mucho mas pequenos |

La ventaja principal frente a `facebook/mbart-large-50` es el menor tamano (36,44 % menos parametros) y un vocabulario 86,90 % mas pequeno; la contrapartida es la perdida de cobertura para otros idiomas. Frente a los modelos OPUS-MT especificos de gallego, este modelo es mas grande pero conserva la flexibilidad seq2seq multilingue del tokenizer.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del gallego puede degradarse notablemente, ya que se eliminaron tokens poco frecuentes en gallego del vocabulario.
- Riesgo de alucinacion y errores de generacion inherente a los modelos seq2seq de este tamano; no hay evaluaciones publicadas que lo cuantifiquen.
- No se han publicado benchmarks que confirmen que el rendimiento en gallego se mantiene respecto al modelo original.
- La longitud de contexto no esta documentada en la model card; debe verificarse antes de usarlo con entradas largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT).
- El modelo tiene muy poca traccion en el Hub (26 descargas, 0 likes) y fue creado en 2026; no hay evidencia de validacion por la comunidad.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales; no es adecuado para tareas que requieran esas funciones.
- El codigo de ejemplo de la model card usa `AutoModel` en lugar de `AutoModelForSeq2SeqLM`; para generacion texto-a-texto conviene cargar la clase seq2seq correspondiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-glg-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

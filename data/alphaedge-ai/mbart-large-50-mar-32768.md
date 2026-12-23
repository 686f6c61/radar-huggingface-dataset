# alphaedge-ai/mbart-large-50-mar-32768

## Resumen

mbart-large-50-mar-32768 es una version podada (trimmed) de facebook/mbart-large-50, un modelo seq2seq multilingue basado en la arquitectura mBART-50, publicada por alphaedge-ai. La poda consiste en reducir el vocabulario del tokenizador de 250.054 a 32.768 tokens, lo que reduce el tamano del modelo un 36,44 % (de 611.129.542 a 388.411.392 parametros) y disminuye de forma significativa la huella de memoria.

El modelo esta orientado al idioma marati (codigo `mr`), por lo que se conservan los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizador `[lang_code] X [eos]`. La reduccion de vocabulario se realizo mediante la tecnica de trimming descrita por Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens conservar.

Es relevante porque permite desplegar un modelo de traduccion y generacion seq2seq para marati con un 36 % menos de parametros y un repositorio de 3,5 GB, manteniendo la licencia MIT y la compatibilidad con la libreria transformers. No obstante, al eliminar tokens poco frecuentes en el idioma seleccionado, su rendimiento en otros idiomas puede degradarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | marati (`mr`); se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de facebook/mbart-large-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising objectives sobre texto en 50 idiomas, descrito en el paper arXiv:2008.00401 (Tang et al., 2020). El modelo base fue entrenado con preentrenamiento multilingue y posteriormente ajustado para traduccion extensible entre idiomas.

Sobre esa base, alphaedge-ai aplica la tecnica de trimming: se reduce el vocabulario del tokenizador a 32.768 tokens (una reduccion del 86,90 % respecto a los 250.054 originales) y se recortan las matrices de embedding y de proyeccion de salida en consecuencia. La seleccion de tokens se realizo a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, orientada al marati. No se indica en la informacion disponible si hubo reentrenamiento adicional, ajuste fino o RLHF tras la poda; los metadatos indican la relacion `base_model_relation: quantized`.

## Capacidades

- Generacion de texto seq2seq (text2text-generation) en formato encoder-decoder.
- Traduccion automatica y tareas de generacion condicionada por prefijo de idioma (`[lang_code] X [eos]`).
- Soporte de los 52 codigos de idioma de mBART-50 a nivel de tokenizador, aunque el rendimiento esperado es optimo solo en marati.
- Conserva el token `<mask>` para tareas de denoising o infilling.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion marati a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50 y el formato `[lang_code] X [eos]`, por lo que puede usarse como traductor seq2seq con marati como idioma principal, con menor huella de memoria que el modelo original.
- Generacion de resumenes en marati: al ser un modelo encoder-decoder, puede ajustarse o usarse con prompts de resumen sobre articulos y noticias en marati, aprovechando el vocabulario reducido y especializado.
- Normalizacion y reescritura de texto en marati: tareas de parafraseo, correccion o simplificacion de contenido en marati mediante generacion condicionada.
- Despliegue en entornos con memoria limitada: con 388 millones de parametros y un repositorio de 3,5 GB, es adecuado para servidores con GPU de gama media donde mbart-large-50 completo no cabria comodamente.
- Pipelines de procesamiento de datos multilingues con foco en marati: generacion de pares de traduccion o aumento de datos para entrenar otros modelos, usando el modelo como generador en lote.
- Investigacion sobre trimming y compresion de vocabulario: el modelo sirve como caso de estudio reproducible de la tecnica de trimming aplicada a mBART-50, con estadisticas publicadas de reduccion de vocabulario y parametros.
- Prototipado rapido con transformers: al cargarse con `AutoModel` y `AutoTokenizer` y ser compatible con endpoints, es util para demos y pruebas de concepto en marati.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de compresion (vocabulario de 250.054 a 32.768 tokens, reduccion del 86,90 %; parametros de 611.129.542 a 388.411.392, reduccion del 36,44 %) y afirma que el modelo podado deberia comportarse de forma similar al original, sin cifras de evaluacion concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 388 millones de parametros, en fp32 ocuparia aproximadamente 1,5 GB solo en pesos; en fp16/bf16 alrededor de 0,8 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: no especificadas en la informacion disponible. Por tamano, cabe en GPU de consumo como RTX 3090, RTX 4090 o RTX 4080 en fp16; tambien en GPU de datacenter como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas de VRAM en fp16, aunque no hay datos oficiales de requisitos.
- Opciones de despliegue: compatible con transformers (`AutoModel`, `AutoTokenizer`); los tags indican `endpoints_compatible`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-mar-32768 | 388.411.392 | 32.768 | marati (principal); 52 codigos conservados | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo podado reduce parametros y vocabulario respecto a facebook/mbart-large-50, a costa de un rendimiento potencialmente inferior fuera del marati. No se dispone de datos de benchmarks para comparar el rendimiento real frente a estas alternativas.

## Limitaciones y advertencias

- El rendimiento puede degradarse en idiomas distintos del marati, ya que se eliminaron tokens poco frecuentes en el idioma seleccionado.
- Riesgo de alucinacion y errores de generacion propio de modelos seq2seq; no hay evaluaciones publicadas que lo cuantifiquen.
- Longitud de contexto no documentada en la informacion disponible.
- La model card no indica si hubo ajuste fino tras la poda, por lo que el comportamiento real frente al modelo original no esta verificado con metricas.
- Licencia MIT: permite uso comercial, pero se recomienda revisar las condiciones del modelo base facebook/mbart-large-50 y del dataset utilizado.
- El modelo tiene muy pocas descargas (27) y ningun like, lo que sugiere poca validacion comunitaria.
- No se documentan capacidades de tool calling, agentes ni vision; no debe asumirse su disponibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-mar-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

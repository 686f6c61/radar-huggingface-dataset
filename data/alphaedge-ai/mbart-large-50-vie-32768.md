# alphaedge-ai/mbart-large-50-vie-32768

## Resumen

mbart-large-50-vie-32768 es una version podada (trimmed) de facebook/mbart-large-50, publicada por alphaedge-ai, especializada en vietnamita mediante reduccion del vocabulario. El modelo conserva la arquitectura seq2seq original de mBART-50 pero recorta el vocabulario de 250.054 a 32.768 tokens, lo que reduce el numero de parametros un 36,44 % (de 611.129.542 a 388.411.392) y disminuye el peso en disco y la huella de memoria.

La poda se realizo con el metodo de trimming descrito en el blog de Hugging Face, usando 200.000 textos del dataset lbourdois/fineweb-2-trimming para determinar que tokens del vocabulario son relevantes para el vietnamita. Se mantienen los 52 codigos de idioma de mBART-50 y el token de mascara, con el formato de tokenizer original.

Es relevante para desarrolladores que despliegan modelos de traduccion o generacion de texto en vietnamita con recursos limitados, ya que ofrece un modelo mas pequeno y ligero que el original, con licencia MIT y compatible con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), variante mBART-50 |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | vietnamita (vi); se conservan los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Vocabulario | 32.768 tokens (original: 250.054) |
| Tamano del repo | 1,6 GB |
| Modelo base | facebook/mbart-large-50 |
| Libreria | transformers |
| Dataset de minado | lbourdois/fineweb-2-trimming (200.000 textos) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de mBART-50: un transformer encoder-decoder preentrenado de forma multilingue con denoising y fine-tuning para traduccion multilingue (paper arXiv:2008.00401). No se ha reentrenado desde cero; la modificacion consiste en la poda del vocabulario y, en consecuencia, de las matrices de embeddings y de la capa de salida, lo que reduce el tamano del modelo un 36,44 %.

El proceso de trimming utiliza 200.000 textos del dataset lbourdois/fineweb-2-trimming para identificar los tokens mas relevantes para el vietnamita y eliminar el resto del vocabulario. Se preservan los 52 codigos de idioma de mBART-50 y el token de mascara, manteniendo el formato `[lang_code] X [eos]`. No se dispone de informacion sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y traduccion automatica en vietnamita (tarea text2text-generation).
- Traduccion entre vietnamita y otros idiomas mediante los codigos de idioma conservados, aunque el rendimiento fuera del vietnamita puede degradarse.
- Generacion condicionada con token de mascara (denoising), heredada de mBART.
- Capacidad multilingue limitada: los codigos de idioma se mantienen, pero los tokens no relevantes para vietnamita fueron eliminados.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion automatica vietnamita-espanol o vietnamita-ingles en pipelines de contenido: el modelo acepta el codigo de idioma de origen y destino con el formato original de mBART, por lo que puede integrarse en flujos de traduccion por lotes con menor huella de memoria que el modelo original.
- Localizacion de documentacion tecnica al vietnamita: al ser un modelo seq2seq mas ligero (388 M de parametros), puede desplegarse en infraestructura modesta para traducir articulos, manuales o interfaces.
- Generacion de texto en vietnamita para aplicaciones de bajo coste: el recorte del vocabulario reduce el tamano del repo a 1,6 GB, lo que facilita el despliegue en entornos con almacenamiento y RAM limitados.
- Prototipado de sistemas de traduccion en investigacion: sirve como punto de partida para experimentos de fine-tuning en vietnamita con menor coste computacional que mBART-50 completo.
- Procesamiento de resenas o contenido de usuario en vietnamita: puede emplearse en tareas de reescritura o normalizacion de texto antes de pasarlo a otros modelos.
- Despliegue en entornos edge o contenedores ligeros: la reduccion del 36,44 % en parametros y del 86,90 % en vocabulario permite servir el modelo con menos VRAM que el original, aunque no se han publicado cifras concretas de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que el modelo podado "deberia comportarse de forma similar al original" con 32.768 tokens, sin aportar metricas (BLEU, MMLU, etc.) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Con 388 M de parametros en fp32 el modelo ocupa aproximadamente 1,5 GB de pesos; en fp16 unos 0,8 GB; en int8 unos 0,4 GB. A estas cifras hay que sumar la memoria de activaciones y del tokenizer.
- GPU recomendadas: no se especifican. Por tamano, el modelo cabe en GPUs consumer como RTX 3060, RTX 4060 o RTX 4090, y en GPUs de datacenter como A100 o H100 sin problemas de capacidad.
- Cabe en consumer GPU: si, con holgura en cualquier GPU con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El tag endpoints_compatible sugiere compatibilidad con Hugging Face Inference Endpoints.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-vie-32768 | 388.411.392 | 32.768 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible en la informacion | no disponible | no disponible | MIT | Hugging Face |

El modelo podado reduce un 36,44 % los parametros y un 86,90 % el vocabulario respecto a facebook/mbart-large-50, a cambio de un posible deterioro en idiomas distintos del vietnamita. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del vietnamita puede degradarse porque se eliminaron tokens poco frecuentes en esos idiomas.
- Riesgo de alucinacion en generacion libre: es un modelo seq2seq entrenado para traduccion y denoising, no para razonamiento ni preguntas abiertas.
- No se han publicado benchmarks que validen la calidad de traduccion tras la poda.
- La longitud de contexto no esta documentada en la informacion disponible.
- Licencia MIT: permite uso comercial, pero conviene revisar las obligaciones de atribucion del modelo base y del metodo de trimming.
- El modelo tiene 28 descargas y 0 likes en el Hub, por lo que su validacion por la comunidad es practicamente nula.
- No se documentan cuantizaciones oficiales ni soporte de tool calling, agentes o vision.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-vie-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401

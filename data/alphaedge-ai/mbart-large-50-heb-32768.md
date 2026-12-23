# alphaedge-ai/mbart-large-50-heb-32768

## Resumen

mbart-large-50-heb-32768 es una version reducida (trimmed) de facebook/mbart-large-50, un modelo seq2seq multilingue basado en la arquitectura mBART-50, optimizada especificamente para el idioma hebreo mediante la reduccion del vocabulario. Lo publica el usuario alphaedge-ai y aplica la metodologia de trimming descrita por Loick Bourdois en el blog de Hugging Face, que consiste en eliminar los tokens del vocabulario poco frecuentes en el idioma objetivo conservando los 52 codigos de idioma originales de mBART-50 y el token de mascara.

El resultado es un modelo un 36,44 % mas pequeno que el original (388.411.392 parametros frente a 611.129.542) con un vocabulario de 32.768 tokens frente a los 250.054 del original, lo que reduce la huella de memoria y el coste de despliegue. Es relevante para desarrolladores que necesitan un modelo de generacion texto-a-texto en hebreo con requisitos de recursos mas bajos, aunque el recorte de vocabulario puede degradar el rendimiento en otros idiomas distintos del hebreo.

El modelo se distribuye en formato safetensors bajo licencia MIT, es compatible con la libreria transformers y con endpoints de inferencia, y esta pensado para tareas de traduccion, generacion y procesamiento de texto en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50, seq2seq) |
| Parametros totales | 388.411.392 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base tiene relacion "quantized" en metadatos) |
| Idiomas soportados | hebreo (he); conserva los 52 codigos de idioma de mBART-50 pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50 de facebook/mbart-large-50: un transformer encoder-decoder de tipo seq2seq disenado para traduccion y generacion texto-a-texto multilingue, presentado en el paper "Multilingual Translation with Extensible Multilingual Pretraining and Finetuning" (arXiv:2008.00401). No se ha realizado un reentrenamiento completo, sino una reduccion del vocabulario (trimming) sobre el modelo base.

El proceso de trimming se apoya en la mineria de tokens a partir de 200.000 textos del dataset lbourdois/fineweb-2-trimming, seleccionando los tokens mas relevantes para el hebreo y descartando el resto. El vocabulario resultante tiene 32.768 tokens (una reduccion del 86,90 % respecto a los 250.054 originales), lo que reduce el numero de parametros en un 36,44 %. Se mantienen los 52 codigos de idioma de mBART-50 y el token de mascara, con el formato de tokenizador original. No se dispone de informacion adicional sobre datos de entrenamiento, RLHF/DPO ni innovaciones tecnicas mas alla del propio trimming.

## Capacidades

- Generacion de texto-a-texto en hebreo (traduccion, resumen, parafraseo y transformaciones de texto).
- Traduccion entre hebreo y otros idiomas soportados por los codigos de idioma de mBART-50, aunque con rendimiento potencialmente degradado fuera del hebreo.
- Procesamiento de texto con el formato de tokenizador original de mBART-50 (codigo de idioma, texto, token eos).
- Compatibilidad con la libreria transformers y con endpoints de inferencia del Hub.
- No se ha documentado soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- No se ha documentado modo de pensamiento ni capacidades multimodales.

## Casos de uso

- Traduccion automatica de contenido web o editorial al hebreo o desde el hebreo: el modelo puede usarse como traductor seq2seq con el codigo de idioma correspondiente, aprovechando su reduccion de memoria para despliegues en infraestructura modesta.
- Resumen y reescritura de documentos en hebreo: al ser un modelo texto-a-texto, puede adaptarse con fine-tuning ligero para resumir articulos, noticias o documentacion tecnica en hebreo.
- Normalizacion y limpieza de texto hebreo en pipelines de datos: util para tareas de transformacion masiva de corpus donde el ahorro de memoria del modelo trimmed reduce el coste de inferencia.
- Clasificacion o etiquetado de texto hebreo mediante fine-tuning: el encoder-decoder puede adaptarse a tareas de generacion de etiquetas o categorias sobre datos en hebreo.
- Prototipado rapido de aplicaciones NLP en hebreo: su tamano reducido (388 millones de parametros) y su licencia MIT facilitan pruebas en entornos de desarrollo con recursos limitados.
- Integracion en servicios de traduccion de bajo coste: al ser compatible con endpoints y transformers, puede desplegarse como microservicio de traduccion en hebreo sin requerir GPUs de gran capacidad.
- Investigacion sobre trimming de vocabularios: el modelo sirve como caso de estudio reproducible para evaluar el impacto del recorte de vocabulario en tareas multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta estadisticas de tamano (vocabulario y numero de parametros) y la reduccion porcentual respecto al modelo original, sin metricas de calidad como BLEU, MMLU o similares.

## Requisitos de hardware

- VRAM estimada para inferencia: con 388 millones de parametros en precision completa (fp32) se requieren aproximadamente 1,5 GB solo para los pesos; en fp16/bf16 alrededor de 0,8 GB; en cuantizacion de 8 bits aproximadamente 0,4 GB y en 4 bits alrededor de 0,2 GB, mas el overhead de activaciones y tokenizador.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son mas que suficientes.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna (incluso GPUs integradas con suficiente memoria compartida para cuantizacion).
- Opciones de despliegue: transformers (libreria nativa), endpoints de Hugging Face (el modelo es endpoints_compatible), y potencialmente vLLM o TGI si se adapta el formato seq2seq; no se ha confirmado soporte en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-heb-32768 | 388.411.392 | no disponible | hebreo (conserva 52 codigos) | MIT | Hugging Face |
| facebook/mbart-large-50 | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo trimmed reduce un 36,44 % los parametros respecto a facebook/mbart-large-50 a cambio de un vocabulario especializado en hebreo, lo que lo hace mas ligero pero menos versatil fuera de ese idioma. Frente a mbart-large-50-many-to-many-mmt, orientado a traduccion multilingue, el modelo trimmed esta optimizado para hebreo y no se han publicado comparativas de calidad.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en hebreo, por lo que el rendimiento en otros idiomas puede degradarse notablemente respecto al modelo base.
- No se han publicado benchmarks que validen la calidad de traduccion o generacion tras el trimming; el autor indica que "deberia" comportarse de forma similar al original, sin garantia empirica.
- Riesgo de alucinacion inherente a los modelos seq2seq generativos, especialmente en tareas abiertas.
- Sesgos conocidos: no se ha documentado un analisis de sesgos; al derivar de mBART-50, puede heredar sesgos de los datos de entrenamiento originales.
- Longitud de contexto no documentada en la informacion disponible.
- Licencia MIT: permite uso comercial con atribucion, pero el modelo base facebook/mbart-large-50 tambien es MIT, por lo que no hay restricciones adicionales conocidas.
- El modelo tiene muy pocas descargas (34) y 0 likes, lo que sugiere poca validacion por parte de la comunidad.
- No se ha confirmado soporte en herramientas de despliegue como llama.cpp, Ollama o vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-heb-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

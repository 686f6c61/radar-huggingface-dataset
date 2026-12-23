# alphaedge-ai/mbart-large-50-kat-16384

## Resumen

`mbart-large-50-kat-16384` es una version podada (trimmed) de `facebook/mbart-large-50`, un modelo seq2seq multilingue basado en la arquitectura mBART-50, publicado por el usuario `alphaedge-ai`. El modelo reduce el vocabulario original de 250.054 tokens a 16.384 tokens mediante la tecnica de trimming, lo que disminuye el numero de parametros de 611.129.542 a 371.617.792 (un 39,19% menos) y reduce el espacio en memoria del modelo y su tokenizer.

La poda se ha realizado con la intencion de optimizar el modelo para el idioma georgiano (codigo `ka`), usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para seleccionar los tokens que se conservan. Se mantienen los 52 codigos de idioma de mBART-50 y el token de mascara, aunque el rendimiento para idiomas distintos del georgiano puede degradarse al haberse eliminado tokens poco frecuentes en ellos.

Es relevante para desarrolladores que necesiten un modelo de traduccion o generacion seq2seq con menor huella de memoria y despliegue en entornos con recursos limitados, siempre que el caso de uso este centrado en georgiano. El modelo usa la libreria `transformers`, se distribuye en formato safetensors y tiene licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | Georgiano (ka) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50, con rendimiento degradado fuera de georgiano |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tamano del repo | 3,2 GB |
| Tamano del vocabulario | 16.384 tokens (original: 250.054) |
| Modelo base | facebook/mbart-large-50 |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura mBART-50: un transformer encoder-decoder de tipo seq2seq, preentrenado originalmente mediante denoising con un esquema multilingue y afinado para traduccion entre 50 idiomas. La modificacion respecto al modelo base consiste en una reduccion del vocabulario (trimming) de 250.054 a 16.384 tokens, lo que elimina la matriz de embeddings de gran parte de los tokens no relevantes para georgiano y reduce el total de parametros en un 39,19%.

La seleccion del vocabulario se realizo a partir de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`. No se ha realizado un reentrenamiento completo del modelo: los pesos se conservan del modelo base para los tokens que permanecen, y se mantiene el formato de tokenizer original `[lang_code] X [eos]` junto con el token `<mask>`. No hay informacion sobre el numero de tokens de entrenamiento, composicion del dataset ni tecnicas de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Generacion de texto seq2seq (encoder-decoder) en el estilo de mBART-50.
- Traduccion automatica hacia y desde georgiano con el resto de idiomas codificados en mBART-50, aunque con calidad potencialmente degradada fuera del par objetivo.
- Generacion condicionada con tokens de idioma (`ar_AR` a `sl_SI`) y token de mascara `<mask>`.
- Uso mediante `AutoModel` y `AutoTokenizer` de `transformers`.
- Compatibilidad con `endpoints_compatible` segun los metadatos del Hub.
- No se documenta soporte de tool calling, agentes, vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Traduccion georgiano-ingles en pipelines de localizacion de contenido: el modelo puede traducir textos de aplicaciones o sitios web al ingles o viceversa usando los codigos de idioma de mBART-50, con menor consumo de memoria que el modelo original.
- Procesamiento de corpus georgianos en entornos con GPU limitada: al reducir un 39,19% los parametros, permite inferencia en tarjetas consumer con cuantizacion adicional.
- Normalizacion y reescritura de texto georgiano: tareas seq2seq como correccion, resumen o parafraseo en georgiano con un modelo compacto.
- Clasificacion o etiquetado mediante generacion condicionada: usando el encoder-decoder para tareas de generacion controlada sobre texto georgiano.
- Integracion en servicios de API con `transformers` y endpoints compatibles del Hub para tareas de traduccion bajo demanda.
- Prototipado de sistemas multilingues donde el georgiano es el idioma principal y los demas idiomas son secundarios, aceptando la perdida de calidad fuera del idioma objetivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 371,6 millones de parametros en fp32 los pesos ocupan aproximadamente 1,5 GB, y en fp16 aproximadamente 0,75 GB, a lo que hay que sumar el estado del decoder y las activaciones.
- GPU recomendadas: no disponible; por tamano, cabria en GPU consumer como RTX 3060, RTX 4070 o RTX 4090 en fp16.
- Cabe en GPU consumer: si, por el numero de parametros reducido respecto al modelo base.
- Opciones de despliegue: `transformers` (uso indicado en la model card); no se documentan otras opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-kat-16384 | 371.617.792 | 16.384 | no disponible | MIT | Version podada para georgiano |
| facebook/mbart-large-50 | 611.129.542 | 250.054 | no disponible | MIT | Modelo base multilingue completo |
| Otros modelos seq2seq para georgiano | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en georgiano, por lo que el rendimiento en otros idiomas puede degradarse respecto al modelo base.
- No se han publicado benchmarks que confirmen la calidad de traduccion o generacion tras el trimming.
- Riesgo de alucinacion propio de modelos generativos seq2seq; no hay evaluaciones disponibles.
- La longitud de contexto no esta documentada en la informacion proporcionada.
- Aunque la licencia es MIT, el modelo deriva de `facebook/mbart-large-50`, cuyos terminos de uso deben verificarse.
- El numero de descargas (29) y likes (0) indica un uso muy limitado y sin validacion comunitaria.
- No se documenta soporte de tool calling, agentes ni capacidades multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-kat-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

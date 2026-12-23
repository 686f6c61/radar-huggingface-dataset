# alphaedge-ai/mbart-large-50-tgl-16384

## Resumen

`mbart-large-50-tgl-16384` es una version podada (trimmed) del modelo multilingue `facebook/mbart-large-50`, publicada por el usuario `alphaedge-ai`. La poda se ha realizado mediante reduccion del vocabulario del tokenizador para optimizar el modelo en tagalo (`tl`), pasando de 250.054 tokens a 16.384 tokens, lo que reduce el numero de parametros un 39,19 % (de 611.129.542 a 371.617.792). El modelo conserva los 52 codigos de idioma originales de mBART-50 y el token `<mask>`, manteniendo el formato de tokenizador original `[lang_code] X [eos]`.

Se trata de un modelo seq2seq basado en la arquitectura mBART (transformer encoder-decoder) orientado a tareas de generacion texto-a-texto, como traduccion o resumen. Su relevancia practica reside en la reduccion de huella de memoria: al recortar el vocabulario y los parametros asociados a la matriz de embeddings, el modelo ocupa aproximadamente 1,5 GB en el repositorio y es mas viable en entornos con recursos limitados que el modelo original.

La mineria del vocabulario se realizo sobre 110.351 textos del dataset `lbourdois/fineweb-2-trimming`. La licencia es MIT y el modelo se distribuye en formato safetensors compatible con la libreria `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART) |
| Parametros totales | 371.617.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | tagalo (`tl`); conserva los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es una version podada de `facebook/mbart-large-50`, un transformer encoder-decoder multilingue preentrenado por Facebook AI. La modificacion aplicada es la tecnica de trimming descrita en el blog de Hugging Face: se reduce el vocabulario del tokenizador de 250.054 a 16.384 tokens, eliminando los tokens poco frecuentes en el idioma objetivo (tagalo) y conservando los 52 codigos de idioma y el token `<mask>`. Esta reduccion del vocabulario elimina un 93,45 % de los tokens y un 39,19 % de los parametros totales, principalmente los asociados a la matriz de embeddings.

La seleccion del vocabulario se realizo mediante mineria sobre 110.351 textos del dataset `lbourdois/fineweb-2-trimming`. No se dispone de informacion sobre un reentrenamiento posterior ni sobre el uso de RLHF o DPO; el modelo es una poda del modelo base, no un modelo afinado.

## Capacidades

- Generacion de texto condicionada (text2text-generation) en tagalo.
- Traduccion y tareas seq2seq gracias a la arquitectura mBART, aunque optimizado para tagalo.
- Conserva los 52 codigos de idioma de mBART-50, lo que permite en teoria tareas multilingues, si bien el rendimiento en idiomas distintos del tagalo puede verse afectado por la poda del vocabulario.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta modo de pensamiento (thinking mode), vision ni audio.

## Casos de uso

- Traduccion tagalo a otros idiomas (o viceversa) en aplicaciones de contenido: el modelo conserva los codigos de idioma de mBART-50 y un vocabulario optimizado para tagalo, lo que lo hace adecuado para pipelines de traduccion ligera.
- Generacion de resumenes de texto en tagalo: al ser un modelo seq2seq, puede emplearse en tareas de summarization sobre articulos o documentos en tagalo.
- Procesamiento de texto en entornos con memoria limitada: con 371,6 M de parametros y un repo de 1,5 GB, es desplegable en GPUs de gama media o incluso en CPU para cargas por lotes.
- Normalizacion y reescritura de texto en tagalo: generacion condicionada para limpiar o reformatear contenido.
- Clasificacion mediante generacion: uso del encoder-decoder para tareas de etiquetado o extraccion en tagalo.
- Prototipado e investigacion sobre tecnicas de trimming: el modelo sirve como referencia reproducible para estudiar el impacto de la reduccion de vocabulario en modelos multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 371,6 M de parametros, en fp32 se situaria en torno a 1,5 GB de pesos, y en fp16/bf16 alrededor de 0,75 GB, mas el overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: si, por su tamano reducido (371,6 M de parametros), es viable en GPUs de consumo con suficiente VRAM; no se especifican modelos concretos.
- Opciones de despliegue: compatible con `transformers`; no se documentan otras opciones (vLLM, llama.cpp, Ollama, TGI) en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-tgl-16384` | 371.617.792 | 16.384 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611.129.542 | 250.054 | no disponible | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | no disponible | no disponible | no disponible | MIT | Hugging Face |

El modelo trimmed reduce un 39,19 % los parametros respecto a `facebook/mbart-large-50` a cambio de un vocabulario mucho menor (16.384 frente a 250.054 tokens), lo que limita su rendimiento fuera del tagalo. No se dispone de datos de benchmarks para comparar el rendimiento efectivo.

## Limitaciones y advertencias

- La poda del vocabulario elimina tokens poco frecuentes en tagalo; el modelo puede rendir peor en otros idiomas, pese a conservar los 52 codigos de idioma.
- No se han publicado benchmarks que validen el rendimiento frente al modelo original.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Limitaciones de contexto: la longitud de contexto no esta documentada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` y del dataset de mineria.
- El modelo se publica con solo 29 descargas y 0 likes; no hay evidencia de validacion comunitaria.
- La model card muestra un ejemplo de uso con `AutoModel` en lugar de `AutoModelForSeq2SeqLM`, lo que puede requerir ajuste para tareas de generacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-tgl-16384
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

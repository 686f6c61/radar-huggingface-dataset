# alphaedge-ai/mbart-large-50-fas-32768

## Resumen

mbart-large-50-fas-32768 es una version podada (trimmed) de facebook/mbart-large-50, desarrollada por alphaedge-ai y optimizada para el idioma persa (farsi) mediante la reduccion del vocabulario del tokenizador. El modelo conserva la arquitectura original de mBART-50 (transformer encoder-decoder para text2text-generation) pero reduce el vocabulario de 250.054 a 32.768 tokens, lo que se traduce en un 86,90 % menos de tokens en el vocabulario y un 36,44 % menos de parametros totales: de 611.129.542 a 388.411.392.

La relevancia de esta variante radica en su menor huella de memoria y en que mantiene los 52 codigos de idioma de mBART-50 (`ar_AR` ... `sl_SI`) y el token `<mask>`, ademas del formato original del tokenizador (`[lang_code] X [eos]`). El modelo se publica bajo licencia MIT y esta pensado para tareas de generacion de texto y traduccion en persa, aunque el autor advierte de que el rendimiento puede degradarse en otros idiomas al haberse eliminado tokens poco frecuentes en la seleccion de idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART-50) para text2text-generation |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el autor no detalla cuantizaciones) |
| Idiomas soportados | Persa (fa) como idioma objetivo; se conservan los 52 codigos de idioma de mBART-50 |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/mbart-large-50, un transformer encoder-decoder multilingue preentrenado para traduccion y generacion de texto, y aplica la tecnica de trimming descrita en el blog de Hugging Face: reducir el vocabulario del tokenizador a los tokens mas relevantes para el idioma persa, recortando las matrices de embeddings y de proyeccion de salida en consecuencia. El vocabulario resultante tiene 32.768 tokens frente a los 250.054 originales.

La seleccion de tokens se realizo mediante mineria sobre 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se detalla en la informacion disponible si hubo un reentrenamiento posterior a la poda, ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable es precisamente el trimming del vocabulario, que reduce el tamano del modelo un 36,44 % manteniendo la estructura y los codigos de idioma originales.

## Capacidades

- Generacion de texto y tareas text2text en persa (traduccion, resumen, reescritura, respuesta a preguntas).
- Traduccion multilingue potencial gracias a la conservacion de los 52 codigos de idioma de mBART-50, aunque con rendimiento esperado inferior en idiomas distintos del persa.
- Soporte del formato original del tokenizador (`[lang_code] X [eos]`) y del token `<mask>`.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking en la informacion disponible.

## Casos de uso

- Traduccion persa a otros idiomas y viceversa: el modelo conserva los codigos de idioma de mBART-50, por lo que puede usarse en pipelines de traduccion automatica con el formato `[lang_code] X [eos]`, con la ventaja de un menor consumo de memoria.
- Resumen de documentos en persa: al ser un modelo text2text-generation, puede generar resumenes de articulos o informes en farsi en entornos con recursos limitados.
- Reescritura y correccion de texto en persa: util para normalizar o reformular contenido en farsi en aplicaciones editoriales.
- Respuesta a preguntas extractiva/generativa en persa: puede integrarse en sistemas de busqueda o atencion al cliente en farsi, aunque sin garantias de contexto largo al no estar documentada la longitud de contexto.
- Despliegue en entornos con poca VRAM: su tamano reducido (388 M de parametros, repo de 3,5 GB) permite ejecutarlo en GPUs de consumo, lo que lo hace adecuado para prototipos y servicios de bajo trafico.
- Generacion de datos sinteticos en persa: puede emplearse para aumentar corpus en farsi en tareas de preprocesamiento o aumento de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 388 M de parametros en safetensors (repo de 3,5 GB) se espera que quepa en GPUs de consumo, aunque el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en consumer GPU: previsiblemente si, dado el tamano reducido, pero sin datos oficiales.
- Opciones de despliegue: transformers (libreria indicada en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-fas-32768 | 388.411.392 | no disponible | MIT | Hugging Face (27 descargas) |
| facebook/mbart-large-50 | 611.129.542 | no disponible | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | no disponible | no disponible | MIT | Hugging Face |

El modelo comparado mas directo es su base facebook/mbart-large-50, con 611 M de parametros y vocabulario de 250.054 tokens; la variante trimmed reduce parametros y vocabulario a cambio de un posible peor rendimiento en idiomas distintos del persa. No se dispone de datos de benchmarks para comparar rendimiento.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede no funcionar bien en otros idiomas distintos del persa, ya que se eliminaron tokens poco frecuentes en la seleccion de idiomas.
- No hay datos publicados de benchmarks, por lo que el rendimiento real frente al modelo original no esta verificado.
- Riesgo de alucinacion inherente a los modelos generativos; no se documentan medidas especificas de mitigacion.
- No se documenta la longitud de contexto soportada.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base facebook/mbart-large-50.
- El modelo tiene muy pocas descargas (27) y 0 likes, lo que indica una validacion comunitaria limitada.
- No se documentan capacidades de tool calling, agentes ni multimodalidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-fas-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de mineria: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

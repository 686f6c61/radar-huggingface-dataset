# alphaedge-ai/mbart-large-50-por-32768

## Resumen

`alphaedge-ai/mbart-large-50-por-32768` es una version recortada (trimming) del modelo multilingue `facebook/mbart-large-50`, especializada en portugues mediante la reduccion del vocabulario de 250.054 a 32.768 tokens. El modelo conserva la arquitectura seq2seq transformer original de mBART-50 y los 52 codigos de idioma del tokenizador, pero elimina los tokens poco frecuentes en portugues, lo que reduce el numero de parametros un 36,44 % (de 611,1 M a 388,4 M) y el tamano del repositorio a 1,6 GB.

El recorte se realizo con el metodo de trimming documentado por Hugging Face, usando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar que tokens del vocabulario son relevantes en portugues. El resultado es un modelo de generacion texto-a-texto (traduccion, resumen, parafraseo) con una huella de memoria notablemente menor, adecuado para despliegues en entornos con recursos limitados donde solo se necesita portugues.

Su relevancia actual radica en que demuestra una via practica de comprimir modelos multilingues grandes sin reentrenar desde cero, manteniendo el formato estandar de transformers y una licencia MIT permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (seq2seq), base mBART-50 |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base mBART-50 usa 1024 tokens, dato no confirmado en la ficha) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion posterior posible con herramientas externas) |
| Idiomas soportados | portugues (optimizado); conserva los 52 codigos de idioma de mBART-50, aunque el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `facebook/mbart-large-50`: un transformer encoder-decoder de tipo seq2seq con 12 capas en encoder y 12 en decoder, disenado originalmente para traduccion multilingue y preentrenado con denoising de texto en 50 idiomas. La innovacion de esta version no esta en el entrenamiento sino en el post-procesado: se aplica trimming al vocabulario, eliminando los tokens que no aparecen de forma relevante en el corpus de portugues seleccionado.

El proceso de minado utilizo 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para determinar la frecuencia de uso de cada token. Se conservan los 52 codigos de idioma (`ar_AR` ... `sl_SI`) y el token `<mask>`, manteniendo el formato original del tokenizador (`[lang_code] X [eos]`). No se realizo un reentrenamiento completo tras el recorte, por lo que el modelo "deberia comportarse de forma similar al original" segun la model card, con la salvedad de que los tokens eliminados pueden afectar a otros idiomas.

## Capacidades

- Generacion de texto texto-a-texto: traduccion, resumen, parafraseo y reescritura en portugues.
- Traduccion entre portugues y los demas idiomas cubiertos por los codigos de mBART-50 (con posible degradacion fuera del portugues).
- Procesamiento de secuencias con el esquema encoder-decoder clasico de mBART.
- Soporte de los 52 codigos de idioma del tokenizador original.
- Compatible con la libreria `transformers` y con endpoints de inferencia (tag `endpoints_compatible`).
- No dispone de tool calling, modo de razonamiento explicito, vision ni audio.

## Casos de uso

- Traduccion portugues-espanol o portugues-ingles en pipelines de contenido: el modelo mantiene los codigos de idioma de mBART-50 y un vocabulario compacto, lo que reduce el coste de inferencia frente al modelo original.
- Resumen automatico de noticias o documentos en portugues: la arquitectura seq2seq de mBART-50 esta disenada para tareas de generacion condicionada, y el recorte de vocabulario no afecta a la capacidad de resumen en ese idioma.
- Parafraseo y reescritura de textos para SEO o correccion de estilo en portugues: el modelo puede generar variantes de una frase manteniendo el significado.
- Despliegue en entornos con memoria limitada: con 388 M de parametros y pesos safetensors de 1,6 GB, cabe en GPUs de consumo (por ejemplo, RTX 3060 de 12 GB) y en CPU con cuantizacion.
- Generacion de titulares o descripciones cortas a partir de texto en portugues: tarea de generacion condicionada tipica de modelos seq2seq.
- Prototipado rapido de sistemas de traduccion o resumen en portugues en entornos de investigacion, gracias a la licencia MIT y al formato estandar de transformers.
- Fine-tuning ligero sobre dominios especificos en portugues (legal, medico, e-commerce): el menor numero de parametros reduce el coste de ajuste fino respecto al modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB de pesos mas overhead de activaciones (estimacion orientativa, no confirmada en la ficha).
- VRAM estimada en fp16/bf16: aproximadamente 0,8 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; RTX 3060, RTX 4090, A100 o H100 son suficientes y sobradas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: `transformers` (libreria nativa), endpoints de Hugging Face (tag `endpoints_compatible`); no se mencionan integraciones especificas con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/mbart-large-50-por-32768 | 388,4 M | no disponible | portugues (optimizado), 52 codigos | MIT | Hugging Face |
| facebook/mbart-large-50 | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| facebook/mbart-large-50-many-to-many-mmt | 611,1 M | no disponible | 50 idiomas | MIT | Hugging Face |
| Helsinki-NLP/opus-mt-pt-es (referencia) | no disponible | no disponible | portugues-espanol | no disponible | Hugging Face |

La principal ventaja del modelo recortado frente a `facebook/mbart-large-50` es el menor tamano (36,44 % menos parametros) y la reduccion del vocabulario (86,90 % menos tokens), a cambio de un rendimiento potencialmente inferior fuera del portugues.

## Limitaciones y advertencias

- El rendimiento en idiomas distintos del portugues puede degradarse significativamente, ya que se eliminaron tokens poco frecuentes en portugues que podrian ser necesarios en otros idiomas.
- La model card advierte de que el modelo "deberia comportarse de forma similar al original", pero no se han publicado benchmarks que lo confirmen.
- Riesgo de alucinacion inherente a los modelos generativos seq2seq, especialmente en tareas de resumen o traduccion de textos largos.
- No se especifica la longitud de contexto efectiva tras el recorte; el modelo base mBART-50 usa 1024 tokens, pero este dato no se confirma en la ficha.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el modelo base original tambien es MIT, por lo que no hay conflicto de licencias conocido.
- El modelo no dispone de tool calling, agentes ni capacidades multimodales, por lo que no es adecuado para tareas que requieran esas funciones.
- El numero de descargas (29) y likes (0) es muy bajo, lo que sugiere poca validacion comunitaria del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-por-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper mBART: https://arxiv.org/abs/2008.00401

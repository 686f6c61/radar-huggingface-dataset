# alphaedge-ai/mbart-large-50-urd-32768

## Resumen

`mbart-large-50-urd-32768` es una version podada (trimmed) del modelo multilingue `facebook/mbart-large-50` de Meta AI, especializada en el idioma urdu (`ur`). El autor del repositorio es la organizacion `alphaedge-ai`, que aplica la tecnica de reduccion de vocabulario documentada por Hugging Face para recortar el tokenizador de 250.054 a 32.768 tokens, conservando los 52 codigos de idioma originales de mBART-50 y el token `<mask>`.

El resultado es un modelo un 36,44 % mas pequeno en numero de parametros (388.411.392 frente a 611.129.542) y con una reduccion del 86,90 % en el tamano del vocabulario, lo que disminuye la huella de memoria y acelera la inferencia manteniendo un comportamiento cercano al modelo original en urdu. Es relevante para despliegues de traduccion y generacion de texto en urdu con recursos limitados.

La arquitectura subyacente es un transformer encoder-decoder de tipo seq2seq (mBART), orientado a tareas de traduccion y text2text-generation. El modelo se distribuye en formato safetensors y con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (mBART) |
| Parametros totales | 388.411.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | ur (urdu); el tokenizador conserva los 52 codigos de idioma de mBART-50, pero el rendimiento en otros idiomas puede degradarse |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `facebook/mbart-large-50`, un transformer encoder-decoder multilingue preentrenado para traduccion automatica y tareas seq2seq sobre 50 idiomas. Sobre esa base, `alphaedge-ai` aplica la tecnica de trimming: se mina un subconjunto de tokens relevantes para urdu a partir de 119.354 textos del dataset `lbourdois/fineweb-2-trimming`, se recorta el vocabulario a 32.768 tokens y se reindexan las matrices de embedding y de la capa de salida del modelo.

No se documenta en la informacion disponible si hubo un reentrenamiento adicional o ajuste fino tras el recorte, ni el numero de tokens de entrenamiento original de mBART-50. El tokenizador conserva el formato original `[lang_code] X [eos]` y los 52 codigos de idioma, ademas del token `<mask>`.

## Capacidades

- Generacion de texto y tareas text2text (traduccion, resumen, parafraseo) en urdu.
- Traduccion automatica entre urdu y los demas idiomas cubiertos por los codigos de idioma de mBART-50, con rendimiento potencialmente degradado fuera del urdu.
- Rellenado de texto enmascarado mediante el token `<mask>`.
- Soporte multilingue nominal a traves de los codigos de idioma, aunque el vocabulario recortado penaliza idiomas distintos del urdu.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion urdu-ingles en pipelines de contenido: el modelo puede traducir articulos y documentacion gracias a su arquitectura seq2seq y al codigo de idioma `ur_PK`, con una huella de memoria reducida frente al mBART-50 completo.
- Localizacion de interfaces y textos de producto al urdu: su vocabulario especializado en urdu reduce el coste de inferencia en entornos con GPU limitada.
- Generacion de resumenes de noticias en urdu: el encoder-decoder permite pasar documentos largos y obtener resumenes, aunque la longitud de contexto no esta documentada y debe validarse.
- Normalizacion y reescritura de texto en urdu en procesos de limpieza de datos: util para corregir o parafrasear corpus antes de alimentar otros modelos.
- Rellenado de texto enmascarado para tareas de edicion asistida en urdu, aprovechando el token `<mask>` conservado.
- Servicio de traduccion de bajo coste en entornos edge o con GPU consumer: al tener 388 millones de parametros y un vocabulario de 32.768 tokens, cabe en GPUs de gama media con cuantizacion adecuada.
- Base para ajuste fino (fine-tuning) en tareas especificas de urdu, como clasificacion o generacion controlada, partiendo de un checkpoint mas ligero que el original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,6 GB solo de pesos; en fp16/bf16 alrededor de 0,8 GB; en int8 en torno a 0,4 GB (estimaciones a partir de 388 millones de parametros, no documentadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para fp16; A100, H100 o RTX 4090 sobran para este tamano.
- Cabe en GPU consumer: si, en tarjetas como RTX 3060, RTX 4060 o superiores, e incluso en GPUs integradas con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), y potencialmente vLLM, TGI o llama.cpp si se generan conversiones, aunque no estan documentadas para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/mbart-large-50-urd-32768` | 388.411.392 | no disponible | ur (52 codigos en tokenizador) | MIT | Hugging Face |
| `facebook/mbart-large-50` | 611.129.542 | no disponible | 50 idiomas | MIT | Hugging Face |
| `facebook/mbart-large-50-many-to-many-mmt` | ~611 millones | no disponible | 50 idiomas | MIT | Hugging Face |

El modelo podado reduce un 36,44 % los parametros y un 86,90 % el vocabulario respecto a `facebook/mbart-large-50`, a cambio de perder cobertura lexica fuera del urdu. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens poco frecuentes en urdu, por lo que el rendimiento en otros idiomas puede degradarse notablemente pese a conservar los codigos de idioma.
- Riesgo de alucinacion y de traducciones inexactas inherente a los modelos seq2seq; no se han publicado evaluaciones de calidad.
- La longitud de contexto no esta documentada; debe validarse antes de usarlo con entradas largas.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base `facebook/mbart-large-50` (tambien MIT).
- El repositorio tiene pocas descargas (35) y ningun like, lo que sugiere un modelo poco validado por la comunidad; se recomienda evaluar en el caso de uso concreto antes de produccion.
- No se documenta cuantizacion oficial ni soporte de tool calling, agentes o multimodalidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/mbart-large-50-urd-32768
- Modelo base: https://huggingface.co/facebook/mbart-large-50
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de mBART: https://arxiv.org/abs/2008.00401

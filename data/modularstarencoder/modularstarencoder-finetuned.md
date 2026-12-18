# modularStarEncoder/ModularStarEncoder-finetuned

## Resumen

ModularStarEncoder-finetuned (MoSE, Multi-exit retrieval) es un modelo de tipo encoder desarrollado por el equipo ModularStarEncoder, afinado a partir de ModularStarEncoder para tareas de recuperacion de codigo y texto (feature-extraction). Su innovacion principal es que expone cinco salidas ("exits") en las capas 4, 9, 18, 27 y 36, cada una con su propia cabeza de proyeccion de dos capas, lo que permite obtener representaciones vectoriales a distintas profundidades de la red y aprovechar senales de capas tempranas para retrieval.

El modelo tiene 1.061.894.145 parametros, 36 bloques transformer, anchura oculta de 1.024, anchura intermedia de 12.288 y atencion bidireccional con GQA (16 cabezas de query y 4 de key-value). La longitud de contexto maxima es de 2.048 tokens. Se almacena en BF16 y se distribuye bajo licencia BigCode OpenRAIL-M v1.

Es relevante porque propone una alternativa eficiente al retrieval clasico de un solo vector final: al exponer embeddings intermedios normalizados, permite indexar y comparar representaciones de multiples capas, lo que resulta util en busqueda semantica de codigo y recuperacion de fragmentos. El checkpoint ha sido corregido en atencion bidireccional para lotes con padding y en serializacion de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder bidireccional con GQA y multi-exit (5 salidas) |
| Parametros totales | 1.061.894.145 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos almacenados en BF16) |
| Idiomas soportados | no disponible |
| Licencia | bigcode-openrail-m (BigCode OpenRAIL-M v1) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer encoder bidireccional de 36 bloques con anchura oculta de 1.024, anchura intermedia de 12.288, 16 cabezas de query y 4 de key-value (GQA), y RoPE con theta 999999,4420358813. La innovacion clave es la arquitectura multi-exit: cinco salidas en las capas 4, 9, 18, 27 y 36, cada una con una cabeza de proyeccion de dos capas independiente. La salida es una lista de cinco tensores de forma batch x 1024, ordenados por exit. El pooling se realiza mediante media desde el ultimo separador valido hasta el token `<cls>` inclusive, y cada vector se escala dividiendo por max(1, su norma L2).

El afinado se realizo con un tamano de lote de 2.048 muestras contrastivas durante 20.000 pasos de entrenamiento, sobre el dataset modularStarEncoder/SynthCoNL-neardedup. El preentrenamiento y el afinado se llevaron a cabo en 512 GPU NVIDIA Ampere de 64 GB en el supercomputador Leonardo, con un coste de 450.000 horas-GPU. El articulo asociado (arXiv:2503.03008, "MoSE: Hierarchical Self-Distillation Enhances Early Layer Embeddings") describe el entrenamiento y los benchmarks historicos; las metricas de retrieval no se han vuelto a medir para esta revision.

## Capacidades

- Generacion de embeddings para recuperacion (retrieval) de codigo y descripciones de codigo.
- Extraccion de caracteristicas a cinco profundidades distintas (capas 4, 9, 18, 27 y 36) mediante cabezas de proyeccion independientes.
- Soporte de consultas de texto con instruccion especifica para recuperar fragmentos de codigo.
- Soporte de consultas de codigo indicando el lenguaje en minusculas.
- Atencion bidireccional con GQA, adecuada para tareas de comprension y representacion.
- Procesamiento por lotes con mascara de atencion y pooling que excluye el padding.
- Inspeccion de pesos de atencion en modo eager.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multimodales.

## Casos de uso

- Busqueda semantica de codigo en repositorios: el modelo genera embeddings de fragmentos de codigo y de descripciones en lenguaje natural, permitiendo recuperar snippets relevantes mediante similitud coseno sobre cualquiera de los cinco exits.
- Indexacion de documentacion tecnica y ejemplos de codigo: al soportar instrucciones especificas para descripciones de codigo, se puede construir un indice vectorial que relacione documentacion con implementaciones.
- Sistemas de recomendacion de codigo en IDE: integrado como backend de embeddings, sugiere funciones o fragmentos similares al contexto del desarrollador.
- Deduplicacion y agrupacion de codigo: los embeddings normalizados permiten detectar fragmentos duplicados o casi duplicados en grandes bases de codigo.
- Recuperacion aumentada (RAG) sobre bases de codigo: actua como retriever en pipelines RAG donde el contexto recuperado son funciones o clases.
- Clasificacion y clustering de fragmentos de codigo: las representaciones de multiples capas permiten analizar similitud estructural y agrupar codigo por patrones.
- Evaluacion de similitud entre descripciones y codigo: util en tareas de alineacion texto-codigo y validacion de documentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el articulo asociado describe benchmarks historicos, pero las metricas de retrieval no se han vuelto a medir para esta revision.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,1 GB en BF16 para los pesos (1.061.894.145 parametros x 2 bytes), mas memoria adicional para activaciones y lotes.
- GPU recomendadas: el modelo se entreno en NVIDIA Ampere de 64 GB (A100), pero por su tamano cabe en GPU de consumo.
- Cabe en GPU de consumo: si, en tarjetas con al menos 4-8 GB de VRAM en BF16 o FP16, dependiendo del tamano de lote.
- Opciones de despliegue: transformers con PyTorch 2.6.0 y Transformers 4.57.6 como configuracion de referencia; requiere trust_remote_code. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de modelos comparables documentados en la informacion proporcionada. Como referencia de categoria, el modelo pertenece a la familia de encoders de retrieval de codigo (tamano ~1.000 millones de parametros, contexto de 2.048 tokens, licencia OpenRAIL-M), pero no se aportan metricas que permitan una comparacion cuantitativa con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: al ser un modelo de embeddings y no generativo, el riesgo de alucinacion de texto no aplica; sin embargo, la calidad de la recuperacion depende de la similitud coseno y puede devolver fragmentos poco relevantes.
- Limitaciones de contexto: maximo de 2.048 tokens por entrada; el contenido debe truncarse antes de anadir `<cls>` y conservar los delimitadores del prompt.
- Limitaciones de idioma: no se especifican idiomas soportados.
- Restricciones de licencia: BigCode OpenRAIL-M v1 incluye restricciones de uso; es necesario revisar el acuerdo antes de un uso comercial.
- Caveats para produccion: requiere trust_remote_code y revision del codigo del modelo antes de habilitarlo; un separador ausente es un error; para inputs_embeds o codigo con separador literal hay que pasar una pooling_mask 2D; al cambiar de version hay que recalcular los vectores de query y corpus; las metricas de retrieval no se han vuelto a medir en esta revision.

## Enlaces

- Hugging Face: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned
- Modelo base: https://huggingface.co/modularStarEncoder/ModularStarEncoder
- Articulo MoSE (arXiv:2503.03008): https://arxiv.org/abs/2503.03008
- Articulo Leonardo (arXiv:2307.16885): https://arxiv.org/abs/2307.16885
- Checkpoint fuente: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/tree/4e674c0e12f3bd56b71d639e5b02a1e314a9380c
- Licencia: https://huggingface.co/modularStarEncoder/ModularStarEncoder-finetuned/blob/main/LICENSE.md

# amalia-ferry/mossy-bert-base-multilingual-uncased

## Resumen

`mossy-bert-base-multilingual-uncased` es un fork de `google-bert/bert-base-multilingual-uncased`, el encoder BERT multilingue de 168 millones de parametros publicado originalmente por Google. Lo mantiene el usuario de Hugging Face `amalia-ferry` y conserva la licencia Apache 2.0 del modelo base. Su naturaleza es la de un modelo base de tipo encoder, no un modelo generativo: no produce texto libre, sino representaciones contextuales de secuencias que se usan para clasificacion, extraccion de informacion, similitud semantica y otras tareas discriminativas.

El fork fija una revision concreta del modelo original (`7cbf9a625e29989f6b9c6c2fa68234c304f7e38f`) y se distribuye con pesos en safetensors, ademas de los formatos PyTorch, TensorFlow y JAX que soporta el repositorio. No hay evidencia en la informacion disponible de un reentrenamiento ni de un ajuste fino sobre el modelo base: la model card solo indica que es un fork y cita la revision de origen.

Su relevancia practica es limitada pero util como artefacto reproducible: permite anclar la version exacta de los pesos para pipelines de NLP multilingue sin depender de cambios silenciosos en el repositorio original. Ahora bien, con 0 descargas y 0 likes, y sin pipeline declarado, no debe tratarse como un modelo validado para produccion sin una evaluacion propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT, bidireccional) |
| Parametros totales | 168.055.961 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT base admite hasta 512 tokens; confirmar en el config del repo) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, PyTorch, TensorFlow y JAX; sin GGUF publicado) |
| Idiomas soportados | no disponibles de forma explicita; el nombre y el modelo base indican caracter multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, PyTorch, TensorFlow, JAX |
| Modelo base | google-bert/bert-base-multilingual-uncased |
| Revision de origen | 7cbf9a625e29989f6b9c6c2fa68234c304f7e38f |
| Tamano del repositorio | 3.0 GB |

## Arquitectura y entrenamiento

La arquitectura es la de BERT base: una pila de capas Transformer bidireccionales con tokenizador WordPiece y vocabulario multilingue. El modelo esta destokenizado en minusculas (variante uncased), lo que implica que capitalizacion y acentos diferenciados no se preservan como senales distintas en la entrada del modelo base. El conteo de 168 millones de parametros coincide con el de BERT base multilingue, cuyo mayor numero de parametros respecto a su equivalente en ingles se debe a un vocabulario mucho mas amplio.

No se dispone de informacion sobre datos de entrenamiento, volumen de tokens, composicion del corpus ni proceso de ajuste (RLHF, DPO u otro) especifica de este fork. Al ser un fork directo del modelo de Google, todo el entrenamiento subyacente corresponde al trabajo original de BERT multilingue; el autor no documenta cambios adicionales de arquitectura, decodificacion especulativa ni atencion lineal. No hay etiquetas think ni capacidades de razonamiento explicito, dado que no es un modelo generativo.

## Capacidades

- Representaciones contextuales de secuencias para tareas de comprension del lenguaje (clasificacion de texto, NER, QA extractiva, analisis de sentimiento).
- Embeddings de frases y documentos para busqueda semantica y agrupamiento, previa agregacion de la salida del encoder.
- Clasificacion por token (etiquetado de secuencias) y por secuencia.
- Caracter multilingue derivado del modelo base, aunque los idiomas exactos no estan listados en la informacion disponible.
- No soporta generacion de texto autoregresiva.
- No soporta, segun la informacion disponible, tool calling, function calling, agentes, modo de razonamiento extendido, vision ni audio.
- No se declara pipeline en la tarjeta del Hub.

## Casos de uso

- Busqueda semantica multilingue: usar los embeddings promedio de las capas del encoder para indexar documentos en varios idiomas y recuperar por similitud coseno; el tamano de 168 millones de parametros permite indexar en CPU con modelos de vectorizacion estandar.
- Deteccion de spam y contenido toxico: ajustar una cabeza de clasificacion sobre el encoder con un dataset etiquetado; el modelo base ya esta preentrenado en contextos multilingues y converge con relativamente pocos ejemplos.
- Extraccion de entidades nombradas (NER): anadir una capa de clasificacion por token y afinar para identificadores en facturas, correos o contratos en varios idiomas.
- Moderacion de comentarios en foros: clasificacion binaria o multiclase con un encoder barato de ejecutar en CPU que consume menos recursos que un modelo generativo.
- Normalizacion de datos en pipelines ETL: embeddings para deduplicar registros y detectar entidades repetidas con variaciones de idioma o formato.
- Clasificacion de tickets de soporte: asignar categorias y prioridades a partir de texto en multiples idiomas usando el modelo como base y una cabeza ligera.
- Reproducibilidad de entornos cientificos: fijar la revision del modelo como dependencia concreta en un proyecto de NLP que necesite resultados deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El fork no incluye evaluaciones propias ni referencias a metricas del modelo base en la tarjeta proporcionada; no se deben inferir cifras del modelo original sin una evaluacion directa sobre la tarjeta del modelo base.

## Requisitos de hardware

- VRAM estimada: alrededor de 0,7 GB en FP32 para los 168 millones de parametros (safetensors), mas el estado de activaciones dependiente de la longitud y el batch.
- Inferencia en CPU: viable, aunque con latencias mayores; el encoder procesa secuencias en paralelo.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (T4, RTX 3060/4060) para inferencia en FP16; A100 o H100 no son necesarias y resuelven el caso con mucho margen.
- Cabe en GPU de consumo: si, en RTX 3060, 4060, 4070, 3080, 4090 y equivalentes; en FP16 ocupa aproximadamente la mitad que en FP32.
- Opciones de despliegue: PyTorch, TensorFlow, JAX segun los formatos publicados; los encoders BERT son ampliamente soportados por vLLM para embeddings, Text Embeddings Inference (TEI), ONNX Runtime y servidores de inferencia como TorchServe. No hay GGUF publicado por lo que llama.cpp u Ollama requeririan conversion previa.
- Latencia y throughput: no disponibles; no se han publicado mediciones en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mossy-bert-base-multilingual-uncased (este fork) | 168 M | no disponible (BERT base: 512) | Encoder | Apache 2.0 | Hugging Face, 0 descargas |
| google-bert/bert-base-multilingual-uncased | 168 M | 512 | Encoder | Apache 2.0 | Hugging Face, modelo original |
| xlm-roberta-base | ~278 M | 512 | Encoder | MIT | Hugging Face |
| bert-base-multilingual-cased | 168 M | 512 | Encoder | Apache 2.0 | Hugging Face, variante con mayusculas |

El fork se diferencia del original unicamente por fijar una revision concreta; en parametros, arquitectura y licencia son practicamente identicos. Frente a `xlm-roberta-base`, este ultimo tiene mas parametros y un rendimiento tipicamente superior en tareas multilingues, pero tambien mayor coste de inferencia. La variante cased del modelo multilingue preserva informacion de capitalizacion, util en NER.

## Limitaciones y advertencias

- El autor no documenta ningun cambio respecto al modelo base, por lo que no debe esperarse mejora de capacidad frente a `google-bert/bert-base-multilingual-uncased`.
- Con 0 descargas y 0 likes, no hay senal de uso comunitario ni de validacion externa; la ausencia de pipeline declarado sugiere que no se ha configurado como modelo de inferencia directa.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-step.
- El tokenizador uncased puede penalizar tareas sensibles a capitalizacion o acentos diferenciados.
- Los idiomas soportados no se especifican en el repo; asumir el conjunto del modelo base sin verificacion puede llevar a expectativas erroneas.
- Riesgo de alucinacion no aplicable en un encoder, pero si hay riesgo de sesgos heredados del corpus de entrenamiento original (no documentados en la informacion disponible).
- Licencia Apache 2.0: permite uso comercial con atribucion y sin garantia; revisar la compatibilidad si el proyecto exige una licencia distinta en el modelo derivado.
- El tamano del repo (3.0 GB) se debe a la inclusion de pesos en varios frameworks; descargar solo el formato necesario reduce la huella de almacenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/amalia-ferry/mossy-bert-base-multilingual-uncased
- Modelo base: https://huggingface.co/google-bert/bert-base-multilingual-uncased
- Revision de origen citada en la tarjeta: 7cbf9a625e29989f6b9c6c2fa68234c304f7e38f
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la informacion disponible.

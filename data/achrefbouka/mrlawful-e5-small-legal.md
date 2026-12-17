# Achrefbouka/mrlawful-e5-small-legal

## Resumen

mrlawful-e5-small-legal es un modelo de embeddings de frases (sentence-transformers) obtenido mediante fine-tuning de intfloat/multilingual-e5-small, un transformer BERT multilingue de aproximadamente 118 millones de parametros. Lo desarrolla el usuario Achrefbouka para el asistente RAG MrLawful, orientado a consultas ciudadanas sobre legislacion tunecina en frances, arabe, derja tunecina y arabizi.

El modelo resuelve el problema de recuperacion de articulos legales relevantes en un corpus juridico tunecino, un dominio con terminologia especifica y consultas coloquiales que los modelos de embeddings genericos recuperan con baja precision. El fine-tuning con MultipleNegativesRankingLoss sobre preguntas ciudadanas sinteticas eleva el MRR@10 en articulos de validacion de 0,312 a 0,418.

Es relevante porque demuestra un patron replicable de adaptacion de un encoder pequeno y multilingue a un dominio juridico de bajos recursos, con licencia MIT y un tamano que permite desplegarlo en CPU o GPU consumer.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo BERT (encoder), base intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantizacion estandar de sentence-transformers, no documentada por el autor) |
| Idiomas soportados | fr, ar (entrenado tambien con derja tunecina y arabizi) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de intfloat/multilingual-e5-small, un encoder transformer de tipo BERT con 117,6 millones de parametros, especializado en generar embeddings de frases para recuperacion y similitud semantica. El fine-tuning se realizo con la libreria sentence-transformers y la funcion de perdida MultipleNegativesRankingLoss, un esquema contrastivo que trata las demas muestras del batch como negativos.

Los datos de entrenamiento son preguntas ciudadanas sinteticas en frances, arabe, derja tunecina y arabizi, emparejadas con articulos de la legislacion tunecina. No se especifica el numero de pares de entrenamiento, la composicion exacta del dataset ni si hubo etapas adicionales de ajuste. El modelo requiere el uso de los prefijos `query: ` y `passage: ` propios de la familia E5 para obtener embeddings comparables entre consulta y documento.

## Capacidades

- Generacion de embeddings de frases para busqueda semantica y recuperacion de informacion (retrieval).
- Recuperacion cross-lingue entre consultas en frances, arabe, derja tunecina y arabizi y pasajes legales tunecinos.
- Soporte de similitud semantica y clustering de textos legales.
- No es un modelo generativo: no produce texto, razonamiento, codigo ni respuestas.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente RAG juridico tunecino: indexar articulos legales como pasajes con prefijo `passage: ` y recuperar los mas relevantes para consultas con prefijo `query: `, aprovechando el MRR@10 de 0,418 en articulos de validacion.
- Busqueda bilingue frances-arabe en portales legales: una consulta en frances puede recuperar articulos escritos en arabe y viceversa gracias al entrenamiento multilingue del modelo base y al fine-tuning en ambos idiomas.
- Atencion ciudadana en lenguaje coloquial: el entrenamiento con derja tunecina y arabizi permite recuperar articulos relevantes a partir de preguntas informales que un encoder generico no resolveria.
- Clasificacion y agrupacion de documentos legales: generar embeddings de articulos y agruparlos por similitud para construir taxonomias o detectar duplicados en un corpus normativo.
- Filtrado previo en pipelines de QA juridica: usar el modelo como primera etapa de recuperacion antes de un modelo generativo que redacte la respuesta, reduciendo el contexto enviado al LLM.
- Deteccion de consultas fuera de dominio: comparar el embedding de la consulta con los pasajes indexados para descartar preguntas que no corresponden a legislacion tunecina.

## Benchmarks y rendimiento

| Metrica | Antes del fine-tuning | Despues del fine-tuning |
|---|---|---|
| MRR@10 (articulos de validacion) | 0,312 | 0,418 |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,5 GB para los pesos (117,6 millones de parametros), mas overhead de activaciones; en FP16 o BF16 alrededor de 0,25 GB.
- Cabe en cualquier GPU consumer, incluidas GTX 1650, RTX 3060, RTX 4090 y superiores, y funciona en CPU para cargas moderadas.
- GPU recomendadas para indexacion masiva: A100, H100 o L4 para procesar grandes corpus en lote; para uso interactivo basta una GPU consumer.
- Opciones de despliegue: sentence-transformers en Python, integracion con frameworks de RAG como LangChain o LlamaIndex, y exportacion a ONNX para inferencia en CPU.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| mrlawful-e5-small-legal | 117,6 M | no disponible | fr, ar (+ derja, arabizi en entrenamiento) | MIT | Fine-tuned para legislacion tunecina; MRR@10 0,418 |
| intfloat/multilingual-e5-small | 117,6 M | no disponible | multilingue | MIT | Modelo base generico; MRR@10 0,312 en el mismo test |
| intfloat/multilingual-e5-base | no disponible | no disponible | multilingue | MIT | Version mayor del mismo modelo base, sin fine-tuning legal |
| BAAI/bge-m3 | no disponible | no disponible | multilingue | MIT | Encoder multilingue de proposito general, sin adaptacion a legislacion tunecina |

## Limitaciones y advertencias

- El modelo es un encoder de embeddings: no genera respuestas y no debe usarse como asistente conversacional por si solo.
- El entrenamiento se realizo con preguntas sinteticas; el rendimiento con consultas reales de ciudadanos puede diferir del reportado en el conjunto de validacion.
- El MRR@10 de 0,418 indica que la recuperacion no es perfecta: en produccion conviene combinar el modelo con reranking o busqueda hibrida (BM25 + embeddings).
- La cobertura idiomatica se centra en frances y arabe; el soporte de derja y arabizi proviene del entrenamiento pero no esta cuantificado por separado.
- El modelo no constituye asesoramiento legal; el propio autor lo advierte en la model card.
- Licencia MIT: permite uso comercial sin restricciones, siempre que se conserve el aviso de copyright.
- No hay informacion sobre sesgos, longitud maxima de secuencia ni comportamiento con textos fuera del dominio legal tunecino.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Achrefbouka/mrlawful-e5-small-legal
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Libreria sentence-transformers: https://www.sbert.net/
- Paper de E5: https://arxiv.org/abs/2212.03533

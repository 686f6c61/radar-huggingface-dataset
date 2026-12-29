# ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner

## Resumen
Este repositorio contiene una copia sin modificar del modelo CAMeLBERT-Mix NER, un modelo BERT base preentrenado en arabe y afinado para reconocimiento de entidades nombradas (NER). Lo desarrolla originalmente CAMeL-Lab, y esta version la republica ExclusiveMoviesOfficial (EXCLUSIVE MOVIES LTD) manteniendo los ficheros de pesos identicos byte a byte al original.

El modelo resuelve la extraccion de entidades en texto arabe (localizaciones, personas, organizaciones y otras categorias del esquema ANERcorp). Estan basados en un encoder tipo BERT de 109 millones de parametros, con un vocabulario arabigo especifico, y se afina sobre ANERcorp, un corpus de NER anotado para arabe estandar moderno.

Es relevante ahora por la escasez de modelos de NER arabes robustos y abiertos, y porque permite instanciarlo directamente con la libreria transformers o con CAMeL Tools. Con licencia Apache 2.0 y pesos en safetensors, su integracion en pipelines de NLP y extraccion de informacion es inmediata.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | BERT base (encoder transformer, 12 capas) |
| Parametros totales | 109.088.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estandar en BERT; no especificado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compatible tambien con PyTorch y TensorFlow segun los tags) |

## Arquitectura y entrenamiento
El modelo es un BERT base con 12 capas de encoder y 109 millones de parametros. El backbone CAMeLBERT-Mix se preentreno con una mezcla de arabe estandar moderno (MSA), arabe dialectal y arabe clasico, segun el articulo Inoue et al. (2021), "The Interplay of Variant, Size, and Task Type in Arabic Pre-trained Language Models". El prefijo "mix" indica que se utilizaron datos de las tres variantes, lo que mejora la cobertura frente a modelos entrenados solo en MSA.

El afinamiento para NER se realizo sobre el corpus ANERcorp, que contiene anotaciones de entidades nombradas en arabe. El repositorio republicado no aplica entrenamiento, modificacion ni evaluacion adicional: los pesos son identicos al repositorio original CAMeL-Lab/bert-base-arabic-camelbert-mix-ner en la revision `40b8059a6f3bfbb49d64038e131f49b93cc37417`.

## Capacidades
- Reconocimiento de entidades nombradas en arabe: personas, localizaciones, organizaciones y categorias del esquema ANERcorp.
- Generacion de etiquetas BIO (B-LOC, I-LOC, B-PER, etc.) token a token mediante pipeline `token-classification`.
- Integracion directa con CAMeL Tools (`NERecognizer`) y con la pipeline `ner` de transformers.
- Procesamiento de secuencias en arabe estandar moderno mayoritariamente, con soporte del preentrenamiento mixto.
- No incluye tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido: es un modelo puramente encoder para clasificacion de tokens.
- Capacidad multilingue limitada: solo se declara arabe.

## Casos de uso
- Extraccion de entidades en noticias arabes: permite detectar ubicaciones, personas y organizaciones en articulos del dominio periodistico, donde los modelos multilingues genericos pierden precision por el vocabulario dialectal.
- Enriquecimiento de bases de datos para inteligencia economica: se procesan informes y comunicados en arabe para poblar tablas de entidades con etiquetas B-PER, B-ORG y B-LOC, aprovechando la etiqueta `endpoints_compatible` para despliegue como endpoint.
- Indexacion y busqueda semantica en corpus arabes: al extraer entidades por documento se puede construir un indice de personas y lugares que acelere busquedas posteriores sobre el corpus.
- Cumplimiento normativo en documentos financieros: deteccion de organizaciones y localizaciones en contratos o informes arabes para trazabilidad interna.
- Limpieza y normalizacion de datos en pipelines de ingestion: preprocesamiento de texto arabigo para aislar entidades antes de tareas de resumen o clasificacion.
- Investigacion en NLP arabe: replicacion de resultados del articulo Inoue et al. (2021) y comparacion de modelos preentrenados sobre ANERcorp.
- Alimentacion de un sistema de preguntas y respuestas sobre documentos: la salida NER sirve para construir respuestas basadas en entidades detectadas en el texto de origen.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en fp32: aproximadamente 436 MB solo de pesos (109 M parametros), mas activaciones; en la practica cabe en cualquier GPU con 1-2 GB libres.
- En fp16: aproximadamente 218 MB de pesos.
- GPU recomendadas: RTX 4090, RTX 3090, T4, A100 o incluso CPU; es un modelo muy ligero.
- Cabe en GPU de consumo basica (GTX 1660, RTX 3060, laptops con 4 GB de VRAM) sin problema.
- Opciones de despliegue: transformers (pipeline `token-classification`), CAMeL Tools (`NERecognizer`), vLLM no aplica (no es modelo generativo), TGI no aplica. Puede servirse con Triton Inference Server o FastAPI.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Tamano del repositorio: 1,3 GB (incluye variantes de pesos en varios formatos).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| CAMeLBERT-Mix NER (original) | 109 M | 512 (BERT) | Apache 2.0 | Repositorio upstream; identico en pesos |
| CAMeLBERT-MSA NER | no disponible | 512 | Apache 2.0 | Variante afinada solo con datos MSA |
| CAMeLBERT-DA NER | no disponible | 512 | Apache 2.0 | Variante afinada con datos dialectales |
| AraBERT NER (familia) | no disponible | 512 | no disponible en la informacion | Alternativa arabe para NER |

## Limitaciones y advertencias
- Sesgos conocidos: el corpus ANERcorp es de dominio periodistico, por lo que el rendimiento fuera de ese genero puede degradarse; los sesgos de representacion del corpus fuente se heredan.
- Riesgo de alucinacion: no aplica en sentido generativo, pero puede asignar etiquetas erroneas en entidades ambiguas o en textos muy dialectales.
- Limitaciones de idioma: solo arabe. La model card no declara soporte para variantes dialectales concretas mas alla del preentrenamiento mixto.
- Limitacion de contexto: 512 tokens (BERT base), lo que obliga a dividir documentos largos con posible perdida de entidades en fronteras.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; la licencia pertenece al publicador original CAMeL-Lab, no a Exclusive Movies LTD.
- Caveat de produccion: esta copia no ha sido verificada con prueba de descarga y carga; el tokenizer no tiene procedencia registrada. Se recomienda usar el repositorio upstream para trazar cambios.
- Recomendacion de uso: la model card original considera recomendado usar CAMeL Tools (`NERecognizer`) para el componente NER.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner
- Original: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix-ner
- Backbone preentrenado: https://huggingface.co/CAMeL-Lab/bert-base-arabic-camelbert-mix/
- Paper: https://arxiv.org/abs/2103.06678
- Codigo de fine-tuning: https://github.com/CAMeL-Lab/CAMeLBERT
- CAMeL Tools: https://github.com/CAMeL-Lab/camel_tools
- Origen de datos: https://camel.abudhabi.nyu.edu/anercorp/
- Procedencia de esta copia: https://huggingface.co/ExclusiveMoviesOfficial/bert-base-arabic-camelbert-mix-ner/blob/main/MODEL_CARD_EXCLUSIVE_MOVIES.md

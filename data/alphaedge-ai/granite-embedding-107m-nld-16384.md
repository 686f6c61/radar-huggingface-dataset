# alphaedge-ai/granite-embedding-107m-nld-16384

## Resumen

`granite-embedding-107m-nld-16384` es un modelo de embeddings de frases (sentence-similarity) derivado de `ibm-granite/granite-embedding-107m-multilingual` mediante la tecnica de *trimming* de vocabulario, especializado para neerlandes. Lo publica el usuario `alphaedge-ai` sobre la arquitectura XLM-RoBERTa del modelo original de IBM Granite. El problema que resuelve es el coste de memoria y almacenamiento de un modelo multilingue de 107 M de parametros cuando solo se necesita un idioma: al recortar el vocabulario de 250.002 a 16.384 tokens, el modelo pasa a 17.284.992 parametros (una reduccion del 83,84 %).

La relevancia practica esta en el despliegue: un encoder de embeddings mucho mas pequeno ocupa menos VRAM, permite indexar corpus grandes con menor huella de disco y reduce el coste por embedding en pipelines de recuperacion (RAG, busqueda semantica, deduplicacion). El contexto de 16.384 tokens indicado en el nombre del modelo corresponde a la ventana de entrada del modelo base de Granite Embedding.

Conviene subrayar que no es un modelo generativo ni un LLM: produce vectores densos para similitud semantica. Su licencia es Apache 2.0 y su uso previsto es el de un encoder de recuperacion en neerlandes, con el caveat de que el recorte de vocabulario degrada el rendimiento fuera de ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, derivado de granite-embedding-107m-multilingual) |
| Parametros totales | 17.284.992 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens (segun nombre del modelo; no verificado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con text-embeddings-inference) |
| Idiomas soportados | neerlandes (nl); el recorte de vocabulario elimina tokens de otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Datos adicionales de la model card:

| Metrica | Original | Trimmed | Reduccion |
|---|---|---|---|
| Vocabulario | 250.002 tokens | 16.384 tokens | 93,45 % |
| Parametros | 106.994.304 | 17.284.992 | 83,84 % |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo XLM-RoBERTa heredado de `ibm-granite/granite-embedding-107m-multilingual`. La intervencion no es un reentrenamiento desde cero sino un *trimming* de vocabulario: se seleccionan los tokens mas frecuentes en neerlandes a partir de un corpus de minado de 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, se recorta la matriz de embeddings de entrada y la proyeccion de salida a 16.384 filas y se ajustan las dimensiones dependientes del vocabulario. El resto de pesos del encoder se conserva.

No se detalla en la informacion disponible si hubo un paso posterior de fine-tuning o distillation tras el recorte, ni el numero total de tokens de entrenamiento del modelo base. El modelo original de IBM Granite Embedding se describe en el paper arXiv:2502.20204, que cubre la familia completa; los detalles de composicion del dataset y del proceso de entrenamiento (posible uso de pares query-documento, hard negatives, etc.) deben consultarse alli. La innovacion tecnica destacable es precisamente el recorte de vocabulario como via para reducir parametros sin tocar la profundidad de la red, con la contrapartida de perder cobertura multilingue.

## Capacidades

- Generacion de embeddings de frases para similitud semantica y recuperacion densa (pipeline `sentence-similarity`).
- Codificacion asimetrica query/documento mediante `encode_query` y `encode_document` de sentence-transformers.
- Busqueda semantica en neerlandes sobre corpus de hasta 16.384 tokens por fragmento.
- Agrupamiento (clustering) y deduplicacion de textos en neerlandes por similitud de vectores.
- Clasificacion zero-shot y few-shot basada en similitud de embeddings.
- Compatible con text-embeddings-inference y con endpoints compatibles del Hub.
- No soporta generacion de texto, tool calling, razonamiento multi-paso ni vision: es un encoder, no un modelo generativo.
- Capacidad multilingue muy limitada: el vocabulario recortado elimina tokens no neerlandeses.

## Casos de uso

- Recuperacion aumentada por generacion (RAG) en neerlandes: indexar la base documental con `encode_document` y consultar con `encode_query`; el modelo es adecuado porque su ventana de 16.384 tokens permite fragmentos largos sin trocear en exceso y su tamano reducido abarata el indexado masivo.
- Busqueda semantica en sitios de comercio electronico neerlandeses: generar embeddings de fichas de producto y consultas de usuario para recuperar articulos por significado y no solo por coincidencia lexica.
- Deduplicacion de corpus: comparar embeddings de articulos o registros para detectar duplicados casi identicos en datasets de gran volumen, donde el bajo coste por embedding importa.
- Moderacion y clasificacion de contenido: usar similitud contra prototipos etiquetados para asignar categorias a mensajes o resenas en neerlandes sin entrenar un clasificador dedicado.
- Sistemas de preguntas frecuentes y atencion al cliente: emparejar la consulta del usuario con respuestas canonicas mediante similitud coseno, con latencia baja por el reducido numero de parametros.
- Agrupamiento de feedback de usuarios: agrupar miles de comentarios en neerlandes por tematica para priorizar incidencias, aprovechando que el modelo cabe holgadamente en una GPU de consumo.
- Filtrado previo en pipelines de traduccion o analisis: recuperar candidatos neerlandeses antes de pasarlos a un LLM generativo, reduciendo el contexto enviado al modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card afirma que el modelo recortado "deberia comportarse de forma similar al original" en neerlandes, pero no aporta cifras de MTEB, retrieval ni similitud semantica que lo respalden.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo pesa unos 0,1 GB en safetensors (17,3 M de parametros en fp32); en fp16 o int8 la huella es inferior a 100 MB, mas el overhead del runtime.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100 o L40S con text-embeddings-inference; para desarrollo, RTX 4090, RTX 3090 o incluso GPUs de gama media.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con 2 GB o mas de VRAM, y tambien en CPU para cargas moderadas.
- Opciones de despliegue: sentence-transformers (referencia de la model card), text-embeddings-inference (tag `text-embeddings-inference`), integracion via endpoints compatibles del Hub. Para CPU pura, sentence-transformers con PyTorch es la via documentada.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo se espera un throughput alto y latencias de milisegundos por lote en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/granite-embedding-107m-nld-16384 | 17,3 M | 16.384 (segun nombre) | nl | Apache 2.0 | Version recortada, 83,84 % menos parametros |
| ibm-granite/granite-embedding-107m-multilingual | 107,0 M | 16.384 (segun nombre) | multilingue | Apache 2.0 | Modelo base, cobertura multilingue completa |
| Modelos de embeddings neerlandeses de terceros | no disponible | no disponible | nl | no disponible | No se dispone de datos en la informacion proporcionada |

La comparacion principal es contra su propio modelo base: el recorte multiplica por seis la reduccion de parametros a costa de perder el resto de idiomas. No se dispone de datos de rendimiento comparado con alternativas como multilingual-e5 o paraphrase-multilingual de sentence-transformers en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: hereda los sesgos del corpus de minado (fineweb-2) y del modelo base de IBM; no se documenta ninguna evaluacion de sesgo.
- Alucinacion: al ser un encoder no genera texto, pero puede producir rankings erroneos si los fragmentos son ambiguos o el dominio difiere del corpus de entrenamiento.
- Idioma: el recorte de vocabulario elimina tokens no neerlandeses; la model card advierte explicitamente de que puede no funcionar bien en otros idiomas, incluido el castellano.
- Contexto: la ventana de 16.384 tokens figura en el nombre del modelo pero no se verifica en la model card; conviene validarla empiricamente antes de disenar el troceado.
- Licencia: Apache 2.0 permite uso comercial, pero se recomienda conservar los avisos de atribucion del modelo base de IBM y del trabajo de trimming.
- Procedencia: el publicador es `alphaedge-ai`, no IBM; es una derivacion de terceros con solo 26 descargas y sin likes, por lo que no hay validacion comunitaria del rendimiento.
- Produccion: al no haber benchmarks publicados, es necesario evaluar el modelo en el dominio concreto antes de sustituir al modelo base multilingue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/granite-embedding-107m-nld-16384
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Granite Embedding Models: https://arxiv.org/abs/2502.20204
- Imagen de estadisticas del trimming: https://raw.githubusercontent.com/lbourdois/blog/refs/heads/master/assets/images/Trimming/granite-embedding-107m-16384.png

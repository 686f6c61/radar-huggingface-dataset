# MayankGupta063/movie-sentiment-distilbert-512

## Resumen

`movie-sentiment-distilbert-512` es un clasificador binario de sentimiento (negativo / positivo) para resenas de peliculas en ingles, obtenido mediante fine-tuning de `distilbert-base-uncased` sobre el split de entrenamiento de IMDB (25.000 resenas). Lo publica el usuario de Hugging Face MayankGupta063 como proyecto de aprendizaje y portfolio, no como sistema listo para produccion.

El modelo destaca por usar una longitud maxima de secuencia de 512 tokens, frente a los 256 habituales en fine-tunings de DistilBERT sobre IMDB, lo que mejora la exactitud del 91,4% al 93,1% segun la propia model card. Con unos 66,96 millones de parametros y un repositorio de 0,3 GB, es lo bastante ligero para ejecutarse en una unica GPU consumer e incluso en CPU, y se distribuye bajo licencia Apache 2.0.

Su relevancia es practica: sirve como referencia reproducible y barata de un pipeline de clasificacion de texto con Transformers, con codigo, demo en navegador y version ONNX publicados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DistilBERT (destilado de BERT, 6 capas) |
| Parametros totales | 66.955.010 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncado por encima) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; existe una version ONNX publicada aparte) |
| Idiomas soportados | ingles (segun la model card; el campo de idiomas del Hub figura como no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); version ONNX en repositorio separado |

## Arquitectura y entrenamiento

La arquitectura es un encoder Transformer DistilBERT de 6 capas y 66,9 millones de parametros, con tokenizador WordPiece en minusculas (`distilbert-base-uncased`). Sobre la cabeza de clasificacion se anade una capa lineal para dos clases: `LABEL_0` (negativo) y `LABEL_1` (positivo).

El entrenamiento se realizo sobre el split de entrenamiento de `stanfordnlp/imdb` (25.000 resenas) con 2 epocas, tasa de aprendizaje 2e-5, weight decay 0,01, batch por dispositivo de 8, `max_length=512` y precision fp16 en una unica GPU T4, con semilla por defecto. El checkpoint publicado corresponde a la primera ejecucion con 512 tokens. No se menciona uso de RLHF, DPO ni tecnicas de decodificacion especulativa; es un fine-tuning supervisado clasico de clasificacion.

## Capacidades

- Clasificacion binaria de sentimiento (positivo / negativo) sobre texto en ingles.
- Procesamiento de entradas de hasta 512 tokens, lo que permite cubrir resenas largas que se truncarian con configuraciones de 256 tokens.
- Inferencia directa mediante `pipeline("text-classification")` de Transformers.
- Exportacion a ONNX disponible en un repositorio hermano para despliegue ligero.
- Compatible con Text Embeddings Inference y endpoints del Hub (segun los tags del repositorio).
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un clasificador.

## Casos de uso

- Analisis de resenas de cine a escala: clasificar lotes de criticas de usuarios en ingles para calcular la proporcion de opiniones positivas por pelicula, usando el modelo en modo batch con `max_length=512` para no perder informacion de resenas largas.
- Moderacion de contenido en foros de cine: marcar automaticamente comentarios con sentimiento negativo extremo para revision humana, aprovechando su baja latencia en CPU o GPU pequena.
- Investigacion academica y docencia: servir como baseline reproducible de fine-tuning de Transformers, ya que el autor publica codigo, hiperparametros y resultados de evaluacion.
- Prototipado rapido de pipelines de NLP: validar la infraestructura de inferencia (Transformers, ONNX, TEI) antes de invertir en modelos mayores o en datos propios.
- Demo interactiva en navegador: el autor mantiene un Space de Hugging Face que usa la version ONNX, util para ensenar el funcionamiento de un clasificador a usuarios no tecnicos.
- Etiquetado asistido de datos: preanotar resenas de peliculas en ingles para construir un conjunto de entrenamiento mayor, con revision humana posterior dado el riesgo de etiquetas ruidosas en IMDB.

## Benchmarks y rendimiento

Datos publicados en la model card sobre las 25.000 resenas de test de IMDB:

| Modelo | Exactitud |
|---|---|
| Baseline TF-IDF + regresion logistica | 88,3% |
| DistilBERT, max_length 256 | 91,4% ± 0,13 (3 semillas) |
| DistilBERT, max_length 512 | 93,1% ± 0,13 (3 semillas) |
| Este checkpoint (max_length 512) | 93,08% |

Tasa de error por longitud de resena (en palabras) para este checkpoint:

| Longitud (palabras) | Error |
|---|---|
| 0-100 | 6,8% |
| 100-200 | 6,2% |
| 200-300 | 6,6% |
| 300-500 | 8,1% |
| 500+ | 10,3% |

Nota: las medias de 3 semillas se obtuvieron con un reentrenamiento separado a batch efectivo de 16; el checkpoint publicado proviene de una unica ejecucion con semilla por defecto.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: alrededor de 270 MB de pesos mas activaciones; en fp16 o int8 baja de forma notable.
- Cabe sin problemas en cualquier GPU consumer (GTX 1060, RTX 2060, RTX 3060, RTX 4090) y tambien en CPU para inferencia por lotes pequenos.
- GPU de datacenter (T4, A100, H100) innecesarias salvo para procesar volumenes muy altos; el autor entreno en una unica T4.
- Opciones de despliegue: `transformers` con `pipeline`, Text Embeddings Inference (tag `text-embeddings-inference`), endpoints del Hub y la version ONNX publicada para runtimes de ONNX.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por tamano de modelo y arquitectura de 6 capas, se espera inferencia de milisegundos por muestra en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud IMDB | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (DistilBERT 512, IMDB) | 66,9 M | 512 tokens | 93,08% | Apache 2.0 | Hugging Face Hub |
| DistilBERT 256 (referencia del autor) | 66,9 M | 256 tokens | 91,4% ± 0,13 | Apache 2.0 | Reentrenamiento propio del autor |
| Baseline TF-IDF + regresion logistica | no aplica | sin limite fijo | 88,3% | no disponible | Referencia del autor |
| Otros clasificadores de sentimiento en el Hub | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los datos de la model card; no se dispone de cifras de otros modelos publicos de la misma tarea en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el tokenizador y los datos son en ingles; texto en hindi o hinglish da resultados poco fiables.
- Dominio restringido: entrenado unicamente con resenas de peliculas; puede no transferir a resenas de productos, tuits u otros dominios.
- Entradas largas: el texto por encima de 512 tokens se trunca y el error sube al 10,3% en resenas de mas de 500 palabras.
- Sarcasmo y opiniones mixtas siguen siendo dificiles; algunas etiquetas de IMDB contienen ruido.
- Clasificacion binaria sin clase neutral: toda entrada se asigna a positivo o negativo.
- Proyecto de aprendizaje y portfolio, no un sistema de produccion segun el propio autor.
- Resultados basados en un numero reducido de ejecuciones sobre un unico conjunto de datos.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y la naturaleza experimental del checkpoint deben tenerse en cuenta antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MayankGupta063/movie-sentiment-distilbert-512
- Codigo y write-up: https://github.com/Mayank063/movie-sentiment-analysis
- Demo en navegador: https://huggingface.co/spaces/MayankGupta063/movie-sentiment
- Version ONNX: https://huggingface.co/MayankGupta063/movie-sentiment-distilbert-onnx
- Modelo base: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset: https://huggingface.co/datasets/stanfordnlp/imdb

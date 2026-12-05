# litert-community/LFM2.5-Embedding-350M

## Resumen

LFM2.5-Embedding-350M es un modelo de embeddings denso y multilingue desarrollado originalmente por LiquidAI y convertido al formato LiteRT (`.tflite`) por la comunidad `litert-community` para su ejecucion en dispositivo (on-device). Se trata de un bi-encoder que genera un unico vector de 1024 dimensiones por texto, pensado para recuperacion de informacion, busqueda semantica y RAG en entornos completamente offline sobre CPU. La conversion preserva el modelo base `LiquidAI/LFM2.5-Embedding-350M` sin modificar sus pesos, ofreciendo variantes en int8 (371 MB) y fp16 (712 MB).

El modelo se apoya en la arquitectura hibrida LFM2, que combina convoluciones cortas con compuertas (gated short-convolutions) y atencion con query agrupada (grouped-query attention), una eleccion que reduce el coste computacional frente a un transformer denso clasico. Soporta once idiomas (ingles, castellano, aleman, frances, italiano, portugues, arabe, sueco, noruego, japones y coreano) y una longitud maxima de contexto de 512 tokens. Su relevancia actual reside en que permite desplegar recuperacion semantica multilingue en moviles y equipos de sobremesa sin conexion, con latencias de decenas de milisegundos por texto.

La ficha describe la version LiteRT publicada en Hugging Face, que incluye tanto ficheros `.tflite` como ficheros `.litertlm` para el motor `EmbeddingEngine` de litert-lm a partir de la version 0.17.0. El modelo base es de LiquidAI y la licencia aplicable es LFM 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bi-encoder denso sobre backbone hibrido LFM2 (convoluciones cortas con compuertas + atencion con query agrupada) |
| Parametros totales | 350M (segun denominacion del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | int8 dynamic-range (lineales + embedding, convoluciones en float) y fp16 |
| Idiomas soportados | en, es, de, fr, it, pt, ar, sv, no, ja, ko (11 idiomas) |
| Licencia | LFM 1.0 (`lfm1.0`, licencia "other") |
| Formato de pesos | `.tflite` (LiteRT) y `.litertlm` (LiteRT-LM EmbeddingEngine) |
| Dimension del embedding | 1024 (CLS, L2-normalizado) |
| Pooling | CLS (posicion 0), ya incluido en el grafo |
| Normalizacion | L2, ya incluida en el grafo (producto escalar = similitud coseno) |
| Firmas de entrada | `embed_64`, `embed_128`, `embed_256`, `embed_512` (batch 1, formas estaticas) |
| Prefijos requeridos | `query: ` para consultas, `document: ` para pasajes (con espacio final) |

## Arquitectura y entrenamiento

El modelo es un bi-encoder denso construido sobre el backbone hibrido LFM2, que intercala convoluciones cortas con compuertas y capas de atencion con query agrupada. Esta combinacion busca reducir el coste de atencion cuadratica manteniendo la capacidad de modelar dependencias locales y globales, lo que resulta adecuado para inferencia en CPU y dispositivos de bajos recursos. La salida es un unico vector de 1024 dimensiones correspondiente al token CLS, L2-normalizado dentro del propio grafo.

La conversion a LiteRT se realizo con `litert_torch.convert` sin modificar el modelo, y segun la model card la salida coincide con la referencia original con un error de 4e-7 en un Galaxy S26 (LiteRT 2.2.0, Android 16). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO para el modelo base. La model card si especifica el contrato de uso: prefijos asimetricos con espacio final, pooling CLS y normalizacion L2 ya aplicados en el grafo, y la advertencia de que el vector es independiente de la firma elegida (bit a bit identico entre `embed_64` y `embed_512`).

## Capacidades

- Generacion de embeddings de texto multilingues en 11 idiomas para recuperacion y similitud semantica.
- Busqueda semantica y recuperacion densa (dense retrieval) con similitud coseno directa.
- Soporte para RAG (retrieval-augmented generation) completamente offline.
- Extraccion de caracteristicas (`feature-extraction`) y similitud de frases (`sentence-similarity`).
- Procesamiento por lotes mediante `compute_embedding_batch` en el motor LiteRT-LM.
- Reduccion de dimensionalidad de salida a 256 dimensiones mediante `EmbeddingOptions(output_size=256)`.
- Estrategias de gestion de entradas largas: truncado (`TRUNCATE`) o chunking con promediado (`CHUNK_AND_AVERAGE`).
- Inferencia en CPU en movil (Android, iPhone) y sobremesa (Mac) sin conexion.
- No soporta generacion de texto, tool calling, agentes ni vision: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones moviles offline: el modelo cabe en 371 MB (int8) y responde en 22-33 ms por texto en un Galaxy S26, lo que permite indexar y consultar documentacion local sin conexion de red.
- RAG en el borde (edge RAG): combinado con un LLM pequeno en el mismo dispositivo, permite recuperar pasajes relevantes de una base documental local antes de la generacion, manteniendo los datos en el dispositivo.
- Clasificacion y deduplicacion de textos multilingues: al generar vectores L2-normalizados, un simple producto escalar sirve para agrupar documentos similares en 11 idiomas sin infraestructura de servidor.
- Motor de recomendacion de contenido: los embeddings de articulos, productos o noticias permiten calcular similitudes y generar recomendaciones en tiempo real dentro de la app.
- Filtrado de spam y moderacion semantica: la comparacion de embeddings de mensajes entrantes contra patrones conocidos permite detectar contenido similar con latencia baja en el propio dispositivo.
- Busqueda en asistentes de voz o chat: la consulta transcrita se embebe con el prefijo `query: ` y se compara contra un indice de pasajes precalculados, habilitando respuestas contextuales sin enviar datos a la nube.
- Procesamiento por lotes en servidor de bajos recursos: la variante fp16 (712 MB) ofrece resultados identicos a la referencia fp32 y puede desplegarse en CPU para pipelines de indexacion masiva.

## Benchmarks y rendimiento

Resultados medidos contra la referencia PyTorch fp32 (`Lfm2BidirectionalModel` + CLS + normalize) en las mismas entradas:

| Variante | STS17 Spearman (11 pares) | NanoSciFact nDCG@10 | recall@5 | hit@1 |
|---|---|---|---|---|
| PyTorch fp32 (referencia) | 0.6720 | 0.8540 | 0.920 | 0.780 |
| fp16 | 0.6720 | 0.8540 | 0.920 | 0.780 |
| int8 (wi8fc) | 0.6721 | 0.8490 | no disponible | no disponible |

Rendimiento de inferencia medido (CPU, texto unico, conjunto de 10 textos de 6-70 tokens, mediana):

| Dispositivo | Runtime | Inicializacion | Por texto |
|---|---|---|---|
| Galaxy S26 (SM-S942Q, Android 16) | litertlm-android 0.17.0, Kotlin `EmbeddingEngine` | 1,86 s | 22-33 ms |
| Mac (M4 Max) | litert-lm 0.17.0, Python | 0,3 s | 19 ms (wi8fc) / 28 ms (fp16) |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K, dado que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada: 371 MB para la variante int8 (`.tflite`) con pico de 1,2 GiB en iPhone; 712 MB para fp16 con pico de 5,8 GiB en un iPhone de 12 GB; ficheros `.litertlm` de 370 MB (int8) y 647 MB (fp16).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. No se documenta soporte de GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 1-2 GB de memoria libre para la variante int8, aunque el objetivo es la ejecucion en CPU.
- Moviles: verificado en Galaxy S26 (Android 16) e iPhone de 12 GB (la variante int8 es bit-exacta y la fp16 carga pero requiere 5,8 GiB de pico).
- Opciones de despliegue: LiteRT (`.tflite`) con `litert-torch`; LiteRT-LM `EmbeddingEngine` en Python, C y Kotlin (`com.google.ai.edge.litertlm:litertlm-android:0.17.0`, requiere proyecto Kotlin 2.4); `pip install litert-lm>=0.17.0` para Python.
- Latencia y throughput: 22-33 ms por texto en Galaxy S26 y 19-28 ms por texto en Mac M4 Max (mediana, texto unico). No se documenta throughput por lotes en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| LFM2.5-Embedding-350M (LiteRT) | 350M | 512 tokens | 11 | LFM 1.0 | `.tflite`, `.litertlm` | Hugging Face (litert-community) |
| LFM2.5-Embedding-350M (base LiquidAI) | 350M | 512 tokens | 11 | LFM 1.0 | safetensors (PyTorch) | Hugging Face (LiquidAI) |
| Otros modelos de embeddings comparables | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de benchmarks de modelos alternativos de la misma categoria para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Longitud maxima de contexto de 512 tokens; las entradas mas largas generan error por defecto salvo que se configure `TRUNCATE` o `CHUNK_AND_AVERAGE`.
- El uso incorrecto de los prefijos (`query: ` y `document: `, con espacio final) degrada silenciosamente la calidad de los resultados.
- El pooling CLS y la normalizacion L2 ya estan aplicados en el grafo; volver a normalizar o hacer pooling sobre la salida produce vectores incorrectos.
- En los ficheros `.litertlm`, desactivar `insert_special_tokens` devuelve vectores erroneos porque el tokenizador del runtime no ejecuta el post-procesador del tokenizador original.
- La variante fp16 requiere 5,8 GiB de pico en iPhone, lo que la hace inviable en muchos dispositivos moviles; la variante int8 es la recomendada para movil.
- Licencia LFM 1.0: es necesario revisar los terminos del fichero `LICENSE` del repositorio base antes de un uso comercial.
- Riesgo de sesgo y alucinacion: no se documentan evaluaciones de sesgo en la informacion disponible; como modelo de embeddings, no genera texto, pero puede recuperar pasajes erroneos si el indice contiene informacion incorrecta.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni vision; su uso esta limitado a tareas de representacion vectorial.
- El modelo no ha sido validado en la informacion disponible para todos los idiomas declarados con la misma profundidad; las metricas publicadas se centran en tareas en ingles (STS17, NanoSciFact).

## Enlaces

- Hugging Face (LiteRT): https://huggingface.co/litert-community/LFM2.5-Embedding-350M
- Modelo base (LiquidAI): https://huggingface.co/LiquidAI/LFM2.5-Embedding-350M
- Repositorio de benchmarks de referencia citado en la model card: https://github.com/john-rocky/apple-silicon-llm-bench/blob/main/results/android/tinyhybridnet-three-runtimes.md
- LiteRT (runtime de Google): no disponible enlace directo en la informacion proporcionada
- LiteRT-LM (`litert-lm`): no disponible enlace directo en la informacion proporcionada

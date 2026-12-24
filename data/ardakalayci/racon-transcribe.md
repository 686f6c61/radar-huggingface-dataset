# ardakalayci/racon-transcribe

## Resumen

`racon-transcribe` es un modelo de reconocimiento automático del habla (ASR) en turco desarrollado por el usuario de Hugging Face `ardakalayci`. Se trata de un transductor Zipformer2 de 69,2 millones de parametros con codificador causal, disenado para transcripcion en streaming en fragmentos de 320 ms. Su rasgo diferencial es que genera texto ya formateado (mayusculas, puntuacion y digitos, por ejemplo "23 kisiydik" o "11 Mart'ta") sin necesidad de un paso posterior de puntuacion o normalizacion inversa de texto.

El modelo se distribuye en formato ONNX cuantizado en int8 (encoder de 70 MB) y se ejecuta mediante `sherpa-onnx` sobre CPU, con un factor de tiempo real de 0,048 (unas 20 veces mas rapido que el tiempo real en un solo nucleo). Fue entrenado con unas 254 horas de voz humana transcrita procedente del ISSAI Turkish Speech Corpus, Mozilla Common Voice y Google FLEURS.

Es relevante ahora porque cubre un nicho poco poblado: ASR en streaming para turco con licencia Apache 2.0, despliegue ligero en CPU y salida formateada directa. Su exactitud es inferior a la de modelos de streaming turcos entrenados con ordenes de magnitud mas datos (oayk con unas 2.100 horas y QiTV con unas 7.700 horas), pero ofrece una huella minima y una latencia predecible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 (transducer RNN-T con codificador causal) |
| Parametros totales | 69,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 tramas de contexto izquierdo (configuracion de exportacion en streaming) |
| Tipos de cuantizacion | int8 (recomendado para CPU) y fp32 |
| Idiomas soportados | turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) + `tokens.txt` + `bpe.model` (SentencePiece BPE, 2.000 tokens) |
| Tamano del repositorio | 0,3 GB |
| Tamano del encoder int8 | 70 MB |
| Tamanos de trozo (chunk) | 320 ms (chunk size 16) |
| Libreria de inferencia | sherpa-onnx |
| Metodos de decodificacion | `modified_beam_search` (4 caminos) o `greedy_search` |
| Frecuencia de muestreo | 16 kHz mono |

## Arquitectura y entrenamiento

La arquitectura es un transductor Zipformer2 con codificador causal y perdida RNN-T podada. Las dimensiones del codificador son 192/256/384/512/384/256 con 2/2/3/4/3/2 capas respectivamente, segun la receta `zipformer` de icefall para LibriSpeech. El modelo se exporto con chunk size 16 (320 ms) y 128 tramas de contexto izquierdo, lo que habilita la inferencia en streaming con una ventana de lookback fija.

El entrenamiento empleo aproximadamente 254 horas de voz leida y de radiodifusion transcrita por humanos, repartidas asi: 200,7 horas del ISSAI Turkish Speech Corpus (TSC, licencia CC BY 4.0, aunque la ficha del dataset en Hugging Face indica MIT), 45,4 horas de Mozilla Common Voice Scripted Speech 28.0 en turco (split oficial de entrenamiento, licencia CC0) y 8,3 horas de Google FLEURS `tr_tr` (split de entrenamiento, licencia CC BY 4.0). Se eliminaron las frases presentes en cualquier conjunto de test, y en Common Voice los hablantes de entrenamiento y test ya eran disjuntos. No se menciona RLHF ni DPO en la informacion disponible.

La innovacion principal es la salida de texto formateado directamente: el modelo produce mayusculas, puntuacion y digitos arabigos en una sola pasada, algo que en la comparativa presentada solo hace este modelo entre los sistemas de streaming evaluados.

## Capacidades

- Reconocimiento automatico del habla en turco en modo streaming (fragmentos de 320 ms) y en modo offline procesando el audio completo por trozos.
- Generacion de texto formateado de forma directa: mayusculas, puntuacion y digitos ("23 kisiydik", "11 Mart'ta"), sin paso separado de puntuacion ni normalizacion inversa de texto.
- Decodificacion incremental con texto parcial disponible mientras el hablante sigue hablando (`get_result` sobre el stream).
- Ejecucion en CPU con un solo nucleo mediante `sherpa-onnx`, con factor de tiempo real de 0,048.
- Dos modos de decodificacion: `modified_beam_search` (4 caminos, mayor precision) y `greedy_search` (algo mas rapido).
- Soporte de dos precisiones: int8 y fp32.
- No se documentan capacidades de vision, audio multimodal, tool calling, agentes ni razonamiento multi-paso; son propias de modelos de lenguaje, no de un ASR.

## Casos de uso

- Subtitulado en directo de reuniones o eventos en turco: el modelo transcribe por trozos de 320 ms con unos 14 ms de proceso por trozo en un nucleo de CPU, lo que permite mostrar subtitulos con latencia subsegundo sin GPU en la maquina del ponente o del cliente.
- Atencion al cliente telefonica con transcripcion en tiempo real: al generar digitos y puntuacion directamente, los numeros de pedido, importes y fechas aparecen listos para extraer mediante reglas, sin un paso de normalizacion adicional.
- Transcripcion de radiodifusion y archivo de medios: con factor de tiempo real 0,048, una hora de audio se procesa en poco mas de tres minutos en un nucleo, lo que abarata el procesado por lotes de archivos historicos.
- Integracion en dispositivos o entornos con recursos limitados: el encoder int8 ocupa 70 MB y el repositorio completo 0,3 GB, de modo que cabe en moviles, Raspberry Pi o portatiles sin GPU.
- Busqueda y indexacion de audio: el modelo puede transcribir grandes volumenes de grabaciones turcas para alimentar indices de texto, y el flujo de chunks permite procesar streams largos con memoria acotada.
- Prototipado rapido de aplicaciones de voz: la API de `sherpa-onnx` con `create_stream` y `accept_waveform` permite construir dictado por voz o comandos hablados con pocas lineas de Python y sin infraestructura de GPU.
- Idiomas concretos de linea de negocio en Turquia: al estar entrenado con voz leida y de radiodifusion (TSC, Common Voice, FLEURS), encaja en dominios de lectura, noticias e instrucciones, no en jerga tecnica muy especializada.

## Benchmarks y rendimiento

Resultados de la evaluacion del autor. Se transcribieron 200 clips por conjunto de test, elegidos al azar con semilla fija, con un unico scorer que pasa a minusculas, elimina puntuacion y escribe los digitos con letras ("23" pasa a "yirmi uc") en ambos lados. Los modelos en streaming se ejecutaron con sherpa-onnx int8 (modified beam search, 4 caminos) y los basados en Whisper con mlx-whisper fp16. Mediciones en un Apple M1 Pro.

Tasa de error de palabras (WER, %, menor es mejor):

| Modelo | Tamano | Latencia | TSC | Common Voice | FLEURS | MediaSpeech | Media |
|---|---|---|---|---|---|---|---|
| racon-transcribe | 69M | streaming 320 ms | 25,4 | 25,6 | 18,7 | 24,0 | 23,4 |
| oayk/zipformer-asr-turkish-v1 | 20M | streaming 320 ms | 15,7 | 12,8 | 7,5 | 11,0 | 11,7 |
| QiTV ASR TR | 115M | streaming ~1 s | 13,7 | 10,4 | 9,6 | 12,0 | 11,4 |
| Nemotron 3.5 ASR streaming | 0,6B | streaming 320 ms | 50,2 | 29,4 | 12,8 | 43,9 | 34,1 |
| Bitig large v1.0 | 1,55B | offline | 11,5 | 7,2 | 4,4 | 9,5 | 8,1 |
| Whisper large-v3 | 1,55B | offline | 15,3 | 7,7 | 5,4 | 10,6 | 9,8 |

Tasa de error de caracteres sin espacios (CER, %):

| Conjunto | racon-transcribe |
|---|---|
| TSC | 10,5 |
| Common Voice | 8,8 |
| FLEURS | 6,1 |
| MediaSpeech | 9,0 |
| Media | 8,6 |

Para comparar, el autor indica CER medios de 3,7 (oayk), 3,5 (QiTV) y 3,4 (Bitig).

Velocidad: factor de tiempo real 0,048 en un nucleo de CPU, es decir, unas 20 veces mas rapido que el tiempo real; cada trozo de 320 ms tarda unos 14 ms en procesarse.

Notas del autor sobre la evaluacion: el modelo se entreno con 254 horas, frente a las aproximadamente 2.100 horas de oayk y las 7.700 horas de QiTV, lo que explica la mayor parte de la diferencia de exactitud. Es el unico modelo en streaming de la tabla que escribe numeros como digitos. Con 200 clips por conjunto, diferencias de 1-2 puntos pueden deberse al azar. Las referencias de TSC estan en minusculas y con sufijos separados, lo que infla el WER por igual en todos los modelos. Nemotron se ejecuto desde una exportacion int8 de la comunidad con el idioma fijado en `tr` y devolvio salida vacia en muchos clips cortos que empiezan con voz, por lo que se le anadio silencio previo y posterior (en 30 clips de TSC su WER bajo de 61,7 % a 53,0 %); sus numeros pueden no reflejar su mejor configuracion.

## Requisitos de hardware

- VRAM estimada: no aplica en el flujo recomendado; el encoder int8 ocupa 70 MB y el repositorio completo 0,3 GB, por lo que la inferencia en CPU es la opcion documentada.
- GPU recomendadas: no se especifican en la documentacion disponible; el modelo se evaluo en un Apple M1 Pro con CPU.
- Cabe en GPU de consumo: no hay datos de despliegue en GPU, pero por tamano (69,2 M de parametros, 70 MB en int8) es compatible con cualquier GPU de consumo si la libreria de inferencia lo soporta; no se documenta.
- Opciones de despliegue: `sherpa-onnx` (libreria oficial y unica documentada), con recetas de decodificacion `modified_beam_search` y `greedy_search`; no se documentan vLLM, llama.cpp, Ollama ni TGI (son para modelos de lenguaje, no para transductores ASR).
- Latencia: 320 ms por trozo en streaming, con unos 14 ms de computo por trozo.
- Throughput: factor de tiempo real 0,048 en un nucleo de CPU, unas 20 veces tiempo real; configurable con `num_threads`.
- Requisito de audio: 16 kHz mono, con relleno final de unos 0,66 s para vaciar las ultimas palabras del stream.

## Comparativa con modelos similares

| Modelo | Parametros | Modalidad | Contexto / latencia | WER medio (tabla del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| racon-transcribe | 69,2 M | streaming (320 ms) | chunks 320 ms, 128 tramas de contexto izquierdo | 23,4 | Apache 2.0 | Hugging Face, ONNX int8/fp32 |
| oayk/zipformer-asr-turkish-v1 | 20 M | streaming (320 ms) | 320 ms | 11,7 | no disponible | Hugging Face |
| QiTV ASR TR | 115 M | streaming (~1 s) | ~1 s | 11,4 | no disponible | Hugging Face |
| Nemotron 3.5 ASR streaming | 0,6 B | streaming (320 ms) | 320 ms | 34,1 | no disponible | Hugging Face + exportacion comunitaria sherpa-onnx |
| Bitig large v1.0 | 1,55 B | offline | offline | 8,1 | no disponible | Hugging Face |
| Whisper large-v3 | 1,55 B | offline | offline | 9,8 | no disponible | Hugging Face (OpenAI) |

Diferencial de racon-transcribe: salida formateada directa (puntuacion, mayusculas y digitos arabigos), 254 horas de entrenamiento frente a 2.100-7.700 horas de los mejores modelos en streaming turcos, y una licencia Apache 2.0 explicita. Su WER de 23,4 frente a 11,7 de oayk es aproximadamente el doble, coherente con la diferencia en horas de datos.

## Limitaciones y advertencias

- Exactitud notablemente inferior a las alternativas en streaming turco: WER medio 23,4 frente a 11,7 (oayk) y 11,4 (QiTV); CER medio 8,6 frente a 3,7 y 3,5. La causa declarada es el menor volumen de entrenamiento (254 horas).
- Solo soporta turco (tr). No se documentan otros idiomas ni cambios de idioma en la misma emision.
- Sesgos conocidos: no se publican analisis de sesgo; el entrenamiento procede de voz leida y de radiodifusion (TSC, Common Voice, FLEURS), por lo que los dominios de jerga, acentos muy marcados, audio telefonico ruidoso o pronunciacion espontanea pueden degradar la calidad. Ademas, estos datos no se describen como informados en detalle por sexo, edad o variante regional.
- Riesgo de alucinacion: como todo modelo ASR, puede producir palabras inexistentes o corregir parcialmente la emitida, especialmente en audio con ruido o solapamiento de hablantes.
- Requisito practico de streaming: sin el relleno final de 0,66 s el modelo puede no emitir las ultimas palabras del fragmento.
- Restricciones de licencia: el modelo es Apache 2.0, pero los datos de entrenamiento tienen licencias propias (TSC CC BY 4.0 segun la ficha del modelo, aunque la ficha del dataset en Hugging Face indica MIT; Common Voice CC0; FLEURS CC BY 4.0); conviene revisar los terminos de atribucion de los datasets si se distribuye el modelo derivado.
- Nivel de madurez: creado el 17 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta; no tiene historial de uso ni validacion de la comunidad.
- Evaluacion limitada: 200 clips por conjunto de test, con lo que el autor advierte que las diferencias de 1-2 puntos pueden deberse al azar; las referencias de TSC estan en minusculas y con sufijos separados, lo que infla el WER de todos los modelos por igual.
- Puntuacion y formato generados por el modelo sin garantia normativa: deben revisarse si el texto se publica o se usa en contextos legales o administrativos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ardakalayci/racon-transcribe
- sherpa-onnx (libreria de inferencia): https://github.com/k2-fsa/sherpa-onnx
- ISSAI Turkish Speech Corpus: https://huggingface.co/datasets/issai/Turkish_Speech_Corpus
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- oayk/zipformer-asr-turkish-v1: https://huggingface.co/oayk/zipformer-asr-turkish-v1
- QiTV ASR TR: https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- Nemotron 3.5 ASR streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Exportacion comunitaria sherpa-onnx de Nemotron: https://huggingface.co/csukuangfj2/sherpa-onnx-nemotron-3.5-asr-streaming-0.6b-320ms-int8-2026-06-11
- Bitig large v1.0: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3

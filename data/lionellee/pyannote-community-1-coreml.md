# lionellee/Pyannote-Community-1-CoreML

## Resumen

Pyannote Community-1 Core ML es un paquete de modelos precompilados en formato Core ML que implementa las etapas neuronales del pipeline de diarizacion de hablantes Pyannote Community-1 sobre plataformas Apple. Lo publica el usuario lionellee como parte del toolkit de voz soniqo.audio, y deriva del modelo original pyannote/speaker-diarization-community-1. No es un modelo de extremo a extremo, sino un bundle de dos grafos neuronales (segmentacion PyanNet y embeddings WeSpeaker enmascarado) mas los transformadores PLDA necesarios para el clustering VBx.

El problema que resuelve es la ejecucion offline y nativa de diarizacion de hablantes en Apple Silicon sin dependencia de Python ni de PyTorch, aprovechando el Neural Engine y la CPU mediante Core ML. Los grafos usan precision FP32, tamano de lote fijo uno y requieren iOS 17 o macOS 14 o superior. El host debe implementar el decodificado powerset, el conteo de hablantes, la seleccion de mascaras con solapamiento, el clustering VBx y la reconstruccion de la linea temporal segun lo descrito en config.json.

La relevancia actual radica en que ofrece una alternativa de despliegue local para diarizacion en dispositivos Apple con un rendimiento medido de 25x sobre tiempo real en un M5 Pro y un DER de 4,65% en un subconjunto de cinco ficheros de VoxConverse, coincidiendo practicamente con la referencia upstream en PyTorch/MPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: segmentacion PyanNet (1,49M parametros) + embeddings WeSpeaker enmascarado (6,86M parametros) + transformadores PLDA |
| Parametros totales | 8,35M (suma de las dos etapas neuronales) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | ventana de 10 s a 16 kHz mono por inferencia |
| Tipos de cuantizacion | FP32 (unica precision publicada) |
| Idiomas soportados | multilingue (la diarizacion es independiente del idioma) |
| Licencia | CC BY 4.0 |
| Formato de pesos | Core ML compilado (.mlmodelc) para las etapas neuronales; safetensors para PLDA |

## Arquitectura y entrenamiento

El paquete no entrena un modelo nuevo: convierte a Core ML las etapas neuronales del pipeline Pyannote Community-1. La primera etapa es un grafo PyanNet de segmentacion que recibe una ventana de 10 segundos a 16 kHz mono y produce log-probabilidades de forma (1, 589, 7), correspondientes al decodificado powerset de 7 clases. La segunda etapa es un grafo WeSpeaker enmascarado que incluye el filtro bancario Kaldi exacto y el pooling de estadisticas ponderadas de Community-1; sus vectores no se normalizan antes de PLDA de forma intencionada. Los transformadores PLDA se distribuyen como safetensors con reduccion de 256 a 128 dimensiones.

Ambos grafos usan tamano de lote fijo uno y estan precompilados para evitar compilacion en tiempo de ejecucion y mantener comportamiento estable entre macOS, iOS y simulador. La revision upstream referenciada es 3533c8cf8e369892e6b79ff1bf80f7b0286a54ee. No se detalla en la informacion disponible la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO, ya que la model card se centra en la conversion y el benchmark.

## Capacidades

- Diarizacion de hablantes offline: identifica quien habla y cuando en audio de 16 kHz mono.
- Segmentacion con decodificado powerset de 7 clases y conteo de hablantes integrado.
- Seleccion de mascaras con reconocimiento de solapamiento (overlap-aware).
- Extraccion de embeddings de hablante de 256 dimensiones por hablante detectado.
- Clustering VBx mediante PLDA precalculado.
- Soporte de conteo de hablantes conocido o acotado (minimo/maximo) para mejorar la precision.
- Capacidades multilingues por diseno (la tarea no depende del idioma).
- Ejecucion nativa en Apple Silicon con CPU y Neural Engine, sin Python.
- Integracion con runtime Swift (speech-swift) y exposicion via CLI y API Swift.

## Casos de uso

- Transcripcion de reuniones con etiquetado de hablantes: el pipeline segmenta ventanas de 10 s y asigna identidades locales, lo que permite anotar transcripciones con quien habla en cada turno en aplicaciones macOS o iOS.
- Actas automaticas en dispositivos Apple: al ejecutarse offline y con 863 MiB de memoria pico, puede integrarse en apps de escritorio que procesan grabaciones sin enviar audio a la nube.
- Analisis de llamadas de atencion al cliente: el conteo de hablantes acotado (minimo/maximo) ayuda a separar agente y cliente en grabaciones de call center con ruido y solapamiento.
- Investigacion en linguistica de corpus: la diarizacion local permite procesar grandes volumenes de audio multilingue sin depender de infraestructura GPU externa.
- Herramientas de accesibilidad: subtitulado en tiempo real con identificacion de interlocutores en apps para personas con dificultades auditivas, aprovechando el throughput de 25x sobre tiempo real.
- Preprocesado para pipelines de ASR: los segmentos diarizados y los centroides de 256 dimensiones pueden alimentar sistemas de reconocimiento de voz que necesitan separar fuentes antes de transcribir.
- Verificacion de identidad a nivel de grabacion: los centroides por hablante permiten matching local o persistente de identidad dentro de una misma grabacion.

## Benchmarks y rendimiento

| Evaluacion | DER | JER | Throughput | Interpretacion |
|---|---:|---:|---:|---|
| VoxConverse dev, subconjunto de cinco ficheros, collar 0,25 s, solapamiento incluido | 4,65% | 21,42% | 25,0x | Por debajo del 10% de DER y coincide exactamente con Community-1 upstream |
| Runtime nativo speech-swift, mismos cinco ficheros y scorer | 4,66% | 21,43% | 25,2x | 0,02 puntos de DER respecto a la referencia publicada |
| Mismos cinco ficheros, collar estricto 0 s | 6,99% | 23,07% | 25,0x | Errores de frontera contabilizados por completo |
| AMI ES2004a, reunion unica, 4 hablantes conocidos | 23,00% | 23,62% | 24,0x | Coincidencia exacta con upstream; precision absoluta debil en esta reunion |

Medido en Apple M5 Pro con cpu-and-neural-engine. Memoria pico del proceso: 863 MiB. La estimacion de numero de hablantes fue exacta en 3 de 5 grabaciones. Las etapas neuronales procesaron una ventana de 10 s en 7,44 ms de mediana para segmentacion y 33,24 ms para las tres embeddings enmascaradas. El resultado de VoxConverse es una comprobacion de release sobre cinco grabaciones, no una afirmacion sobre el dataset completo; la fila AMI es una sola reunion mostrada como limitacion.

## Requisitos de hardware

- VRAM/ memoria: no aplica VRAM de GPU dedicada; memoria pico del proceso de 863 MiB en M5 Pro.
- Hardware recomendado: Apple Silicon (M5 Pro probado), con CPU y Neural Engine; requiere iOS 17 o macOS 14 o superior.
- Cabe en hardware de consumo: si, en equipos Apple Silicon; no esta pensado para GPU NVIDIA ni consumer GPU convencionales.
- Opciones de despliegue: Core ML nativo en Apple, runtime Swift speech-swift (engine community1), coremltools en Python para la etapa de segmentacion.
- Latencia y throughput: 25x sobre tiempo real en M5 Pro; 7,44 ms por ventana de segmentacion y 33,24 ms por las tres embeddings enmascaradas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | DER (VoxConverse) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Pyannote Community-1 Core ML (este) | 8,35M (neuronales) | 10 s | 4,65% (subconjunto 5 ficheros) | CC BY 4.0 | Hugging Face, Core ML |
| pyannote/speaker-diarization-community-1 (upstream) | no disponible | 10 s | referencia equivalente | no disponible en la informacion | Hugging Face, PyTorch |
| Runtime nativo speech-swift | mismos grafos | 10 s | 4,66% (mismos ficheros) | no disponible | GitHub |

La comparacion con otros pipelines de diarizacion fuera del ecosistema Pyannote no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de extremo a extremo: el host debe implementar decodificado powerset, conteo de hablantes, mascaras con solapamiento, VBx y reconstruccion de linea temporal segun config.json.
- La estimacion automatica de numero de hablantes solo fue exacta en 3 de 5 grabaciones; se recomienda aportar un conteo conocido o acotado.
- Precision absoluta debil en la reunion AMI ES2004a (DER 23,00%), mostrada como limitacion.
- El resultado de VoxConverse es un subconjunto de cinco ficheros, no una evaluacion completa del dataset.
- Solo se distribuye en FP32; no hay cuantizaciones alternativas publicadas.
- Requiere iOS 17 o macOS 14 o superior y hardware Apple; no es portable a otras plataformas sin reconversion.
- Los identificadores de hablante son locales a cada resultado; para identidad persistente deben usarse los centroides.
- Riesgo de sesgo y alucinacion no documentado en la informacion disponible; la diarizacion puede fallar en audio con ruido, solapamiento severo o hablantes muy similares.
- Licencia CC BY 4.0: permite uso comercial con atribucion; debe conservarse el aviso de atribucion upstream.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, lo que sugiere adopcion temprana y poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/lionellee/Pyannote-Community-1-CoreML
- Modelo base upstream: https://huggingface.co/pyannote/speaker-diarization-community-1
- Toolkit soniqo.audio: https://soniqo.audio
- Guia de diarizacion: https://soniqo.audio/guides/diarize
- Runtime Swift speech-swift: https://github.com/soniqo/speech-swift/tree/a6ed5a5/Sources/SpeechVAD
- Commit del runtime: https://github.com/soniqo/speech-swift/commit/a6ed5a5
- Coleccion Core ML Speech Models: https://huggingface.co/collections/aufklarer/coreml-speech-models-69b52fb6987dffb06fd47570

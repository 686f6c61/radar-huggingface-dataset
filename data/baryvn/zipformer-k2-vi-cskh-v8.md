# baryvn/zipformer-k2-vi-cskh-v8

## Resumen

`baryvn/zipformer-k2-vi-cskh-v8` es un modelo de reconocimiento automático del habla (ASR) en vietnamita basado en la arquitectura Zipformer2 Transducer de k2/icefall, afinado específicamente para audio de telefonía y call center de atención al cliente (CSKH). Lo publica el usuario `baryvn` como exportación a ONNX (FP32 e INT8) para su uso con sherpa-onnx en CPU, sin necesidad de GPU. El modelo parte del checkpoint `zzasdf/icefall-asr-gigaspeech2-vi-zipformer` y se ha ajustado en varias rondas con datos internos de llamadas.

Con unos 151 millones de parámetros (encoder ~148,6M, decoder ~1,3M, joiner ~1,0M) y vocabulario BPE de 2000 tokens, el modelo es no streaming: reconoce cada segmento tras un corte previo por VAD. Su salida es texto en vietnamita en mayúsculas, sin puntuación y con los números escritos en palabras. Es relevante porque cubre un nicho poco servido, el ASR telefónico vietnamita de 8 kHz con ruido y conversación natural, y porque su empaquetado ONNX + sherpa-onnx permite desplegarlo en infraestructura de CPU barata.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 Transducer (configuración "large" de icefall), no streaming |
| Parametros totales | ~151 M (encoder ~148,6 M, decoder ~1,3 M, joiner ~1,0 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (reconoce segmentos de hasta ~15 s tras corte por VAD) |
| Tipos de cuantizacion | FP32 e INT8 (ONNX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 e INT8); librería sherpa-onnx |
| Vocabulario | BPE de 2000 tokens |
| Entrada de audio | 16 kHz mono, fbank de 80 dimensiones (sherpa-onnx remuestrea si se le pasa el `sr` correcto, p. ej. 8 kHz de telefonía) |
| Modelo base | `zzasdf/icefall-asr-gigaspeech2-vi-zipformer` (epoch-32-avg-10) |
| Tamaño del repo | 0,8 GB |

## Arquitectura y entrenamiento

El modelo es un transducer Zipformer2 en configuración "large" de icefall, entrenado con el framework k2/icefall. Incluye encoder, decoder y joiner, sin modelo de lenguaje externo: según el autor, añadir un RNNLM degradaba la precisión en datos de call center, por lo que esta versión prescinde de él. La inferencia es no streaming, pensada para reconocer frases cortas ya segmentadas por VAD.

El ajuste fino parte del checkpoint vietnamita de GigaSpeech2 (`epoch-32-avg-10`) y se realizó en varias rondas sobre grabaciones de llamadas de atención al cliente, cortadas en segmentos de hasta 15 segundos, más una pequeña proporción de audio telefónico vietnamita público. El conjunto de entrenamiento de esta ronda ronda las 127,5 horas tras aumento de velocidad (factores ×0,9, ×1,0 y ×1,1), equivalentes a unas 42 horas de audio original. Las etiquetas de las llamadas son automáticas: parte generadas por un servicio STT comercial y unas 22 horas son etiquetas pseudo-etiquetadas, conservando solo los segmentos donde dos versiones previas del propio modelo coincidían. Los datos de llamadas son internos y no se distribuyen con el repositorio.

## Capacidades

- Reconocimiento de voz en vietnamita para audio telefónico de 8 kHz y también para 16 kHz (remuestreo automático en sherpa-onnx).
- Transcripción no streaming de segmentos cortos (hasta ~15 s) tras segmentación por VAD.
- Salida en mayúsculas, sin puntuación y con números deletreados (por ejemplo, `MỘT TRĂM HAI MƯƠI`).
- Manejo de abreviaturas del dominio (`CTY`, `CSKH`, `KW`, `TNHH`, etc.) gracias a las etiquetas de entrenamiento; el repositorio incluye `postprocess_abbrev.py` con `expand_text()` para expandirlas.
- Decodificación con búsqueda greedy o `modified_beam_search` (beam 4, 8, 16) mediante `OfflineRecognizer` de sherpa-onnx.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio más allá de la transcripción.
- No incluye puntuación ni restauración de mayúsculas/minúsculas; tampoco modelo de lenguaje opcional en este paquete.

## Casos de uso

- Transcripción de llamadas de atención al cliente: el modelo está afinado sobre audio telefónico de 8 kHz con ruido y conversación natural, por lo que es adecuado para volcar a texto grabaciones de call center segmentadas por VAD y almacenarlas para análisis posterior.
- Analítica de calidad y cumplimiento en call centers: al transcribir las llamadas se pueden calcular tiempos de habla, detectar palabras clave o alimentar sistemas de evaluación automática de agentes, con la ventaja de que la salida en mayúsculas y sin puntuación simplifica el procesamiento posterior.
- Enrutamiento y clasificación de llamadas: la transcripción alimenta clasificadores de intención o motivos de contacto; el modelo maneja abreviaturas frecuentes del dominio (`CSKH`, `CTY`, `TNHH`), lo que reduce errores en entidades de negocio.
- Despliegue en CPU sin GPU: al estar exportado a ONNX FP32/INT8 y ejecutarse con sherpa-onnx `OfflineRecognizer`, se puede integrar en servidores modestos o incluso en el borde, reduciendo costes frente a servicios STT comerciales.
- Búsqueda y archivado de conversaciones: transcripciones de llamadas indexables para búsqueda textual posterior; el contexto de segmentos de hasta 15 s encaja con la segmentación típica de llamadas.
- Prototipado de asistentes de voz telefónicos: como bloque ASR en pipelines de IVR o agentes de voz, combinado con un LLM posterior que añada puntuación y razonamiento, aprovechando la salida limpia y en mayúsculas del modelo.
- Evaluación comparativa de ASR vietnamita: el autor publica métricas frente a TinyASR en `Vi_Tele_test`, lo que permite usarlo como referencia en estudios de ASR telefónico en vietnamita.

## Benchmarks y rendimiento

El autor publica CER (tasa de error de carácter, sin espacios, agregada) sobre conjuntos separados por llamada (ninguna llamada aparece a la vez en entrenamiento y test):

| Conjunto | Decodificación | CER |
|---|---|---|
| Test – 1.711 frases, 64 llamadas | PyTorch, beam 4 | 8,79 % |
| Test – modelo base sin ajuste | PyTorch, greedy | 18,59 % |
| Dev – 543 frases | PyTorch, greedy | 5,28 % |
| Test, muestra de 400 frases | ONNX INT8, beam 4 / 8 / 16 | 9,34 % / 9,16 % / 9,13 % |
| `Vi_Tele_test`, parte `test` – 36 frases largas | ONNX INT8, beam 8 | 12,20 % |

Comparación con TinyASR (paquete vietnamita, sin ajuste) sobre todo `Thienpkae/Vi_Tele_test` (240 frases, ~56 min; 4 sin transcripción):

| Parte | Frases | v8 ONNX INT8 (CER/WER) | v8 ONNX FP32 (CER/WER) | TinyASR frase completa | TinyASR streaming |
|---|---|---|---|---|---|
| `test` | 36 | 12,20 / 15,30 | 12,08 / 15,17 | 8,70 / 11,61 | 8,75 / 11,52 |
| `validation` | 36 | 6,52 / 7,91 | 6,61 / 7,96 | 5,54 / 6,76 | 5,32 / 6,41 |
| `train` | 168 | 7,81 / 10,86 | 7,55 / 10,55 | 5,89 / 8,38 | 5,88 / 8,38 |
| Agregado | 240 | 8,35 / 11,17 | 8,16 / 10,94 | 6,30 / 8,68 | 6,27 / 8,61 |

Tras eliminar la palabra "phẩy" de transcripciones y resultados, el agregado queda en v8 INT8 6,09 / 9,31, v8 FP32 5,91 / 9,09, TinyASR frase completa 3,97 / 6,76 y TinyASR streaming 3,94 / 6,69. En este conjunto, TinyASR obtiene menor tasa de error que v8, si bien el propio autor advierte que `Vi_Tele_test` no es audio de call center (es principalmente lectura tipo noticias). Las etiquetas de test y dev son automáticas, por lo que los CER absolutos están afectados por ruido de etiqueta y son más fiables como comparación relativa (por ejemplo, frente al modelo base, 8,79 % frente a 18,59 %).

## Requisitos de hardware

- VRAM estimada: el modelo está pensado para CPU; con ~151 M de parámetros, en FP32 ocupa unos 0,6 GB de pesos y en INT8 aproximadamente la mitad (el repo completo pesa 0,8 GB incluyendo ambas variantes y ficheros auxiliares).
- GPU recomendadas: no son necesarias; el paquete está orientado a sherpa-onnx en CPU. En GPU podría ejecutarse con ONNX Runtime, pero no hay datos publicados de rendimiento en GPU.
- Cabe en cualquier equipo consumer, incluso sin GPU dedicada: el despliegue típico es CPU con ONNX Runtime.
- Opciones de despliegue: sherpa-onnx (`OfflineRecognizer`) con los ficheros ONNX FP32 o INT8; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo ASR de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modo | Rendimiento (Vi_Tele_test, CER/WER agregado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `baryvn/zipformer-k2-vi-cskh-v8` | ~151 M | No streaming, segmentos ≤15 s | 8,35 / 11,17 (INT8); 8,16 / 10,94 (FP32) | Apache 2.0 | Hugging Face, ONNX + sherpa-onnx |
| TinyASR (paquete vi) | no disponible | Frase completa y streaming | 6,30 / 8,68 (frase completa); 6,27 / 8,61 (streaming) | no disponible | Hugging Face / WebAssembly (`dkaraush/tinyasr`) |
| `zzasdf/icefall-asr-gigaspeech2-vi-zipformer` (modelo base) | ~151 M (misma familia) | No streaming | 18,59 % CER en test interno del autor (greedy) | no disponible | Hugging Face |

El modelo base es claramente inferior en el dominio de call center (18,59 % frente a 8,79 % con beam 4), lo que justifica el ajuste fino. Frente a TinyASR, el modelo v8 pierde en el conjunto `Vi_Tele_test`, pero este conjunto no representa audio telefónico real de call center; el autor recomienda medir en datos propios antes de elegir.

## Limitaciones y advertencias

- Afinado para un dominio estrecho (call center, telefonía 8 kHz): en voz limpia, locución de noticias o acentos poco representados puede rendir peor que el modelo base.
- Las etiquetas de entrenamiento, test y dev son automáticas (servicio STT comercial y pseudo-etiquetado por consenso de versiones previas); los CER publicados reflejan ruido de etiqueta y no son una garantía de precisión en datos nuevos.
- En `Vi_Tele_test`, TinyASR supera a este modelo; conviene validar en el corpus propio antes de adoptarlo.
- La salida es en mayúsculas, sin puntuación y con números en palabras; requiere postprocesado (`expand_text()`) si se necesitan abreviaturas desarrolladas y un modelo posterior si se requiere puntuación o capitalización.
- No incluye modelo de lenguaje; el autor observó que un RNNLM empeora la precisión en datos de call center.
- Audio mono con solapamiento de hablantes en los datos de entrenamiento; no hay diarización ni separación de hablantes.
- Los datos de llamadas son internos y no se publican, lo que impide reproducir el entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero deben respetarse las condiciones de la licencia y las obligaciones de atribución.
- Riesgo de alucinación propio de ASR: en segmentos ruidosos o con habla solapada puede generar texto incorrecto; no hay mecanismo de confianza publicado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; soporte comunitario limitado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/baryvn/zipformer-k2-vi-cskh-v8
- Modelo base: https://huggingface.co/zzasdf/icefall-asr-gigaspeech2-vi-zipformer
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall: https://github.com/k2-fsa/icefall
- TinyASR (referencia comparativa): https://huggingface.co/TelegramMessenger/TinyASR
- Implementación TinyASR WebAssembly: https://github.com/dkaraush/tinyasr
- Conjunto de evaluación Vi_Tele_test: https://huggingface.co/datasets/Thienpkae/Vi_Tele_test

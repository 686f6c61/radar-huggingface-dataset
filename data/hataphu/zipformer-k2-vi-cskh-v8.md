# hataphu/zipformer-k2-vi-cskh-v8

## Resumen

`hataphu/zipformer-k2-vi-cskh-v8` es un modelo de reconocimiento automático del habla (ASR) en vietnamita basado en Zipformer2 Transducer, desarrollado por el usuario hataphu y fine-tuneado con la herramienta icefall/k2 a partir de `zzasdf/icefall-asr-gigaspeech2-vi-zipformer`. Está especializado en audio de telefonía y centros de atención al cliente (CSKH, chăm sóc khách hàng), es decir, grabaciones a 8 kHz con ruido, solapamiento de hablantes y conversación natural, un dominio donde los modelos ASR genéricos pierden precisión.

El modelo tiene aproximadamente 151 millones de parámetros (encoder de unos 148,6M, decoder de 1,3M y joiner de 1,0M), opera en modo no streaming sobre segmentos cortados mediante VAD y se distribuye en formato ONNX (FP32 e INT8) para ejecutarse en CPU con sherpa-onnx mediante `OfflineRecognizer`, sin necesidad de GPU. Su relevancia práctica reside en que ofrece una alternativa ligera y desplegable en local para transcripción de llamadas en vietnamita con licencia Apache 2.0, aunque con una serie de advertencias importantes: las etiquetas de entrenamiento y evaluación son automáticas (no humanas) y el modelo está sobreajustado a un dominio muy estrecho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 Transducer (configuración "large" de icefall), no streaming |
| Parametros totales | ~151 millones (encoder ~148,6M, decoder ~1,3M, joiner ~1,0M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica como ventana de tokens; se procesan segmentos cortados por VAD de hasta 15 segundos |
| Tipos de cuantizacion | FP32 e INT8 (ambos exportados a ONNX) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (FP32 e INT8) para sherpa-onnx; pesos originales de icefall en PyTorch |
| Vocabulario | BPE de 2000 tokens; salida en mayúsculas, sin puntuación ni dígitos (números escritos en palabras) |
| Entrada de audio | 16 kHz mono, fbank de 80 dimensiones calculadas por sherpa-onnx; remuestreo automático para audio de 8 kHz |
| Modelo de lenguaje externo | No incluido (el RNNLM empeoraba la precisión en el dominio de call center) |
| Tamano del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer2 Transducer (encoder-decoder-joiner) implementada en icefall/k2. El encoder Zipformer2 combina capas downsampled con atención lineal y convoluciones, lo que reduce el coste computacional frente a un transformer estándar; el decoder y el joiner son ligeros. El modelo es no streaming: cada segmento de audio, previamente delimitado con VAD, se transcribe de una vez.

El ajuste fino se realizó en varias rondas usando icefall/k2 sobre el checkpoint `epoch-32-avg-10` del modelo base `zzasdf/icefall-asr-gigaspeech2-vi-zipformer`. Los datos de entrenamiento son principalmente grabaciones de llamadas reales de atención al cliente, segmentadas en frases de hasta 15 segundos, complementadas con una pequeña parte de datos públicos de habla vietnamita. La versión v8 usó aproximadamente 127,5 horas tras aumentación de velocidad (factores ×0,9, ×1,0 y ×1,1), equivalentes a unas 42 horas de audio original. Es fundamental señalar que las etiquetas del dominio de llamadas son automáticas: una parte proviene de un servicio STT comercial y unas 22 horas son etiquetas pseudoetiquetadas (solo se conservaron segmentos donde dos versiones anteriores del modelo coincidían). Los datos de llamadas son internos y no se publican.

## Capacidades

- Transcripción de voz a texto en vietnamita, orientada a audio telefónico de 8 kHz con ruido y solapamiento de hablantes.
- Reconocimiento de segmentos completos (no streaming) con beam search configurable (beam 4, 8, 16).
- Salida en mayúsculas, sin puntuación y con los números escritos en palabras (por ejemplo, "MỘT TRĂM HAI MƯƠI").
- Expansión de abreviaturas mediante la función `expand_text()` de `postprocess_abbrev.py` (por ejemplo, `CTY`, `CSKH`, `TNHH`).
- Remuestreo automático de audio de 8 kHz a 16 kHz al invocar `accept_waveform(sr, audio)` con la frecuencia real del archivo.
- Sin soporte de tool calling, agentes, visión, audio generativo ni capacidades multimodales adicionales.
- No incluye modelo de lenguaje externo integrado.

## Casos de uso

- Transcripción de llamadas de call center: el modelo está fine-tuneado específicamente para audio telefónico de 8 kHz con ruido, y su salida en mayúsculas sin puntuación es adecuada para indexación y búsqueda sobre registros de llamadas.
- Análisis de calidad de atención al cliente: al transcribir conversaciones y expandir abreviaturas con `expand_text()`, se pueden generar informes de cumplimiento y detectar guiones repetidos en lotes de llamadas.
- Despliegue en CPU sin GPU: gracias al formato ONNX INT8 y sherpa-onnx, se puede ejecutar en servidores sin acelerador o incluso en dispositivos embebidos, reduciendo costes frente a modelos basados en GPU.
- Pipelines de transcripción offline por lotes: es compatible con `OfflineRecognizer` y beam search, por lo que encaja en procesos nocturnos de transcripción masiva de grabaciones archivadas.
- Sistemas de búsqueda sobre conversaciones: las transcripciones en mayúsculas sin puntuación permiten normalizar y la expansión de abreviaturas mejora la recuperación en consultas de usuarios.
- Prototipado de ASR en vietnamita para dominios telefónicos: su licencia Apache 2.0 y su tamaño (0,8 GB de repositorio) lo hacen adecuado para experimentos internos; se recomienda medir CER sobre datos propios antes de producción.
- Integración con VAD en pipelines de transcripción en tiempo casi real: como el modelo es no streaming, se utiliza VAD para segmentar llamadas y transcribir cada frase de hasta 15 segundos.

## Benchmarks y rendimiento

Los datos publicados por el autor, medidos en CER sobre cadenas sin espacios y agregadas por conjunto, son los siguientes:

| Conjunto | Decodificacion | CER |
|---|---|---|
| Test – 1.711 frases, 64 llamadas (divididas por llamada) | PyTorch, beam 4 | 8,79% |
| Test – modelo base sin fine-tune | PyTorch, greedy | 18,59% |
| Dev – 543 frases | PyTorch, greedy | 5,28% |
| Test, muestra de 400 frases | ONNX INT8, beam 4 / 8 / 16 | 9,34% / 9,16% / 9,13% |
| Vi_Tele_test, parte `test` – 36 frases largas | ONNX INT8, beam 8 | 12,20% |

Comparativa con TinyASR (paquete vietnamita, sin fine-tune) sobre todo `Thienpkae/Vi_Tele_test` (240 frases, ~56 minutos):

| Parte | Frases | v8 ONNX INT8 (CER/WER %) | v8 ONNX FP32 (CER/WER %) | TinyASR completa | TinyASR streaming |
|---|---|---|---|---|---|
| `test` | 36 | 12,20 / 15,30 | 12,08 / 15,17 | 8,70 / 11,61 | 8,75 / 11,52 |
| `validation` | 36 | 6,52 / 7,91 | 6,61 / 7,96 | 5,54 / 6,76 | 5,32 / 6,41 |
| `train` | 168 | 7,81 / 10,86 | 7,55 / 10,55 | 5,89 / 8,38 | 5,88 / 8,38 |
| Agregado | 240 | 8,35 / 11,17 | 8,16 / 10,94 | 6,30 / 8,68 | 6,27 / 8,61 |

El propio autor advierte que en este conjunto TinyASR tiene un error menor que la versión v8. Si se elimina la palabra "phẩy" del transcript y de la salida, los valores agregados son: v8 INT8 6,09 / 9,31; v8 FP32 5,91 / 9,09; TinyASR completa 3,97 / 6,76; TinyASR streaming 3,94 / 6,69.

## Requisitos de hardware

- Inferencia en CPU: el modelo se distribuye en ONNX (FP32 e INT8) para sherpa-onnx y no requiere GPU. El tamaño de checkpoint es de ~151M parámetros, lo que sitúa la memoria de trabajo en el orden de cientos de megabytes en FP32 y bastante menos en INT8.
- VRAM estimada en GPU: no se han publicado cifras; con ~151M parámetros y cuantización INT8, el modelo cabe cómodamente en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque el flujo previsto por el autor es CPU.
- Opciones de despliegue: sherpa-onnx `OfflineRecognizer` (soporte nativo), con los modelos ONNX exportados por icefall; no se documentan despliegues específicos con vLLM, Ollama o TGI, que están orientados a modelos de lenguaje.
- Latencia y throughput: no publicados. El coste computacional de un encoder Zipformer2 de este tamaño es reducido en CPU moderna, pero el autor no aporta mediciones de latencia ni de factor de tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / modo | Resultado en Vi_Tele_test (CER agregado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `hataphu/zipformer-k2-vi-cskh-v8` | ~151M | No streaming, segmentos VAD ≤15 s | 8,35% (INT8, beam 8) | Apache 2.0 | Hugging Face, ONNX |
| `zzasdf/icefall-asr-gigaspeech2-vi-zipformer` (modelo base) | ~151M (misma familia) | No streaming | 18,59% en el test del autor (greedy, modelo sin fine-tune) | No disponible | Hugging Face |
| TinyASR – paquete vietnamita (TelegramMessenger/TinyASR) | No disponible | Streaming/completa, WebAssembly | 6,30% completa / 6,27% streaming en Vi_Tele_test | No disponible | Hugging Face y GitHub (dkaraush/tinyasr) |

## Limitaciones y advertencias

- El modelo está fine-tuneado para un dominio muy estrecho (call center, telefonía de 8 kHz). En voz limpia, locución de noticias o dialectos poco representados puede rendir peor que el modelo base.
- Las etiquetas del entrenamiento y de los conjuntos de test y dev son automáticas, no transcritas por humanos; el CER absoluto está afectado por el ruido de etiquetas y solo es fiable como comparación relativa.
- En la comparativa publicada, TinyASR obtiene menor CER que este modelo en Vi_Tele_test, un conjunto que el propio autor señala que no representa telefonía de call center.
- La salida es siempre en mayúsculas, sin puntuación y con números escritos en palabras; las abreviaturas deben expandirse con `expand_text()` para una lectura correcta.
- No incluye modelo de lenguaje externo; en este dominio el autor comprobó que un RNNLM reduce la precisión.
- No es streaming: requiere segmentación previa con VAD para procesar audio en fragmentos de hasta 15 segundos.
- Riesgo de alucinación y errores de transcripción en grabaciones con solapamiento de hablantes, como se refleja en los conjuntos evaluados.
- Aunque la licencia es Apache 2.0, los datos de audio de call center empleados en el entrenamiento son internos y no se publican; el modelo debe evaluarse sobre datos propios antes de usarse en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de redactar esta ficha: no hay evidencia pública de adopción ni de estabilidad en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hataphu/zipformer-k2-vi-cskh-v8
- Modelo base: https://huggingface.co/zzasdf/icefall-asr-gigaspeech2-vi-zipformer
- Sherpa-ONNX: https://github.com/k2-fsa/sherpa-onnx
- Icefall: https://github.com/k2-fsa/icefall
- Dataset Vi_Tele_test: https://huggingface.co/datasets/Thienpkae/Vi_Tele_test
- TinyASR (modelo): https://huggingface.co/TelegramMessenger/TinyASR
- TinyASR (repositorio): https://github.com/dkaraush/tinyasr

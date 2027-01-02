# hataphu/zipformer-k2-vi-cskh-v8

## Resumen
El modelo hataphu/zipformer-k2-vi-cskh-v8 es un sistema de reconocimiento automático del habla (ASR) en vietnamita basado en una arquitectura Zipformer2 Transducer, desarrollado por el usuario hataphu y publicado en Hugging Face. Está específicamente ajustado (fine-tuned) para transcripción de llamadas de centro de atención al cliente (CSKH) con audio telefónico de 8 kHz, conversaciones naturales y ruido de fondo. Se distribuye en formato ONNX (FP32 e INT8) para su ejecución con sherpa-onnx en CPU sin necesidad de GPU.

El modelo parte del checkpoint zzasdf/icefall-asr-gigaspeech2-vi-zipformer y se ha entrenado con k2/icefall sobre aproximadamente 127,5 horas de datos tras aplicar aumento de velocidad (×0,9, ×1,0, ×1,1), equivalentes a unas 42 horas de audio original. Con unos 151 millones de parámetros y un vocabulario BPE de 2000, el modelo es no-streaming: procesa cada segmento tras aplicar VAD. Su relevancia radica en queReduce el CER en llamadas reales de soporte unas tres veces respecto a TinyASR (8,50% frente a 23,52–25,18%), aunque en voz leída y dialectos públicos otros modelos generalistas mantienen una ligera ventaja.

La salida es texto en mayúsculas, sin puntuación ni cifras (los números se deletrean), lo que permite un postprocesado determinista con scripts incluidos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer2 Transducer (encoder, decoder, joiner), no-streaming |
| Parámetros totales | ~151 millones (encoder ~148,6M, decoder ~1,3M, joiner ~1,0M) |
| Parámetros activos | No es MoE |
| Longitud de contexto | No disponible (procesa segmentos; entrenamiento con frases ≤15 s) |
| Tipos de cuantización | FP32 e INT8 (ONNX) |
| Idiomas soportados | Vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (sherpa-onnx); repo de 0,8 GB |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura Zipformer2 Transducer con configuración "large" de icefall, evaluada como no-streaming: el sistema procesa fragmentos completos delimitados previamente mediante detección de actividad de voz (VAD). El encoder concentra el grueso de los parámetros (~148,6M) y el joiner/decoder son compactos (~1,3M y ~1,0M respectivamente). La entrada esperada es audio mono a 16 kHz con fbank de 80 dimensiones, que sherpa-onnx calcula internamente remuestreando automáticamente llamadas telefónicas de 8 kHz cuando se proporciona la tasa correcta en `accept_waveform(sr, audio)`.

El entrenamiento parte del checkpoint zzasdf/icefall-asr-gigaspeech2-vi-zipformer (epoch-32-avg-10) y se ha realizado con icefall/k2 en varias rondas. Los datos proceden principalmente de grabaciones de llamadas reales de centros de atención al cliente, segmentadas en frases de hasta 15 segundos, más una pequeña porción de voz vietnamita pública. Las etiquetas de las llamadas son automáticas: una parte generada por un servicio STT comercial y unas 22 horas mediante etiquetas falsas que conservaban solo tramos donde dos versiones previas del propio modelo coincidían. Los datos de llamadas son internos y no se publican. El modelo no incluye modelo de lenguaje; según el autor, añadir un RNNLM empeora la precisión en el dominio de las llamadas.

## Capacidades
- Reconocimiento automático del habla en vietnamita para voz telefónica de 8 kHz y conversaciones naturales con ruido.
- Transcripción por segmentos tras VAD (no-streaming): apto para llamadas particionadas.
- Soporte de cuantización INT8 para despliegue en CPU; FP32 como alternativa de mayor precisión.
- Salida en mayúsculas sin puntuación ni cifras; los números se escriben como texto.
- Incluye utilidades de postprocesado (`postprocess_abbrev.py`, `expand_text()`) para expandir abreviaturas frecuentes como `CTY`, `CSKH`, `KW`, `TNHH`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (audio, visión) más allá del ASR.
- No dispone de modo "thinking".

## Casos de uso
- Transcripción de llamadas de atención al cliente: el modelo procesa grabaciones de 8 kHz en segmentos de hasta 15 s tras VAD, con CER ~8,5% en llamadas reales, ideal para generar transcripciones masivas sin GPU.
- Analítica de contact center: alimentar un pipeline de búsqueda y categorización de reclamaciones usando los ficheros ONNX INT8 sobre CPU, reduciendo costes de infraestructura.
- Sistemas de escritorio o embebidos: la versión INT8 se ejecuta con sherpa-onnx en CPU y permite integraciones en local sin dependencias de nube.
- Enrutamiento inteligente de llamadas: la transcripción rápida por segmento puede alimentar reglas o clasificadores de intención en tiempo casi real.
- Auditoría de calidad y cumplimiento: transcripción automática de llamadas para supervisiones y revisiones de calidad con marcas de tiempo por segmento.
- Investigación en ASR vietnamita: base de partida para explorar fine-tuning sobre nuevos dominios telefónicos con k2/icefall.
- Procesado de voz ofimática cuando se requiera texto normalizado: el postprocesado `expand_text()` convierte abreviaturas y expande cifras para presentaciones legibles.

## Benchmarks y rendimiento
Los resultados publicados en la model card son de CER (caracteres sin espacios, agregados y sensibles a mayúsculas/puntuación ignoradas) sobre conjuntos de desarrollo y test con llamadas separadas por partición de llamadas.

| Conjunto / modo | CER |
|---|---|
| Test (1.711 frases, 64 llamadas) – PyTorch, beam 4 | 8,79% |
| Test – modelo base sin fine-tuning, greedy | 18,59% |
| Dev (543 frases) – PyTorch, greedy | 5,28% |
| Test (primeras 400 frases) – ONNX INT8, beam 4 / 8 / 16 | 9,34% / 9,16% / 9,13% |
| Test (400 frases equidistantes) – ONNX INT8, beam 8, con `expand_text()` | 8,50% |

Comparativa frente a TinyASR (CER / WER en %, sin distinción de mayúsculas y sin puntuación):

| Conjunto | Frases | v8 (ONNX INT8) | TinyASR (full) | TinyASR (streaming) | Mejor |
|---|---|---|---|---|---|
| Llamadas reales de call-center (internas) | 400 | **8,50 / 10,65** | 25,18 / 28,09 | 23,52 / 26,57 | v8 |
| Vi_Tele_test – voz leída | 240 | 8,35 / 11,17 | 6,30 / 8,68 | **6,27 / 8,61** | TinyASR |
| ViMD test – 63 provincias | 2.026 | 7,09 / 9,66 | 6,51 / 8,42 | **6,46 / no disponible** | TinyASR |

Nota: las etiquetas de test y dev son automáticas, no humanas, por lo que los valores absolutos están condicionados por el ruido de etiqueta y resultan más fiables para comparativas relativas.

## Requisitos de hardware
- VRAM estimada: el modelo es INT8 y ~151M parámetros, apto para CPU; con FP32 el peso ronda 600 MB y la memoria de trabajo puede mantenerse por debajo de 1–2 GB.
- GPU recomendadas: no requiere GPU; funciona en cualquier CPU moderna. En caso de usar GPU, cualquier tarjeta con ≥2 GB de VRAM (GTX 1650, RTX 3060, A100, H100) es suficiente.
- Cabe en GPU de consumo sin problema (incluidas RTX 4090, RTX 3050 y equipos con gráfica integrada).
- Opciones de despliegue: sherpa-onnx `OfflineRecognizer` (principal), además de los ficheros ONNX exportados; no se documentan despliegues con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada. El repo pesa 0,8 GB y el uso principal es CPU, lo que orienta hacia baja latencia en entornos sin GPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / modo | CER en llamadas | CER en voz leída | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zipformer-k2-vi-cskh-v8 | ~151M | No-streaming, segmentos VAD | **8,50%** | 8,35% | Apache-2.0 | Hugging Face (ONNX + script) |
| TinyASR (vi, original) | No disponible | Streaming | 23,52–25,18% | **6,27–6,30%** | No disponible | Hugging Face (TelegramMessenger/TinyASR) |
| zzasdf/icefall-asr-gigaspeech2-vi-zipformer (base) | No disponible | No-streaming | 18,59% (test interno) | No disponible | No disponible | Hugging Face |

## Limitaciones y advertencias
- Mirada estrecha: rendimiento óptimo solo en llamadas telefónicas de 8 kHz; en voz leída, noticias o dialectos poco representados es peor que modelos generalistas (0,4–2,2 puntos CER por debajo de TinyASR).
- Salida sin puntuación, en mayúsculas y con números en palabras; requiere postprocesado para aplicaciones que necesiten texto normalizado.
- Riesgo de alucinación y errores en etiquetas automáticas: el entrenamiento y la evaluación usan etiquetas generadas automáticamente, por lo que la precisión absoluta no está garantizada en datos propios.
- Sesgos derivados de los datos: procede de un dominio concreto (atención al cliente) y puede degradarse en otros sectores o acentos.
- Licencia Apache-2.0: permite uso comercial, pero el autor declara que los datos de llamadas son internos y no se publican; verificar compliance si se redistribuye.
- No incluye modelo de lenguaje; en dominios telefónicos funciona mejor sin RNNLM, pero en otros dominios podría beneficiarse de uno.
- Compatibilidad: la versión ONNX INT8 introduce una pequeña pérdida (CER 8,50–9,34% según configuración) frente a PyTorch en FP32.
- No es streaming: requiere segmentación con VAD previa.

## Enlaces
- Hugging Face: https://huggingface.co/hataphu/zipformer-k2-vi-cskh-v8
- Modelo base: https://huggingface.co/zzasdf/icefall-asr-gigaspeech2-vi-zipformer
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- icefall: https://github.com/k2-fsa/icefall
- TinyASR (referencia comparativa): https://huggingface.co/TelegramMessenger/TinyASR
- Dataset Vi_Tele_test: https://huggingface.co/datasets/Thienpkae/Vi_Tele_test
- Dataset ViMD: https://huggingface.co/datasets/nguyendv02/ViMD_Dataset

# Amit-I/tinyasr-coreml

## Resumen

TinyASR Core ML es una conversión no oficial a Core ML del modelo de reconocimiento automático del habla TelegramMessenger/TinyASR, publicada por el usuario Amit-I para su uso con la librería FluidAudio. Resuelve el problema de ejecutar ASR de alta eficiencia en dispositivos Apple (macOS/iOS) aprovechando Neural Engine y GPU sin necesidad de conversiones manuales desde PyTorch.

El paquete contiene un encoder en dos variantes combinables (fp16 para Neural Engine e INT4 para GPU) y un decodificador y joint INT8 para CPU, todos ellas con pesos ya cuantizados procedentes del checkpoint publicado. El modelo base es un transductor TDT con ventana fija de 15,1 s (1511 tramas Kaldi fbank a 16 kHz), salida a 25 Hz, beam de 4 y un índice de idioma integrado para hindi, maratí y urdu, con variantes de escritura Devanagari o palabras inglesas en alfabeto latino.

Es relevante porque demuestra una vía práctica para ASR on-device multilingüe (hindi, maratí y urdu) con tamaños reducidos: el encoder fp16 ocupa 116 MB y la variante INT4 solo 34 MB, lo que permite despliegue local en Apple Silicon sin infraestructura de servidores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transductor TDT (transducer) con encoder, decoder y joint; variant Core ML |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | Ventana fija de 15,1 s de audio (1511 tramas Kaldi fbank a 16 kHz) |
| Tipos de cuantizacion | fp16 (encoder en Neural Engine), INT4 (encoder en GPU), INT8 (decoder y joint en CPU) |
| Idiomas soportados | Hindi (hi, hi-Deva), maratí (mr, mr-Deva), urdu (ur) |
| Licencia | Apache-2.0 |
| Formato de pesos | Core ML (.mlmodelc), SentencePiece (vocab.json) |

## Arquitectura y entrenamiento

El modelo deriva de TelegramMessenger/TinyASR y mantiene su arquitectura de transductor TDT (Transducer con duraciones 0 a 4). El encoder recibe 1511 tramas fbank generadas a partir de audio de 16 kHz (15,1 s), una máscara y un índice de idioma, y produce salida a 25 Hz; el decoder y el joint operan con un batch de 4 para beam search. La conversión fija la ventana de entrada a 15,1 s, por lo que no admite audio variable sin troceado previo. El índice de idioma contempla cinco modos: 0 `hi`, 1 `hi-Deva`, 2 `mr`, 3 `mr-Deva` y 4 `ur`.

Según la model card del autor, los pesos del decoder y del joint son los códigos y escalas INT8 publicados sin modificar, y el encoder INT4 usa los códigos y escalas publicados sin modificar; el encoder fp16 se deriva del checkpoint en coma flotante publicado. El entrenamiento original (a cargo de los autores de TinyASR) se realizó principalmente sobre YODAS v3 (licencia CC BY 3.0). No se detallan en la información disponible la composición completa del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla en hindi, maratí y urdu.
- Soporte de dos convenciones ortográficas por idioma en hindi y maratí: escritura Devanagari completa (`hi-Deva`, `mr-Deva`) o palabras inglesas en alfabeto latino (`hi`, `mr`); urdu emplea su propia escritura.
- Decodificación con beam search (beam de 4) sobre transductor TDT con duraciones discreta 0-4.
- Ejecución en Apple Neural Engine (encoder fp16), GPU (encoder INT4) o CPU (decoder y joint), con encoders intercambiables.
- Integración pensada para FluidAudio, que expone el benchmark `tinyasr-benchmark` y la gestión del paquete por idiomas.
- No se documentan capacidades de tool calling, agentes, traducción, resumen ni otras tareas distintas del ASR.

## Casos de uso

- Dictado y transcripción en aplicaciones iOS y macOS: el encoder fp16 se ejecuta en Neural Engine y el decoder y el joint en CPU, permitiendo transcripción local en hindi, maratí o urdu sin enviar audio a servidores.
- Subtitulado o transcripción de reuniones con troceado de 15,1 s: el modelo procesa cada segmento de 15,1 s con salida a 25 Hz y beam 4, lo que resulta adecuado para flujos por segmentos.
- Aplicaciones de accesibilidad y asistencia por voz con inferencia on-device: al no requerir conexión, se garantiza privacidad del audio en hablantes de hindi, maratí y urdu.
- Procesamiento por lotes de audios cortos en Mac: con FluidAudio y el benchmark incluido, se pueden transcribir conjuntos de grabaciones para evaluación o análisis con errores medidos (WER/CER).
- Integración en pipelines de transcripción de devengo en infraestructura Apple: el encoder INT4 (34 MB) cabe en GPU y permite mayor densidad de instancias paralelas que la variante fp16.
- Sistemas de reconocimiento de voz para aplicaciones de servicios financieros o administrativos en India: la variante `hi`/`mr` con palabras inglesas en latín facilita salidas mixtas hindi-inglés habituales en estos contextos.

## Benchmarks y rendimiento

Resultados publicados en la model card del autor sobre los conjuntos de test completos de FLEURS, beam 4, WER / CER en porcentaje, puntuados con `tinyasr-benchmark` de FluidAudio. La referencia es el runtime propio de TinyASR con las mismas grabaciones y beam.

| Modo de idioma | Grabaciones | fp16, Neural Engine | INT4, GPU | Runtime de TinyASR |
|---|---|---|---|---|
| Hindi, Devanagari (`hi-Deva`) | 418 | 11,79 / 7,41 | 11,84 / 7,43 | 11,73 / 7,34 |
| Hindi, palabras inglesas en latín (`hi`) | 418 | 13,39 / 13,11 | 13,37 / 13,10 | 13,14 / 12,71 |
| Maratí, Devanagari (`mr-Deva`) | 1015 | 20,60 / 9,87 | 20,61 / 9,85 | 20,40 / 9,62 |
| Maratí, palabras inglesas en latín (`mr`) | 1015 | 22,25 / 15,45 | 22,29 / 15,52 | 21,91 / 15,06 |
| Urdu (`ur`) | 299 | 15,82 / 6,66 | 15,79 / 6,67 | 15,79 / 6,64 |

No se han publicado en la información disponible resultados de benchmarks adicionales (por ejemplo, MMLU, HumanEval o GSM8K), que no corresponden a un modelo de ASR.

## Requisitos de hardware

- Tamaño del repo: 0,2 GB en total. Encoder fp16: 116 MB; encoder INT4: 34 MB; decoder y joint INT8: 4,6 MB; vocabulario: 0,1 MB.
- Se ejecuta en Apple Silicon con Neural Engine (encoder fp16, macOS 14 / iOS 17 como mínimo) y GPU (encoder INT4, macOS 15 / iOS 18 como mínimo). El decoder y el joint corren en CPU (macOS 14 / iOS 17).
- No cabe en GPUs NVIDIA o AMD ni en hardware x86 convencional: es un paquete Core ML exclusivo de Apple.
- Opciones de despliegue: FluidAudio sobre Core ML en macOS/iOS. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje de texto.
- Latencia y throughput no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone en la información proporcionada de resultados comparativos con otros modelos de ASR de tamaño o tarea equivalente. Como referencia directa, el runtime original TinyASR (no Core ML) obtiene WER/CER prácticamente idénticos a esta conversión (diferencias inferiores a 0,5 puntos porcentuales en todas las filas), según la tabla de benchmarks.

| Modelo | Idiomas | Ventana | Formato | Licencia |
|---|---|---|---|---|
| TinyASR Core ML (este modelo) | hi, mr, ur | 15,1 s fija | Core ML | Apache-2.0 |
| TelegramMessenger/TinyASR | hi, mr, ur | no disponible | no disponible | Apache-2.0 |
| Otros modelos de ASR de similares características | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Conversión no oficial: no está afiliada ni respaldada por Telegram, según indica la propia model card.
- Ventana fija de 15,1 s: los audios de mayor duración deben trocearse, lo que puede degradar la precisión en fronteras de segmento.
- Solo tres idiomas (hindi, maratí y urdu); los resultados en maratí son notablemente peores (WER del 20 % al 22 %) que en hindi o urdu (del 11,8 % al 15,8 %).
- Dependencia estricta de versiones de sistema operativo: Neural Engine requiere macOS 14 / iOS 17; la variante INT4 requiere macOS 15 / iOS 18.
- La variante con palabras inglesas en latín tiene un WER más alto (13-22 %) que la variante Devanagari (11-20 %), lo que hay que tener en cuenta al elegir el modo de idioma.
- Riesgo de errores de transcripción inherente a un modelo ASR pequeño; no hay información sobre sesgos específicos de género, acento o dominio.
- Licencia Apache-2.0 tanto en este paquete como en el modelo base; el dataset de entrenamiento original es YODAS v3 con licencia CC BY 3.0, por lo que las obligaciones de atribución deben respetarse.
- No se han publicado resultados de benchmarks adicionales ni estimaciones de latencia; no conviene asumir rendimiento en tiempo real sin medirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Amit-I/tinyasr-coreml
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- FluidAudio: https://github.com/FluidInference/FluidAudio
- Issue de FluidAudio #49: https://github.com/FluidInference/FluidAudio/issues/49
- Dataset YODAS v3: https://huggingface.co/datasets/espnet/yodas3

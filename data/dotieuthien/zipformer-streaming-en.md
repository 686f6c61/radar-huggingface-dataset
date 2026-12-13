# dotieuthien/zipformer-streaming-en

## Resumen

Zipformer streaming en es un modelo de reconocimiento automático del habla (ASR) de tipo transducer, desarrollado por el equipo k2-fsa/icefall y reempaquetado por dotieuthien en formato safetensors. Se trata de una implementación causal del encoder Zipformer2 pensada específicamente para inferencia en streaming, lo que permite transcribir audio en tiempo real a medida que llega la señal, sin necesidad de esperar a tener la frase completa. El modelo tiene 65,6 millones de parámetros y está entrenado sobre LibriSpeech (960 horas de audio en inglés).

La relevancia de este checkpoint radica en su formato de distribución: los pesos originales del checkpoint de icefall se han convertido a safetensors con nombres de tensor preservados y un config.json que documenta la arquitectura, los parámetros de fbank y la configuración de streaming, además del sha256 del checkpoint original. Esto facilita su integración en pipelines modernos que evitan pickle y prefieren formatos seguros y auditables.

El modelo está pensado para inglés y produce 500 tokens BPE mediante un decoder stateless y un joiner RNN-T. Su ventana de streaming procesa bloques de 16 frames del encoder (320 ms) con 128 frames de contexto izquierdo, lo que lo hace adecuado para aplicaciones de transcripción en vivo con latencia controlada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 encoder causal, decoder stateless, joiner RNN-T (transducer) |
| Parametros totales | 65.597.914 (65,6 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128 frames de contexto izquierdo; chunks de 16 frames del encoder (320 ms) |
| Tipos de cuantizacion | no disponible (pesos en float32; el repo no documenta cuantizaciones) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (float32, 835 tensores), config.json, bpe.model (SentencePiece) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer2 en su variante causal, diseñada para ASR en streaming. El encoder Zipformer2 procesa características acústicas de 80 dimensiones Kaldi fbank a 16 kHz y genera representaciones que alimentan un decoder stateless y un joiner RNN-T. La naturaleza causal del encoder, junto con la configuración de chunks de 16 frames (320 ms) y 128 frames de contexto izquierdo, permite emitir transcripciones de forma incremental con una latencia acotada. La salida es un vocabulario de 500 tokens BPE definido mediante un modelo SentencePiece (bpe.model).

El entrenamiento se realizó sobre LibriSpeech (960 horas de audio en inglés) por el equipo k2-fsa/icefall. No se documenta en la información disponible el número exacto de tokens de entrenamiento, la composición detallada del dataset más allá de LibriSpeech, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en ASR). Los pesos distribuidos son idénticos a los del checkpoint original Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17, con la única diferencia de que se han omitido los tensores usados solo en entrenamiento (simple_am_proj, simple_lm_proj) y se ha registrado el sha256 del checkpoint original en config.json.

## Capacidades

- Reconocimiento automático del habla en inglés con salida de texto a partir de audio de 16 kHz.
- Inferencia en streaming: procesa audio por bloques de 320 ms con 128 frames de contexto izquierdo, apto para transcripción en vivo.
- Extracción de características integrada mediante fbank Kaldi de 80 dimensiones (no requiere un extractor externo distinto al especificado).
- Tokenización de salida con SentencePiece (500 tokens BPE).
- Modelo causal: no utiliza información futura, lo que habilita su uso en escenarios de baja latencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, visión, audio más allá del ASR, ni modo thinking.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- Transcripción en vivo de reuniones y videoconferencias: el modelo procesa bloques de 320 ms con contexto izquierdo de 128 frames, lo que permite generar subtítulos incrementales con latencia controlada durante la llamada.
- Subtitulado automático de retransmisiones: al ser causal y operar en streaming, puede alimentar un pipeline de subtítulos en directo para eventos, webinars o streams, sin esperar al cierre de la frase.
- Asistentes de voz y dictado: integrado en aplicaciones de escritorio o móvil, transcribe la voz del usuario en inglés a medida que habla, con un footprint de 65,6 M de parámetros que facilita el despliegue en entornos con recursos limitados.
- Anotación y transcripción por lotes de audio en inglés: aunque está optimizado para streaming, puede usarse para transcribir ficheros de LibriSpeech-like o grabaciones de reuniones, aprovechando su licencia Apache-2.0 para uso comercial.
- Análisis de llamadas de atención al cliente: transcripción de conversaciones en inglés para su posterior indexación, búsqueda y análisis de sentimiento, con la ventaja de que el modelo causal permite procesar el audio conforme llega en sistemas de telefonía.
- Componente de ASR en pipelines de investigación con icefall/k2: sirve como baseline reproducible para experimentos de streaming, comparación de arquitecturas transducer o ajuste fino sobre dominios específicos, gracias a que los pesos coinciden con el checkpoint original y el config documenta el sha256.
- Prototipado de interfaces de voz de baja latencia: su tamano reducido (0,3 GB de repo) y su naturaleza causal permiten desplegarlo en entornos edge o en CPUs para demos interactivas de reconocimiento en inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 65,6 M de parámetros en float32, los pesos ocupan aproximadamente 262 MB; con overhead de activaciones y buffers de streaming, el consumo cabe holgadamente en menos de 1 GB de memoria.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece margen de sobra. Para despliegues de alta concurrencia se pueden usar A100 o H100, aunque el modelo es pequeño para aprovecharlas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 2060 en adelante) e incluso en iGPU con memoria compartida suficiente.
- Opciones de despliegue: el modelo depende de la librería k2 y del ecosistema icefall; no se documenta soporte nativo en vLLM, llama.cpp, Ollama o TGI (herramientas orientadas a LLM). El despliegue típico se realiza con los scripts de icefall/k2 o mediante un wrapper propio que cargue model.safetensors y bpe.model.
- Latencia y throughput estimados: no disponibles en la información proporcionada; la latencia vendrá determinada por el tamano de chunk (320 ms) y el contexto izquierdo de 128 frames.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dotieuthien/zipformer-streaming-en | 65,6 M | Streaming causal, chunks de 320 ms, 128 frames de contexto izquierdo | en | Apache-2.0 | Hugging Face (k2/icefall) |
| Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17 | no disponible en la información | Streaming (checkpoint original) | en | Apache-2.0 | Hugging Face |
| Whisper (variantes small/base) | no disponible en la información | No streaming nativo (ventana completa) | Multilingüe | MIT / Apache-2.0 según variante | Hugging Face, OpenAI |
| wav2vec 2.0 / HuBERT base | no disponible en la información | No streaming nativo | en (mayoritariamente) | MIT / Apache-2.0 según checkpoint | Hugging Face, torchaudio |

La comparación cuantitativa de rendimiento (WER, latencia) no está disponible en la información proporcionada. Frente a Whisper, la diferencia clave es la naturaleza causal y de streaming del Zipformer, que permite transcripción incremental; frente a wav2vec 2.0/HuBERT, el Zipformer transducer ofrece decodificación integrada sin necesidad de un cabezal CTC externo.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible; al entrenarse solo con LibriSpeech (audiolibros en inglés), es probable que tenga peor rendimiento en acentos no estadounidenses, audio con ruido de fondo o dominios alejados del corpus.
- Riesgo de alucinación: en ASR, el equivalente son transcripciones incorrectas o inserciones de texto no presentes en el audio; no se documentan tasas de error ni análisis de este fenómeno.
- Limitaciones de contexto e idioma: solo inglés; el contexto izquierdo está limitado a 128 frames y los chunks a 16 frames, lo que puede penalizar en frases con dependencias largas o en audio con cambios bruscos de hablante.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene verificar la procedencia del checkpoint original y las condiciones de LibriSpeech para el entrenamiento subyacente.
- Caveat para producción: el modelo depende del ecosistema k2/icefall y no se documenta soporte en servidores de inferencia estándar para LLM; requiere infraestructura específica. Además, el repo tiene 0 descargas y 0 likes, por lo que no hay validación comunitaria del reempaquetado.
- El formato safetensors distribuido no incluye los tensores de entrenamiento (simple_am_proj, simple_lm_proj), por lo que no es directamente reentrenable sin recuperar el checkpoint original.
- No se documentan tasas de error (WER) ni comparativas de rendimiento en la información disponible, lo que impide evaluar su calidad frente a alternativas sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dotieuthien/zipformer-streaming-en
- Checkpoint original: https://huggingface.co/Zengwei/icefall-asr-librispeech-streaming-zipformer-2023-05-17
- Repositorio icefall (k2-fsa): https://github.com/k2-fsa/icefall
- Repositorio k2: https://github.com/k2-fsa/k2
- LibriSpeech: https://www.opensourceforSpeech.org/12/

# BuilderHelm/Parakeet-Realtime-EOU-120M-CoreML

## Resumen

Parakeet Realtime EOU 120M · Core ML es una conversion a Core ML del modelo NVIDIA Parakeet Realtime EOU 120M, un sistema de reconocimiento automatico del habla (ASR) en ingles disenado para transcripcion en streaming de baja latencia. Lo desarrolla BuilderHelm AI a partir del modelo original de NVIDIA y esta empaquetado para ejecutarse en Apple Silicon (Macs con macOS 14+ y dispositivos iOS 17+), aprovechando la Neural Engine y la CPU mediante el framework Core ML.

El modelo resuelve el problema de la transcripcion de voz en tiempo real en dispositivo (on-device), sin necesidad de enviar audio a la nube. Su rasgo diferencial es la deteccion nativa del final de intervencion (end-of-utterance, EOU) mediante un token especial, lo que permite a agentes de voz saber cuando el usuario ha terminado de hablar. Emplea una arquitectura FastConformer cache-aware de 120 millones de parametros con un decodificador RNN-T, y se ofrece en tres perfiles de streaming (160 ms, 320 ms y 1280 ms) que equilibran latencia, velocidad y precision.

Es relevante ahora porque permite construir asistentes de voz y sistemas de subtitulado en directo totalmente locales en hardware Apple, con una latencia de chunk de 9,34 ms y un rendimiento de 68,6 veces tiempo real en un Apple M5. El repositorio ocupa 0,6 GB y cada perfil pesa aproximadamente 214 MB, lo que facilita su integracion en aplicaciones de escritorio y moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer cache-aware (encoder) + RNN-T (decoder LSTM + joint network) |
| Parametros totales | 120 M (modelo base) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming por chunks; ventanas de 160 ms, 320 ms o 1280 ms) |
| Tipos de cuantizacion | no disponible (pesos Core ML compilados, sin detalle de precision) |
| Idiomas soportados | ingles (en) |
| Licencia | NVIDIA Open Model License |
| Formato de pesos | Core ML (.mlmodelc: streaming_encoder, decoder, joint_decision) + vocab.json |
| Tamano del repositorio | 0,6 GB (cada perfil ~214 MB) |
| Entrada de audio | 16 kHz mono, espectrograma mel de 128 bins calculado en host via Accelerate |
| Vocabulario | SentencePiece de 1024 piezas; 1027 clases de salida (1024 tokens + EOU + EOB + blank) |
| Capas del encoder | 17 (d_model = 512) |
| Decoder | LSTM de 1 capa con 640 unidades ocultas |
| Plataformas | Apple Silicon Macs (macOS 14+), iOS 17+ |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura FastConformer cache-aware de 17 capas con dimension de modelo 512, disenada para procesar audio de forma incremental manteniendo estado de atencion y convolucion (loopback attention y conv state). El decodificador es una red de prediccion LSTM de una capa con 640 unidades ocultas, y la red conjunta RNN-T realiza la decision greedy con argmax sobre 1027 clases, incluyendo los tokens especiales de fin de intervencion (EOU), fin de bloque (EOB) y blank. Los espectrogramas mel de 128 bins a 16 kHz se calculan en el host mediante el framework Accelerate para lograr paridad exacta con NeMo, sin necesidad de un modelo preprocesador adicional.

La conversion a Core ML separa el modelo en tres componentes (encoder, decoder y joint_decision) y ofrece tres perfiles de streaming con ventanas y desplazamientos distintos: 160 ms (17 frames mel, 16 de pre-cache, 2 de salida valida), 320 ms (64 frames, 9 de pre-cache, 4 de salida valida) y 1280 ms (129 frames, 16 de pre-cache, 16 de salida valida). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; se trata de una conversion del modelo NVIDIA, cuyo entrenamiento original no se describe en esta model card.

## Capacidades

- Reconocimiento automatico del habla en ingles en streaming, con transcripcion incremental (resultados parciales y finales).
- Deteccion nativa del final de intervencion (EOU) mediante token especial, con debouncing deterministico basado en tiempo de audio.
- Generacion de marcas de tiempo por token (startSeconds y endSeconds en las actualizaciones finales).
- Tres perfiles de latencia configurables: 160 ms (agentes de voz y subtitulos en directo), 320 ms (equilibrio por defecto) y 1280 ms (maximo throughput y subtitulos casi en directo).
- Ejecucion on-device en Apple Silicon con aceleracion por Neural Engine (computeUnits .neuralEngine) y CPU.
- Vaciado (flush) del audio residual al detener la sesion para no perder la ultima parte de la locucion.
- Integracion mediante SDK Swift (BuilderHelmAudio) con verificacion de digest SHA-256 y cache local del perfil.
- No soporta vision, audio generativo, tool calling ni razonamiento multi-paso; es exclusivamente un modelo ASR.

## Casos de uso

- Agentes de voz conversacionales: el perfil de 160 ms permite transcribir la locucion del usuario con latencia ultrabaja y detectar el final de intervencion mediante el token EOU, de modo que el agente puede responder en cuanto el usuario termina de hablar, sin pausas artificiales.
- Subtitulado en directo en aplicaciones de videollamada o streaming: el perfil de 1280 ms ofrece el mayor throughput y subtitulos casi en directo con marcas de tiempo por token, adecuado para generar subtitulos sincronizados.
- Dictado por voz en aplicaciones macOS e iOS: el modelo se ejecuta en dispositivo con ~214 MB, lo que permite integrar dictado sin conexion y sin enviar audio a servidores externos.
- Asistentes de accesibilidad: transcripcion en tiempo real de conversaciones presenciales para personas con discapacidad auditiva, ejecutandose localmente en un Mac o iPhone.
- Transcripcion de reuniones con segmentacion por intervencion: el token EOU y las marcas de tiempo permiten dividir el audio en turnos de habla y asociar cada fragmento a su intervalo temporal.
- Automatizacion de notas de voz: procesar grabaciones o flujos de microfono en local para generar transcripciones con marcas temporales, integrable en pipelines de productividad sin dependencia de la nube.
- Prototipado de interfaces de voz en dispositivos Apple: el SDK Swift con verificacion de integridad y cache de perfiles facilita iterar sobre experiencias de voz en macOS 14+ e iOS 17+.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Rendimiento (perfil 320 ms) | 68,6x tiempo real | Apple M5, computeUnits CPU_AND_NE |
| Latencia mediana por chunk (320 ms) | 9,34 ms | Apple M5, CPU_AND_NE |
| WER (perfil 320 ms) | 0,00 % | Sobre el fixture de voz de referencia del autor |
| Perfil 160 ms | ventana 160 ms / shift 80 ms | 17 frames mel, 16 pre-cache, 2 salida valida |
| Perfil 320 ms | ventana 630 ms / shift 320 ms | 64 frames mel, 9 pre-cache, 4 salida valida |
| Perfil 1280 ms | ventana 1280 ms / shift 1280 ms | 129 frames mel, 16 pre-cache, 16 salida valida |

No se han publicado en la informacion disponible resultados de benchmarks estandar (como LibriSpeech, Common Voice o MMLU) ni comparaciones numericas con otros modelos ASR. El dato de 0,00 % WER corresponde unicamente al fixture de referencia interno del autor y no debe interpretarse como rendimiento general.

## Requisitos de hardware

- VRAM/almacenamiento: cada perfil ocupa aproximadamente 214 MB en disco; el encoder pesa ~203,6 MB, el decoder 7,52 MB y la joint network 2,68 MB.
- Plataformas objetivo: Apple Silicon Macs con macOS 14 o superior y dispositivos con iOS 17 o superior.
- Aceleracion: Neural Engine mediante computeUnits .neuralEngine; validado en un Apple M5 fisico con CPU_AND_NE.
- GPU dedicadas (NVIDIA A100, H100, RTX 4090): no aplica, ya que el modelo esta empaquetado exclusivamente para Core ML y Apple Silicon.
- Cabe en hardware de consumo Apple: si, en cualquier Mac con chip M-series y en iPhone/iPad compatibles con iOS 17+.
- Despliegue: Core ML nativo y SDK Swift BuilderHelmAudio; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 9,34 ms de latencia mediana por chunk y 68,6x tiempo real en Apple M5 con el perfil de 320 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| Parakeet Realtime EOU 120M · Core ML (este) | 120 M | Streaming por chunks (160/320/1280 ms) | Ingles | NVIDIA Open Model License | Core ML / Apple Silicon |
| nvidia/parakeet_realtime_eou_120m-v1 | 120 M | Streaming, EOU nativo | Ingles | NVIDIA Open Model License | NeMo / GPU NVIDIA |
| Whisper (variantes) | 39 M – 1,55 B | Ventana fija de 30 s, no streaming nativo | Multilingue | MIT | Multiples (PyTorch, GGML, etc.) |

La informacion disponible no incluye datos de rendimiento comparativos con Whisper ni con otros modelos ASR, por lo que la comparacion se limita a parametros, contexto, licencia y plataforma. La principal diferencia frente al modelo base de NVIDIA es el empaquetado Core ML para Apple Silicon; frente a Whisper, la ventaja es el streaming nativo con deteccion EOU, a costa de soportar unicamente ingles.

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues.
- El dato de 0,00 % WER procede de un fixture de referencia interno y no refleja el rendimiento en audio real diverso (acentos, ruido, dominio).
- Al ser un modelo ASR, no genera texto libre ni razona; su unica salida es la transcripcion y los tokens EOU/EOB.
- La licencia NVIDIA Open Model License impone condiciones para uso comercial; es necesario revisar el texto completo antes de desplegar en produccion.
- Requiere hardware Apple Silicon y versiones minimas de sistema (macOS 14+, iOS 17+); no es ejecutable en GPU NVIDIA ni en CPU x86 mediante este paquete.
- La validacion se realizo en un unico dispositivo (Apple M5); el rendimiento en otros chips M-series o en iPhone puede diferir.
- No se detallan en la informacion disponible posibles sesgos del modelo base ni el impacto de la conversion a Core ML en la precision respecto al original.
- El calculo del espectrograma mel depende de Accelerate en el host; desviaciones en la implementacion pueden afectar a la paridad con NeMo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BuilderHelm/Parakeet-Realtime-EOU-120M-CoreML
- Modelo base NVIDIA: https://huggingface.co/nvidia/parakeet_realtime_eou_120m-v1
- Repositorio SDK Swift BuilderHelmAudio: https://github.com/BuilderHelm/BuilderHelmAudio
- Pagina del autor en Hugging Face: https://huggingface.co/BuilderHelm
- ZenVoice (homepage): https://getzenvoice.com
- Descarga de ZenVoice para Mac: https://getzenvoice.com/download
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/

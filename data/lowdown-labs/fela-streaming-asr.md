# lowdown-labs/fela-streaming-asr

## Resumen

FELA Streaming ASR es un modelo de reconocimiento automático de voz (ASR) en streaming desarrollado por Lowdown-Labs, disenado para ejecutarse en CPU y en dispositivos de borde con memoria constante independientemente de la duracion del audio. Se trata de un reconocedor CTC en streaming construido sobre una columna vertebral acustica basada en un Fourier Neural Operator (FNO), que sustituye la atencion cuadratica por mezcla en el dominio de la frecuencia a coste N log N.

El modelo cuenta con 64,4 millones de parametros, procesa audio a 16 kHz en fragmentos y genera transcripciones mediqnte decodificacion CTC voraz sobre un vocabulario de 257 unidades (256 unidades SentencePiece byte pair mas un token blank), sin modelo de lenguaje. Su propiedad diferencial es que la salida en streaming coincide exactamente con la pasada offline y el consumo de memoria permanece plano (0,3-0,4 MB anadidos sobre un flujo continuo de 2,6 minutos).

Su relevancia actual radica en la combinacion de inferencia nativa en CPU (28-30 veces mas rapida que tiempo real con 4 hilos), privacidad al no requerir ida y vuelta a la nube, y robustez en audio degradado, donde los modelos transformer densos como wav2vec2 colapsan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Fourier Neural Operator (FNO) con decodificador CTC |
| Parametros totales | 64.396.641 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | Contexto acotado por bloque en streaming; sin limite de duracion del flujo; ventana log mel de 25 ms con salto de 10 ms |
| Tipos de cuantizacion | fp32, int8, bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | lowdown-labs-lovely-license-1.0 (other) |
| Formato de pesos | safetensors (fp32, int8, bf16) |

## Arquitectura y entrenamiento

La columna vertebral acustica es una secuencia de bloques FNO que mezcla informacion a lo largo del tiempo en el dominio de la frecuencia, con coste aproximado N log N en lugar del coste N cuadrado de la atencion completa. No utiliza atencion ni cache de claves y valores; cada bloque en modo streaming transporta un contexto acotado, lo que garantiza memoria constante. La entrada es una onda de audio a 16 kHz convertida en espectrograma log mel de 80 bins (ventana de 25 ms, salto de 10 ms) y submuestreada. El decoder es CTC voraz sobre 257 unidades.

Los datos de entrenamiento proceden de LibriSpeech (CC BY 4.0): el checkpoint de streaming de 64,4M se entreno con train clean 100 mas train clean 360 (460 horas), mientras que el modelo de 206M byte CTC se entreno con las 960 horas completas. La model card tambien menciona Common Voice (CC0) y Multilingual LibriSpeech (CC BY 4.0) como parte de la composicion de datos. Se uso SpecAugment durante el entrenamiento y no se emplea modelo de lenguaje en la decodificacion. No se registra uso de RLHF ni DPO.

## Capacidades

- Reconocimiento automatico de voz en streaming: transcribe audio conforme llega, en fragmentos, con salida incremental.
- Decodificacion CTC voraz sin modelo de lenguaje externo.
- Memoria constante sobre flujos de audio de duracion ilimitada (0,3-0,4 MB anadidos sobre 2,6 minutos continuos).
- Inferencia nativa en CPU: 28-30 veces mas rapida que tiempo real con 4 hilos en fp32.
- Robustez en audio degradado (ruido y baja tasa de bits), donde wav2vec2 colapsa.
- Salida en streaming identica a la pasada offline completa.
- Soporte de cuantizacion int8 para despliegue en dispositivo (3,3 veces menor: 258 MB a 78 MB).
- Preprocesamiento y validacion de entrada autocontenidos (resampleo a 16 kHz, downmix a mono, frontend log mel).
- Capacidad multilingue: no disponible (solo ingles).
- Soporte de tool calling o agentes: no disponible.

## Casos de uso

- Transcripcion en directo en movil: el modelo procesa audio en fragmentos en CPU con memoria plana, permitiendo que el transcript se desplace en pantalla mientras el audio se reproduce sin limites de duracion.
- Dictado en Raspberry Pi o dispositivo embebido: con 78 MB en int8 y sin necesidad de GPU, cabe en hardware de borde y mantiene la privacidad al no enviar audio a la nube.
- Subtitulado en tiempo real de grabaciones o reuniones: la inferencia 28-30 veces mas rapida que tiempo real en CPU permite transcribir con margen amplio incluso en portatiles modestos.
- Transcripcion de audio degradado en entornos reales: el FNO mantiene WER estable en condiciones de ruido (noise5) y baja tasa de bits (lowbit), donde wav2vec2 colapsa con WER de 48,8 y 60,7.
- Servicio de ASR en produccion sin GPU: mediante el servidor nativo FELA (`fela_server`) se puede desplegar en CPU, reduciendo coste de infraestructura frente a modelos que requieren acelerador.
- Procesamiento de flujos largos e ilimitados: podcasts, llamadas o emisiones continuas se transcriben sin crecimiento de memoria ni degradacion por longitud de ventana.
- Integracion en aplicaciones de accesibilidad: transcripcion local de voz a texto en portatiles sin conexion, con el loader autocontenido (`modeling.py`) que valida tasa de muestreo y normalizacion de la entrada.

## Benchmarks y rendimiento

LibriSpeech, decodificacion voraz, sin modelo de lenguaje, sobre test completos. Las lineas base fueron reejecutadas por el autor (n=200) donde se indica.

| Benchmark | Metrica | Este modelo | Linea base |
|---|---|---|---|
| LibriSpeech test clean, 460h train (64,4M streaming) | WER | 16,4 | wav2vec2 base 960h: 2,55; whisper base.en: 3,41; whisper small.en: 2,29 |
| LibriSpeech test clean, 960h train (206M byte CTC) | WER | 13,4 | las anteriores |
| LibriSpeech test other, 960h train (206M byte CTC) | WER | 26,2 | las anteriores |
| LibriSpeech test clean, 100h train (64,4M) | WER | 25,4 | las anteriores |
| Audio degradado (noise5 test clean) | WER | se mantiene | wav2vec2 colapsa (48,8) |
| Audio degradado (lowbit test other) | WER | se mantiene | wav2vec2 colapsa (60,7) |

Rendimiento de ejecucion:

| Formato | Tamano en disco | Factor de tiempo real (CPU) | RAM sobre 2,6 min de flujo |
|---|---|---|---|
| fp32 | 258 MB (64,4M) | 28-30x tiempo real (4 hilos) | 0,3-0,4 MB anadidos (plano) |
| int8 | 78 MB (64,4M, 3,3x menor) | ver nota | plano |

En WER limpio el modelo esta por detras de las lineas base autosupervisadas y de gran escala (13,4 frente a aproximadamente 3-6). El WER escala correctamente con datos y tamano: 25,4 con 100h/64M, 16,4 con 460h/64M y 13,4 con 960h/206M.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; ejecucion nativa en CPU.
- Memoria en disco: 258 MB en fp32, 78 MB en int8.
- GPU recomendadas: no disponible (disenado para CPU); bf16 reservado a servidor y GPU.
- Cabe en GPU de consumo: si, aunque no es necesario; cualquier GPU puede ejecutar la version bf16, pero el caso de uso principal es CPU.
- CPU objetivo: telefonos, Raspberry Pi, portatiles y microcontroladores; ARM y microcontroladores carecen de bf16 nativo, por lo que int8 es el formato en dispositivo.
- Opciones de despliegue: `transformers` con `modeling.py` y `config.json` autocontenidos; servidor nativo FELA (`fela_server`) para produccion; playground en Hugging Face Space.
- Latencia y throughput: 28-30 veces mas rapida que tiempo real en CPU con 4 hilos (fp32).
- Memoria RAM en streaming: 0,3-0,4 MB anadidos sobre 2,6 minutos continuos (plana).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / streaming | WER LibriSpeech test clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FELA Streaming ASR (64,4M, 460h) | 64,4M | Streaming, memoria constante, sin limite | 16,4 | lowdown-labs-lovely-license-1.0 | Hugging Face |
| wav2vec2 base 960h | No disponible en la informacion | Ventana de contexto fija | 2,55 | No disponible en la informacion | Hugging Face |
| Whisper base.en | No disponible en la informacion | Chunks offline de 30 s | 3,41 | No disponible en la informacion | Hugging Face |
| Whisper small.en | No disponible en la informacion | Chunks offline de 30 s | 2,29 | No disponible en la informacion | Hugging Face |

FELA prioriza streaming real, memoria plana y ejecucion en CPU sobre precision en audio limpio; Whisper y wav2vec2 ofrecen mejor WER en limpio pero no tienen la propiedad de memoria constante ni la coincidencia exacta entre streaming y offline.

## Limitaciones y advertencias

- Precisión inferior en audio limpio: WER de 16,4 en test clean (460h/64M) frente a 2-3 de las lineas base.
- Solo soporta ingles; no se ha validado para otros idiomas pese a mencionar datasets multilingues.
- Sin modelo de lenguaje en la decodificacion, por lo que puede producir transcripciones menos fluidas que sistemas con LM.
- Licencia personalizada `lowdown-labs-lovely-license-1.0`: es necesario revisar el archivo LICENSE antes de cualquier uso comercial, ya que no es una licencia estandar y el uso comercial no esta garantizado.
- El checkpoint de 64,4M se entreno solo con LibriSpeech clean (460h), lo que limita su cobertura de acentos y condiciones fuera de audiolibros.
- La cuantizacion bf16 no es adecuada para despliegue en dispositivo por falta de soporte nativo en CPU ARM y microcontroladores.
- Riesgo de alucinacion en ASR: al no usar LM, la salida se limita al vocabulario de 256 unidades SentencePiece, pero puede presentar errores en nombres propios y terminos fuera de distribucion.
- WER en test other (26,2 con el modelo de 206M) es notablemente peor que en clean, reflejando sesgo hacia audio de audiolibros.
- Uso de `custom_code`: requiere confiar en `modeling.py` del repositorio al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/lowdown-labs/fela-streaming-asr
- Servidor FELA: https://github.com/Lowdown-Labs/fela_server
- LibriSpeech: https://www.openslr.org/12/
- arXiv 1912.06670: https://arxiv.org/abs/1912.06670
- arXiv 2012.03411: https://arxiv.org/abs/2012.03411
- arXiv 2006.11477: https://arxiv.org/abs/2006.11477
- arXiv 2212.04356: https://arxiv.org/abs/2212.04356
- arXiv 2010.08895: https://arxiv.org/abs/2010.08895
- arXiv 2312.06635: https://arxiv.org/abs/2312.06635
- arXiv 1808.06226: https://arxiv.org/abs/1808.06226
- DOI: https://doi.org/10.57967/hf/9526
- Espacio de demostracion: enlazado en el repositorio de Hugging Face (no disponible URL directa)

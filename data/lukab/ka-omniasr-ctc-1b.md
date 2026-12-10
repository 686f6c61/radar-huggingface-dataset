# lukab/ka-omniasr-ctc-1b

## Resumen

ka-omniasr-ctc-1b es un modelo de reconocimiento automatico del habla (ASR) especializado en georgiano, desarrollado por el usuario lukab a partir del modelo Omnilingual ASR CTC 1B v2 de Meta, distribuido en Hugging Face a traves del port bezzam/omniasr-ctc-1b-v2. Resuelve el problema de la transcripcion de voz espontanea en georgiano, un idioma de bajos recursos, con especial enfasis en conversaciones telefonicas y llamadas VoIP, donde los modelos multilingues genericos suelen degradarse por la compression de codecs y el ruido de fondo.

El modelo parte de una base que cubre mas de 1.600 idiomas y se ha afinado sobre 501 horas de audio georgiano, la mayor parte habla no guionizada extraida de YouTube, mas conversaciones grabadas en llamadas de aplicacion. Incorpora entrenamiento con lineas telefonicas simuladas, codecs VoIP y ruido de fondo para mejorar la robustez en llamadas reales.

Con 975 millones de parametros, encoder estilo wav2vec 2.0 de 48 capas y cabeza CTC, el modelo transcribe audio de 16 kHz mono en minusculas georgianas sin puntuacion ni digitos. Su relevancia actual radica en que mejora sustancialmente al modelo base en habla espontanea georgiana (WER 0.218 frente a 0.361) y ofrece una licencia Apache 2.0 permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder estilo wav2vec 2.0 (48 capas) con cabeza CTC |
| Parametros totales | 975M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | clips de 1-25 s en entrenamiento; ventanas de hasta 30 s recomendadas en inferencia |
| Tipos de cuantizacion | no disponible (pesos bf16 en la referencia de velocidad) |
| Idiomas soportados | georgiano (ka) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (via transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer estilo wav2vec 2.0 de 48 capas con una cabeza CTC que emite una letra por fotograma (decodificacion greedy por defecto). La entrada es audio mono a 16 kHz, y la salida son letras georgianas en minusculas y espacios, sin puntuacion; los numeros se escriben como palabras, sin digitos. El modelo base, Omnilingual ASR CTC 1B v2 de Meta, cubre mas de 1.600 idiomas; este fine-tune se ha especializado en georgiano.

El entrenamiento se realizo sobre 501 horas de audio georgiano, mayoritariamente habla espontanea de YouTube y conversaciones grabadas de llamadas de aplicacion, complementado con los datasets Peacockery/georgian-asr-corpus-v0, google/fleurs, espnet/yodas3 y basis-ai/basis-conversations-1500. Se aplico aumento de datos con lineas telefonicas simuladas (G.711 mu-law, 8 kHz, 300-3400 Hz), codecs VoIP (Opus a 8 kbps) y ruido de fondo con multiples voces a 10 dB SNR. No se menciona el uso de RLHF ni DPO; el ajuste es supervisado con CTC.

## Capacidades

- Transcripcion de voz a texto en georgiano, con salida en letras minusculas y espacios.
- Reconocimiento robusto en habla espontanea (YouTube, conversaciones multi-participante).
- Reconocimiento en condiciones telefonicas simuladas: linea G.711 mu-law, VoIP Opus 8 kbps y ruido de fondo.
- Decodificacion greedy nativa; soporta beam search con modelo de lenguaje n-grama de palabras (KenLM + pyctcdecode) para reducir errores.
- Entrada de audio a 16 kHz mono (remuestrear audio telefonico de 8 kHz antes de la inferencia).
- No soporta tool calling, function calling, agentes ni vision; es un modelo puramente ASR.
- No genera puntuacion ni digitos; los numeros se emiten como palabras.

## Casos de uso

- Transcripcion de llamadas de atencion al cliente: el modelo esta entrenado con lineas telefonicas simuladas y codecs VoIP, por lo que mantiene un WER de 0.251 en linea telefonica y 0.275 en Opus 8 kbps sobre YouTube, adecuado para generar transcripciones automaticas de llamadas entrantes.
- Subtitulado de videos de YouTube en georgiano: con WER 0.218 sobre canales no vistos en entrenamiento, sirve para generar subtitulos automaticos de creadores georgianos alli donde YouTube no ofrece buena cobertura.
- Analitica de conversaciones de aplicaciones: permite transcribir llamadas de app grabadas para su posterior analisis de sentimiento, extraccion de temas o control de calidad, aunque con la advertencia de que el habla espontanea multi-participante es mas dificil (WER 0.612 con referencias automaticas no corregidas).
- Digitalizacion de archivos audiovisuales de instituciones publicas: con WER 0.107 en el conjunto de instituciones publicas, es adecuado para transcribir discursos, ruedas de prensa y videos institucionales del Banco Nacional de Georgia o la radiodifusion publica.
- Investigacion en ASR de bajos recursos: sirve como punto de partida o baseline para experimentos con georgiano, con pesos abiertos y licencia Apache 2.0 que permite modificacion y redistribucion.
- Sistemas de dictado o notas de voz: para audio de lectura clara (FLEURS WER 0.162, Common Voice 0.139), puede integrarse en aplicaciones de transcripcion de notas de voz, teniendo en cuenta que no genera puntuacion.
- Pipeline de subtitulado en produccion con post-procesado: combinado con un modelo de lenguaje n-grama de palabras (4-grama KenLM con beam search), el WER baja a 0.113 en FLEURS y 0.073 en Common Voice, lo que lo hace viable para transcripcion de alta calidad en lectura.

## Benchmarks y rendimiento

Resultados de WER/CER con decodificacion greedy, sin modelo de lenguaje, sobre conjuntos de test no vistos en entrenamiento:

| Conjunto de test | Clips | WER / CER |
|---|---|---|
| YouTube, 7 canales, subtitulos de creadores | 1.952 (7,8 h) | 0.218 / 0.075 |
| YouTube conversacional, 10 canales (referencias: subtitulos automaticos de YouTube) | 2.905 (6,4 h) | 0.173 / 0.046 |
| Instituciones publicas (referencias: subtitulos automaticos de YouTube) | 3.000 (8,0 h) | 0.107 / 0.022 |
| FLEURS georgiano, test | 774 (2,3 h) | 0.162 / 0.029 |
| Common Voice georgiano, test | 3.000 (4,9 h) | 0.139 / 0.021 |
| Conversaciones de llamadas de app, 9 hablantes no vistos (referencias: transcripciones automaticas sin corregir) | 3.000 (3,5 h) | 0.612 / 0.376 |

Comparacion con el modelo base en los mismos clips: YouTube 0.361, FLEURS 0.182, Common Voice 0.183.

Condiciones telefonicas simuladas (WER, greedy):

| Condicion | YouTube (subtitulos de creadores) | YouTube conversacional | FLEURS |
|---|---|---|---|
| Limpio | 0.218 | 0.173 | 0.162 |
| Linea telefonica: G.711 mu-law, 8 kHz, 300-3400 Hz | 0.251 | 0.196 | 0.185 |
| VoIP: Opus a 8 kbps | 0.275 | 0.218 | 0.233 |
| Linea telefonica + 6 voces de fondo a 10 dB SNR | 0.385 | 0.308 | 0.286 |

Con 4-grama de palabras (KenLM) y beam search (pyctcdecode, beam 100, alpha 0.5, beta 0.5):

| Conjunto de test | Clips | Greedy WER / CER | Con 4-grama |
|---|---|---|---|
| YouTube, subtitulos de creadores | 1.952 | 0.218 / 0.075 | 0.190 / 0.075 |
| FLEURS georgiano, test | 774 | 0.162 / 0.029 | 0.113 / 0.022 |
| Common Voice georgiano, test | 3.000 | 0.139 / 0.021 | 0.073 / 0.013 |
| Conversaciones de llamadas de app (referencias automaticas) | 3.000 | 0.612 / 0.376 | 0.584 / 0.377 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con 975M parametros en bf16 el peso ronda los 2 GB, mas el pico de activaciones para ventanas de hasta 300 s de audio.
- GPU recomendadas: la referencia de velocidad usa una RTX 5090 con pesos bf16 y lotes de hasta 300 s de audio.
- Cabe en GPU de consumo: si, por el tamano del modelo (menos de 1.000M de parametros) es compatible con GPUs consumer modernas con suficiente VRAM para el lote de audio.
- Opciones de despliegue: transformers (AutoModelForCTC y AutoProcessor, requiere transformers >= 5.27, torch y soundfile); decodificacion con pyctcdecode y KenLM para beam search.
- Rendimiento: aproximadamente 1.070 s de audio transcritos por segundo en una RTX 5090 con bf16 y lotes de hasta 300 s. El beam search con n-grama de palabras es mucho mas lento que la decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER YouTube (georgiano) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| lukab/ka-omniasr-ctc-1b | 975M | ventanas de hasta 30 s | 0.218 | Apache 2.0 | Hugging Face |
| bezzam/omniasr-ctc-1b-v2 (modelo base) | 1B | ventanas de hasta 30 s | 0.361 | no disponible | Hugging Face |
| lukab/ka-fastconformer | 115M | no disponible | no disponible | no disponible | Hugging Face |

El modelo base multilingue Omnilingual ASR CTC 1B v2 es la alternativa directa: cubre mas de 1.600 idiomas pero rinde peor en georgiano espontaneo. El hermano menor ka-fastconformer (115M) es mas ligero y genera puntuacion, pero no se han publicado sus resultados de WER en la informacion disponible.

## Limitaciones y advertencias

- No genera puntuacion ni digitos; los numeros se escriben como palabras, lo que requiere post-procesado para muchos usos finales.
- El habla espontanea multi-participante en llamadas es mucho mas dificil: WER 0.612 con referencias automaticas no corregidas (el error real es menor, pero sigue siendo alto).
- En habla leida (FLEURS, Common Voice) el error de letra es bajo pero el de palabra es mayor de lo que sugiere el CER, porque el modelo escribe letra a letra y muchas palabras erroneas difieren en una o dos letras.
- Las referencias de subtitulos automaticos de YouTube y de transcripciones de llamadas contienen errores propios, por lo que esas filas son aproximadas.
- El 4-grama de palabras no se distribuye en el repositorio por restricciones de redistribucion de las transcripciones; hay que construirlo.
- Riesgo de alucinacion y de errores en audio con ruido fuerte: el WER sube a 0.385 en YouTube con linea telefonica y 6 voces de fondo a 10 dB SNR.
- El modelo solo soporta georgiano; no es multilingue en la practica.
- No se han documentado sesgos especificos mas alla de los derivados de la composicion del corpus (YouTube, instituciones publicas, llamadas de app).
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de los datasets de entrenamiento subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lukab/ka-omniasr-ctc-1b
- Modelo base (port): https://huggingface.co/bezzam/omniasr-ctc-1b-v2
- Hermano menor con puntuacion: https://huggingface.co/lukab/ka-fastconformer
- Dataset Peacockery/georgian-asr-corpus-v0: https://huggingface.co/datasets/Peacockery/georgian-asr-corpus-v0
- Dataset google/fleurs: https://huggingface.co/datasets/google/fleurs
- Dataset espnet/yodas3: https://huggingface.co/datasets/espnet/yodas3
- Dataset basis-ai/basis-conversations-1500: https://huggingface.co/datasets/basis-ai/basis-conversations-1500
- Paper de referencia (wav2vec 2.0): https://arxiv.org/abs/1510.08484

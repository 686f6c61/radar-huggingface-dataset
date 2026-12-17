# ardakalayci/racon-transcribe

## Resumen

racon-transcribe es un modelo de reconocimiento automático del habla (ASR) en turco desarrollado por ardakalayci, diseñado para transcripción en streaming con una latencia de 320 ms por fragmento. Está construido sobre una arquitectura Zipformer2 con encoder causal y pérdida RNN-T podada, con 69,2 millones de parámetros, y se distribuye en formato ONNX cuantizado a int8 para ejecución en CPU mediante sherpa-onnx.

El modelo destaca por su eficiencia: funciona aproximadamente 20 veces más rápido que el tiempo real en un solo núcleo de CPU, con un factor de tiempo real de 0,048 y unos 14 ms de procesamiento por fragmento de 320 ms. Además, genera texto formateado directamente (mayúsculas, puntuación y dígitos), eliminando la necesidad de pasos separados de puntuación o normalización inversa de texto.

Su relevancia radica en que ofrece una alternativa ligera (70 MB en int8) para transcripción en tiempo real en turco, un idioma con menos recursos que el inglés. Aunque su precisión es inferior a la de modelos más grandes entrenados con miles de horas de audio, su bajo coste computacional y su capacidad de streaming lo hacen adecuado para despliegues en dispositivos con recursos limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer2 transducer con encoder causal (streaming) |
| Parametros totales | 69,2M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128 frames de contexto izquierdo (encoder); fragmentos de 320 ms |
| Tipos de cuantizacion | int8 (recomendado para CPU) y fp32 |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (encoder, decoder, joiner) + tokens.txt + bpe.model |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura Zipformer2 con encoder causal y pérdida RNN-T podada. Las dimensiones del encoder son 192/256/384/512/384/256 con 2/2/3/4/3/2 capas respectivamente. Está construido sobre la receta `zipformer` de icefall para LibriSpeech y exportado con tamaño de fragmento 16 (320 ms) y 128 frames de contexto izquierdo. El tokenizador es SentencePiece BPE con 2.000 tokens.

El entrenamiento se realizó con 254,3 horas de habla leída y de radiodifusión transcrita por humanos, procedente de tres fuentes: ISSAI Turkish Speech Corpus (200,7 horas, CC BY 4.0), Mozilla Common Voice Scripted Speech 28.0 turco (45,4 horas, CC0) y Google FLEURS tr_tr train (8,3 horas, CC BY 4.0). Se eliminaron las frases que aparecen en cualquier conjunto de test. Las transcripciones originales (minúsculas, sin puntuación y con números escritos con letras) se reescribieron mediante un modelo de lenguaje (Claude Haiku 5.5) para generar texto con mayúsculas, puntuación y dígitos, con verificación automática de que el contenido hablado no cambiara.

## Capacidades

- Reconocimiento automático del habla en turco en modo streaming con fragmentos de 320 ms.
- Generación de texto formateado directamente: mayúsculas, puntuación y dígitos (por ejemplo, "23 kişiydik", "11 Mart'ta"), sin necesidad de un paso separado de puntuación o normalización inversa de texto.
- Decodificación en streaming con resultados parciales disponibles mientras el hablante sigue hablando.
- Ejecución en CPU con sherpa-onnx, con un factor de tiempo real de 0,048 (aproximadamente 20 veces más rápido que el tiempo real en un núcleo).
- Soporte de dos métodos de decodificación: `modified_beam_search` (4 caminos) y `greedy_search` (ligeramente más rápido).
- No dispone de capacidades de visión, audio (más allá de la transcripción), tool calling ni razonamiento multi-paso.

## Casos de uso

- Transcripción en tiempo real de reuniones y conferencias: el modelo procesa fragmentos de 320 ms y ofrece texto parcial mientras se habla, lo que permite generar actas o subtítulos en directo con una latencia inferior a un segundo.
- Subtitulado automático de vídeo en turco: al generar puntuación y mayúsculas directamente, el texto de salida requiere menos postprocesado antes de mostrarse como subtítulos.
- Atención al cliente telefónica: con 70 MB en int8 y ejecución en CPU, puede desplegarse en servidores modestos para transcribir llamadas en tiempo real y alimentar sistemas de análisis o enrutamiento.
- Asistentes de voz en dispositivos locales: su bajo consumo computacional (un núcleo de CPU, 14 ms por fragmento) permite integrarlo en aplicaciones de escritorio o dispositivos embebidos con recursos limitados.
- Accesibilidad para personas con discapacidad auditiva: transcripción en directo de conversaciones presenciales o llamadas, mostrando el texto formateado en pantalla.
- Archivado y búsqueda de contenido audiovisual: transcripción por lotes de grabaciones en turco para indexación y búsqueda textual, aprovechando su velocidad (20 veces más rápido que el tiempo real).
- Anotación de datos para entrenamiento de otros modelos: generación de transcripciones preliminares que luego se revisan manualmente, reduciendo el coste de anotación.

## Benchmarks y rendimiento

Los resultados se obtuvieron transcribiendo 200 clips por conjunto de test, elegidos aleatoriamente con semilla fija, con un único scorer que pasa a minúsculas, elimina puntuación y escribe los dígitos con letras en ambos lados. Los modelos streaming se ejecutaron con sherpa-onnx int8 (modified beam search, 4 caminos) y los basados en Whisper con mlx-whisper fp16, todo en un Apple M1 Pro.

**WER** (word error rate, %, menor es mejor)

| Modelo | Tamano | Latencia | TSC | Common Voice | FLEURS | MediaSpeech | Media |
|---|---|---|---|---|---|---|---|
| racon-transcribe | 69M | 320 ms streaming | 25,4 | 25,6 | 18,7 | 24,0 | 23,4 |
| oayk/zipformer-asr-turkish-v1 | 20M | 320 ms streaming | 15,7 | 12,8 | 7,5 | 11,0 | 11,7 |
| QiTV ASR TR | 115M | ~1 s streaming | 13,7 | 10,4 | 9,6 | 12,0 | 11,4 |
| Nemotron 3.5 ASR streaming | 0,6B | 320 ms streaming | 50,2 | 29,4 | 12,8 | 43,9 | 34,1 |
| Bitig large v1.0 | 1,55B | offline | 11,5 | 7,2 | 4,4 | 9,5 | 8,1 |
| Whisper large-v3 | 1,55B | offline | 15,3 | 7,7 | 5,4 | 10,6 | 9,8 |

**CER** (character error rate sin espacios, %): racon-transcribe TSC 10,5 · Common Voice 8,8 · FLEURS 6,1 · MediaSpeech 9,0 (media 8,6; oayk 3,7, QiTV 3,5, Bitig 3,4).

**Velocidad:** factor de tiempo real 0,048 en un núcleo de CPU, es decir, aproximadamente 20 veces más rápido que el tiempo real. Cada fragmento de 320 ms tarda unos 14 ms en procesarse.

Notas del autor: el modelo se entrenó con 254 horas de habla, frente a las 2.000-8.000 horas de los otros modelos streaming de la tabla, lo que explica la mayor parte de la diferencia de precisión. Es el único modelo streaming de la tabla que escribe números como dígitos. Con 200 clips por conjunto, diferencias de 1-2 puntos pueden deberse al azar. Las referencias de TSC están en minúsculas y con sufijos separados, lo que infla el WER por igual en todos los modelos. Nemotron devolvió salida vacía en muchos clips cortos que empiezan con habla, por lo que se le añadió 0,5 s de silencio inicial y 2 s final (en 30 clips de TSC esto redujo su WER de 61,7% a 53,0%); sus números pueden no reflejar la mejor configuración.

## Requisitos de hardware

- VRAM estimada: no aplica en CPU; en GPU, el modelo int8 ocupa unos 70 MB para el encoder, más decoder y joiner (el repositorio completo pesa 0,3 GB).
- GPU recomendadas: no se requieren GPU; el modelo está diseñado para ejecución en CPU con sherpa-onnx. Puede ejecutarse en cualquier CPU moderna.
- Cabe en cualquier GPU consumer y en dispositivos embebidos, dado su tamaño reducido (69,2M parámetros).
- Opciones de despliegue: sherpa-onnx (recomendado, con `OnlineRecognizer.from_transducer`), con soporte para Python mediante `pip install sherpa-onnx soundfile huggingface_hub`.
- Latencia y throughput: 14 ms por fragmento de 320 ms en un núcleo de CPU; factor de tiempo real 0,048 (aproximadamente 20 veces más rápido que el tiempo real). La latencia de streaming es de 320 ms.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/latencia | WER medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| racon-transcribe | 69M | 320 ms streaming | 23,4 | Apache 2.0 | Hugging Face (sherpa-onnx) |
| oayk/zipformer-asr-turkish-v1 | 20M | 320 ms streaming | 11,7 | no disponible | Hugging Face |
| QiTV ASR TR | 115M | ~1 s streaming | 11,4 | no disponible | Hugging Face |
| Nemotron 3.5 ASR streaming | 0,6B | 320 ms streaming | 34,1 | no disponible | Hugging Face (NVIDIA) |
| Bitig large v1.0 | 1,55B | offline | 8,1 | no disponible | Hugging Face |
| Whisper large-v3 | 1,55B | offline | 9,8 | MIT | Hugging Face (OpenAI) |

racon-transcribe es el único de la comparativa que genera números como dígitos y texto formateado directamente. Su precisión es inferior a la de oayk, QiTV y Bitig, pero su ventaja es la salida formateada sin postprocesado y su licencia Apache 2.0 explícita.

## Limitaciones y advertencias

- Precisión inferior a la de modelos más grandes: WER medio de 23,4 frente a 11,7 de oayk o 8,1 de Bitig, atribuible principalmente a que se entrenó con 254 horas frente a 2.000-8.000 horas de los otros modelos streaming.
- Entrenado únicamente en turco; no soporta otros idiomas.
- Solo transcripción de habla leída y de radiodifusión; puede degradarse en dominios muy alejados (conversación espontánea, jerga, acentos no representados).
- Riesgo de alucinación en segmentos de silencio o ruido, inherente a los modelos transducer.
- Los conjuntos de test tienen solo 200 clips, por lo que diferencias de 1-2 puntos en WER pueden no ser estadísticamente significativas.
- Las referencias de TSC están en minúsculas y con sufijos separados, lo que infla el WER de todos los modelos por igual.
- Licencia Apache 2.0: permite uso comercial con atribución, pero el modelo se distribuye sin garantías.
- El modelo requiere audio a 16 kHz mono y un padding final de 0,66 s para vaciar las últimas palabras en streaming.
- No dispone de soporte para tool calling, agentes ni razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/ardakalayci/racon-transcribe
- sherpa-onnx (repositorio): https://github.com/k2-fsa/sherpa-onnx
- ISSAI Turkish Speech Corpus: https://huggingface.co/datasets/issai/Turkish_Speech_Corpus
- Google FLEURS: https://huggingface.co/datasets/google/fleurs
- oayk/zipformer-asr-turkish-v1: https://huggingface.co/oayk/zipformer-asr-turkish-v1
- QiTV ASR TR: https://huggingface.co/ozankaraali/qitv-asr-tr-conformer
- Nemotron 3.5 ASR streaming: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Bitig large v1.0: https://huggingface.co/turkish-sa-asr/bitig-large-v1.0
- Whisper large-v3: https://huggingface.co/openai/whisper-large-v3

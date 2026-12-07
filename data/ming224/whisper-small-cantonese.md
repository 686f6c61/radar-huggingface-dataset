# Ming224/whisper-small-cantonese

## Resumen

Whisper-small-cantonese es un ajuste fino del modelo openai/whisper-small (242 millones de parametros) realizado por el desarrollador Ming224 para el reconocimiento automatico de voz (ASR) en cantonés de Hong Kong. El problema que aborda es concreto: el Whisper original, al transcribir audio en cantonés, tiende a traducir la salida al mandarin escrito, perdiendo los caracteres coloquiales propios del cantonés (喺, 唔, 嘅, 佢, 哋). Este modelo produce transcripciones en caracteres tradicionales de Hong Kong respetando el lexico cantones.

El modelo se entreno sobre el split `zh-HK` de Mozilla Common Voice 27.0 (22,6 horas, 19.942 clips validados, 303 hablantes) y se distribuye bajo licencia Apache 2.0 en formato `transformers` (safetensors). Es relevante porque demuestra que un ajuste fino relativamente economico (unas 3 horas en una T4) sobre un modelo pequeno puede reducir el CER del 37,0 % al 10,2 % en el split de test oficial, y del 42,2 % al 21,8 % en audio real fuera de dominio.

Se trata de un proyecto de curso (IERG4320 / IEMS5726A, CUHK, 2026-27), no de un modelo de produccion con validacion extensiva, pero sus resultados son reproducibles y su licencia permisiva lo hace util para prototipos y aplicaciones de transcripcion en cantonés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), ajuste fino completo |
| Parametros totales | 241.734.912 (242M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (Whisper-small usa ventanas de 30 s de audio) |
| Tipos de cuantizacion | fp16 (entrenamiento); int8 via CTranslate2 (version ct2 publicada) |
| Idiomas soportados | yue (cantonés), zh (usado como token de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); CTranslate2 int8 en repo separado |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder con 242M de parametros y ventanas de audio de 30 segundos. Se ajustaron todos los parametros (fine-tuning completo) durante 4.000 pasos (aproximadamente 3,2 epocas), con batch efectivo de 16 (8 x 2 de acumulacion de gradientes), learning rate de 1e-5 con 500 pasos de warm-up y decaimiento lineal, en precision fp16 sobre una unica NVIDIA T4 (Google Colab), en torno a 2 h 50 min. El mejor checkpoint fue el paso 3.500.

Los datos de entrenamiento provienen de Mozilla Common Voice 27.0, locale `zh-HK` (licencia CC0-1.0): 19.942 clips validados, 22,6 horas y 303 hablantes. Se excluyeron los hablantes y frases presentes en los splits oficiales `dev` y `test`, se limito a 5 grabaciones por frase y a 20 minutos por hablante para equilibrar el dataset. El texto objetivo se normalizo sin puntuacion y en caracteres tradicionales de Hong Kong. Como Whisper-small no dispone de token de idioma para cantonés, el modelo se entrena y debe usarse con `language="zh"`.

## Capacidades

- Transcripcion de voz a texto en cantonés de Hong Kong, con salida en caracteres tradicionales.
- Escritura correcta de caracteres coloquiales cantoneses (喺, 唔, 嘅, 佢, 哋) en torno al 93 % de las veces, frente a la tendencia del modelo base a sustituirlos por equivalentes en mandarin.
- Reconocimiento de habla leida y relativamente limpia (mediana de 3,7 s por clip).
- Soporte de dos idiomas declarados: yue y zh (este ultimo como token de control).
- Compatible con el pipeline `automatic-speech-recognition` de transformers y con endpoints compatibles.
- Conversion a CTranslate2 int8 para inferencia rapida en CPU con faster-whisper.
- No soporta tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Subtitulado de videos en cantonés: transcripcion de contenido hablado en Hong Kong para generar subtitulos en caracteres tradicionales, adecuado por su manejo del lexico coloquial y su bajo CER en habla leida.
- Prototipos de asistentes de voz para cantonés: integracion en pipelines de ASR previos a un modulo de comprension, usando la version int8 con faster-whisper para reducir coste en CPU.
- Transcripcion de reuniones y entrevistas cortas: dividiendo el audio con un VAD en segmentos de menos de 30 s, el modelo ofrece transcripciones sin puntuacion utiles para busqueda y archivado.
- Investigacion linguistica y corpus: generacion de transcripciones de habla cantonesa para anotacion o analisis de vocabulario coloquial, gracias a su tasa de acierto en caracteres propios del cantonés.
- Educacion y aprendizaje de idiomas: transcripcion de material didactico en cantonés para estudiantes que necesitan ver la forma escrita de lo que escuchan.
- Evaluacion comparativa de ASR: linea base reproducible para experimentos academicos sobre Common Voice `zh-HK` y WSYue-ASR-eval, con metricas CER publicadas.
- Preprocesado de datos para entrenar otros modelos: generacion de pseudo-etiquetas en cantonés a partir de audio no anotado, con la cautela de que el modelo no puntua y comete errores en homofonos.

## Benchmarks y rendimiento

CER (character error rate, menor es mejor). Texto normalizado antes de puntuar: sin puntuacion, simplificado a tradicional de Hong Kong (OpenCC `s2hk`), variantes inequivocas unificadas.

Split oficial `test` completo (5.604 enunciados, 1.241 hablantes; faster-whisper, int8, beam size 5):

| Modelo | CER |
|---|---|
| whisper-tiny (zero-shot) | 58,8 % |
| whisper-base (zero-shot) | 47,3 % |
| whisper-small (zero-shot) | 37,0 % |
| whisper-small-cantonese (este modelo) | 10,2 % |

Conjunto de validacion (500 enunciados del split `dev` oficial): 10,71 % CER (mejor checkpoint, paso 3.500).

Fuera de dominio, audio real de cantonés (WSYue-ASR-eval, conjunto corto: vlogs, noticias, conversacion con muletillas y code-switching; 500 enunciados fijos; ambos lados convertidos a simplificado antes de puntuar):

| Modelo | CER |
|---|---|
| whisper-small (zero-shot) | 42,2 % |
| whisper-small-cantonese (este modelo) | 21,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (242M parametros), mas overhead de activaciones; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: NVIDIA T4 (usada en entrenamiento), RTX 3060/4060 o superiores para inferencia; A100/H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en CPU mediante la conversion int8 de CTranslate2.
- Opciones de despliegue: transformers (`pipeline`), faster-whisper con el repo `Ming224/whisper-small-cantonese-ct2`, y endpoints compatibles de Hugging Face.
- Latencia y throughput: no disponible en la informacion proporcionada; el entrenamiento completo tardo unas 2 h 50 min en una T4, lo que da una idea del coste reducido del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | CER en test `zh-HK` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small-cantonese | 242M | ventanas de 30 s | 10,2 % | Apache 2.0 | Hugging Face |
| whisper-small (zero-shot) | 242M | ventanas de 30 s | 37,0 % | Apache 2.0 | Hugging Face |
| whisper-base (zero-shot) | 74M | ventanas de 30 s | 47,3 % | Apache 2.0 | Hugging Face |
| whisper-tiny (zero-shot) | 39M | ventanas de 30 s | 58,8 % | Apache 2.0 | Hugging Face |

La comparacion se limita a variantes de Whisper evaluadas en el mismo conjunto; no se dispone de datos de otros modelos ASR especificos para cantonés en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado solo con habla leida y clips cortos (mediana de 3,7 s); el habla espontanea, el ruido de fondo y las grabaciones largas no estan cubiertos. El audio largo debe dividirse, por ejemplo con un VAD.
- El rendimiento cae en habla espontanea: en WSYue-ASR-eval el CER sube al 21,8 % frente al 10,2 % en test leido; las particulas finales de frase (啊, 啦, 呢) a menudo se omiten o se escriben de forma distinta.
- Los errores restantes son principalmente homofonos, sobre todo en nombres de lugares y nombres propios.
- La salida no incluye puntuacion, porque los objetivos de entrenamiento se normalizaron sin ella.
- Los hablantes de Common Voice no estan equilibrados por genero ni edad; el rendimiento en grupos infrarrepresentados puede ser inferior.
- Riesgo de alucinacion en segmentos de audio ambiguos o con silencio, comun en modelos Whisper.
- Licencia Apache 2.0: permite uso comercial, pero el modelo es un proyecto de curso sin validacion en produccion; conviene evaluarlo en el dominio concreto antes de desplegarlo.
- No dispone de token de idioma propio para cantonés; debe usarse con `language="zh"` para obtener el comportamiento esperado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ming224/whisper-small-cantonese
- Conversion CTranslate2 int8: https://huggingface.co/Ming224/whisper-small-cantonese-ct2
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de evaluacion fuera de dominio: https://huggingface.co/datasets/ASLP-lab/WSYue-ASR-eval
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Mozilla Common Voice: https://commonvoice.mozilla.org/

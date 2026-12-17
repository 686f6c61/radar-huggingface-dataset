# Ming224/whisper-small-cantonese

## Resumen

Ming224/whisper-small-cantonese es un ajuste fino de openai/whisper-small (242 millones de parametros) especializado en reconocimiento automatico del habla (ASR) para cantonés de Hong Kong. Lo desarrolla el usuario Ming224 como proyecto de curso (IEMS5726A Data Science in Practice, CUHK, 2026-27 Term 1) y resuelve un problema concreto: el Whisper original tiende a convertir el cantonés hablado a mandarin estandar, mientras que este modelo transcribe a cantonés escrito en caracteres tradicionales (por ejemplo, «我住喺堅尼地城站附近»).

El modelo parte de la arquitectura encoder-decoder de Whisper-small y se ha entrenado sobre 22,6 horas de audio validado de Mozilla Common Voice 27.0 (locale `zh-HK`, 19.942 clips, 303 hablantes). La relevancia principal es que reduce el CER del 37,0 % (zero-shot de whisper-small) al 10,2 % en el split oficial de test, y mejora notablemente la escritura de caracteres coloquiales cantoneses (喺, 唔, 嘅, 佢, 哋) que el modelo base sustituye por equivalentes en mandarin.

Se distribuye en formato `transformers` con pesos safetensors (licencia Apache 2.0) y existe una conversion a CTranslate2 int8 para inferencia rapida en CPU con faster-whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 241.734.912 (242 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio estandar de Whisper; el autor recomienda dividir audio largo con VAD) |
| Tipos de cuantizacion | fp16 (entrenamiento e inferencia en transformers); int8 via CTranslate2 (faster-whisper) |
| Idiomas soportados | yue (cantonés), zh (se debe invocar con `language="zh"` porque Whisper-small no tiene token de idioma dedicado a cantonés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); repo hermano en CTranslate2 int8 |

## Arquitectura y entrenamiento

El modelo mantiene la arquitectura Whisper-small completa: un encoder y un decoder transformer con atencion, entrenados originalmente por OpenAI para ASR multitarea. El ajuste fino actualiza los 242 millones de parametros sobre datos de Mozilla Common Voice 27.0, locale `zh-HK`, con 19.942 clips validados (22,6 horas, 303 hablantes). Para evitar fuga de datos, se excluyeron los hablantes y las frases presentes en los splits oficiales `dev` y `test`, se limito a un maximo de 5 grabaciones por frase y 20 minutos por hablante.

El entrenamiento consistio en 4.000 pasos (aproximadamente 3,2 epocas), batch size 8 con acumulacion de gradiente de 2 (efectivo 16), learning rate 1e-5 con 500 pasos de warm-up y decaimiento lineal, en precision fp16 sobre una NVIDIA T4 (Google Colab) durante unas 2 h 50 min. El mejor checkpoint fue el paso 3.500. Los objetivos de texto se normalizaron sin puntuacion y en caracteres tradicionales de Hong Kong. No se menciona RLHF ni DPO.

## Capacidades

- Transcripcion de voz a texto en cantonés de Hong Kong, con salida en caracteres tradicionales.
- Escritura correcta de caracteres coloquiales cantoneses (喺, 唔, 嘅, 佢, 哋) en aproximadamente el 93 % de los casos, frente a la tendencia del modelo base a escribir equivalentes en mandarin.
- Soporte de `language="zh"` y tarea `transcribe` mediante la pipeline de `automatic-speech-recognition` de transformers.
- Compatible con faster-whisper a traves de la conversion CTranslate2 int8 para inferencia en CPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo exclusivamente ASR).
- No tiene capacidades de vision, audio generativo ni modo de razonamiento.
- La salida no incluye puntuacion, ya que los objetivos de entrenamiento se normalizaron.

## Casos de uso

- Transcripcion de notas de voz y grabaciones cortas en cantonés: el modelo convierte audio de duracion breve (el entrenamiento tiene una mediana de 3,7 s) en texto en caracteres tradicionales, adecuado para aplicaciones de mensajeria o dictado.
- Subtitulado de contenido en cantonés: util para vlogs, entrevistas o videos de YouTube en cantonés, dividiendo el audio en segmentos con un VAD antes de pasar cada trozo al modelo.
- Archivado y busqueda de audio en organizaciones de Hong Kong: transcripcion de reuniones o llamadas grabadas (segmentadas previamente) para habilitar busqueda por texto sobre el contenido hablado.
- Sistemas de atencion al cliente con voz en cantonés: integracion en pipelines de ASR para transcribir consultas telefonicas antes de pasarlas a un sistema de clasificacion o a un LLM.
- Investigacion linguistica y corpus de cantonés: generacion de transcripciones de habla leida para estudios de fonetica, lexico o evaluacion de modelos de ASR.
- Evaluacion comparativa de ASR en cantonés: el modelo sirve como referencia de ajuste fino sobre Common Voice `zh-HK` para medir mejoras frente a Whisper zero-shot en tareas de reconocimiento de habla leida.
- Inferencia en CPU sin GPU: gracias a la conversion CTranslate2 int8 y faster-whisper, se puede desplegar en servidores sin acelerador grafico para transcripcion por lotes de audio corto.

## Benchmarks y rendimiento

CER = character error rate (menor es mejor). Texto normalizado antes de evaluar: sin puntuacion, simplificado a tradicional de Hong Kong (OpenCC `s2hk`) y variantes unificadas.

Conjunto de validacion (500 enunciados del split oficial `dev`):

| Modelo | CER |
|---|---|
| Este modelo (mejor checkpoint, paso 3500) | 10,71 % |

Split oficial `test` completo (5.604 enunciados, 1.241 hablantes; faster-whisper int8, beam size 5):

| Modelo | CER |
|---|---|
| whisper-tiny (zero-shot) | 58,8 % |
| whisper-base (zero-shot) | 47,3 % |
| whisper-small (zero-shot) | 37,0 % |
| Este modelo | 10,2 % |

Fuera de dominio: habla cantonesa real (WSYue-ASR-eval, conjunto corto; 500 enunciados aleatorios fijos; ambos lados convertidos a simplificado para la evaluacion):

| Modelo | CER |
|---|---|
| whisper-small (zero-shot) | 42,2 % |
| Este modelo | 21,8 % |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1 GB para los pesos (242 M de parametros) mas overhead de activaciones y buffers de audio; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM (GTX 1050 Ti, RTX 2060, RTX 3060, RTX 4090, A100, H100). El entrenamiento se realizo en una NVIDIA T4.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas, e incluso en CPU mediante CTranslate2 int8.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), faster-whisper con el repo `Ming224/whisper-small-cantonese-ct2`, y cualquier runtime compatible con CTranslate2. No se mencionan vLLM, TGI ni Ollama (no aplican a un modelo ASR).
- Latencia y throughput: no disponibles en la informacion proporcionada. El entrenamiento completo de 4.000 pasos en una T4 tardo aproximadamente 2 h 50 min.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CER en test `zh-HK` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-tiny (zero-shot) | 39 M | no disponible | 58,8 % | MIT (OpenAI Whisper) | Hugging Face |
| whisper-base (zero-shot) | 74 M | no disponible | 47,3 % | MIT (OpenAI Whisper) | Hugging Face |
| whisper-small (zero-shot) | 242 M | no disponible | 37,0 % | MIT (OpenAI Whisper) | Hugging Face |
| Ming224/whisper-small-cantonese | 242 M | no disponible | 10,2 % | Apache 2.0 | Hugging Face |

En el conjunto fuera de dominio WSYue-ASR-eval, whisper-small zero-shot obtiene 42,2 % de CER frente al 21,8 % de este modelo. La comparativa se limita a variantes de Whisper porque la informacion disponible no incluye otros modelos de ASR en cantonés.

## Limitaciones y advertencias

- Entrenado solo con habla leida corta (mediana de 3,7 s): no cubre conversacion espontanea, ruido de fondo ni grabaciones largas. El audio largo debe dividirse (por ejemplo, con un VAD) antes de transcribir.
- El rendimiento en habla espontanea es claramente peor que en habla leida; las particulas finales de frase (啊, 啦, 呢) se omiten o se escriben de forma distinta con frecuencia.
- Los errores restantes son sobre todo homofonos, especialmente en nombres propios y toponimos.
- La salida no tiene puntuacion porque los objetivos de entrenamiento se normalizaron.
- Los hablantes de Common Voice no estan equilibrados por genero ni edad; el rendimiento en grupos infrarrepresentados puede ser inferior.
- El modelo no tiene token de idioma dedicado a cantonés: debe invocarse con `language="zh"`; usar otro valor puede degradar la transcripcion.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El modelo se desarrollo como proyecto de curso, con 66 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion en produccion a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ming224/whisper-small-cantonese
- Conversion CTranslate2 int8: https://huggingface.co/Ming224/whisper-small-cantonese-ct2
- Modelo base: https://huggingface.co/openai/whisper-small
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Dataset de evaluacion WSYue-ASR-eval: https://huggingface.co/datasets/ASLP-lab/WSYue-ASR-eval

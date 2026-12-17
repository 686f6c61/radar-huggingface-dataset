# Ming224/whisper-small-cantonese-ct2

## Resumen

Whisper-small-cantonese-ct2 es un modelo de reconocimiento automático del habla (ASR) especializado en cantonés de Hong Kong, publicado por el usuario Ming224 como proyecto de curso de la asignatura IEMS5726A Data Science in Practice (CUHK, 2026–27 Term 1). Se trata de un ajuste fino de openai/whisper-small (242 millones de parámetros) sobre el subconjunto `zh-HK` de Mozilla Common Voice 27.0, convertido posteriormente a CTranslate2 en int8 para su uso con faster-whisper.

El problema que resuelve es concreto: Whisper original no dispone de token de idioma para el cantonés y, cuando se le fuerza con `language="zh"`, tiende a transcribir el habla cantonesa en mandarín estándar (por ejemplo, escribiendo 在、不、的 en lugar de 喺、唔、嘅). Este ajuste produce texto en caracteres tradicionales de Hong Kong y respeta las partículas y caracteres coloquiales del cantonés, reduciendo el CER del 37,0 % del modelo base en el split de test oficial al 10,2 %.

Su relevancia práctica radica en el tamaño reducido (237 MB en int8) y en el rendimiento en CPU: aproximadamente 0,4 veces el tiempo real en un portátil, lo que permite desplegar transcripción de cantonés sin GPU. La licencia Apache 2.0 y el formato CTranslate2 facilitan su integración en pipelines de faster-whisper.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper-small de OpenAI) |
| Parametros totales | 242 millones (todos ajustados en el fine-tuning) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper-small usa ventanas de audio de 30 s; la model card no explicita la longitud de contexto en tokens) |
| Tipos de cuantizacion | int8 (convertido a CTranslate2); el checkpoint original en safetensors esta disponible en Ming224/whisper-small-cantonese |
| Idiomas soportados | yue (cantonés), zh (chino); debe invocarse con `language="zh"` porque Whisper-small no tiene token dedicado de cantonés |
| Licencia | Apache 2.0 |
| Formato de pesos | CTranslate2 (model.bin y ficheros asociados); el modelo base ajustado sin convertir esta en formato Hugging Face/safetensors |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-small, un transformer encoder-decoder de 242 millones de parámetros con entrada de audio de 30 segundos. El ajuste fino se realizó sobre 19.942 clips validados de Mozilla Common Voice 27.0, locale `zh-HK` (licencia CC0-1.0), que suman 22,6 horas y 303 hablantes. Para evitar fugas de datos, se excluyeron del entrenamiento los hablantes y las frases presentes en los splits oficiales `dev` y `test`. Además, se limitó a un máximo de 5 grabaciones por frase y 20 minutos por hablante para equilibrar el conjunto.

El entrenamiento consistió en 4.000 pasos (aproximadamente 3,2 épocas) con batch efectivo de 16 (8 × 2 de acumulación de gradiente), learning rate de 1e-5 con 500 pasos de warm-up y decaimiento lineal, en precisión fp16 sobre una única NVIDIA T4 (Google Colab) durante unas 2 horas y 50 minutos. El mejor checkpoint se obtuvo en el paso 3.500. El texto objetivo se normalizó sin puntuación y en caracteres tradicionales de Hong Kong. Posteriormente, el checkpoint se convirtió a CTranslate2 en int8 para su uso con faster-whisper, reduciendo el tamaño del repositorio a 0,2 GB.

## Capacidades

- Transcripción de voz a texto en cantonés de Hong Kong, con salida en caracteres tradicionales y respeto por los caracteres coloquiales (喺、唔、嘅、佢、哋), que el modelo base tiende a sustituir por equivalentes en mandarín.
- Reconocimiento de habla cantonesa leída y, con menor precisión, habla espontánea con muletillas y cambio de código.
- Funcionamiento en CPU con cuantización int8 mediante faster-whisper, con un rendimiento aproximado de 0,4× tiempo real en un portátil.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente ASR.
- No dispone de modo de pensamiento, visión ni audio de salida; la entrada es audio y la salida es texto.
- Soporte multilingüe limitado a yue y zh; no se ha entrenado para otros idiomas.

## Casos de uso

- Transcripción de contenido audiovisual en cantonés: subtitulado de vídeos, pódcast o entrevistas en cantonés de Hong Kong. El modelo genera texto en caracteres tradicionales con partículas coloquiales, lo que evita la corrección manual necesaria cuando Whisper base transcribe en mandarín.
- Atención al cliente en call centers de Hong Kong: transcripción de llamadas grabadas en CPU con faster-whisper, dado que el modelo funciona a 0,4× tiempo real en un portátil y no requiere GPU para volúmenes moderados.
- Archivado y búsqueda de audio histórico: digitalización de grabaciones en cantonés para indexación y búsqueda textual. La ventana de audio de 30 s de Whisper permite procesar ficheros largos por fragmentos.
- Evaluación lingüística y corpus de investigación: generación de transcripciones para estudios sociolingüísticos del cantonés, aprovechando que el modelo respeta los caracteres coloquiales con una tasa de acierto aproximada del 93 %.
- Integración en aplicaciones de notas de voz: transcripción local en dispositivos sin GPU mediante faster-whisper con `compute_type="int8"`, adecuada para apps de escritorio o móviles que priorizan privacidad.
- Prototipado de asistentes de voz para cantonés: pipeline ASR + LLM + TTS donde este modelo actúa como primera etapa, con la advertencia de que el texto de salida no lleva puntuación y debe normalizarse antes de pasarlo a etapas posteriores.
- Evaluación comparativa de sistemas ASR: referencia para medir la mejora de modelos de cantonés frente a Whisper zero-shot en el split de test de Common Voice.

## Benchmarks y rendimiento

CER (character error rate, menor es mejor). Texto normalizado antes de puntuar: puntuación eliminada, simplificado → tradicional de Hong Kong (OpenCC `s2hk`), variantes unificadas.

Conjunto de validación (500 enunciados del split oficial `dev`): 10,71 % CER (mejor checkpoint, paso 3.500).

Split oficial completo de `test` (5.604 enunciados, 1.241 hablantes; faster-whisper, int8, beam size 5):

| Modelo | CER |
|---|---|
| whisper-tiny (zero-shot) | 58,8 % |
| whisper-base (zero-shot) | 47,3 % |
| whisper-small (zero-shot) | 37,0 % |
| Este modelo | 10,2 % |

Fuera de dominio: habla cantonesa real (WSYue-ASR-eval, conjunto corto — vlogs, noticias, conversación con muletillas y cambio de código; 500 enunciados aleatorios fijos; ambos lados convertidos a simplificado antes de puntuar):

| Modelo | CER |
|---|---|
| whisper-small (zero-shot) | 42,2 % |
| Este modelo | 21,8 % |

El modelo base zero-shot escribe los caracteres coloquiales como equivalentes en mandarín; el ajustado los acierta aproximadamente el 93 % de las veces.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en int8 ocupa 237 MB de pesos y puede ejecutarse en CPU con unos pocos GB de RAM.
- GPU recomendadas: no necesarias; el entrenamiento se hizo en una NVIDIA T4 (Colab). Para inferencia en GPU, cualquier tarjeta con soporte CUDA y al menos 1–2 GB de VRAM es suficiente.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer (RTX 3060, RTX 4090, etc.), aunque el caso de uso principal es CPU.
- Opciones de despliegue: faster-whisper (librería de referencia, con `device="cpu"` y `compute_type="int8"`), CTranslate2 directamente; el checkpoint original en safetensors puede servirse con transformers o convertirse a otros formatos.
- Latencia y throughput: aproximadamente 0,4× tiempo real en CPU de portátil con int8 según la model card. No se publican cifras de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | CER test (Common Voice zh-HK) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whisper-small (zero-shot) | 242 M | Ventana de 30 s | 37,0 % | Apache 2.0 | Hugging Face (openai/whisper-small) |
| whisper-base (zero-shot) | 74 M | Ventana de 30 s | 47,3 % | Apache 2.0 | Hugging Face (openai/whisper-base) |
| whisper-tiny (zero-shot) | 39 M | Ventana de 30 s | 58,8 % | Apache 2.0 | Hugging Face (openai/whisper-tiny) |
| Este modelo (whisper-small-cantonese-ct2) | 242 M | Ventana de 30 s | 10,2 % | Apache 2.0 | Hugging Face (Ming224/whisper-small-cantonese-ct2) |

Frente a los modelos zero-shot de la misma familia, este ajuste reduce el CER de 37,0 % a 10,2 % en el test oficial y de 42,2 % a 21,8 % en habla cantonesa real fuera de dominio. No se dispone de datos comparativos con otros modelos ASR específicos de cantonés en la información proporcionada.

## Limitaciones y advertencias

- Entrenado solo con habla leída y corta (mediana de 3,7 s); la conversación espontánea, el ruido de fondo y las grabaciones largas no están cubiertas. El audio largo debe dividirse (por ejemplo, con un VAD) antes de transcribir.
- El rendimiento en habla espontánea es claramente inferior al de habla leída: las partículas finales de frase (啊、啦、呢…) se omiten o se escriben de forma distinta.
- La salida no incluye puntuación porque los objetivos de entrenamiento se normalizaron sin ella.
- Los errores restantes son mayoritariamente homófonos, especialmente en nombres de lugares y nombres propios.
- Los hablantes de Common Voice no están equilibrados por género ni edad; el rendimiento en grupos infrarrepresentados puede ser menor.
- Debe invocarse con `language="zh"`; Whisper-small no tiene token de idioma cantonés.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar las condiciones de los datos de entrenamiento (Common Voice CC0-1.0) y del modelo base.
- Es un modelo de curso académico con 326 descargas y 0 likes; no hay garantía de mantenimiento ni de soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ming224/whisper-small-cantonese-ct2
- Modelo base ajustado (sin convertir a CTranslate2): https://huggingface.co/Ming224/whisper-small-cantonese
- Modelo base original: https://huggingface.co/openai/whisper-small
- faster-whisper: https://github.com/SYSTRAN/faster-whisper
- Dataset WSYue-ASR-eval: https://huggingface.co/datasets/ASLP-lab/WSYue-ASR-eval
- Mozilla Common Voice: https://commonvoice.mozilla.org/

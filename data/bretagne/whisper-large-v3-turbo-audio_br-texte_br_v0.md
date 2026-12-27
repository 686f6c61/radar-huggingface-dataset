# Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0

## Resumen

Whisper large-v3-turbo audio_br-texte_br_v0 es un ajuste fino (fine-tuning) de whisper-large-v3-turbo de OpenAI, publicado por el usuario Bretagne en agosto de 2025, especializado en reconocimiento automático del habla (ASR) para el idioma bretón. El modelo parte de los 809 millones de parámetros de la arquitectura Whisper large-v3-turbo y se ha entrenado sobre aproximadamente 700 horas equivalentes de audio en bretón, procedentes de una colección de datasets reutilizada durante unas 8 épocas.

El autor lo presenta explícitamente como una experiencia o versión 0 destinada a establecer una línea base (baseline) para ASR en bretón, un idioma con muy pocos recursos anotados. El modelo reporta un WER de 4,516 sobre el split de test de Common Voice 22.0 en bretón, aunque el propio autor advierte de que este resultado puede reflejar sobreajuste a los datos de entrenamiento más que una capacidad real de generalización.

Su relevancia radica en que demuestra que es viable adaptar un modelo Whisper multilingüe a un idioma de bajos recursos con un presupuesto de cómputo muy limitado (menos de 40 horas de GPU A100), y sirve como punto de partida para futuras iteraciones (el autor ya publica una versión v2).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para speech-to-text) |
| Parametros totales | 808.878.080 (~809M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | bretón (br) |
| Licencia | MIT (según la model card; el campo de licencia del Hub figura como no disponible) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder diseñado para transcripción de audio, en su variante large-v3-turbo, que reduce el número de capas del decoder respecto a large-v3 manteniendo el encoder. El modelo base fue entrenado por OpenAI sobre millones de horas de audio multilingüe (el autor cita 5M de horas para large-v3-turbo, frente a las 700K de distil-whisper).

El ajuste fino se realizó sobre aproximadamente 700 horas equivalentes de audio en bretón, extraídas de la colección de datasets de ASR en bretón del propio autor y vistas unas 8 épocas. Los datos se agruparon en paquetes de 30 segundos antes de alimentar al modelo, siguiendo la observación de los autores de distil-whisper de que secuencias de esa longitud mejoran los resultados. El entrenamiento se llevó a cabo en una A100 PCIe de 40/80 GB durante 38 h 52 min, con una huella estimada de 195 g de CO2 equivalente. No se menciona el uso de RLHF, DPO ni otras técnicas de alineación.

## Capacidades

- Transcripción de voz a texto (automatic-speech-recognition) en bretón.
- Reconocimiento de audio de hasta 30 segundos por segmento, con la posibilidad de encadenar segmentos para audios más largos mediante el pipeline de Hugging Face.
- Hereda las capacidades multilingües latentes del modelo base Whisper large-v3-turbo, aunque el ajuste se ha especializado exclusivamente en bretón.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento (thinking), ya que no es un modelo de lenguaje generativo de propósito general sino un modelo ASR.
- No se documenta capacidad de visión ni de audio más allá de la transcripción.

## Casos de uso

- Transcripción de archivos de audio en bretón: el modelo puede procesar grabaciones de hasta 30 segundos por segmento y encadenarse para audios más largos, siendo adecuado para digitalizar entrevistas, programas de radio o archivos orales en bretón.
- Pseudo-etiquetado de corpus sin transcripción: tal como propone el propio autor, el modelo puede usarse para generar transcripciones automáticas de audio libre de derechos sin anotar, ampliando así el conjunto de datos disponible para futuros entrenamientos.
- Línea base para investigación en ASR de bajos recursos: sirve como punto de comparación (baseline) para medir mejoras de futuros modelos o técnicas en bretón, dado su WER documentado en Common Voice 22.0.
- Subtitulado automático de contenido audiovisual en bretón: puede integrarse en flujos de generación de subtítulos para vídeos o podcasts en esta lengua, con revisión humana posterior dada la tasa de error.
- Evaluación de calidad de datasets de voz: el modelo permite detectar discrepancias entre transcripciones y audio en corpus existentes, ayudando a depurar conjuntos de datos.
- Prototipado de asistentes de voz en bretón: aunque no es un modelo conversacional, puede combinarse con un LLM para construir un pipeline de reconocimiento de voz + generación de respuesta en aplicaciones de accesibilidad o atención en bretón.

## Benchmarks y rendimiento

| Metrica | Valor | Dataset |
|---|---|---|
| WER | 4,516 | Common Voice 22.0 (split de test, bretón) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 3,2 GB para los 809M de parámetros, más overhead de activaciones y del pipeline.
- VRAM estimada en fp16/bf16: aproximadamente 1,6-2 GB, lo que permite ejecución en GPUs consumer.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para inferencia; el entrenamiento se realizó en A100 PCIe 40/80 GB.
- Cabe en GPU consumer: sí, en la mayoría de GPUs modernas con 4 GB o más de VRAM.
- Opciones de despliegue: pipeline de Hugging Face Transformers (AutoModelForSpeechSeq2Seq + AutoProcessor), así como las integraciones habituales de Whisper (faster-whisper, whisper.cpp) si se convierten los pesos a los formatos correspondientes, aunque no se documenta explícitamente en la model card.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0 | ~809M | 30 s/segmento | bretón | MIT (según model card) | Hugging Face |
| openai/whisper-large-v3-turbo | ~809M | 30 s/segmento | multilingüe (incluye bretón de forma limitada) | MIT | Hugging Face |
| distil-whisper (Gandhi et al.) | ~756M | 30 s/segmento | inglés | MIT | Hugging Face |
| Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2 | no disponible | 30 s/segmento | bretón | no disponible | Hugging Face (versión posterior) |

El modelo se diferencia de whisper-large-v3-turbo en que está especializado en bretón y ajustado con datos adicionales de ese idioma, mientras que el modelo base de OpenAI ofrece cobertura multilingüe pero con rendimiento limitado en bretón. Frente a distil-whisper, la diferencia clave es el idioma (inglés frente a bretón) y el número de horas de entrenamiento. La versión v2 del mismo autor es la evolución natural de esta v0.

## Limitaciones y advertencias

- Riesgo de sobreajuste: el autor advierte explícitamente de que el modelo ha visto los datos de entrenamiento unas 8 épocas, por lo que el WER de 4,516 en Common Voice 22.0 puede no reflejar su capacidad real de generalización a audio nuevo.
- Es una versión 0 experimental: el propio autor lo describe como una experiencia para establecer una línea base, sin "pretensión particular".
- Sesgos conocidos: no disponibles en la información proporcionada; al entrenarse con un corpus limitado de bretón, es probable que el rendimiento varíe según el acento, la edad o el dominio del hablante.
- Limitaciones de contexto: la ventana de audio es de 30 segundos por segmento, por lo que audios más largos requieren segmentación y encadenamiento.
- Limitaciones de idioma: el ajuste se ha realizado exclusivamente en bretón; el comportamiento en otros idiomas no está documentado.
- Restricciones de licencia: la model card indica licencia MIT, pero el campo de licencia del Hub figura como no disponible; conviene verificar antes de uso comercial.
- Caveat para producción: dada su naturaleza experimental y el posible sobreajuste, no se recomienda su uso en producción sin una evaluación exhaustiva sobre datos propios y sin revisión humana de las transcripciones.
- La model card incluye un ejemplo de código con el identificador "Bretagne/whisper-large-v3-turbo-breton", que no coincide con el ID real del repositorio; hay que usar el ID correcto al cargar el modelo.

## Enlaces

- Hugging Face: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v0
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset Common Voice 22.0 en bretón: https://huggingface.co/datasets/Bretagne/common_voice_22.0_br
- Colección de datasets de ASR en bretón: https://huggingface.co/collections/Bretagne/br-audio-finetuning-asr-en-breton-67a27f1fcf9d856beb5c97b9
- Repositorio distil-whisper: https://github.com/huggingface/distil-whisper
- Paper de Whisper (Radford et al., 2022): https://arxiv.org/abs/2212.04356
- Paper de impacto ambiental (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact#compute
- Versión posterior v2: https://huggingface.co/Bretagne/whisper-large-v3-turbo-audio_br-texte_br_v2

# ArthurYeghinyan/w2v-bert-2.0-armenian

## Resumen

w2v-bert-2.0-armenian es un modelo de reconocimiento automático del habla (ASR) para armenio, desarrollado por ArthurYeghinyan a partir del modelo base facebook/w2v-bert-2.0. El autor ha adaptado la arquitectura Wav2Vec2-BERT (24 capas, dimensión oculta 1024) añadiendo una cabeza CTC de 42 símbolos basada en caracteres para transcribir audio en armenio. El modelo se publica como versión experimental.

Se distribuye a través de Hugging Face con la librería transformers, etiqueta de pipeline automatic-speech-recognition y licencia Apache-2.0. El autor acompaña el modelo de un ecosistema de recursos propios: aproximadamente 7.500 horas de audio armenio sin etiquetar, 695 horas de audio transcrito con particiones de entrenamiento, validación y prueba, subconjuntos por fuente (noticias, televisión, comedia) y un corpus legal en armenio.

El modelo es relevante porque el armenio es un idioma con recursos limitados en ASR; esta adaptación aprovecha un backbone preentrenado multilingüe de 580 millones de parámetros y datos específicos del idioma. No obstante, su carácter experimental, la ausencia de benchmarks publicados y el gran tamaño del repositorio (113,8 GB) obligan a evaluar con cautela su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Wav2Vec2-BERT (24 capas, dimensión oculta 1024) con cabeza CTC de 42 símbolos |
| Parametros totales | 580.535.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de audio; no se indica ventana de entrada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio (hy) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de facebook/w2v-bert-2.0, un backbone de extracción de características de audio basado en Wav2Vec2-BERT con 24 capas y dimensión oculta de 1024, que en su versión original se preentrena de forma autosupervisada sobre audio multilingüe. Sobre ese backbone, el autor ha añadido una cabeza de clasificación CTC con 42 símbolos basados en caracteres para el armenio, siguiendo el enfoque estándar de Wav2Vec2BertForCTC de transformers. El modelo se carga con AutoProcessor y Wav2Vec2BertForCTC y trabaja con audio a 16 kHz.

La model card no detalla el número exacto de tokens de audio, la composición del dataset de ajuste ni si hubo etapas de entrenamiento supervisado adicionales. Los recursos asociados del autor indican que dispone de unas 695 horas de audio armenio transcrito con particiones train/validation/test y unas 7.500 horas de audio sin etiquetar segmentado con VAD a 16 kHz, lo que sugiere un posible uso de esas horas sin etiquetar en una fase autosupervisada, aunque el autor no lo confirma explícitamente. No consta información sobre RLHF, DPO ni innovaciones técnicas adicionales como decodificación especulativa.

## Capacidades

- Reconocimiento automático del habla en armenio a partir de audio de 16 kHz, con decodificación CTC por caracteres.
- Extracción de características de audio mediante el backbone Wav2Vec2-BERT, según las etiquetas del repositorio.
- Generación de transcripciones en armenio con un vocabulario de 42 símbolos basado en caracteres.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al armenio (hy); no se declara soporte de otros idiomas.
- Capacidades especiales adicionales: no disponible.

## Casos de uso

- Transcripción automática de reuniones y entrevistas en armenio: el modelo convierte grabaciones de 16 kHz en texto transcrito, útil para generar actas o subtítulos, siempre que se acepte su carácter experimental.
- Subtitulado de contenido audiovisual armenio: puede procesar audio de televisión, noticias o comedia (fuentes presentes en los datasets del autor) para producir subtítulos en armenio.
- Archivado y búsqueda de audio histórico: transcripción de grabaciones archivísticas para permitir búsquedas por texto sobre material sonoro en armenio.
- Dictado por voz en aplicaciones armenias: integrado como motor ASR en aplicaciones de escritorio o móvil mediante la librería transformers, con audio a 16 kHz.
- Análisis de llamadas y atención al cliente en armenio: transcripción de conversaciones para posterior análisis de calidad o extracción de información.
- Investigación en ASR para idiomas de bajos recursos: el modelo y sus datasets asociados sirven como línea base para experimentos de ajuste fino con Wav2Vec2-BERT en armenio.
- Generación de datos para entrenamiento de modelos TTS: las transcripciones generadas pueden servir como pares texto-audio, junto con los recursos speecht5-tts-armenian y f5-tts-armenian-preview del mismo autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): alrededor de 2,3 GB para los 580 millones de parámetros, sin contar activaciones ni el procesador. En fp16 o bf16, se reduce a aproximadamente 1,2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en fp16; para procesamiento por lotes o mayor throughput, GPU como A100, H100 o RTX 4090 son adecuadas.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4090) usando fp16 o cuantización si estuviera disponible.
- Opciones de despliegue: transformers (Wav2Vec2BertForCTC) de forma nativa; no se mencionan soportes específicos de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| w2v-bert-2.0-armenian | 580,5 M | audio 16 kHz, longitud no disponible | sin benchmarks publicados; experimental | Apache-2.0 | Hugging Face |
| whisper-medium-armenian (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| whisper-small-armenian (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| fastconformer-armenian (mismo autor) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se han encontrado en la información disponible benchmarks ni comparativas cuantitativas con modelos ASR alternativos para armenio.

## Limitaciones y advertencias

- Modelo marcado explícitamente como experimental por el autor; no se recomienda su uso en producción sin una evaluación propia.
- Ausencia total de benchmarks publicados: no hay métricas de WER, CER ni comparativas que permitan estimar la calidad de transcripción.
- Sesgos conocidos: no disponible; el ajuste se ha realizado sobre datos del autor (noticias, televisión, comedia), lo que puede introducir sesgos de dominio y registro.
- Riesgo de alucinación en la transcripción CTC: posible generación de caracteres incorrectos o vacíos en audio ruidoso o fuera de dominio.
- Limitación de idioma: solo armenio; el vocabulario CTC de 42 símbolos basado en caracteres no cubre otros idiomas ni, presumiblemente, todos los signos o variantes del armenio.
- Tamaño del repositorio de 113,8 GB: indica la presencia de artefactos adicionales (posiblemente pesos en múltiples formatos); conviene verificar qué archivos se descargan antes de usar.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor ofrece soporte comercial y licencias de datos por contacto (evanroubert@gmail.com); el modelo base facebook/w2v-bert-2.0 es MIT.
- No se documentan requisitos de normalización de audio ni el formato exacto del vocabulario; el ejemplo de uso exige audio a 16 kHz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArthurYeghinyan/w2v-bert-2.0-armenian
- Modelo base: https://huggingface.co/facebook/w2v-bert-2.0
- Dataset de audio sin etiquetar: https://huggingface.co/datasets/ArthurYeghinyan/armenian-speech-unlabeled
- Dataset de audio transcrito: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-transcribed
- Subconjunto de noticias: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-news
- Subconjunto de televisión: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-tv
- Subconjunto de comedia: https://huggingface.co/datasets/ArthurYeghinyan/armenian-asr-comedy
- Corpus legal armenio: https://huggingface.co/datasets/ArthurYeghinyan/armenian-legal-corpus
- whisper-medium-armenian: https://huggingface.co/ArthurYeghinyan/whisper-medium-armenian
- whisper-small-armenian: https://huggingface.co/ArthurYeghinyan/whisper-small-armenian
- fastconformer-armenian: https://huggingface.co/ArthurYeghinyan/fastconformer-armenian
- speecht5-tts-armenian: https://huggingface.co/ArthurYeghinyan/speecht5-tts-armenian
- f5-tts-armenian-preview: https://huggingface.co/ArthurYeghinyan/f5-tts-armenian-preview

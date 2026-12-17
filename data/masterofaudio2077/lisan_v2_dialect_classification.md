# masterofaudio2077/Lisan_v2_Dialect_Classification

## Resumen

Lisan v2 (لسان) es un modelo de clasificación de dialectos árabes a partir de audio, desarrollado por el usuario masterofaudio2077 y publicado en Hugging Face bajo licencia Apache 2.0. Se trata de un fine-tuning del encoder de CohereLabs/cohere-transcribe-2.0-nano, con 358 millones de parámetros, que predice 19 dialectos regionales árabes o árabe estándar moderno (MSA) a partir de una entrada de voz.

El modelo resuelve el problema de la identificación del dialecto hablado (spoken dialect identification), una tarea relevante para sistemas de ASR multi-dialecto, enrutamiento de llamadas, moderación de contenido y análisis sociolingüístico. Es la versión reducida de Lisan v1 (1.900 millones de parámetros): con aproximadamente una quinta parte de los parámetros, Lisan v2 obtiene un macro-F1 de 92,02 en el conjunto de test balanceado de ADI, por encima del 88,90 de v1, y mantiene alrededor del 96 % del macro-F1 de v1 en el conjunto fuera de dominio NADI 2025 SLID (67,07 frente a 69,69 en 20 clases).

Su relevancia actual radica en que combina un tamaño compacto (358 M de parámetros, repo de 1,4 GB) con un rendimiento que supera al de todos los modelos abiertos comparados en la tabla de NADI 2025 SLID 20-way, lo que lo hace viable para despliegue en producción con recursos moderados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder transformer (fine-tuning del encoder de CohereLabs/cohere-transcribe-2.0-nano) |
| Parámetros totales | 358 millones |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Árabe (ar) y 19 dialectos/variedades etiquetados: arb, arz, acm, apc, arq, ary, aeb, ayl, apd, afb, acx, entre otros |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Modelo base | CohereLabs/cohere-transcribe-2.0-nano |
| Tamaño del repositorio | 1,4 GB |
| Librería | transformers (custom_code) |
| Datasets de entrenamiento | ArabicSpeech/ADI17, ArabicSpeech/ADI20 |

## Arquitectura y entrenamiento

Lisan v2 se construye mediante fine-tuning del encoder de CohereLabs/cohere-transcribe-2.0-nano, un modelo de transcripción de voz. La cabeza de clasificación se entrena para predecir 20 clases (19 dialectos regionales árabes más árabe estándar moderno). El checkpoint seleccionado es el paso 26.500, elegido por macro-F1 en el conjunto de desarrollo.

El entrenamiento utiliza los datasets ArabicSpeech/ADI17 y ArabicSpeech/ADI20, orientados a identificación de dialecto árabe. El extractor de características propio del modelo difiere del de Lisan v1 únicamente en el parámetro de dither (1e-5 en v1, 0.0 en v2). No se dispone de información sobre el número total de tokens de audio procesados, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card no lo detalla.

## Capacidades

- Clasificación de dialecto árabe hablado en 20 clases: 19 dialectos regionales (egipcio, levantino, del Golfo, magrebí, marroquí, tunecino, argelino, iraquí, sudanés, etc.) más árabe estándar moderno (MSA).
- Identificación de variedades como darija marroquí y MSA.
- Procesamiento de audio de voz como entrada (pipeline audio-classification).
- Funciona como clasificador de una sola etiqueta por clip de audio.
- No dispone de capacidades de generación de texto, tool calling, agentes, visión ni razonamiento multi-paso, al ser un modelo de clasificación.

## Casos de uso

- Enrutamiento de atención al cliente: el modelo clasifica el dialecto del hablante en la llamada entrante y permite dirigir la conversación a agentes o modelos ASR especializados en ese dialecto (por ejemplo, egipcio frente a magrebí), mejorando la precisión de la transcripción posterior.
- Sistemas ASR multi-dialecto: como etapa previa a un sistema de reconocimiento de voz, Lisan v2 selecciona el modelo o adaptador de ASR adecuado para el dialecto detectado, lo que reduce errores de transcripción en variedades no estándar.
- Moderación y análisis de contenido en plataformas de audio: clasificación automática de grandes volúmenes de audio árabe para segmentar por región dialectal y detectar contenido dirigido a mercados específicos.
- Investigación sociolingüística: análisis de corpus de audio para estudiar la distribución de dialectos en grabaciones, con un macro-F1 de 92,02 en el test balanceado de ADI.
- Indexación y búsqueda de archivos de audio: etiquetado automático de grabaciones por dialecto para facilitar búsquedas y filtrado en archivos de medios.
- Detección de idioma hablado en pipelines de preprocesamiento: como filtro previo para confirmar que un audio está en árabe y determinar su variedad antes de aplicar modelos de traducción o subtitulado.
- Evaluación de calidad en centros de contacto: clasificación de llamadas por dialecto para auditar la cobertura lingüística de los servicios y detectar sesgos en la atención.

## Benchmarks y rendimiento

Resultados en el conjunto de test balanceado de ADI (20.000 clips, 20 salidas):

| Rank | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Lisan v2 | 20.000 | 20 | 92,22 % | 92,02 % | 0,0409 |
| 2 | Lisan v1 | 20.000 | 20 | 89,03 % | 88,90 % | 0,0577 |

Resultados en el test oficial ADI17 (12.150 clips):

| Rank | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Elyadata/ADI-whisper-ADI17 | 12.150 | 17 | 95,39 % | 95,33 % | 0,0246 |
| 2 | Elyadata/ADI-whisper-ADI20 | 12.150 | 20 | 92,40 % | 94,25 % | 0,0391 |
| 3 | IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 12.150 | 18 | 91,41 % | 91,50 % | 0,0456 |
| 4 | Lisan v2 | 12.150 | 20 | 91,56 % | 91,34 % | 0,0451 |
| 5 | Lisan v1 | 12.150 | 20 | 89,64 % | 89,79 % | 0,0548 |
| 6 | NAMAA-Space/nadi26-adi20-whisper-small | 12.150 | 20 | 88,87 % | 89,22 % | 0,0591 |
| 7 | mesoj8/whisper-large-v3-arabic-dialect-30s | 12.150 | 17 | 85,42 % | 85,19 % | 0,0769 |

Resultados en el test oficial ADI20 (2.307 clips):

| Rank | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Lisan v2 | 2.307 | 20 | 89,55 % | 93,06 % | No disponible |

Comparativa fuera de dominio en NADI 2025 SLID (25.600 clips de adaptación, 20 clases):

| Rank | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Lisan v1 | 25.600 | 20 | 63,80 % | 69,69 % | 0,1873 |
| 2 | Lisan v2 | 25.600 | 20 | 61,47 % | 67,07 % | 0,1998 |
| 3 | Elyadata/ADI-whisper-ADI17 | 25.600 | 8 | 66,98 % | 62,56 % | 0,1887 |
| 4 | Elyadata/ADI-whisper-ADI20 | 25.600 | 8 | 64,54 % | 62,42 % | 0,2026 |
| 5 | mesoj8/whisper-large-v3-arabic-dialect-30s | 25.600 | 8 | 56,62 % | 54,85 % | 0,2479 |
| 6 | NAMAA-Space/nadi26-adi20-whisper-small | 25.600 | 8 | 57,44 % | 54,21 % | 0,2432 |
| 7 | IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 25.600 | 8 | 58,16 % | 53,38 % | 0,2391 |

Comparativa fuera de dominio en NADI 2025 SLID (25.600 clips, 8 clases restringidas a los ocho dialectos SLID):

| Rank | Modelo | Clips | Salidas | Accuracy | Macro-F1 | Cavg |
|---:|---|---:|---:|---:|---:|---:|
| 1 | Lisan v1 | 25.600 | 8 | 76,14 % | 72,77 % | 0,1363 |
| 2 | Lisan v2 | 25.600 | 8 | 72,77 % | 69,14 % | 0,1556 |
| 3 | Elyadata/ADI-whisper-ADI17 | 25.600 | 8 | 66,98 % | 62,56 % | 0,1887 |
| 4 | Elyadata/ADI-whisper-ADI20 | 25.600 | 8 | 64,54 % | 62,42 % | 0,2026 |
| 5 | mesoj8/whisper-large-v3-arabic-dialect-30s | 25.600 | 8 | 56,62 % | 54,85 % | 0,2479 |
| 6 | NAMAA-Space/nadi26-adi20-whisper-small | 25.600 | 8 | 57,44 % | 54,21 % | 0,2432 |
| 7 | IbrahimAmin/hubert-arabic-spoken-dialect-classifier | 25.600 | 8 | 58,16 % | 53,38 % | 0,2391 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada. Con 358 millones de parámetros y pesos en safetensors (repo de 1,4 GB), la inferencia en FP32 ocuparía aproximadamente 1,4 GB de pesos, y en FP16/BF16 alrededor de 0,7 GB, más el overhead del extractor de características y del runtime de transformers.
- GPU recomendadas: no disponible. Por tamaño, el modelo es compatible con GPUs de consumo como RTX 3090, RTX 4090 o RTX 4080, así como con GPUs de datacenter (A100, H100) para procesamiento por lotes.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con 2 GB o más de VRAM en FP16, aunque no se han publicado mediciones oficiales.
- Opciones de despliegue: transformers (librería declarada, con custom_code), y en principio cualquier runtime compatible con safetensors y la arquitectura del encoder de Cohere. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro-F1 ADI17 | Macro-F1 NADI 2025 (20-way) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Lisan v2 | 358 M | No disponible | 91,34 % | 67,07 % | Apache 2.0 | Hugging Face |
| Lisan v1 | 1.900 M | No disponible | 89,79 % | 69,69 % | Apache 2.0 | Hugging Face |
| Elyadata/ADI-whisper-ADI17 | No disponible | No disponible | 95,33 % | 62,56 % (8 salidas) | No disponible | Hugging Face |
| Elyadata/ADI-whisper-ADI20 | No disponible | No disponible | 94,25 % | 62,42 % (8 salidas) | No disponible | Hugging Face |
| IbrahimAmin/hubert-arabic-spoken-dialect-classifier | No disponible | No disponible | 91,50 % | 53,38 % (8 salidas) | No disponible | Hugging Face |
| NAMAA-Space/nadi26-adi20-whisper-small | No disponible | No disponible | 89,22 % | 54,21 % (8 salidas) | No disponible | Hugging Face |
| mesoj8/whisper-large-v3-arabic-dialect-30s | No disponible | No disponible | 85,19 % | 54,85 % (8 salidas) | No disponible | Hugging Face |

## Limitaciones y advertencias

- Sesgos conocidos: no se han documentado sesgos específicos en la información disponible. Al entrenarse con ADI17 y ADI20, el rendimiento puede degradarse en dialectos o acentos poco representados en esos corpus.
- Riesgo de alucinación: al ser un modelo de clasificación (no generativo), no produce texto libre; el riesgo se limita a etiquetas incorrectas, especialmente en audios cortos, ruidosos o con mezcla de dialectos.
- Limitaciones de contexto o idioma: solo cubre árabe y sus variedades dialectales; no soporta otros idiomas. La longitud máxima de audio procesable no está especificada. En el conjunto fuera de dominio NADI 2025 SLID el macro-F1 baja a 67,07 (20-way), lo que indica una caída notable respecto a los tests dentro de dominio (92,02 en el test balanceado).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución. No obstante, el modelo base CohereLabs/cohere-transcribe-2.0-nano tiene su propia licencia que debe verificarse antes de uso comercial.
- Caveats para producción: el modelo requiere custom_code en transformers, lo que puede complicar la integración en algunos entornos. Los resultados de NADI 2025 SLID no son resultados oficiales de leaderboard y no se comprobó el solapamiento entre clips y grabaciones de entrenamiento de ADI. El modelo se publicó en diciembre de 2026 y tiene un historial de uso muy limitado (53 descargas, 2 likes en el momento de la consulta), por lo que no existe validación comunitaria extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masterofaudio2077/Lisan_v2_Dialect_Classification
- Lisan v1: https://huggingface.co/masterofaudio2077/Lisan_Dialect_Classification
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Resultados NADI 2025 de v1: https://huggingface.co/masterofaudio2077/Lisan_Dialect_Classification/resolve/d8c75f1a575109418fb7ac317e7f5880a6fb5db1/head_to_head_nadi2025.csv
- Dataset ADI17: https://huggingface.co/datasets/ArabicSpeech/ADI17
- Dataset ADI20: https://huggingface.co/datasets/ArabicSpeech/ADI20
- Elyadata/ADI-whisper-ADI17: https://huggingface.co/Elyadata/ADI-whisper-ADI17
- Elyadata/ADI-whisper-ADI20: https://huggingface.co/Elyadata/ADI-whisper-ADI20
- IbrahimAmin/hubert-arabic-spoken-dialect-classifier: https://huggingface.co/IbrahimAmin/hubert-arabic-spoken-dialect-classifier
- NAMAA-Space/nadi26-adi20-whisper-small: https://huggingface.co/NAMAA-Space/nadi26-adi20-whisper-small
- mesoj8/whisper-large-v3-arabic-dialect-30s: https://huggingface.co/mesoj8/whisper-large-v3-arabic-dialect-30s
- Referencias arXiv citadas en las etiquetas: arxiv:2511.10070 y arxiv:2603.21900 (no se proporcionan URLs directas en la información disponible)

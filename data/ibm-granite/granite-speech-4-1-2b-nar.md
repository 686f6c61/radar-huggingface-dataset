# ibm-granite/granite-speech-4.1-2b-nar

## Resumen

Granite-Speech-4.1-2B-NAR es un modelo de reconocimiento automático del habla (ASR) no autorreactivo desarrollado por IBM dentro de la familia Granite Speech. En lugar de generar la transcripción token a token como los modelos autorreactivos tradicionales, formula la ASR como una tarea de edición condicional de transcripciones: un codificador CTC produce una hipótesis inicial y un LLM bidireccional la corrige en una sola pasada hacia delante. Esto permite alcanzar una precisión competitiva con una latencia de inferencia muy inferior a la de los alternativas autorreactivas.

El modelo combina un codificador Conformer con CTC, un proyector tipo Q-Former y un editor basado en granite-4.0-1b-base adaptado con LoRA y atención bidireccional. Con unos 2.250 millones de parámetros totales y soporte para inglés, francés, alemán, español y portugués, está pensado para aplicaciones sensibles a la latencia donde el throughput en transcripción masiva es prioritario. Se libera bajo licencia Apache 2.0 y su arquitectura se describe en el paper de NLE (Non-autoregressive LLM-based Editing).

Su relevancia radica en el rendimiento medido: un RTFx de aproximadamente 1.820 en una única GPU H100 con inferencia por lotes (batch size 128), una cifra muy elevada que lo posiciona como opción destacada para transcripción de grandes volúmenes de audio en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ASR no autorreactivo (NLE): codificador Conformer con CTC + Q-Former + LLM bidireccional editor |
| Parámetros totales | 2.254.635.356 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (inferencia documentada en bfloat16) |
| Idiomas soportados | inglés, francés, alemán, español, portugués |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura se compone de tres módulos. Primero, un codificador CTC de 440 millones de parámetros: un Conformer de 16 capas entrenado con CTC sobre objetivos a nivel de carácter, que procesa audio a 16 kHz con características log-mel apiladas (80 bins mel, apilamiento de 2 frames), atención por bloques de 4 segundos y auto-acondicionamiento en la capa 8. Destaca su doble cabeza CTC: además de la salida a nivel de carácter, una cabeza BPE secundaria produce logits CTC sobre el vocabulario de 100K tokens del LLM, usando pooling ponderado por posteriores (ventana de 4) con pesos de importancia derivados de las probabilidades de blank en capas intermedias.

Segundo, un proyector Q-Former de 160 millones de parámetros: un Q-Former de ventana de 2 capas que reduce 5 veces la resolución temporal de las representaciones ocultas concatenadas de las capas 4, 8, 12 y 16 del codificador. Cada ventana de 15 frames se reduce a 3 consultas mediante atención cruzada, lo que resulta en una tasa de embedding acústico de 10 Hz para el LLM. Tercero, el editor LLM de 1.000 millones de parámetros: granite-4.0-1b-base al que se le elimina la máscara de atención causal, habilitando contexto bidireccional, adaptado con LoRA de rango 128 aplicado tanto a las capas de atención como a las MLP. El LLM recibe embeddings de audio concatenados con una hipótesis CTC intercalada y la edita en una única pasada. Los detalles completos del entrenamiento (número de tokens, composición del dataset, uso de RLHF) no están disponibles en la información proporcionada.

## Capacidades

- Transcripción de voz a texto (ASR) en cinco idiomas: inglés, francés, alemán, español y portugués.
- Decodificación en una sola pasada hacia delante (no autorreactiva), sin generación token a token.
- Procesamiento eficiente por lotes para transcripción masiva de audio.
- Pipeline integrado con `transformers` mediante `AutoModel` y `AutoProcessor`, con método `transcribe` de alto nivel.
- A diferencia del modelo hermano autorreactivo granite-speech-4.1-2b, no produce transcripciones con puntuación y mayúsculas garantizadas, ni soporta AST (traducción de voz), reconocimiento sesgado por palabras clave ni japonés.

## Casos de uso

- Transcripción masiva de archivos de audio: con un RTFx de ~1.820 en una H100 con batch size 128, es idóneo para procesar grandes corpus de audio (horas o días de grabación) en tiempo mínimo.
- Generación de subtítulos y captions: la baja latencia permite transcribir vídeo grabado a gran velocidad para generar subtítulos en los cinco idiomas soportados.
- Indexación y búsqueda en archivos de audio: la transcripción rápida habilita la creación de índices de texto sobre bibliotecas de podcast, reuniones o llamadas para búsqueda semántica posterior.
- Preprocesamiento en pipelines de voz en la nube: como etapa de alto throughput previa a otros modelos (extracción de entidades, resumen, clasificación), donde la velocidad importa más que la puntuación perfecta.
- Transcripción de reuniones y llamadas: buenos resultados en AMI IHM (WER 7,91) y Earnings-22 (WER 8,48) lo hacen adecuado para audio de conferencias y llamadas grabadas, con posterior procesado para añadir formato.
- Procesamiento multilingüe europeo: soporte de inglés, francés, alemán, español y portugués en un único modelo, útil para organizaciones con operaciones en varios mercados europeos.
- Investigación en ASR no autorreactivo: la arquitectura NLE y los pesos públicos bajo Apache 2.0 permiten reproducir y extender el enfoque de edición de hipótesis CTC.

## Benchmarks y rendimiento

Resultados publicados en la model card (decodificación greedy, inferencia bfloat16, WER calculado con jiwer tras normalización con `EnglishTextNormalizer`):

| Dataset | WER |
|---|---|
| LibriSpeech clean | 1,29 |
| LibriSpeech other | 2,75 |
| CommonVoice 15 EN | 6,50 |
| CommonVoice 15 DE | 4,73 |
| CommonVoice 15 ES | 4,02 |
| CommonVoice 15 FR | 7,17 |
| CommonVoice 15 PT | 2,57 |
| Earnings-22 | 8,48 |
| SPGISpeech | 3,04 |
| VoxPopuli | 5,83 |
| MLS EN | 4,77 |
| MLS DE | 4,75 |
| MLS ES | 3,31 |
| MLS FR | 4,52 |
| MLS PT | 11,86 |
| AMI IHM | 7,91 |
| AMI SDM | 19,59 |
| GigaSpeech | 10,12 |
| TED-LIUM | 3,67 |

Rendimiento de inferencia: RTFx de ~1.820 medido en una única GPU H100 con inferencia por lotes (batch size 128). También aparece en el Open ASR Leaderboard (resultados RTFx-WER a abril de 2026).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 2.250 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 4,5 GB, a los que hay que sumar activaciones y el tamaño del repo (36,7 GB, probablemente incluyendo checkpoints adicionales).
- GPU recomendadas: H100 es la GPU de referencia en la model card (RTFx ~1.820 con batch 128). No hay mediciones publicadas para otras GPU.
- Consumer GPU: no hay datos oficiales; con ~4,5 GB de pesos en bfloat16 es plausible su ejecución en GPUs de gama media con soporte de flash-attention-2, pero no está verificado por IBM.
- Requisitos de software: `transformers>=5.5.3`, `torch>=2.9.1`, `flash-attn==2.8.3` (flash_attention_2 es obligatorio, ya que soporta sequence packing y respeta `is_causal=False`), además de `torchaudio`, `accelerate`, `safetensors`, `soundfile` y `huggingface-hub`.
- Opciones de despliegue: inferencia con `transformers` (código de ejemplo en la model card con `trust_remote_code=True`). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: RTFx ~1.820 en H100 con inferencia por lotes (batch size 128); no hay datos de latencia para un único stream.

## Comparativa con modelos similares

Comparativa con los modelos hermanos de la familia Granite Speech 4.1 mencionados en la model card (datos de los hermanos limitados a lo descrito en la model card):

| Modelo | Enfoque | Precisión | Latencia | Funciones extra | Licencia |
|---|---|---|---|---|---|
| granite-speech-4.1-2b-nar | No autorreactivo (edición CTC) | Competitiva (WER 1,29 en LibriSpeech clean) | Muy baja (RTFx ~1.820) | — | Apache 2.0 |
| granite-speech-4.1-2b | Autorreactivo | Mayor precisión de transcripción | Mayor latencia | Puntuación y mayúsculas, AST, reconocimiento sesgado por palabras clave, japonés | Apache 2.0 |
| granite-speech-4.1-2b-plus | Autorreactivo extendido | Alta | Mayor | Atribución de hablante (etiquetas de speaker + transcripción) y timestamps a nivel de palabra | Apache 2.0 |

Regla práctica sugerida por IBM: elegir la variante NAR cuando la latencia sea prioridad, la autorreactiva cuando la precisión sea prioritaria, y la plus cuando se necesite diarización o timestamps de palabra. La comparación con modelos ASR de otros fabricantes (Whisper, etc.) está disponible gráficamente en el Open ASR Leaderboard, pero no se incluyen cifras numéricas comparativas en la información proporcionada.

## Limitaciones y advertencias

- La salida no garantiza puntuación ni capitalización, a diferencia del modelo autorreactivo de la familia; puede requerir postprocesado para casos de uso orientados a texto legible.
- No soporta traducción de voz (AST), reconocimiento sesgado por palabras clave ni japonés; para ello hay que usar granite-speech-4.1-2b.
- No proporciona timestamps de palabra ni etiquetas de hablante; usar granite-speech-4.1-2b-plus si se necesitan.
- WER notablemente superior en condiciones difíciles: AMI SDM (19,59) indica degradación con audio multi-hablante a distancia, y MLS PT (11,86) sugiere menor robustez en portugués multilingüe.
- Requiere flash-attention-2 obligatoriamente, lo que limita el hardware compatible (GPUs con soporte de flash-attn) y complica el despliegue en CPU o GPUs antiguas.
- No hay información publicada sobre cuantización, sesgos conocidos del modelo ni riesgo de alucinación específico; la decodificación no autorreactiva con CTC suele ser más estable que la autorreactiva, pero no hay datos que lo confirmen para este modelo.
- Requiere `trust_remote_code=True` al cargar el modelo y el procesador, lo que implica ejecutar código personalizado del repo; revisar el código antes de usar en producción.
- La licencia Apache 2.0 permite uso comercial sin restricciones relevantes.

## Enlaces

- Model card en Hugging Face: https://huggingface.co/ibm-granite/granite-speech-4.1-2b-nar
- Paper NLE (arquitectura): https://arxiv.org/abs/2603.08397
- Modelo autorreactivo de la familia: https://huggingface.co/ibm-granite/granite-speech-4.1-2b
- Modelo plus (speaker attribution y word timing): https://huggingface.co/ibm-granite/granite-speech-4.1-2b-plus
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-1b-base
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Librería jiwer (evaluación WER): https://github.com/jitsi/jiwer
- Normalizador whisper_normalizer: https://github.com/openai/whisper
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

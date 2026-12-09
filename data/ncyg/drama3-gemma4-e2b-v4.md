# NCYG/drama3-gemma4-e2b-v4

## Resumen

Drama3-Gemma4-E2B-V4 es un modelo de síntesis de voz (text-to-speech) desarrollado por el usuario NCYG que sustituye el backbone autorregresivo del modelo Drama 3 de Fish Audio por un decodificador de texto Gemma-4-E2B destilado. El Drama 3 original empleaba un backbone MoE de 35B parámetros totales (unos 3B activos); esta variante lo reemplaza por un decodificador de 1536 dimensiones y 35 capas, manteniendo congelados el `lm_head`, el `audio_decoder` con decodificación MTP por codebook, el códec y los embeddings semánticos del modelo original.

La relevancia del modelo radica en la reducción drástica del coste de inferencia: el repositorio ocupa 3,9 GB y en tiempo de ejecución no se cargan los pesos del backbone MoE de 35B, solo los componentes congelados del Drama 3 (3 de 15 shards) y las tablas de embeddings de Gemma-4-E2B. El resultado es un sistema de clonación de voz zero-shot, diálogo multi-hablante y edición por continuación que conserva buena parte de las capacidades del profesor a una fracción del tamaño.

Está orientado a síntesis de voz en chino, inglés y japonés, con licencia comunitaria de Fish Audio (no plenamente permisiva). La model card reporta resultados de benchmarks externos (Seed-TTS, MiniMax-ZH, Ming-Freeform) y una suite propia de 264 ítems que permiten evaluar el coste en calidad respecto al profesor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador de texto transformer (Gemma-4-E2B destilado, 35 capas, 1536 dim, sliding_window=512 + 7 capas de atención completa) + decodificador de audio MTP por codebook con LoRA rank-32 |
| Parametros totales | no disponible (repo de 3,9 GB; `student.safetensors` 3,58 GiB + `tower_lora.safetensors` 76,4 MiB) |
| Parametros activos | no aplica (no es MoE en esta variante; el profesor Drama 3 sí era MoE 35B/~3B) |
| Longitud de contexto | sliding window de 512 tokens en el decodificador de texto |
| Tipos de cuantizacion | no disponible (la comparativa usa Drama-3 INT4 como profesor, pero no se documentan cuantizaciones del estudiante) |
| Idiomas soportados | chino (zh), inglés (en), japonés (ja) |
| Licencia | fish-audio-community-license (other) |
| Formato de pesos | safetensors (`student.safetensors`, `tower_lora.safetensors`) + `student.json` de metadatos |

## Arquitectura y entrenamiento

El modelo es el resultado de una destilación: se toma el Drama 3 de Fish Audio (backbone MoE autorregresivo Qwen3.5-35B-A3B, 35B totales / ~3B activos) y se reemplaza su backbone por un Gemma-4-E2B destilado de 1536 dimensiones y 35 capas, con atención de ventana deslizante de 512 tokens y 7 capas de atención completa. Se conservan congelados el `lm_head`, el `audio_decoder` con decodificación MTP por codebook (con un adaptador LoRA de rango 32 y alpha 32 sobre la torre de audio), el `codec.pth` y los priors de embeddings semánticos y de codebook. El checkpoint incluye 107 tensores `per_layer` de proyección/gate/norm de la etapa 2, una `input_projection` (76 filas de tokens de control más proyecciones de frames de audio `c0`/`c1`) y una `output_projection` de 1536 a 2048.

El entrenamiento se realizó en al menos 3000 pasos (el fichero `v4_eval.jsonl` recoge pérdida de validación, KL sobre Code-0, entropía cruzada de codebook, similitud coseno y R² oculto desde el paso 0 hasta el 3000). No se detalla en la información disponible el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque por herencia del profesor el dominio es síntesis de voz en chino principalmente, con inglés y japonés. La innovación técnica principal es la sustitución de un backbone MoE de 35B por un decodificador denso destilado manteniendo el decodificador de audio y el códec originales congelados, lo que reduce el peso del repositorio a 3,9 GB y evita cargar los pesos del MoE en inferencia.

## Capacidades

- Clonación de voz zero-shot a partir de un clip de referencia y su transcripción.
- Diálogo multi-hablante con etiquetas `<|speaker:0|>` a `<|speaker:15|>`, soportando 2-4 o más hablantes con bloqueo de voz por turno.
- Edición por continuación (`previous_takes`) con contexto multi-turno sin recitar el historial.
- Indicaciones de actuación en línea, etiquetas no verbales y anotaciones fonéticas: `[laughs]`, `[sighs]`, `[voice cracking]`, `<whisper>...</whisper>`, `<phoneme value="mo4 qi2">万俟</phoneme>`.
- Síntesis de voz en chino, inglés y japonés.
- Control de expresividad mediante barrido de temperatura (evaluado de T=0.44 a T=1.16).
- No se documentan capacidades de tool calling, agentes ni visión; es un modelo exclusivamente de texto a voz.

## Casos de uso

- Audiolibros y narración multi-personaje: el modelo permite asignar voces distintas a varios personajes con `<|speaker:N|>` y mantener el bloqueo de voz por turno, lo que facilita producir diálogos narrados sin cambiar de modelo entre escenas.
- Doblaje y localización de contenido: con clonación zero-shot y anotaciones fonéticas se puede ajustar la pronunciación de nombres propios y términos técnicos en chino, inglés y japonés a partir de un clip de referencia del actor original.
- Asistentes de voz y atención al cliente: la edición por continuación permite mantener coherencia de voz entre turnos de una conversación larga, aunque la ventana de 512 tokens del decodificador limita el contexto textual.
- Producción de pódcasts sintéticos: el soporte multi-hablante y las etiquetas no verbales (`[laughs]`, `[sighs]`) permiten generar conversaciones con matices expresivos sin grabación.
- Prototipado de videojuegos y personajes: la anotación de phonemes y las indicaciones de actuación en línea permiten dirigir la interpretación de un personaje desde el propio texto de guion.
- Accesibilidad y lectura en voz alta: la síntesis multilingüe (zh/en/ja) con control de susurro (`<whisper>`) sirve para generar versiones de audio de documentos en varios idiomas.
- Investigación en destilación de TTS: el repositorio incluye `v4_eval.jsonl` con métricas por paso, útil como referencia para estudiar el compromiso entre tamaño y calidad en destilación de backbones de voz.

## Benchmarks y rendimiento

Resultados reportados en la model card (CER / SIM / UTMOS; menor CER y mayor SIM/UTMOS es mejor):

| Benchmark | Items | Drama-3 INT4 (profesor) | Drama3-Gemma4-E2B-V4 |
|---|---:|---:|---:|
| Seed-TTS `test-zh` | 2.020 | 0,83% / — / — | 1,12% / 0,717 / 3,592 |
| Seed-TTS `test-hard` | 400 | — | 24,19% / 0,662 / 3,379 |
| MiniMax-ZH | 100 | 0,73% / 0,784 / — | 1,21% / 0,782 / 3,885 |
| Ming-Freeform `basic` | 500 | 8,11% / — | 4,79% / 0,877 |
| Ming-Freeform `open` | 895 | 7,64% / — | 4,06% / 0,885 |

Suite `scene3` (264 ítems, 9 categorías):

| Categoría | Items | Profesor CER (SIM) | V4 CER (SIM) |
|---|---:|---:|---:|
| `expressiveness_sweep` | 32 | 0,00% (0,619) | 0,00% (0,583) |
| `ref_annotated` | 28 | 1,00% (0,678) | 0,71% (0,639) |
| `clause_cues` | 23 | 0,50% (0,687) | 1,25% (0,646) |
| `polyphone` | 39 | 1,50% (0,686) | 1,74% (0,653) |
| `nonverbal` | 26 | 1,80% (0,594) | 2,91% (0,605) |
| `multi_speaker` (total / con historial) | 24 (16+8) | 0,60% / 0,30% | 4,34% / 5,59% |
| `phoneme_tag` | 40 | 6,30% (0,700) | 7,46% (0,673) |
| `breathy_sfw` | 22 | 2,50% (0,596) | 7,85% (0,547) |
| `lang_dialect` | 22 | 12,00% (0,702) | 18,56% (0,695) |
| Total `scene3` | 264 | — | 4,45% (0,619) |

En `multi_speaker` la confusión de hablante del estudiante es del 24,3% frente al 27,1% del profesor. En Seed-TTS `test-zh`, 0 ítems superan el 50% de CER; en MiniMax-ZH también 0. El modelo mejora al profesor en Ming-Freeform (CER 4,79% vs 8,11% en `basic` y 4,06% vs 7,64% en `open`) y en `ref_annotated`, pero empeora en `test-hard` (24,19%), `breathy_sfw` (7,85% vs 2,50%) y `lang_dialect` (18,56% vs 12,00%).

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 3,9 GB; en inferencia se cargan `student.safetensors` (3,58 GiB), `tower_lora.safetensors` (76,4 MiB), las tablas de embeddings de Gemma-4-E2B y 3 de los 15 shards del Drama 3. No se aporta una cifra de VRAM medida.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU de consumo: por el tamaño del checkpoint (por debajo de 4 GB en pesos) es plausible en GPUs de consumo con 8-12 GB, aunque no se confirma en la model card.
- Opciones de despliegue: el repositorio de código `LingXuanYin/drama3-gemma4-e2b` con `fish-speech` (commit `0f8a12e`) y `transformers==5.24.1`; se invoca con `python -m student.say`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento (referencia) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Drama3-Gemma4-E2B-V4 | Repo 3,9 GB; backbone 1536 dim / 35 capas | 512 (sliding window) | Seed-TTS test-zh CER 1,12%; scene3 4,45% | fish-audio-community-license | Hugging Face (NCYG) |
| Fish Audio Drama 3 (profesor) | MoE 35B totales / ~3B activos | no disponible | Seed-TTS test-zh CER 0,83%; MiniMax-ZH 0,73% | fish-audio-community-license | Hugging Face (fishaudio) |
| Gemma-4-E2B | no disponible | no disponible | no disponible | no disponible | Hugging Face (google) |

La comparación directa con otros TTS de la misma categoría (por ejemplo, sistemas de clonación zero-shot de tamaño reducido) no está disponible en la información proporcionada. Los únicos puntos de referencia son el profesor Drama 3 y el backbone Gemma-4-E2B.

## Limitaciones y advertencias

- Tokens BPE de palabras inglesas completas poco frecuentes o no vistas: las tablas de embeddings de texto de Gemma (262k) permanecen congeladas y la tokenización usa `latin="word"`, por lo que palabras inglesas raras fuera del vocabulario de destilación pueden pronunciarse mal salvo que se fonemicen o se dividan en subpalabras.
- Dialectos regionales sin etiquetar con referencia en mandarín: texto en sichuanés o cantonés sin etiqueta, emparejado con una voz de referencia en mandarín estándar, tiende a revertir a contornos tonales del mandarín.
- Degradación en `test-hard` (CER 24,19%) y en `breathy_sfw` (7,85% frente a 2,50% del profesor), lo que indica pérdida de calidad en casos difíciles y voz susurrada/soplada.
- Confusión de hablante del 24,3% en diálogo multi-hablante, aunque ligeramente mejor que el 27,1% del profesor.
- Ventana de contexto de 512 tokens en el decodificador de texto, que limita la longitud de los guiones y el historial de continuación.
- Licencia `fish-audio-community-license`: es una licencia "other" que impone condiciones comunitarias; conviene revisar el texto completo antes de uso comercial, ya que retiene pesos estructurales congelados del Drama 3 original.
- Riesgo de alucinación y artefactos en la prosodia no cuantificado en la información disponible; los benchmarks reportados son de CER/SIM/UTMOS, no de naturalidad subjetiva.
- No se documentan sesgos demográficos ni de acento; el modelo está entrenado principalmente para chino, con soporte secundario de inglés y japonés.

## Enlaces

- Hugging Face: https://huggingface.co/NCYG/drama3-gemma4-e2b-v4
- Repositorio de código e inferencia: https://github.com/LingXuanYin/drama3-gemma4-e2b
- Modelo base Drama 3: https://huggingface.co/fishaudio/drama-3
- Modelo base Gemma-4-E2B: https://huggingface.co/google/gemma-4-E2B
- Licencia: https://huggingface.co/fishaudio/drama-3

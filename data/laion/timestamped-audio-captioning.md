# laion/timestamped-audio-captioning

## Resumen

`laion/timestamped-audio-captioning` es un modelo de comprensión de audio densa y polifónica con marcas temporales, publicado por LAION bajo licencia Apache 2.0. Se construye mediante ajuste fino y *waveform-steering* sobre `OpenMOSS-Team/MOSS-Audio-8B-Thinking`, un modelo multimodal de audio de 9.052 millones de parámetros. El resultado es un checkpoint open-weight que, dado audio en bruto de cualquier duración, produce una única línea de tiempo cronológica que combina ASR multihablante literal, diarización de hablantes (`S1`, `S2`, ...), descripción de la entrega vocal, efectos de sonido (`sfx`) y música (`music`) con precisión temporal declarada de 0,01 s.

El modelo aborda un problema clásico en la anotación y el análisis de audio: la separación en tareas independientes (ASR, diarización, detección de eventos, etiquetado musical) que luego hay que alinear a posteriori. Aquí se unifican en un único pipeline de Hugging Face (`task="timestamped-audio-captioning"`) que devuelve eventos solapados con intervalos de inicio y fin, sin necesidad de separación de fuentes (stems). Es relevante porque ofrece, según el autor, estado del arte zero-shot en *grounding* temporal de audio, superando a modelos multimodales de 30B–35B y a codificadores dedicados de *grounding* por fotograma.

El checkpoint tiene 9.052 millones de parámetros, ventana de contexto no especificada en la información disponible, y está orientado a inglés (`en`). El repositorio ocupa 18,1 GB en formato safetensors y requiere `trust_remote_code=True` en `transformers`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (derivado de MOSS-Audio-8B-Thinking); el detalle interno no está disponible en la información proporcionada |
| Parámetros totales | 9.052.463.488 (9,05B) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (soporta audio de duración arbitraria mediante chunking de ~30 s con detección de silencios) |
| Tipos de cuantización | no disponible (el autor recomienda `bfloat16`; no se listan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`transformers`, `custom_code`) |

## Arquitectura y entrenamiento

El modelo parte de `OpenMOSS-Team/MOSS-Audio-8B-Thinking`, un modelo multimodal de audio de 9,05B parámetros, y se ajusta finamente sobre anotaciones holísticas de paisajes sonoros a gran escala, con una técnica adicional de *waveform-steering*. La información disponible no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO; tampoco se describe la arquitectura interna más allá de su naturaleza audio-texto y del uso de atención con soporte para FlashAttention-2.

La innovación técnica principal es el pipeline unificado: procesa audio a 12,5 Hz, aplica chunking automático de ~30 s guiado por silencios y cose (stitching) los eventos entre fragmentos mediante IoU temporal. Esto permite manejar desde clips de 2 segundos hasta grabaciones de más de 30 minutos en una sola pasada, manteniendo eventos solapados de varias capas (música, efectos, habla por hablante) sin separación de fuentes. El pipeline admite `include_asr=False` para ejecutar solo el modelo de eventos, o recibir turnos ASR precalculados.

## Capacidades

- Generación de líneas de tiempo densas y cronológicas con eventos solapados de habla, efectos de sonido y música.
- ASR multihablante literal con diarización (`S1`, `S2`, ...) integrada en el pipeline por defecto.
- Descripción de la entrega vocal por hablante: género, edad, tono, emoción y cadencia.
- Detección de eventos sonoros de vocabulario abierto zero-shot (`sfx`) con marcas temporales.
- Comprensión musical: pasajes de música de fondo y primer plano descritos en la línea de tiempo.
- *Grounding* temporal de audio con precisión declarada de 0,01 s en la salida.
- Soporte de audio de duración arbitraria mediante chunking y stitching por IoU temporal.
- Salida en formato JSON/texto estructurado y, en modo sin ASR, en formato `[inicio]categoría: caption[fin]`.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información disponible.
- Capacidad multilingüe limitada al inglés según la model card.

## Casos de uso

- **Anotación de archivos audiovisuales**: generar líneas de tiempo densas de habla, música y efectos para conjuntos de datos de entrenamiento o para indexación de vídeo, aprovechando la salida estructurada con intervalos de inicio y fin.
- **Accesibilidad y subtitulado enriquecido**: producir transcripciones con identificación de hablante y descripciones de sonido y música para contenido en inglés, útiles en subtítulos para personas con discapacidad auditiva.
- **Análisis de grabaciones de reuniones y llamadas**: separar hablantes, transcribir y describir la entrega vocal (tono, emoción) para análisis de calidad de atención o moderación.
- **Monitorización de entornos urbanos o industriales**: detección zero-shot de eventos sonoros (maquinaria, alarmas, impactos) con marcas temporales, adecuada para vigilancia acústica y mantenimiento predictivo.
- **Producción musical y postproducción de audio**: descripción cronológica de pasajes musicales y efectos para etiquetado de bibliotecas de sonido o para tareas de *music understanding*.
- **Investigación en percepción auditiva y *grounding* temporal**: evaluación y desarrollo de sistemas que requieren localización precisa de eventos en audio polifónico, con benchmarks como SpotSound-Bench, TAG o TACOS-2k.
- **Moderación de contenido en audio**: detección de gritos, explosiones o diálogo superpuesto en clips, con la ventaja de procesar audio de cualquier duración en una sola pasada.

## Benchmarks y rendimiento

El autor declara estado del arte zero-shot open-weight en *grounding* temporal de audio (SpotSound-Bench, TAG), detección de eventos sonoros de vocabulario abierto (DESED, URBAN-SED, AudioSet-Strong) y detección semántica en TACOS-2k, superando a `Qwen3-Omni-30B`, `LongCap-35B` y `OpenFLAM`. Los únicos valores numéricos concretos proporcionados son:

| Métrica | Valor declarado |
|---|---|
| Error mediano de inicio (onset) | 0,15 s |
| MAE de frontera en TACOS-2k (zero-shot) | 0,69 s |
| MAE de inicio en AudioSet-Strong | 0,52 s |
| MAE de inicio en URBAN-SED | 0,52 s |
| Throughput máximo | hasta 587× tiempo real en 4× GH200 |

No se han publicado en la información disponible tablas completas de MMLU, HumanEval, GSM8K ni resultados desglosados por benchmark con comparativas numéricas frente a los modelos citados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 9,05B parámetros en `bfloat16` se requieren aproximadamente 18 GB solo para los pesos, más memoria para activaciones y el pipeline ASR adicional.
- GPU recomendadas: el autor cita 4× GH200 para el máximo throughput (587× tiempo real) y recomienda FlashAttention-2 en GPUs Ampere, Hopper y Blackwell.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) en `bfloat16` con margen ajustado; no confirmado en la información disponible. En GPUs de 16 GB requeriría cuantización, no documentada.
- Opciones de despliegue: `transformers` (con `trust_remote_code=True`), `vLLM` y `SGLang` según el autor; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: hasta 587× tiempo real en 4× GH200; no se proporcionan cifras para configuraciones menores.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `laion/timestamped-audio-captioning` | 9,05B | audio arbitrario vía chunking | Audio-texto con marcas temporales, ASR + diarización + sfx + música | Apache 2.0 | Hugging Face |
| `OpenMOSS-Team/MOSS-Audio-8B-Thinking` | ~8B (base) | no disponible | Audio-texto multimodal | no disponible en la información | Hugging Face |
| `Qwen3-Omni-30B` | 30B | no disponible | Multimodal audio-texto | no disponible en la información | no disponible |
| `LongCap-35B` | 35B | no disponible | *Captioning* de audio largo | no disponible en la información | no disponible |
| `OpenFLAM` | no disponible | no disponible | Codificador de *grounding* por fotograma | no disponible en la información | no disponible |

El autor sitúa a este modelo por encima de los tres últimos en *grounding* temporal zero-shot, pese a tener menos parámetros. No se dispone de datos de contexto ni de licencia de los comparadores en la información proporcionada.

## Limitaciones y advertencias

- Idiomas: solo inglés según la model card; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación: como modelo generativo de descripciones, puede producir eventos o transcripciones inexactas, especialmente en audio ruidoso o solapado.
- Precisión temporal: aunque declara 0,01 s de resolución en la salida, el error mediano de inicio es de 0,15 s y el MAE de frontera en TACOS-2k es de 0,69 s; no debe interpretarse como precisión de muestreo.
- Sesgos: no se documentan sesgos específicos; al describir género, edad o emoción de la voz puede amplificar estereotipos.
- Dependencia del pipeline ASR: el modo unificado incorpora un componente ASR cuyo origen y licencia no se detallan; conviene revisarlo antes de uso comercial.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; hay que auditar el `custom_code` en producción.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los componentes auxiliares pueden tener condiciones adicionales no especificadas.
- No hay cuantizaciones publicadas ni datos de rendimiento en GPUs de consumo, lo que limita el despliegue en hardware modesto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/timestamped-audio-captioning
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Thinking
- Demo en vídeo del pipeline: https://huggingface.co/laion/timestamped-audio-captioning/resolve/main/assets/pipeline_demo.mp4
- Póster del demo: https://huggingface.co/laion/timestamped-audio-captioning/resolve/main/assets/pipeline_demo_poster.png
- Organización LAION en Hugging Face: https://huggingface.co/laion

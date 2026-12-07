# laion/timestamped-audio-captioning

## Resumen

`laion/timestamped-audio-captioning` es un modelo de comprensión de audio de 9.052 millones de parámetros publicado por LAION bajo licencia Apache 2.0. Se construye mediante ajuste fino y "waveform-steering" sobre `OpenMOSS-Team/MOSS-Audio-8B-Thinking`, un modelo multimodal de audio de la familia MOSS. Su funcionamiento por defecto es un pipeline unificado que, dada una señal de audio cruda de cualquier duración, devuelve una única línea temporal cronológica que combina ASR literal con diarización de hablantes (S1, S2...), descripción de la entrega vocal de cada hablante, efectos de sonido y pasajes musicales, todo con precisión de timestamps de 0,01 segundos.

El modelo aborda el problema del "audio captioning denso" y polifónico: no se limita a transcribir voz ni a etiquetar eventos aislados, sino que resuelve simultáneamente capas solapadas de música, efectos y diálogo sin separación de stems, directamente desde audio a 12,5 Hz. Incorpora chunking consciente de silencios en ventanas de ~30 segundos y stitching de eventos por IoU temporal, lo que permite procesar desde clips de 2 segundos hasta grabaciones de más de 30 minutos en una sola pasada.

Es relevante ahora porque, según la model card, alcanza estado del arte zero-shot en open weights en tareas de grounding temporal (SpotSound-Bench, TAG), detección de eventos sonoros de vocabulario abierto (DESED, URBAN-SED, AudioSet-Strong) y detección semántica en TACOS-2k, superando a modelos multimodales de 30B–35B como Qwen3-Omni-30B y LongCap-35B, y a encoders de grounding framewise como OpenFLAM. El checkpoint se publicó en diciembre de 2026 y acumula 168 descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de audio (familia MOSS-Audio); pesos safetensors con código personalizado (`moss_audio`) |
| Parametros totales | 9.052.463.488 (~9,05B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible de forma explícita; procesa audio de duración arbitraria mediante chunking de ~30 s con detección de silencios |
| Tipos de cuantizacion | no disponible (la model card solo menciona bfloat16) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 18,1 GB) |
| Precisión de timestamps | 0,01 s en la salida |
| Frecuencia de audio de entrada | 12,5 Hz (representación interna) |
| Modelo base | OpenMOSS-Team/MOSS-Audio-8B-Thinking |

## Arquitectura y entrenamiento

El modelo parte de `MOSS-Audio-8B-Thinking`, un modelo multimodal audio-texto de 9,05B parámetros, y se ajusta finamente sobre anotaciones holísticas de paisajes sonoros a gran escala ("holistic soundscape annotations"). Además del ajuste fino supervisado, la model card menciona "waveform-steering", una técnica de modificación del comportamiento del modelo a nivel de forma de onda cuyo detalle no se especifica en la información disponible. No se indican el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

La innovación principal no está en el backbone sino en el pipeline de inferencia: un modo unificado que ejecuta ASR y diarización junto al modelo de eventos, chunking consciente de silencios en ventanas de ~30 segundos, stitching de eventos mediante IoU temporal y soporte de audio de longitud arbitraria. La salida cruda del modelo de eventos sigue el formato `[start]categoría: caption[end]` con categorías `voice(S1)`, `sfx`, `music` o `NONE`. El pipeline admite `bfloat16` y FlashAttention-2 por defecto, y también servir mediante vLLM y SGLang, con hasta 587× tiempo real sobre 4 GPU GH200 según el autor.

## Capacidades

- Generación de líneas temporales densas y polifónicas de audio con timestamps a 0,01 s.
- ASR literal multihablante con diarización (`S1`, `S2`, ...) integrada en el pipeline por defecto.
- Descripción de la entrega vocal por hablante: género, edad aparente, tono, emoción y cadencia.
- Detección de efectos de sonido de vocabulario abierto (`sfx`).
- Comprensión musical: pasajes de música de fondo y primer plano con descripción semántica.
- Grounding temporal de eventos y detección de eventos solapados en múltiples capas sin separación de stems.
- Procesamiento de audio de duración arbitraria (de 2 s a más de 30 min) mediante chunking y stitching.
- Modo autónomo de eventos acústicos (`include_asr=False`) y modo con turnos ASR precalculados aportados por el usuario (`speech_turns`).
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio en otros idiomas distintos del inglés.

## Casos de uso

- **Etiquetado y enriquecimiento de archivos audiovisuales**: el modelo genera una línea temporal alineada de voz, música y efectos para cada clip, lo que permite indexar y buscar por contenido sonoro en bibliotecas de vídeo o podcast sin transcripción manual.
- **Subtitulado enriquecido y accesibilidad**: además del texto por hablante, produce descripciones de entrega vocal y de sonidos relevantes, útil para subtítulos descriptivos y para audiodescripción de escenas.
- **Monitorización de entornos urbanos o industriales**: con detección de vocabulario abierto de eventos (evaluada en URBAN-SED y AudioSet-Strong), puede detectar y localizar en el tiempo sonidos anómalos como alarmas, maquinaria o impactos en grabaciones continuas.
- **Análisis de producción musical y postproducción**: identifica pasajes musicales y su relación temporal con diálogo y efectos, lo que facilita la sincronización, el etiquetado de stems lógicos y la revisión de mezclas.
- **Investigación en percepción auditiva y datasets**: al devolver anotaciones densas y temporales sobre audio crudo, sirve como anotador automático para construir datasets de soundscape con precisión subsegundo.
- **Moderación y análisis de contenido en plataformas**: la combinación de transcripción, diarización y detección de eventos permite revisar clips por hablante y por tipo de sonido (gritos, explosiones, música) en un solo paso.
- **Pipelines de ASR con metadatos acústicos**: integrable con turnos ASR propios mediante `speech_turns`, de modo que equipos con su propio motor de reconocimiento pueden añadir la capa de eventos y entrega vocal sin sustituir su ASR.

## Benchmarks y rendimiento

La model card cita resultados agregados, pero no presenta una tabla numérica completa de benchmarks en la información disponible. Los datos concretos mencionados son:

| Benchmark / metrica | Resultado citado |
|---|---|
| Error mediano de onset | 0,15 s |
| MAE de frontera zero-shot en TACOS-2k | 0,69 s |
| MAE de onset en AudioSet-Strong | 0,52 s |
| MAE de onset en URBAN-SED | 0,52 s |
| Throughput maximo (4× GH200) | hasta 587× tiempo real |

El autor afirma superar en estas tareas a Qwen3-Omni-30B, LongCap-35B y OpenFLAM, pero no se proporcionan las cifras comparativas desglosadas. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de benchmarks de texto, que no aplican a este modelo.

## Requisitos de hardware

- **VRAM estimada en bfloat16**: en torno a 18 GB solo para pesos (9,05B × 2 bytes), más overhead de activaciones y del pipeline unificado con ASR y diarización; se recomienda al menos 24 GB para el modo completo.
- **GPU recomendadas**: A100 40/80 GB, H100, GH200 (el autor reporta 587× tiempo real con 4× GH200), y GPUs consumer de gama alta con 24 GB o más.
- **Consumer GPU**: viable en RTX 4090 (24 GB) y RTX 3090 (24 GB) en bfloat16 para clips cortos; en GPUs de 12–16 GB requeriría cuantización, cuyos formatos no se documentan.
- **Opciones de despliegue**: `transformers` con `trust_remote_code=True` y `pipeline(task="timestamped-audio-captioning")`, FlashAttention-2, vLLM y SGLang. No se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: hasta 587× tiempo real en 4× GH200 según el autor; no se detallan cifras para configuraciones de una sola GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/timestamped-audio-captioning | ~9,05B | audio arbitrario con chunking ~30 s | Captioning denso con timestamps, ASR + diarización + sfx + música | Apache 2.0 | Hugging Face |
| Qwen3-Omni-30B | ~30B | no disponible | Multimodal audio-texto generalista | no disponible en la información | no disponible en la información |
| LongCap-35B | ~35B | no disponible | Captioning de audio de formato largo | no disponible en la información | no disponible en la información |
| OpenFLAM | no disponible | no disponible | Encoder de grounding framewise | no disponible en la información | no disponible en la información |

Según la model card, el modelo supera a los tres alternativos en grounding temporal y detección de eventos, pese a tener menos parámetros que Qwen3-Omni-30B y LongCap-35B. No se dispone de cifras detalladas de esos competidores para una comparación cuantitativa completa.

## Limitaciones y advertencias

- **Solo inglés**: el campo `language` declara únicamente `en`; el rendimiento en otros idiomas no está documentado.
- **Riesgo de alucinación**: al ser un modelo generativo de descripciones, puede producir eventos, hablantes o atributos vocales inexistentes, especialmente en audio ruidoso o con eventos ambiguos.
- **Precisión temporal no perfecta**: aunque el error mediano de onset es de 0,15 s, el MAE de frontera en TACOS-2k es de 0,69 s, relevante para aplicaciones que exijan alineación exacta.
- **Dependencia de código remoto**: requiere `trust_remote_code=True` con arquitectura `moss_audio` personalizada, lo que implica revisar el código y fijar versiones de `transformers` (>=4.51) para producción.
- **Chunking y stitching**: el procesamiento por ventanas de ~30 s con detección de silencios puede fragmentar eventos que cruzan fronteras; el stitching por IoU mitiga pero no elimina este efecto.
- **Sesgos**: no se documentan análisis de sesgo; las descripciones de género, edad o emoción del hablante son inferencias subjetivas y pueden ser inexactas o estereotipadas.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `MOSS-Audio-8B-Thinking` y de los datasets de entrenamiento, no detalladas en la información disponible.
- **Madurez**: el checkpoint es reciente (diciembre de 2026), con 168 descargas y 0 likes, por lo que la validación comunitaria es todavía escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/timestamped-audio-captioning
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Thinking
- LAION: https://laion.ai/
- Proyectos de LAION: https://laion.ai/projects/
- LAION en Wikipedia: https://en.wikipedia.org/wiki/LAION
- LAION en Wikipedia (francés): https://fr.wikipedia.org/wiki/LAION

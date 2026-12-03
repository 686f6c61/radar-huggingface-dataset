# laion/timestamped-audio-captioning

## Resumen

`laion/timestamped-audio-captioning` es un modelo de comprensión de audio de pesos abiertos desarrollado por LAION mediante ajuste fino del modelo base `OpenMOSS-Team/MOSS-Audio-8B-Thinking`. Resuelve un problema concreto: la generación de líneas de tiempo densas y polifónicas a partir de audio en bruto, combinando reconocimiento automático del habla (ASR) multihablante con diarización, descripción de la entrega vocal, efectos de sonido y música, todo con precisión de marca temporal de 0,01 segundos. El checkpoint cuenta con 9.052 millones de parámetros y se distribuye bajo licencia Apache 2.0.

La relevancia del modelo radica en su enfoque unificado: en lugar de encadenar varios sistemas especializados (ASR, diarización, detección de eventos sonoros, etiquetado musical), el pipeline por defecto produce una única cronología alineada con eventos solapados, etiquetados como `speech(S1)`, `sfx`, `music` o `voice(S1)`. Está entrenado sobre anotaciones holísticas de paisajes sonoros a gran escala y, según la model card, alcanza estado del arte zero-shot en tareas de anclaje temporal de audio, superando a modelos multimodales de 30B-35B parámetros.

El modelo está orientado a audio en inglés, soporta audio de longitud arbitraria mediante chunking consciente de silencios en torno a los 30 segundos y stitching de eventos por IoU temporal, y ofrece inferencia acelerada con bfloat16 y FlashAttention-2, además de servir con vLLM y SGLang.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal audio-texto (derivada de MOSS-Audio-8B-Thinking); detalles internos no disponibles |
| Parametros totales | 9.052.463.488 (9,05B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (soporta audio de longitud arbitraria mediante chunking de ~30 s) |
| Tipos de cuantizacion | no disponible (la model card menciona bfloat16 para inferencia) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `OpenMOSS-Team/MOSS-Audio-8B-Thinking`, un modelo audio-texto de 8B parámetros, y se ajusta mediante fine-tuning y waveform-steering sobre anotaciones holísticas de paisajes sonoros a gran escala. La model card no detalla la arquitectura interna (número de capas, tipo de atención, codificador de audio), por lo que esa información no está disponible. El resultado es un modelo de 9,05B parámetros que procesa audio en bruto a 12,5 Hz y emite eventos con categoría y marcas temporales.

La innovación técnica principal es el pipeline unificado: ASR multihablante con diarización, descripción de la entrega vocal (género, edad, tono, emoción, cadencia), efectos de sonido y música se combinan en una sola línea de tiempo. El sistema trocea audio largo en fragmentos de ~30 s delimitados por silencios y recompone los eventos mediante stitching por IoU temporal. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO.

## Capacidades

- Reconocimiento automático del habla multihablante con diarización (identificadores `S1`, `S2`, etc.) y transcripción literal.
- Descripción de la entrega vocal por hablante: género, edad, tono, emoción y cadencia.
- Detección de eventos sonoros de vocabulario abierto con marcas temporales (`sfx`).
- Comprensión musical con descripción de pasajes (`music`).
- Generación de líneas de tiempo polifónicas con eventos solapados en múltiples capas concurrentes.
- Anclaje temporal de audio con precisión de 0,01 s en la salida.
- Procesamiento de audio de longitud arbitraria (desde 2 segundos hasta más de 30 minutos) en una sola pasada.
- Salida estructurada en JSON/texto con categoría, hablante, transcripción y caption.
- Modo autónomo sin ASR mediante `include_asr=False`, o condicionamiento con turnos de habla precalculados.
- Soporte de serving con vLLM y SGLang además de transformers.
- No se documentan capacidades de tool calling, agentes ni visión en la información disponible.

## Casos de uso

- **Subtitulado enriquecido y accesibilidad**: generar pistas con transcripción, identificación de hablante y descripción de sonidos y música para vídeo o podcasts, aprovechando la salida cronológica unificada con marcas de 0,01 s.
- **Indexación y búsqueda de archivos audiovisuales**: procesar grabaciones largas (chunking automático de ~30 s) para producir metadatos temporales que permitan buscar por evento sonoro, hablante o fragmento musical.
- **Producción y postproducción de audio**: obtener una descripción densa de escenas polifónicas (música, maquinaria, diálogos, efectos) sin separación de stems, útil para documentar sesiones o auditar mezclas.
- **Moderación y análisis de contenido**: detectar eventos sonoros y describir la entrega vocal (emoción, tono) en grabaciones para revisión automatizada de contenido.
- **Investigación en audio y lingüística computacional**: usar el modelo como anotador zero-shot de vocabulario abierto para DESED, URBAN-SED o AudioSet-Strong, reduciendo el etiquetado manual.
- **Análisis de reuniones y llamadas**: combinar diarización y transcripción con descripciones de entrega vocal para generar actas estructuradas por hablante y momento.
- **Monitorización acústica urbana o industrial**: detección de eventos sonoros con marcas temporales precisas en grabaciones continuas, aprovechando el throughput de hasta 587× tiempo real en 4× GH200.

## Benchmarks y rendimiento

Según la model card, el modelo alcanza estado del arte zero-shot en las siguientes tareas y métricas:

| Benchmark | Metrica | Resultado |
|---|---|---|
| TACOS-2k | boundary MAE zero-shot | 0,69 s |
| AudioSet-Strong | onset MAE | 0,52 s |
| URBAN-SED | onset MAE | 0,52 s |
| Precisión temporal general | error mediano de onset | 0,15 s |
| Serving (4× GH200) | throughput | hasta 587× tiempo real |

La model card afirma superar a `Qwen3-Omni-30B`, `LongCap-35B` y `OpenFLAM` en anclaje temporal de audio, detección de eventos sonoros de vocabulario abierto y detección semántica en TACOS-2k. No se proporcionan en la información disponible las puntuaciones numéricas completas de esos benchmarks ni resultados de MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- **VRAM estimada**: con 9,05B parámetros en bfloat16, se requieren aproximadamente 18-20 GB de VRAM solo para los pesos, más memoria para activaciones y audio de entrada; el repositorio ocupa 18,1 GB.
- **GPU recomendadas**: A100, H100, GH200 (la model card reporta 587× tiempo real en 4× GH200); FlashAttention-2 requiere Ampere, Hopper o Blackwell.
- **GPU de consumo**: cabe en RTX 4090 (24 GB) en bfloat16, aunque con margen ajustado para audio largo; cuantizaciones menores no están documentadas.
- **Despliegue**: pipeline de `transformers` (`trust_remote_code=True`), vLLM y SGLang; no se mencionan llama.cpp, Ollama ni TGI.
- **Latencia y throughput**: hasta 587× tiempo real en 4× GH200; no se detallan cifras para configuraciones menores.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/timestamped-audio-captioning | 9,05B | audio arbitrario (chunking ~30 s) | ASR + diarización + SFX + música con timestamps | apache-2.0 | Hugging Face |
| Qwen3-Omni-30B | 30B | no disponible | Multimodal audio-texto general | no disponible en la información | no disponible |
| LongCap-35B | 35B | no disponible | Captioning de audio | no disponible en la información | no disponible |
| OpenFLAM | no disponible | no disponible | Anclaje framewise de audio | no disponible en la información | no disponible |

Según la model card, el modelo supera a las tres alternativas en anclaje temporal y detección de eventos, pese a tener menos parámetros. No se dispone de datos adicionales de contexto, licencia o disponibilidad de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; el rendimiento en otros idiomas no está documentado.
- Riesgo de alucinación en la descripción de eventos o en la transcripción, especialmente en audio con ruido o solapamientos densos.
- La precisión temporal es aproximada: error mediano de onset de 0,15 s y MAE de hasta 0,69 s en límites de eventos.
- El chunking en torno a silencios de ~30 s puede fragmentar eventos que cruzan los límites de fragmento, aunque se aplica stitching por IoU.
- No se documentan sesgos específicos de género, edad o acento en la descripción de la entrega vocal; estos campos podrían amplificar estereotipos.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar la licencia del modelo base MOSS-Audio-8B-Thinking.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar antes de producción.
- No se especifican cuantizaciones oficiales, lo que limita el despliegue en hardware con poca VRAM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/timestamped-audio-captioning
- Modelo base: https://huggingface.co/OpenMOSS-Team/MOSS-Audio-8B-Thinking
- Demo en vídeo: https://huggingface.co/laion/timestamped-audio-captioning/resolve/main/assets/pipeline_demo.mp4
- LAION: https://laion.ai

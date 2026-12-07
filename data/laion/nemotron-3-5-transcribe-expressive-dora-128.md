# laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128

## Resumen

El adaptador Nemotron-3.5-Transcribe-Expressive-DoRA-128 es un ajuste fino mediante DoRA (Weight-Decomposed Low-Rank Adaptation) de rango 128 sobre el modelo base NVIDIA Nemotron-3.5-Transcribe-30B-A4B, un transformer de tipo MoE con 30.000 millones de parámetros totales y 4.000 millones activos. Lo desarrolla el colectivo LAION y su función es transformar una grabación de conversación en una transcripción con marcas temporales, atribución de hablante, descripciones de la entrega vocal y anotación de eventos no verbales (risas, suspiros, respiraciones). El adaptador añade únicamente 14.985.984 parámetros entrenables sobre el backbone congelado.

El interés de esta ficha radica en que combina dos tareas tradicionalmente separadas: el reconocimiento automático del habla (ASR) y la diarización de hablantes, enriquecidas con "captioning" expresivo en inglés sobre el contenido acústico. El modelo transcribe las palabras en el idioma hablado pero describe la presentación audible en inglés, lo que lo hace adecuado para pipelines de subtitulado enriquecido, análisis de reuniones o generación de datos de entrenamiento para modelos de voz.

El adaptador se publica bajo licencia OpenMDW-1.1 y requiere el checkpoint base de NVIDIA (aproximadamente 67,5 GB en BF16), por lo que su despliegue está orientado a GPU de centro de datos con al menos 80 GB de VRAM. El repositorio del adaptador ocupa 0,1 GB y no registra descargas ni "likes" en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DoRA (Weight-Decomposed Low-Rank Adaptation) de rango 128 sobre transformer MoE (base NVIDIA Nemotron-3.5-Transcribe-30B-A4B) |
| Parametros totales | 14.985.984 parametros entrenables en el adaptador; el backbone base tiene 30B totales |
| Parametros activos | 4B en el backbone MoE (sufijo A4B) |
| Longitud de contexto | no disponible (la decodificacion codiciosa por defecto limita a 4096 tokens nuevos) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el backbone base en BF16) |
| Idiomas soportados | Transcripcion en el idioma hablado; descripciones de entrega vocal en ingles. Lista concreta de idiomas: no disponible |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (adaptador PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica DoRA de rango 128 sobre el modelo base NVIDIA Nemotron-3.5-Transcribe-30B-A4B, un transformer con arquitectura Mixture-of-Experts de 30.000 millones de parámetros totales y 4.000 millones activos por token. DoRA descompone la actualización de pesos en magnitud y dirección, lo que en la práctica suele ofrecer mejor estabilidad que LoRA estándar con el mismo rango. El adaptador contiene 14.985.984 parámetros aprendidos y se adjunta a una copia fresca del backbone congelado.

El entrenamiento se realizó sobre el dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K, con 500.000 episodios de entrenamiento y 40 de validación (acceso privado concedido por TTS-AGI). El pipeline de datos incluye grabaciones de referencia para enroñamiento de voces (enrollment) y targets de conversación. El entorno de producción utilizó GPU NVIDIA GH200 y PyTorch 2.9.1 con CUDA 12.8. El procesador base se aplica con el modo "thinking" desactivado, se codifican las referencias juntas y el target por separado, y las características resultantes se colocan en el orden de la plantilla de chat. No se documenta en la información disponible si hubo RLHF, DPO ni el número total de tokens de audio procesados.

## Capacidades

- Transcripción ASR con marcas temporales a nivel de palabra (inicio y fin en segundos, dos decimales).
- Diarización de hablantes con etiquetas "Speaker N" y reutilización del mismo número para hablantes recurrentes.
- Enroñamiento de voces mediante grabaciones de referencia con alias locales por petición (por ejemplo, `--ref Mira mira-reference.wav`).
- Descripción expresiva de la entrega vocal en inglés mediante `[FULL CAPTION: ...]` (por turno) y `[SEGMENT CAPTION: ...]` (por segmento de habla).
- Anotación de eventos vocales no verbales con `[VOCAL BURST: inicio–fin | descripción en inglés]` (risas, suspiros, respiraciones, etc.).
- Manejo de solapamiento entre turnos de hablantes (los rangos temporales pueden solaparse).
- Salida en formato de texto estructurado o JSON (`--json`) con campo `prediction`, recuento de tokens y aviso de truncamiento.
- Procesamiento de audio WAV u otros formatos soportados por libsndfile, mezcla a mono y remuestreo a 16 kHz.
- No se documenta soporte de tool calling, function calling, agentes multi-paso ni otras modalidades (visión, audio generativo).

## Casos de uso

- Subtitulado enriquecido para medios: el modelo genera subtítulos con marcas temporales por palabra y descripciones de la entrega (tono, volumen, urgencia), útiles para accesibilidad y para doblaje asistido.
- Análisis de reuniones y entrevistas: la diarización con alias permite atribuir intervenciones a participantes concretos y detectar solapamientos, facilitando actas automáticas con tiempos precisos.
- Generación de datos de entrenamiento para TTS expresivo: las captions de entrega vocal y los vocal bursts proporcionan etiquetas ricas para modelos de síntesis con control prosódico.
- Moderación y análisis de contenido en centros de contacto: la detección de suspiros, risas o respiraciones en momentos concretos permite identificar frustración o tensión en la conversación.
- Investigación en diarización: al publicarse junto a un adaptador LoRA de rango 128 entrenado de forma independiente, permite comparar DoRA frente a LoRA en la misma tarea y dataset.
- Archivado y búsqueda de audio: la transcripción con tiempos por palabra y la atribución de hablante habilitan índices de búsqueda granular sobre grabaciones largas (dividiendo el audio si se alcanza el límite de 4096 tokens nuevos).
- Producción de podcasts y audiolibros: las captions de segmento indican cómo se entrega cada frase, lo que sirve para control de calidad de locución o para generar notas de dirección.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint base en BF16 ocupa aproximadamente 67,5 GB, más activaciones de audio y caché de decodificación; se recomienda al menos 80 GB de VRAM para targets cortos y más para targets largos o múltiples referencias.
- GPU recomendadas: NVIDIA GH200 (entorno de producción documentado), H100 80 GB, A100 80 GB. No se documenta funcionamiento en GPU de consumo.
- GPU de consumo: no cabe en tarjetas consumer (RTX 4090 con 24 GB, etc.) sin cuantización del backbone, y no se documentan recetas de cuantización para este adaptador.
- Opciones de despliegue: el repositorio incluye un CLI de inferencia (`code/infer.py`) y utilidades de audio (`code/audio.py`); se apoya en Transformers y torchaudio. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La decodificación es codiciosa con 4096 tokens nuevos por defecto y se puede ajustar con `--max-new-tokens`.
- Versiones: PyTorch 2.9.1 con CUDA 12.8; se requiere una revisión de Transformers que coincida con las fuentes de Python usadas en entrenamiento.
- El backbone se fija a la revisión `c421d6acdb436edd7ae00565f6414631fb9bd56d` de NVIDIA; se puede sobrescribir con la variable de entorno `NEMOTRON_BASE`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128 | 14.985.984 en adaptador; 30B totales / 4B activos en backbone | no disponible | ASR + diarizacion + captioning expresivo | OpenMDW-1.1 | Hugging Face (adaptador PEFT) |
| laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128 | no disponible (adaptador LoRA rango 128) | no disponible | Misma tarea, entrenamiento independiente | no disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 30B totales / 4B activos | no disponible | ASR base sin adaptador expresivo | no disponible | Hugging Face (revision fijada) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el checkpoint base de NVIDIA de aproximadamente 67,5 GB en BF16; no es desplegable en GPU de consumo sin cuantizacion no documentada.
- El adaptador solo funciona adjuntado a una copia fresca del backbone en la revisión exacta indicada; otras revisiones pueden romper la compatibilidad.
- La decodificación codiciosa por defecto se detiene a los 4096 tokens nuevos; conversaciones largas deben dividirse o ajustar `--max-new-tokens`, y los tiempos se reinician con cada target enviado por separado.
- Las descripciones de entrega vocal y de vocal bursts se generan en inglés aunque la transcripción sea en el idioma hablado; no se documenta la lista de idiomas soportados.
- Los alias de referencia son locales a cada petición; no hay memoria de voces entre llamadas.
- Riesgo de alucinación en captions expresivas: al ser descripciones generadas, pueden no corresponder con precisión a la señal acústica real.
- Sesgos: no se documentan análisis de sesgo por acento, género, edad ni idioma; el dataset de entrenamiento (500K episodios de TTS-AGI) es privado y su composición no está disponible públicamente.
- Licencia OpenMDW-1.1: es necesario revisar el texto de la licencia para confirmar condiciones de uso comercial y obligaciones de atribución antes de producción.
- El dataset de entrenamiento es privado y requiere acceso concedido por TTS-AGI, lo que limita la reproducibilidad completa del ajuste.
- No se documentan benchmarks, latencias ni throughput, por lo que la evaluación en producción debe hacerse de forma empírica.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128
- Backbone base NVIDIA (revisión fijada): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B/tree/c421d6acdb436edd7ae00565f6414631fb9bd56d
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K
- Adaptador LoRA de comparación: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128
- Código de inferencia: `./code/infer.py` (en el repositorio del modelo)
- Utilidades de prompt y audio: `./code/audio.py`
- Implementación de entrenamiento: `./code/train.py`
- Instrucciones de entrenamiento y validación: `./TRAINING.md`
- Licencia: `./LICENSE` (OpenMDW-1.1)

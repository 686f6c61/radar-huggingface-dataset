# laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128

## Resumen

Nemotron-3.5-Transcribe-Expressive-DoRA-128 es un adaptador PEFT (DoRA, rank 128) publicado por LAION que se acopla al modelo base NVIDIA Nemotron-3.5-Transcribe-30B-A4B para convertir una grabación de conversación en una transcripción con marcas de tiempo, atribución de hablante y descripción de la entrega vocal. No es un modelo autónomo: aporta 14.985.984 parámetros entrenados que se cargan sobre una copia limpia del backbone de NVIDIA.

El adaptador resuelve un problema concreto de la transcripción tradicional: además de las palabras, genera descripciones en inglés de cómo se dice cada turno (timbre, intensidad, ritmo), direcciones de interpretación por segmento, eventos no verbales temporizados (risas, suspiros, respiraciones) y tiempos de inicio y fin por palabra. Las palabras se transcriben en el idioma hablado; las descripciones auditivas se emiten en inglés.

Se entrenó sobre el dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K (500.000 episodios de entrenamiento y 40 de validación, acceso privado bajo solicitud). Es relevante para quienes necesitan transcripción enriquecida para doblaje, accesibilidad, análisis de locución o generación de subtítulos expresivos, y sirve como referencia reproducible frente al adaptador LoRA rank 128 entrenado de forma independiente por el mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador DoRA (weight-decomposed low-rank adaptation, rank 128) sobre transformer multimodal de audio NVIDIA Nemotron-3.5-Transcribe-30B-A4B |
| Parametros totales | 14.985.984 parámetros aprendidos en el adaptador (el backbone tiene 30B totales, A4B activos) |
| Parametros activos | 4B activos en el backbone (MoE); el adaptador es denso |
| Longitud de contexto | No disponible como cifra explícita; la decodificación codiciosa por defecto se limita a 4.096 tokens nuevos |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; el backbone se usa en BF16) |
| Idiomas soportados | Transcripción en el idioma hablado; descripciones y anotaciones en inglés. Lista de idiomas no disponible |
| Licencia | OpenMDW-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (PEFT), tamaño de repo 0,1 GB |

## Arquitectura y entrenamiento

El adaptador es un DoRA de rank 128 que modifica las capas del backbone NVIDIA Nemotron-3.5-Transcribe-30B-A4B, un modelo MoE de 30B parámetros totales con 4B activos. El pipeline de inferencia codifica las grabaciones de referencia de forma conjunta, codifica el objetivo por separado y coloca las características en el orden de la plantilla de chat, con el modo de razonamiento (thinking) desactivado en el procesador base. La entrada de audio se decodifica a mono y se remuestrea a 16 kHz.

El entrenamiento usó 500.000 episodios del dataset TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K, con 40 episodios reservados para validación. El entorno de producción empleó GPUs GH200 y PyTorch 2.9.1 con CUDA 12.8. El prompt de entrenamiento fija el formato de salida: turnos con "Speaker N", rangos temporales, alias del roster entre paréntesis, etiquetas FULL CAPTION y SEGMENT CAPTION, tiempos por palabra y etiquetas VOCAL BURST con descripción en inglés. No se documentan en la información disponible detalles sobre RLHF, DPO ni composición lingüística del dataset.

## Capacidades

- Transcripción ASR con marcas de tiempo de inicio y fin por palabra, en segundos y con dos decimales.
- Diarización de hablantes con identificadores "Speaker N" estables para hablantes recurrentes.
- Enrollment de voces: acepta grabaciones de referencia con alias locales para asignar nombres a voces coincidentes.
- Descripción de la entrega vocal: etiquetas FULL CAPTION (por turno) y SEGMENT CAPTION (por segmento de habla) en inglés.
- Detección y descripción de eventos no verbales temporizados: risas, suspiros, respiraciones y otros vocal bursts, con intervalo propio.
- Manejo de solapamiento entre turnos (los rangos temporales pueden cruzarse).
- Salida en texto plano o JSON (`--json`), con campo `prediction` y metadatos de conteo de tokens y truncamiento.
- Procesamiento de archivos WAV u otros formatos soportados por libsndfile.
- No se documentan capacidades de tool calling, agentes, visión ni audio de entrada más allá de la transcripción.

## Casos de uso

- Subtitulado expresivo para cine y series: el adaptador genera tiempos por palabra y descripciones de entrega que alimentan herramientas de subtitulado y doblaje, evitando el paso manual de anotar énfasis y pausas.
- Doblaje y localización: las etiquetas SEGMENT CAPTION indican cómo se dice cada fragmento, lo que permite dirigir a actores de doblaje o a modelos TTS con control de estilo.
- Accesibilidad audiovisual: transcripciones con eventos no verbales (risas, suspiros) mejoran la experiencia de personas sordas frente a una transcripción plana.
- Análisis de locución y coaching de voz: los tiempos por palabra y las descripciones de ritmo e intensidad permiten medir velocidad, pausas y energía por turno.
- Actas de reuniones y entrevistas: la diarización con alias y los rangos temporales facilitan la atribución fiable de intervenciones en conversaciones multi-hablante.
- Investigación en habla expresiva: sirve como referencia reproducible (DoRA rank 128) frente al adaptador LoRA equivalente para estudiar el efecto del método de adaptación.
- Generación de datos de entrenamiento para TTS: las anotaciones de estilo y los vocal bursts temporizados pueden usarse como supervisión para modelos de síntesis expresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint base en BF16 ocupa aproximadamente 67,5 GB, más activaciones de audio y caché de decodificación. Objetivos largos y múltiples referencias incrementan el consumo.
- GPU recomendadas: GH200 (entorno de producción documentado); se requiere una GPU CUDA con capacidad para el checkpoint completo en BF16.
- GPU de consumo: no cabe en GPUs de consumo convencionales por el tamaño del backbone de 30B en BF16.
- Despliegue: el autor proporciona un CLI de inferencia (`code/infer.py`) con PyTorch y torchaudio 2.9.1 sobre CUDA 12.8, y permite fijar una copia local del backbone mediante la variable `NEMOTRON_BASE`.
- Latencia y throughput: no disponibles. La decodificación es codiciosa con límite por defecto de 4.096 tokens nuevos por objetivo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128 | 14,98M en adaptador sobre backbone 30B-A4B | No disponible (límite de 4.096 tokens nuevos por defecto) | Transcripción expresiva con diarización, tiempos por palabra y vocal bursts | OpenMDW-1.1 | Hugging Face, 32 descargas |
| laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128 | Mismo backbone, adaptador LoRA rank 128 | No disponible | Misma tarea, entrenamiento independiente | No disponible | Hugging Face |
| nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B | 30B totales, 4B activos | No disponible | Backbone ASR base sin adaptador expresivo | No disponible | Hugging Face (revisión fijada c421d6ac) |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere descargar el backbone NVIDIA en la revisión exacta indicada y una GPU con capacidad para unos 67,5 GB en BF16.
- El límite de 4.096 tokens nuevos por defecto puede truncar conversaciones largas; hay que dividir el audio o ajustar `--max-new-tokens`.
- Las descripciones de entrega y los vocal bursts se generan en inglés aunque la transcripción sea en otro idioma, lo que limita su uso en flujos monolingües no ingleses.
- Los alias de referencia son locales a cada petición; no se persiste un roster entre ejecuciones.
- Riesgo de alucinación en las descripciones de estilo y en la atribución de hablantes, especialmente con solapamientos densos o audio ruidoso.
- El dataset de entrenamiento es privado y requiere acceso concedido por TTS-AGI, lo que dificulta la reproducibilidad completa del entrenamiento.
- La licencia OpenMDW-1.1 debe revisarse antes de uso comercial; la model card la etiqueta como "other" en Hugging Face.
- No se documentan sesgos conocidos, cobertura idiomática ni evaluaciones de robustez en la información disponible.
- El adaptador tiene un uso muy específico (transcripción expresiva); no debe esperarse de él tool calling, agentes ni capacidades multimodales adicionales.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-DoRA-128
- Modelo base NVIDIA (revisión fijada): https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B/tree/c421d6acdb436edd7ae00565f6414631fb9bd56d
- Dataset de entrenamiento y validación: https://huggingface.co/datasets/TTS-AGI/Nemotron-3.5-Transcribe-Expressive-500K
- Adaptador LoRA rank 128 de comparación: https://huggingface.co/laion/Nemotron-3.5-Transcribe-Expressive-LoRA-128
- Código de inferencia (CLI): ./code/infer.py
- Utilidades de prompt y audio: ./code/audio.py
- Implementación de entrenamiento: ./code/train.py
- Instrucciones de entrenamiento y validación: ./TRAINING.md

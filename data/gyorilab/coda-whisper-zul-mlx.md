# gyorilab/coda-whisper-zul-mlx

## Resumen

coda-whisper-zul-mlx es un modelo de reconocimiento automático del habla (ASR) para zulú, derivado de whisper-large-v3-turbo y ajustado por el proyecto CODA de Northeastern University. Su objetivo concreto es transcribir zulú grabado en condiciones reales de sala: reverberación, ruido de fondo y voces superpuestas, un escenario habitual en entornos africanos de baja calidad de grabación.

El ajuste fino parte del modelo dsfsi-anv/whisper-large-v3-turbo-anv-zul (Data Science for Social Impact, Universidad de Pretoria), ya especializado en zulú, y se entrena con el corpus African Next Voices (también llamado Swivuriso) más simulaciones de sala y ruido. El modelo se distribuye en formato MLX en float16 para ejecución sobre Apple Silicon.

Su relevancia inmediata es de nicho pero práctica: mejora la tasa de error de palabras del modelo fuente de 0,113 a 0,038 en clip con ruido de sala (y de 0,014 a 0,009 en limpio), manteniendo el tamaño del baseline whisper-large-v3-turbo. La distribución actual es muy reciente y con muy poca adopción (2 descargas), por lo que debe tratarse como un artefacto experimental en MLX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper encoder-decoder (transformer), derivada de whisper-large-v3-turbo |
| Parametros totales | No disponible (repo de 1.6 GB en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | Float16 (formato MLX); no se documentan otras |
| Idiomas soportados | Zulú (zu) |
| Licencia | CC BY 4.0 |
| Formato de pesos | MLX (float16), librería `mlx` |

## Arquitectura y entrenamiento

Arquitectura Whisper estándar de tipo encoder-decoder para transcripción de audio, heredada de whisper-large-v3-turbo de OpenAI (MIT) y refinada a partir de dsfsi-anv/whisper-large-v3-turbo-anv-zul (Universidad de Pretoria, MIT). El conversión final a MLX en float16 es la que da nombre al artefacto.

El entrenamiento combina el corpus African Next Voices / Swivuriso (CC BY 4.0) con respuestas al impulso de sala y ruido del Room Impulse Response and Noise Database (OpenSLR 28, Apache 2.0) para simular condiciones acústicas adversas. No se documentan en la model card detalles de número de tokens, composición exacta del dataset, ni si hubo RLHF o DPO. Tampoco se mencionan innovaciones técnicas adicionales como decodificación especulativa; el modelo mantiene la decodificación estándar de Whisper.

## Capacidades

- Transcripción automática de voz en zulú en condiciones de sala con eco, ruido y voces de fondo.
- Manejo de variabilidad ortográfica del zulú: la evaluación admite palabras unidas y hasta una letra de diferencia en cinco como aciertos.
- Pipeline de ASR (`automatic-speech-recognition`) compatible con la familia Whisper.
- No se documentan capacidades de traducción, identificación de hablante, diarización, tool calling, agentes ni visión.

## Casos de uso

- Transcripción de entrevistas y grupos focales en campo: el modelo está ajustado específicamente a grabaciones con reverberación, ruido y voces superpuestas, escenarios típicos de trabajo etnográfico o de campo en Sudáfrica.
- Subtitulado de contenido audiovisual en zulú: genera transcripciones base para subtítulos en medios locales con calidad de grabación mediocre.
- Actas de reuniones y sesiones comunitarias: transcripción multi-hablante (Whisper no diariza, pero el ajuste a voces superpuestas mejora la cobertura textual) para documentación institucional.
- Investigación lingüística y sociolingüística: obtención de corpus escritos a partir de grabaciones de campo con ortografía variable, aprovechando que la métrica tolera variantes ortográficas.
- Sistemas de accesibilidad para hablantes de zulú: transcripción en tiempo cuasi-real sobre Apple Silicon con MLX, para interfaces de subtitulado o asistentes locales.
- Evaluación de pipelines ASR en entornos ruidosos: el modelo sirve como baseline especializado en ruido de sala para comparar frente a Whisper genérico.

## Benchmarks y rendimiento

Métricas publicadas en la model card sobre clips reservados de African Next Voices, con tolerancia a palabras unidas y a una letra de diferencia en cinco:

| Modelo | WER limpio | WER ruido de sala |
|---|---|---|
| Modelo fuente (dsfsi-anv/whisper-large-v3-turbo-anv-zul) | 0.014 | 0.113 |
| Este modelo (coda-whisper-zul-mlx) | 0.009 | 0.038 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, Common Voice, FLEURS) en la información disponible.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: alrededor de 1,6 GB en float16 para pesos, más el overhead de activaciones y buffers de audio. El formato MLX está orientado a memoria unificada de Apple Silicon.
- GPUs recomendadas: por el formato MLX, principalmente chips Apple M-series (M1, M2, M3, M4 y variantes Pro/Max/Ultra). En GPU NVIDIA/AMD habría que convertir los pesos a safetensors o GGUF, lo que no está documentado por el autor.
- GPU de consumo: sí cabe en cualquier Apple Silicon con memoria unificada de 8 GB o superior. En consumer NVIDIA se requeriría conversión y no está soportado de serie.
- Opciones de despliegue: librería `mlx` (referenciada en la model card). No se documenta soporte oficial en vLLM, TGI, llama.cpp ni Ollama, aunque la conversión a GGUF para llama.cpp es viable técnicamente sin que el autor la haya publicado.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER ruido de sala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| coda-whisper-zul-mlx | No disponible (repo 1,6 GB fp16) | Audio 30 s | 0.038 | CC BY 4.0 | MLX en HF |
| dsfsi-anv/whisper-large-v3-turbo-anv-zul | No disponible | Audio 30 s | 0.113 | MIT | HF |
| openai/whisper-large-v3-turbo | 809 M | Audio 30 s | No evaluado aquí | MIT | HF |

No disponible más información comparativa con otros modelos ASR específicos de zulú o de lenguas bantúes.

## Limitaciones y advertencias

- Whisper no tiene token de zulú en su vocabulario: la model card instruye a decodificar con el token inglés (`en`) y con `condition_on_previous_text=False`; ignorar esto puede degradar seriamente la transcripción.
- El modelo está entrenado exclusivamente para zulú; su uso en otros idiomas o en mezclas de idiomas no está validado y probablemente produzca salidas erróneas.
- Sesgos: heredados del corpus African Next Voices y de Whisper; no hay análisis de sesgos documentado.
- Riesgo de alucinación típico de Whisper en pasajes de audio muy ruidosos o silenciosos.
- Restricción de uso de los datos de entrenamiento: African Next Voices prohíbe expresamente usar el corpus para text-to-speech, clonación de voz o síntesis de voz. La model card solicita no usar este modelo para esos fines.
- Licencia del modelo: CC BY 4.0, con atribución al proyecto CODA, Universidad Northeastern.
- Despliegue: dependencia estricta del stack MLX, lo que limita su uso a Apple Silicon salvo conversión de pesos.
- Adopción mínima (2 descargas), por lo que la fiabilidad en producción no está validada por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gyorilab/coda-whisper-zul-mlx
- Modelo base: https://huggingface.co/dsfsi-anv/whisper-large-v3-turbo-anv-zul
- Whisper large-v3-turbo (OpenAI): https://huggingface.co/openai/whisper-large-v3-turbo
- Proyecto CODA: https://github.com/codaproject/coda
- Corpus African Next Voices / Swivuriso: https://doi.org/10.5281/zenodo.17776289
- Paper (arXiv:2512.02201): https://arxiv.org/abs/2512.02201
- Room Impulse Response and Noise Database: https://www.openslr.org/28/
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/

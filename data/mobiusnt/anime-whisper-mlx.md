# mobiusNT/anime-whisper-mlx

## Resumen

anime-whisper-mlx es una conversión a formato Apple MLX (fp16) del modelo litagin/anime-whisper, un fine-tuning de Whisper orientado al reconocimiento automático del habla (ASR) en japonés. Lo publica el usuario mobiusNT y su propósito es permitir la carga directa del modelo en el ecosistema mlx-whisper sobre hardware de Apple (chips de la serie M), sin necesidad de reconvertir pesos.

El modelo hereda la arquitectura Whisper de OpenAI, un transformer encoder-decoder para transcripción de audio, y el trabajo de ajuste fino del autor original sobre datos en japonés. La conversión mantiene la licencia MIT del modelo base y se distribuye en un repositorio de 1,5 GB, coherente con pesos en fp16.

Su relevancia es práctica: facilita ejecutar ASR en japonés de forma local en Macs con Apple Silicon, un escenario habitual para desarrolladores que trabajan con contenido audiovisual japonés (anime, podcasts, vídeo) y prefieren inferencia on-device sin depender de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (transformer encoder-decoder para ASR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | fp16 (conversion MLX); no se documentan otras |
| Idiomas soportados | japones (etiqueta japanese); no se detallan otros |
| Licencia | MIT |
| Formato de pesos | MLX (fp16), cargable con mlx-whisper |

## Arquitectura y entrenamiento

La ficha del repositorio no describe la arquitectura en detalle más allá de identificar el modelo como Whisper y su uso para reconocimiento de voz. Whisper, en su formulación estándar, es un transformer encoder-decoder que procesa espectrogramas de audio de hasta 30 segundos y genera texto de forma autorregresiva. El modelo base litagin/anime-whisper es un fine-tuning de Whisper sobre datos en japonés, presumiblemente orientado a contenido de anime y habla japonesa en general.

La conversión realizada por mobiusNT se hizo con la herramienta `convert.py` de mlx-examples/whisper, produciendo pesos en fp16 para Apple MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del fine-tuning. El crédito del modelo y del ajuste corresponde al autor original.

## Capacidades

- Reconocimiento automático del habla (ASR) en japonés a partir de audio.
- Transcripción de audio a texto mediante la interfaz de mlx-whisper.
- Ejecución local en hardware Apple Silicon gracias al formato MLX.
- No se documentan capacidades de traducción, diarización de hablantes, tool calling, agentes ni modos de razonamiento.
- No se documenta soporte multilingüe más allá de la etiqueta japonesa.

## Casos de uso

- Transcripción de episodios de anime o drama japonés: el modelo, ajustado sobre habla japonesa, permite generar subtítulos o transcripciones de audio localmente en un Mac con Apple Silicon usando mlx-whisper, sin enviar contenido a servicios externos.
- Subtitulado de vídeo para creadores: integración en un pipeline que extraiga audio (por ejemplo con ffmpeg) y genere ficheros de subtítulos en japonés para plataformas de vídeo.
- Indexación y búsqueda de archivos de audio: transcribir un archivo de podcasts o grabaciones en japonés para construir un índice de texto consultable.
- Investigación en procesamiento de habla japonesa: uso como línea base de ASR en japonés para experimentos de comparación o fine-tuning adicional.
- Prototipado de aplicaciones de voz en Mac: desarrollo de demos de dictado o asistentes de voz en japonés con inferencia on-device.
- Archivado y accesibilidad: generación de transcripciones para material audiovisual japonés con fines de accesibilidad o documentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: el repositorio ocupa 1,5 GB en fp16, por lo que la inferencia requiere del orden de 2 GB de memoria unificada, más el overhead de mlx-whisper.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No está pensado para GPUs NVIDIA, ya que el formato es MLX.
- Cabe en equipos consumer: sí, en cualquier Mac con Apple Silicon con memoria suficiente (8 GB o más).
- Opciones de despliegue: mlx-whisper (librería MLX); no se documentan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| anime-whisper-mlx | no disponible | audio de 30 s (Whisper) | no disponible | MIT | Hugging Face (MLX) |
| litagin/anime-whisper | no disponible | audio de 30 s (Whisper) | no disponible | MIT | Hugging Face (formato original) |
| Whisper de OpenAI (tamaños small/medium) | 244 M / 769 M aprox. | audio de 30 s | benchmarks públicos de Whisper | MIT | Hugging Face, múltiples runtimes |

La comparativa se limita a señalar que anime-whisper-mlx es una conversión del modelo litagin/anime-whisper; no hay datos de rendimiento publicados para comparar numéricamente con Whisper estándar ni con otros modelos de ASR en japonés.

## Limitaciones y advertencias

- No se han publicado métricas de evaluación (WER, CER) en la información disponible; el rendimiento real en japonés no está cuantificado.
- Al ser un fine-tuning de Whisper, hereda las limitaciones típicas de la familia: ventana de audio de 30 segundos, posible degradación con ruido, solapamiento de hablantes o acentos no vistos en entrenamiento.
- Riesgo de alucinación en pasajes de audio ambiguos o silenciosos, comportamiento conocido en modelos Whisper.
- Solo se documenta el idioma japonés; no hay garantías para otros idiomas.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones del modelo base litagin/anime-whisper y de los datos de entrenamiento originales.
- El formato MLX limita el despliegue a hardware Apple; para GPUs NVIDIA u otros entornos habría que usar el modelo base en su formato original.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/mobiusNT/anime-whisper-mlx
- Modelo base: https://huggingface.co/litagin/anime-whisper
- Herramienta de conversión: mlx-examples/whisper (`convert.py`)

# alphaedge-ai/whisper-large-v3-turbo-haw-32768

## Resumen

`whisper-large-v3-turbo-haw-32768` es una versión recortada (trimmed) de `openai/whisper-large-v3-turbo`, publicada por el usuario alphaedge-ai y optimizada específicamente para el idioma hawaiano (`haw`). El modelo aplica la técnica de trimming de vocabulario: reduce el vocabulario original de 51.865 tokens a 32.768 tokens (una reducción del 36,82%), lo que se traduce en una disminución del 3,02% en el número de parámetros (de 808.878.080 a 784.432.640) y en una huella de memoria menor.

La relevancia de este modelo radica en que permite desplegar un sistema de reconocimiento automático del habla (ASR) para hawaiano con menos recursos computacionales que el modelo original, manteniendo un rendimiento esperado similar en ese idioma. Es un modelo especializado de un solo idioma: al eliminar los tokens poco frecuentes en hawaiano, el rendimiento en otros idiomas puede degradarse significativamente.

El modelo se distribuye en formato safetensors, con licencia Apache 2.0, y es compatible con la librería `transformers` y con endpoints de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para ASR) |
| Parametros totales | 784.432.640 (frente a 808.878.080 del original) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos en Whisper) |
| Tipos de cuantizacion | No disponible (pesos safetensors; cuantizacion no especificada) |
| Idiomas soportados | Hawaiano (`haw`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Whisper de OpenAI: un transformer encoder-decoder entrenado para reconocimiento automático del habla con supervisión débil a gran escala (Radford et al., 2022, arXiv:2212.04356). La variante `large-v3-turbo` reduce el número de capas del decoder respecto a `large-v3`, lo que acelera la inferencia.

Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming" (Bourdois et al., 2026). El proceso consiste en identificar los tokens del vocabulario relevantes para el hawaiano mediante minería de textos del dataset `lbourdois/fineweb-2-trimming` (71.087 textos utilizados para la minería) y eliminar el resto, reduciendo el vocabulario de 51.865 a 32.768 tokens. No se especifica en la información disponible si hubo reentrenamiento adicional, ajuste fino o RLHF tras el recorte.

## Capacidades

- Reconocimiento automático del habla (transcripción) en hawaiano.
- Procesamiento de audio a 16 kHz, tal como requiere Whisper.
- Tarea de transcripción configurable mediante `generate_kwargs` (`language: "hawaiian"`, `task: "transcribe"`).
- Integración con el pipeline `automatic-speech-recognition` de `transformers`.
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá de la transcripción estándar de Whisper.

## Casos de uso

- Transcripción de archivos de audio en hawaiano: el modelo convierte grabaciones a 16 kHz en texto mediante el pipeline de `transformers`, siendo adecuado por su especialización en `haw` y su menor huella de memoria frente al modelo original.
- Archivado y digitalización de patrimonio oral hawaiano: permite transcribir entrevistas, canciones o relatos históricos en hawaiano con un modelo ligero desplegable en infraestructura modesta.
- Subtitulado de contenido audiovisual en hawaiano: integrable en pipelines de procesado de vídeo para generar subtítulos automáticos en ese idioma.
- Aplicaciones educativas de aprendizaje de hawaiano: transcripción de ejercicios orales o grabaciones de estudiantes para su evaluación.
- Servicios de atención en contextos donde se hable hawaiano: transcripción de llamadas o mensajes de voz con un modelo de menor coste computacional que el original.
- Investigación lingüística: generación de corpus textuales a partir de audio en hawaiano para estudios de la lengua, aprovechando la reducción de vocabulario específica del idioma.
- Despliegue en entornos con recursos limitados: al reducir parámetros y vocabulario, el modelo es apto para servidores con menos VRAM que los necesarios para `whisper-large-v3-turbo` completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 784.432.640 parámetros y un tamaño de repositorio de 1,6 GB, por lo que en precisión completa (fp32) requeriría del orden de 3 GB de VRAM, y en fp16/bf16 aproximadamente 1,6 GB (estimación orientativa, no confirmada en la información).
- GPU recomendadas: no especificadas en la información disponible.
- Compatibilidad con GPU de consumo: por el tamaño del repositorio (1,6 GB) es probable que quepa en GPU de consumo con al menos 4 GB de VRAM, aunque no se confirma en la documentación.
- Opciones de despliegue: pipeline `automatic-speech-recognition` de `transformers`; compatibilidad con endpoints de inferencia. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-haw-32768 | 784.432.640 | 32.768 | Hawaiano (`haw`) | Apache 2.0 | Versión trimmed especializada |
| openai/whisper-large-v3-turbo | 808.878.080 | 51.865 | Multilingüe | Apache 2.0 | Modelo base original |
| openai/whisper-large-v3 | No disponible en la información | No disponible en la información | Multilingüe | Apache 2.0 | Variante anterior de mayor tamaño |

## Limitaciones y advertencias

- El modelo está especializado únicamente en hawaiano; el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens del vocabulario que no son frecuentes en `haw`.
- Al ser una versión trimmed, el rendimiento esperado es similar al original solo en hawaiano; no hay benchmarks publicados que lo confirmen.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio ambiguos o con ruido.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de sus términos.
- El modelo tiene muy pocas descargas (2) y ningún like, lo que indica que no ha sido ampliamente validado por la comunidad.
- No se especifican requisitos de cuantización ni formatos alternativos (GGUF, etc.), lo que puede limitar su despliegue en herramientas que no usen `transformers`.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-haw-32768
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

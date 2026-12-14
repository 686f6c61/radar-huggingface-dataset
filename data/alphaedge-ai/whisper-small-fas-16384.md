# alphaedge-ai/whisper-small-fas-16384

## Resumen

`whisper-small-fas-16384` es una variante podada (*trimmed*) de `openai/whisper-small` desarrollada por `alphaedge-ai`, especializada en reconocimiento automático del habla (ASR) en persa (`fa`). El modelo reduce el vocabulario original de Whisper de 51.865 a 16.384 tokens, lo que elimina el 68,41 % de las entradas del vocabulario y rebaja el total de parámetros de 241.734.912 a 214.485.504 (un 11,27 % menos), con un repositorio de 0,4 GB en formato safetensors.

La poda se realizó con el método *trimming* documentado por Hugging Face, usando 200.000 textos del conjunto `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes en persa. El resultado es un modelo de transcripción más ligero y con menor huella de memoria, pensado para despliegues en producción donde el idioma de entrada está acotado. Es relevante porque demuestra una técnica de compresión sencilla y reproducible que mantiene el pipeline estándar de `transformers` sin necesidad de reentrenar.

Al estar basado en Whisper small (arquitectura encoder-decoder transformer de ~244 M de parámetros originales), hereda la ventana de audio de 30 segundos y el enfoque multitarea de Whisper, aunque su vocabulario reducido lo hace inadecuado para idiomas distintos del persa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer) |
| Parametros totales | 214.485.504 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s, característica de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | persa (`fa`) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un Whisper small estándar (encoder-decoder transformer con atención, entrenado originalmente por OpenAI con supervisión débil a gran escala, según el paper arXiv:2212.04356). No se ha reentrenado: la adaptación consiste en una reducción del vocabulario del tokenizador de 51.865 a 16.384 tokens, eliminando los tokens poco frecuentes en persa.

El proceso de *trimming* se apoyó en 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para minar la frecuencia de tokens en persa y conservar únicamente los más relevantes. Al recortar el vocabulario, se eliminan las filas correspondientes de la matriz de embeddings y de la capa de salida, reduciendo el tamaño del modelo en 11,27 %. No se documenta en la información disponible ningún ajuste fino adicional, RLHF ni cambio en el esquema de entrenamiento.

## Capacidades

- Reconocimiento automático del habla (ASR) en persa, con tarea de transcripción (`task: transcribe`).
- Pipeline de `transformers` (`automatic-speech-recognition`) con `AutoProcessor` y `pipeline`.
- Entrada de audio a 16 kHz (frecuencia de muestreo requerida por Whisper).
- Compatible con `endpoints_compatible` según los tags del Hub.
- No se documenta soporte de traducción, tool calling, agentes, visión ni otras modalidades más allá de ASR.
- Capacidad multilingüe limitada: el autor advierte explícitamente que puede no funcionar bien en otros idiomas distintos del persa.

## Casos de uso

- Transcripción de llamadas de atención al cliente en persa: el modelo convierte audio telefónico (resampleado a 16 kHz) en texto para su posterior análisis, con menor huella de memoria que Whisper small completo.
- Subtitulado automático de vídeo en persa: integración en pipelines de procesado de medios que segmentan el audio en ventanas de 30 segundos y generan subtítulos.
- Generación de actas de reuniones en persa: transcripción de grabaciones para alimentar resúmenes posteriores con un LLM.
- Búsqueda sobre archivos de audio en persa: indexación de transcripciones para búsqueda por texto en plataformas de contenido.
- Asistentes de voz en persa: reconocimiento de comandos o dictado en aplicaciones de escritorio o móvil con recursos limitados.
- Investigación en ASR de bajo recurso: base ligera para experimentos de ajuste fino o comparación de técnicas de compresión de vocabulario en persa.
- Despliegue en entornos con restricciones de memoria: al reducir parámetros y vocabulario, encaja mejor en instancias pequeñas o en GPU de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene ~214 M de parámetros; en fp32 ocupa aproximadamente 0,86 GB de pesos, en fp16 ~0,43 GB y en int8 ~0,21 GB, más el overhead de activaciones y del feature extractor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; funciona en RTX 3060, RTX 4090, A100 o H100 sin problemas.
- Cabe en GPU de consumo: sí, en tarjetas de gama media y baja (por ejemplo, GTX 1650 o superiores).
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), servidores compatibles con endpoints del Hub; no se documenta soporte específico de vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-fas-16384 | 214.485.504 | no disponible (audio 30 s) | persa | apache-2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | no disponible (audio 30 s) | multilingüe | apache-2.0 | Hugging Face |
| whisper-small (variantes trimmed de otros idiomas) | variable | no disponible | idioma específico | apache-2.0 | Hugging Face |

Frente a `openai/whisper-small`, este modelo reduce un 11,27 % los parámetros y un 68,41 % el vocabulario, a cambio de perder cobertura multilingüe. No se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens de otros idiomas; el autor advierte que el rendimiento fuera del persa puede degradarse notablemente.
- Riesgo de alucinación inherente a Whisper en segmentos de audio con ruido, silencios o habla no inteligible.
- Sesgos heredados de los datos de entrenamiento originales de Whisper (supervisión débil a gran escala).
- Requiere audio a 16 kHz; es necesario resamplear entradas de otras frecuencias.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los datos de minería (`lbourdois/fineweb-2-trimming`) si se redistribuye.
- No se han publicado benchmarks que validen la calidad de transcripción en persa tras la poda.
- Modelo con muy pocas descargas (26) y sin likes: poca validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-fas-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

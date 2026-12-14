# alphaedge-ai/whisper-small-haw-16384

## Resumen

`whisper-small-haw-16384` es una variante podada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai y optimizada específicamente para reconocimiento automático del habla en hawaiano (`haw`). El modelo aplica la técnica de trimming de vocabulario: se reduce el vocabulario del tokenizador de Whisper de 51.865 a 16.384 tokens, eliminando los tokens poco relevantes para el hawaiano, lo que da como resultado un modelo un 11,27 % más pequeño (214.485.504 parámetros frente a 241.734.912 del original) y con una huella de memoria menor.

La arquitectura subyacente es la de Whisper small: un modelo encoder-decoder de tipo transformer con aproximadamente 244 millones de parámetros en su versión original, entrenado por OpenAI para transcripción y traducción de voz. Esta versión mantiene la arquitectura y los pesos del modelo base, pero con las capas de embedding y la cabeza de salida recortadas al nuevo tamaño de vocabulario.

El modelo es relevante para despliegues en entornos con recursos limitados que necesiten transcripción de hawaiano, ya que reduce el tamaño del repositorio a unos 0,4 GB y mantiene la compatibilidad con la librería `transformers` y con endpoints de inferencia. Su licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper small) |
| Parametros totales | 214.485.504 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos, estándar de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización posterior con herramientas estándar) |
| Idiomas soportados | Hawaiano (`haw`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`, un transformer encoder-decoder diseñado para tareas de reconocimiento automático del habla. El encoder procesa espectrogramas mel de audio de 16 kHz y el decoder genera tokens de texto de forma autorregresiva. La innovación principal de esta variante es el trimming del vocabulario: mediante el dataset `lbourdois/fineweb-2-trimming` y 71.087 textos utilizados para el minado de tokens, se identificaron los tokens relevantes para el hawaiano y se recortó el vocabulario de 51.865 a 16.384 tokens, lo que reduce el tamaño del modelo en un 11,27 %.

No se dispone de información sobre el proceso de entrenamiento adicional, fine-tuning o datos específicos de audio utilizados para el hawaiano. El modelo base Whisper fue entrenado por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356). Esta versión no indica si se realizó ajuste fino posterior sobre datos de hawaiano o si simplemente se aplicó el recorte de vocabulario sobre los pesos originales.

## Capacidades

- Reconocimiento automático del habla (ASR) en hawaiano.
- Transcripción de audio de 16 kHz (frecuencia de muestreo requerida por Whisper).
- Compatible con el pipeline `automatic-speech-recognition` de `transformers`.
- Soporte de la tarea de transcripción (`task: transcribe`) y, potencialmente, traducción (`task: translate`), aunque no se detalla en la model card.
- No se documentan capacidades de tool calling, agentes, visión, audio más allá de ASR, ni razonamiento multi-paso.
- Capacidad multilingüe limitada: el recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del hawaiano puede degradarse significativamente.

## Casos de uso

- Transcripción de audio en hawaiano para archivos históricos o culturales: el modelo permite convertir grabaciones en hawaiano a texto con un modelo de tamaño reducido (0,4 GB), adecuado para digitalización de patrimonio oral.
- Subtitulado automático de contenido audiovisual en hawaiano: integrable en pipelines de procesamiento de vídeo para generar subtítulos en tiempo casi real en entornos con GPU modesta.
- Aplicaciones educativas de aprendizaje de hawaiano: transcripción de lecciones o ejercicios orales para retroalimentación automática.
- Sistemas de accesibilidad para hablantes de hawaiano: conversión de voz a texto en aplicaciones de asistencia para personas con discapacidad auditiva.
- Análisis de llamadas o entrevistas en hawaiano: procesamiento por lotes de grabaciones para extracción de texto y posterior análisis.
- Despliegue en dispositivos con recursos limitados: al reducir el tamaño del modelo un 11,27 % y el repositorio a 0,4 GB, es viable en GPUs de gama media o incluso CPU con cuantización, para aplicaciones de transcripción en el borde.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 214 millones de parámetros; en precisión fp32 ocuparía aproximadamente 0,86 GB de pesos, y en fp16 unos 0,43 GB. Con cuantización a 8 bits podría reducirse a unos 0,22 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre, como NVIDIA GTX 1650, RTX 3050, RTX 4090, A100 o H100 (estas últimas sobredimensionadas para este tamaño).
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer con más de 1 GB de VRAM, e incluso en CPU con cuantización.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), potencialmente `whisper.cpp` o `faster-whisper` si se convierten los pesos, y endpoints compatibles con Hugging Face Inference Endpoints (el tag `endpoints_compatible` está presente).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `alphaedge-ai/whisper-small-haw-16384` | 214.485.504 | No disponible (audio 30 s) | Hawaiano | Apache 2.0 | Hugging Face |
| `openai/whisper-small` | 241.734.912 | No disponible (audio 30 s) | Multilingüe (99 idiomas) | Apache 2.0 | Hugging Face |
| `openai/whisper-base` | ~74 millones | No disponible (audio 30 s) | Multilingüe | Apache 2.0 | Hugging Face |

El modelo trimmed es un 11,27 % más pequeño que `whisper-small` original, pero sacrifica cobertura multilingüe a cambio de especialización en hawaiano. Frente a `whisper-base`, es más grande pero ofrece mayor capacidad de representación para el hawaiano. No se dispone de datos de rendimiento comparativo en benchmarks.

## Limitaciones y advertencias

- El recorte de vocabulario elimina tokens de otros idiomas, por lo que el rendimiento en idiomas distintos del hawaiano puede ser deficiente o inexistente.
- No se han publicado métricas de evaluación (WER, etc.) para esta variante, por lo que se desconoce su precisión real en hawaiano.
- Riesgo de alucinación inherente a los modelos Whisper en segmentos de audio con silencio o ruido.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Whisper tiene su propia licencia (MIT/Apache 2.0 según la versión); se recomienda verificar compatibilidad.
- El modelo requiere audio a 16 kHz; no se documenta soporte para otras frecuencias sin remuestreo.
- No se dispone de información sobre sesgos específicos del hawaiano ni sobre la calidad del dataset de minado.
- El tamaño del repositorio (0,4 GB) y el número de descargas (3) sugieren un modelo poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-haw-16384
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper Whisper: https://arxiv.org/abs/2212.04356

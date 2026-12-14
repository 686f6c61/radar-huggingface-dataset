# alphaedge-ai/whisper-large-v3-turbo-zho-16384

## Resumen

`alphaedge-ai/whisper-large-v3-turbo-zho-16384` es una versión recortada mediante la técnica de *trimming* de vocabulario del modelo `openai/whisper-large-v3-turbo`, optimizada específicamente para el idioma chino. Desarrollado por el usuario `alphaedge-ai`, reduce el vocabulario original de 51.865 tokens a 16.384 tokens, lo que supone una disminución del 68,41% en el tamaño del vocabulario y del 5,61% en el número total de parámetros (de 808.878.080 a 763.461.120).

El modelo resuelve un problema concreto: el despliegue de Whisper large-v3-turbo en entornos donde el vocabulario multilingüe completo supone una sobrecarga innecesaria de memoria. Al eliminar los tokens poco frecuentes en chino, se obtiene un modelo más ligero (1,5 GB en el repositorio) manteniendo un rendimiento esperado similar al original para ese idioma. Es relevante para desarrolladores que necesitan transcripción automática de voz en chino con requisitos de memoria reducidos, ya sea en servidores o en dispositivos con recursos limitados.

La arquitectura subyacente es la de Whisper large-v3-turbo (transformer encoder-decoder para reconocimiento automático del habla), con licencia Apache 2.0 y formato de pesos safetensors compatible con la librería `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo) |
| Parametros totales | 763.461.120 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio de 30 segundos, característica de Whisper) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no documenta cuantizaciones específicas) |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-large-v3-turbo`, un transformer encoder-decoder diseñado para reconocimiento automático del habla. La innovación principal de esta variante es el *trimming* de vocabulario: se eliminaron los tokens del vocabulario original (51.865) que no son relevantes para el chino, reduciendo el vocabulario a 16.384 tokens. Este proceso se realizó mediante minería de textos sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens más frecuentes en chino.

El resultado es una reducción del 5,61% en parámetros totales y del 68,41% en el tamaño del vocabulario. No se documenta un reentrenamiento completo ni ajuste fino adicional: el modelo es una versión "recortada" del original, por lo que conserva los pesos del modelo base para los tokens retenidos. No se dispone de información sobre el número de tokens de entrenamiento original, la composición del dataset de Whisper ni si hubo RLHF/DPO, ya que esos datos pertenecen al modelo base y no se detallan en la model card.

## Capacidades

- Reconocimiento automático del habla (ASR) en chino, con transcripción de audio a texto.
- Procesamiento de audio a 16 kHz (requisito de Whisper, documentado en el ejemplo de uso con `librosa`).
- Soporte de pipeline `automatic-speech-recognition` de `transformers`.
- Compatible con endpoints (tag `endpoints_compatible`).
- Capacidad multilingüe limitada: solo chino; el autor advierte que el rendimiento en otros idiomas puede degradarse porque se eliminaron tokens no comunes en chino.
- No se documentan capacidades de tool calling, agentes, visión, audio generativo ni modo de razonamiento (thinking mode).

## Casos de uso

- Transcripción de reuniones y llamadas en chino: el modelo puede procesar audio de 30 segundos por ventana (característica de Whisper) y transcribir conversaciones en chino con un footprint de memoria reducido (763M parámetros, 1,5 GB), adecuado para servidores con GPU de gama media.
- Subtitulado automático de vídeo en chino: integrable en pipelines de procesamiento de vídeo mediante la API de `transformers`; la reducción de vocabulario disminuye la memoria necesaria en producción sin pérdida esperada de calidad para chino.
- Atención al cliente por voz en chino: transcripción de llamadas en tiempo casi real en entornos con recursos limitados, usando el pipeline de ASR con `generate_kwargs={"language": "chinese", "task": "transcribe"}`.
- Archivado y búsqueda de audio en chino: conversión masiva de grabaciones a texto indexable, aprovechando el menor tamaño del modelo para despliegues en clústeres con múltiples instancias.
- Transcripción en dispositivos edge o entornos con VRAM limitada: al ser un 5,61% más pequeño que el original, puede ejecutarse en GPUs consumer con cuantización adicional (aunque el autor no documenta cuantizaciones específicas).
- Investigación en ASR para chino: base ligera para experimentos de ajuste fino o evaluación de técnicas de trimming, con licencia Apache 2.0 que permite uso comercial y modificación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de WER (word error rate) ni comparaciones cuantitativas con el modelo original u otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 763M parámetros en fp32 serían aproximadamente 3 GB, y en fp16 unos 1,5 GB (estimación basada en el tamaño de parámetros, no documentada por el autor).
- GPU recomendadas: no disponible; por tamaño, cabría en GPUs consumer como RTX 3060, RTX 4070 o RTX 4090, así como en A100/H100 para despliegues de alta concurrencia.
- Cabe en consumer GPU: sí, previsiblemente en cualquier GPU con al menos 2-3 GB de VRAM (estimación no confirmada por el autor).
- Opciones de despliegue: `transformers` (documentado en la model card), pipeline `automatic-speech-recognition`; compatible con endpoints. No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-large-v3-turbo-zho-16384 | 763.461.120 | 30 s (Whisper) | Chino | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3-turbo | 808.878.080 | 30 s (Whisper) | Multilingüe | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | No disponible en la información | 30 s (Whisper) | Multilingüe | Apache 2.0 | Hugging Face |

El modelo recortado ofrece un 5,61% menos de parámetros y un vocabulario un 68,41% menor que `openai/whisper-large-v3-turbo`, a cambio de perder soporte multilingüe y quedarse solo en chino. Frente a `openai/whisper-large-v3`, no se dispone de datos comparativos de parámetros o rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento degradado en idiomas distintos del chino: el autor advierte explícitamente que los tokens no comunes en chino fueron eliminados, por lo que el modelo puede no funcionar bien en otras lenguas.
- Sesgos conocidos: no documentados en la model card; al derivar de Whisper, hereda los sesgos del modelo base (no detallados aquí).
- Riesgo de alucinación: no documentado específicamente para esta variante; Whisper en general puede alucinar texto en segmentos de silencio o ruido.
- Limitaciones de contexto: ventana de audio de 30 segundos por segmento (característica de Whisper), no documentada explícitamente en la model card pero inherente a la arquitectura.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se identifican restricciones adicionales.
- Caveats para producción: el modelo tiene solo 49 descargas y 0 likes en el momento de la consulta, lo que indica poca validación comunitaria; no hay benchmarks publicados que confirmen el rendimiento esperado; el autor no documenta cuantizaciones ni requisitos de hardware verificados.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-large-v3-turbo-zho-16384
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

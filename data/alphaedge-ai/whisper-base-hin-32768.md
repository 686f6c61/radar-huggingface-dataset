# alphaedge-ai/whisper-base-hin-32768

## Resumen

`alphaedge-ai/whisper-base-hin-32768` es una variante podada (trimmed) de `openai/whisper-base`, especializada en reconocimiento automático del habla en hindi. El autor, alphaedge-ai, ha aplicado la técnica de trimming de vocabulario para reducir el tamaño del vocabulario de 51.865 a 32.768 tokens, lo que se traduce en una reducción del 36,82% en el vocabulario y del 13,47% en el número total de parámetros (de 72.593.920 a 62.816.256).

El modelo conserva la arquitectura encoder-decoder transformer de Whisper (Radford et al., 2022) y el pipeline `automatic-speech-recognition` de la librería transformers, pero con una huella de memoria menor, lo que facilita su despliegue en entornos con recursos limitados. La poda se realizó minando 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens menos relevantes para el hindi y eliminarlos del vocabulario.

Es relevante ahora porque demuestra una vía práctica de compresión de modelos ASR sin reentrenamiento completo, manteniendo un rendimiento esperado similar al original para el idioma objetivo, con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s en Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no especificada) |
| Idiomas soportados | hindi (hi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `openai/whisper-base`, un transformer encoder-decoder con 72.593.920 parámetros y un vocabulario original de 51.865 tokens, entrenado por OpenAI con supervisión débil a gran escala (Radford et al., 2022). Sobre esa base, alphaedge-ai aplica la técnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming": se minan 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para estimar la frecuencia de uso de cada token en hindi y se eliminan los tokens poco relevantes hasta dejar el vocabulario en 32.768 tokens.

El resultado es un modelo con 62.816.256 parámetros (13,47% menos) y un vocabulario un 36,82% menor. No se indica en la información disponible si hubo un ajuste fino posterior a la poda ni qué datos o hiperparámetros se usaron para ello. La model card advierte de que el modelo puede no funcionar bien en otros idiomas, ya que los tokens eliminados eran los menos usados en el hindi.

## Capacidades

- Reconocimiento automático del habla (ASR) en hindi, con pipeline `automatic-speech-recognition` de transformers.
- Transcripción de audio a 16 kHz (requisito de Whisper), con ventana de audio de 30 segundos por segmento.
- Soporte de la tarea `transcribe` mediante `generate_kwargs={"language": "hindi", "task": "transcribe"}`.
- Integración con `AutoProcessor`, `AutoModelForSpeechSeq2Seq` y `pipeline` de transformers.
- No se documentan capacidades de traducción, tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.
- No se documenta modo de razonamiento ni etiquetas think.

## Casos de uso

- Transcripción de reuniones y llamadas en hindi: el modelo convierte audio de 16 kHz en texto mediante el pipeline de transformers, adecuado para equipos que necesitan actas automáticas en hindi con un modelo de menos de 63 millones de parámetros.
- Subtitulado de vídeo en hindi: se puede integrar en un pipeline de procesamiento por lotes que segmenta el audio en ventanas de 30 segundos y genera subtítulos, aprovechando el menor consumo de memoria frente al whisper-base original.
- Atención al cliente en hindi: transcripción de grabaciones de call center para análisis de calidad o búsqueda de palabras clave, con despliegue en CPU o GPU de gama baja gracias a los 62,8 millones de parámetros.
- Dictado y notas de voz: integración en aplicaciones móviles o de escritorio que transcriben notas de voz en hindi en local, con pesos safetensors de 0,1 GB en el repositorio.
- Accesibilidad: generación de transcripciones para contenido en hindi dirigido a personas con discapacidad auditiva, usando el modelo como componente de un pipeline ASR más amplio.
- Investigación en compresión de modelos: el modelo sirve como referencia para estudiar el impacto del trimming de vocabulario en ASR, comparando su rendimiento con `openai/whisper-base` en hindi.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 62,8 millones de parámetros en fp32 el modelo ocupa aproximadamente 0,25 GB de pesos, y en fp16 unos 0,13 GB, más el overhead de activaciones y del feature extractor.
- GPU recomendadas: no disponible; por tamaño, cabe en cualquier GPU consumer (RTX 3060, RTX 4090) y probablemente en CPU para inferencia por lotes pequeños.
- Cabe en consumer GPU: sí, por el tamaño reducido del modelo (0,1 GB de repositorio).
- Opciones de despliegue: pipeline de transformers (documentado en la model card); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Contexto audio |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-hin-32768 | 62.816.256 | 32.768 | hindi | apache-2.0 | 30 s (Whisper) |
| openai/whisper-base | 72.593.920 | 51.865 | multilingue | apache-2.0 | 30 s (Whisper) |
| openai/whisper-small | no disponible en la informacion | no disponible | multilingue | apache-2.0 | 30 s (Whisper) |

El modelo trimmed reduce parámetros y vocabulario frente a `openai/whisper-base`, a costa de perder cobertura multilingüe. No hay datos de benchmarks que permitan comparar rendimiento en hindi.

## Limitaciones y advertencias

- El modelo está optimizado solo para hindi; la model card advierte de que puede no funcionar bien en otros idiomas porque se eliminaron tokens poco usados en el idioma seleccionado.
- Riesgo de alucinación propio de Whisper en segmentos de audio con ruido o silencios, no cuantificado en la información disponible.
- No se han publicado benchmarks que confirmen que el rendimiento en hindi sea equivalente al del modelo original.
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las obligaciones de la licencia.
- El modelo requiere audio remuestreado a 16 kHz; no hacerlo degrada la transcripción.
- El repositorio tiene pocas descargas (29) y 0 likes, lo que sugiere poca validación comunitaria.
- No se documentan cuantizaciones ni formatos alternativos a safetensors.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-hin-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

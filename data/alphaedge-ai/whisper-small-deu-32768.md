# alphaedge-ai/whisper-small-deu-32768

## Resumen

`whisper-small-deu-32768` es una variante podada (trimmed) de `openai/whisper-small`, desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en alemán. El modelo reduce el vocabulario original de Whisper de 51.865 a 32.768 tokens mediante la técnica de trimming, lo que elimina los tokens poco relevantes para el alemán y disminuye el número de parámetros de 241.734.912 a 227.068.416 (un 6,07% menos), con una reducción del vocabulario del 36,82%.

La propuesta es relevante porque mantiene el pipeline estándar de Whisper (transformers, safetensors, pipeline `automatic-speech-recognition`) y la licencia Apache 2.0 del modelo original, pero con una huella de memoria menor, lo que facilita su despliegue en entornos con recursos limitados o en el borde (edge). El modelo está pensado exclusivamente para alemán: los tokens eliminados del vocabulario corresponden a otros idiomas, por lo que su rendimiento fuera del alemán puede degradarse.

El modelo se publica bajo la licencia Apache 2.0, con pesos en formato safetensors y un tamaño de repositorio de 0,5 GB. La fecha de creación es el 29 de mayo de 2026 y la última actualización el 14 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer para speech-to-text) |
| Parametros totales | 227.068.416 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estándar) |
| Idiomas soportados | alemán (de) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-small`: un transformer encoder-decoder entrenado para transcripción y traducción de voz, con una ventana de audio de 30 segundos y una frecuencia de muestreo de 16 kHz. No se ha reentrenado el modelo desde cero; se trata de una poda de vocabulario (trimming) aplicada sobre los pesos del modelo base `openai/whisper-small`, manteniendo la relación de cuantización declarada en los metadatos del Hub (`base_model_relation: quantized`).

El proceso de trimming se realizó con el dataset `lbourdois/fineweb-2-trimming`, usando 200.000 textos para minar qué tokens del vocabulario son relevantes en alemán. Los tokens no utilizados en ese idioma se eliminaron, reduciendo el vocabulario de 51.865 a 32.768 tokens. No se dispone de información sobre datos de entrenamiento adicionales, RLHF, DPO ni innovaciones técnicas más allá de la propia poda de vocabulario.

## Capacidades

- Reconocimiento automático del habla (ASR) en alemán: transcripción de audio a texto.
- Pipeline estándar de `transformers` (`automatic-speech-recognition`) con `AutoProcessor` y `AutoModelForSpeechSeq2Seq`.
- Compatible con endpoints del Hub (`endpoints_compatible`).
- Entrada de audio a 16 kHz (requisito de Whisper).
- No se documentan capacidades de traducción, tool calling, agentes, visión, audio generativo ni modo de razonamiento.
- Capacidad multilingüe limitada: el modelo está optimizado solo para alemán y puede degradarse en otros idiomas.

## Casos de uso

- Transcripción de reuniones y llamadas en alemán: el modelo convierte audio de 16 kHz en texto mediante el pipeline de `transformers`, con una huella de memoria un 6,07% menor que la del Whisper small original, lo que reduce el coste de despliegue en servidores modestos.
- Subtitulado automático de vídeo en alemán: integrable en pipelines de procesado de medios que segmentan el audio en ventanas de hasta 30 segundos y generan subtítulos con `generate_kwargs={"language": "german", "task": "transcribe"}`.
- Atención al cliente con voz en alemán: transcripción de grabaciones o llamadas para análisis de calidad, clasificación de intenciones o generación de resúmenes posteriores con un LLM.
- Despliegue en el borde (edge) o en dispositivos con recursos limitados: al reducir el vocabulario y el número de parámetros, el modelo ocupa menos memoria y puede ejecutarse en entornos donde el Whisper small completo resultaría ajustado.
- Investigación en ASR en alemán: base ligera para experimentos de fine-tuning o evaluación de técnicas de poda de vocabulario en modelos de reconocimiento de voz.
- Procesado por lotes de archivos de audio en alemán: transcripción masiva de grabaciones (podcasts, entrevistas, archivos históricos) usando el pipeline de Hugging Face con `librosa` para la carga y remuestreo a 16 kHz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,9 GB solo para pesos (227 M de parámetros × 4 bytes); en fp16/bf16, alrededor de 0,45 GB.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; el modelo es pequeño y cabe en GPUs de consumo como RTX 3060, RTX 4060 o RTX 4090, así como en A100/H100 para despliegues de alto throughput.
- Cabe en GPU de consumo: sí, en la práctica totalidad de GPUs consumer actuales.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), servidores de inferencia compatibles con endpoints del Hub; no se documentan integraciones específicas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Vocabulario | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-small-deu-32768 | 227.068.416 | 32.768 | alemán | Apache 2.0 | Hugging Face |
| openai/whisper-small | 241.734.912 | 51.865 | multilingüe | Apache 2.0 | Hugging Face |
| openai/whisper-base | no disponible en la informacion proporcionada | no disponible | multilingüe | Apache 2.0 | Hugging Face |

El modelo podado reduce un 6,07% los parámetros y un 36,82% el vocabulario respecto a `openai/whisper-small`, a cambio de perder cobertura multilingüe. Frente a `openai/whisper-base` (de menor tamaño), no se dispone de datos comparativos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de Whisper hereda los sesgos del modelo base en cuanto a acentos, dialectos y calidad de audio.
- Riesgo de alucinación: Whisper puede generar transcripciones plausibles pero incorrectas en audio ruidoso o silencioso; el trimming no elimina este riesgo.
- Limitaciones de idioma: el modelo está optimizado solo para alemán; los tokens de otros idiomas fueron eliminados del vocabulario, por lo que el rendimiento fuera del alemán puede degradarse significativamente.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Caveats para producción: requiere audio a 16 kHz; la ventana de contexto de audio es de 30 segundos por segmento; no se han publicado benchmarks que validen el rendimiento tras el trimming frente al modelo original; el número de descargas (27) y likes (0) es bajo, por lo que la validación comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-small-deu-32768
- Modelo base: https://huggingface.co/openai/whisper-small
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

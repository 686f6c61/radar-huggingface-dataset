# alphaedge-ai/whisper-base-guj-32768

## Resumen

`alphaedge-ai/whisper-base-guj-32768` es una versión recortada (trimmed) de `openai/whisper-base`, un modelo de reconocimiento automático del habla (ASR) desarrollado originalmente por OpenAI. La variante ha sido publicada por alphaedge-ai y está optimizada específicamente para el idioma guyaratí (código `gu`), mediante una reducción del vocabulario del tokenizador de 51.865 a 32.768 tokens.

El recorte elimina los tokens poco frecuentes en guyaratí, lo que reduce el tamaño del modelo un 13,47% (de 72.593.920 a 62.816.256 parámetros) y disminuye la huella de memoria en inferencia. El modelo mantiene la arquitectura encoder-decoder transformer de Whisper y la licencia Apache 2.0 del original, lo que facilita su uso comercial.

Su relevancia radica en que permite desplegar ASR en guyaratí con menos recursos que el modelo base completo, a costa de perder capacidad multilingüe: al haber eliminado tokens de otros idiomas, el rendimiento fuera del guyaratí puede degradarse notablemente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | 62.816.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion posterior con herramientas estándar) |
| Idiomas soportados | guyaratí (`gu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-base`: un transformer encoder-decoder con aproximadamente 62,8 millones de parámetros tras el recorte, diseñado para transcripción de audio de hasta 30 segundos por ventana a 16 kHz. Whisper fue entrenado por OpenAI con supervisión débil a gran escala (paper arXiv:2212.04356), pero esta variante no ha sido reentrenada: es un proceso de trimming que reduce el vocabulario del tokenizador y ajusta las capas de embeddings y de salida en consecuencia.

El proceso de selección de tokens se realizó sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming`, identificando los tokens más relevantes para el guyaratí y descartando el resto. El vocabulario resultante es de 32.768 tokens (frente a 51.865 del original, una reducción del 36,82%). No se dispone de información sobre fine-tuning adicional, RLHF ni datos de entrenamiento específicos para esta variante.

## Capacidades

- Reconocimiento automático del habla (transcripción) en guyaratí.
- Traducción de audio a texto únicamente en el sentido audio-guyaratí (tarea `transcribe`); la tarea `translate` a inglés puede verse afectada por el recorte de vocabulario.
- Procesamiento de audio a 16 kHz con ventanas de hasta 30 segundos.
- Integración directa con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq` y `pipeline`.
- No dispone de tool calling, capacidades de agente, visión ni modo de razonamiento.
- Capacidad multilingüe muy limitada: el recorte elimina tokens de otros idiomas, por lo que no se recomienda su uso fuera del guyaratí.

## Casos de uso

- Transcripción de reuniones y llamadas en guyaratí: el modelo convierte audio de hasta 30 segundos por segmento en texto, adecuado para actas automáticas o subtitulado en entornos donde el guyaratí es la lengua principal.
- Subtitulado de vídeo y contenido audiovisual en guyaratí: al tener un tamaño reducido (0,1 GB en el repositorio), puede desplegarse en servidores modestos para generar subtítulos en lotes.
- Atención al cliente por voz en guyaratí: integrado en un pipeline de ASR + NLP, permite transcribir consultas telefónicas o de voz en centros de atención en la India.
- Sistemas de accesibilidad para hablantes de guyaratí: dictado por voz o lectura de contenido para personas con discapacidad visual, ejecutándose en hardware de gama media.
- Archivado y búsqueda de audio en guyaratí: transcripción masiva de grabaciones históricas o periodísticas para indexación y búsqueda textual.
- Investigación en ASR de bajos recursos: como punto de partida para experimentos de fine-tuning o comparación de técnicas de compresión (trimming) en lenguas indoarias.
- Despliegue en el borde (edge): su reducido tamaño permite ejecutarlo en dispositivos con recursos limitados para transcripción offline en guyaratí.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica únicamente que el modelo recortado "debería comportarse de forma similar al original" en guyaratí, sin cifras de WER (word error rate) ni comparativas numéricas.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5-1 GB en FP32 (62,8 M de parámetros) y menos de 0,5 GB en FP16 o cuantización de 8 bits.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es más que suficiente; también funciona en CPU con latencia aceptable para audio corto.
- Cabe en GPU consumer y en dispositivos con poca memoria; el repositorio ocupa 0,1 GB.
- Opciones de despliegue: `transformers` (pipeline de ASR), `vLLM` no aplica (no es un modelo de lenguaje generativo), `llama.cpp` no soporta Whisper de forma nativa, `TGI` no es la vía habitual; se recomienda `transformers` o `faster-whisper` si se convierte el modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-base-guj-32768 | 62,8 M | 30 s | guyaratí | Apache 2.0 | Recortado, 13,47% más pequeño |
| openai/whisper-base | 72,6 M | 30 s | multilingüe | Apache 2.0 | Modelo original completo |
| openai/whisper-small | 244 M | 30 s | multilingüe | Apache 2.0 | Mayor precisión, más recursos |

## Limitaciones y advertencias

- El recorte de vocabulario degrada el rendimiento en idiomas distintos del guyaratí; no usar como ASR multilingüe.
- Riesgo de errores en transcripción de audio con ruido, acentos o vocabulario técnico no representado en el dataset de selección de tokens.
- Ventana de audio limitada a 30 segundos por segmento; audios más largos requieren segmentación.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base de OpenAI y citar adecuadamente.
- No se han publicado métricas de WER ni evaluaciones formales; el rendimiento real en producción debe validarse con datos propios.
- El modelo tiene muy pocas descargas (28) y 0 likes, por lo que su validación comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/alphaedge-ai/whisper-base-guj-32768
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset de trimming: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

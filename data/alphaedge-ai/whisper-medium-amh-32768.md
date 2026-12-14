# alphaedge-ai/whisper-medium-amh-32768

## Resumen

`whisper-medium-amh-32768` es una variante podada (trimmed) de `openai/whisper-medium` desarrollada por alphaedge-ai, especializada en reconocimiento automático del habla (ASR) en amárico. Se ha obtenido reduciendo el vocabulario original de Whisper de 51.865 a 32.768 tokens mediante la técnica de trimming descrita por Hugging Face, lo que elimina los tokens poco relevantes para el amárico y reduce el número de parámetros del modelo en un 2,56% (de 763.857.920 a 744.302.592 parámetros).

El modelo mantiene la arquitectura encoder-decoder transformer original de Whisper (entrada de audio a 16 kHz, ventana de 30 segundos) y se distribuye en formato safetensors con licencia Apache 2.0. Su interés práctico reside en una huella de memoria algo menor y un vocabulario de salida más compacto para despliegues centrados exclusivamente en amárico, aunque a costa de perder capacidad multilingüe: los tokens eliminados no están disponibles para otras lenguas.

Es un modelo de nicho, con muy poca tracción en el Hub (21 descargas, 0 likes en el momento de la consulta), pensado para pipelines de transcripción en amárico que quieran optimizar el tamaño del vocabulario y el consumo de memoria frente al Whisper medium completo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper (encoder-decoder transformer, speech-to-text) |
| Parametros totales | 744.302.592 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (ventana de audio estándar de Whisper de 30 s; contexto de texto no especificado) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | Amárico (`am`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de `openai/whisper-medium`: un encoder transformer que procesa espectrogramas log-Mel de audio a 16 kHz en ventanas de 30 segundos y un decoder transformer autorregresivo que genera tokens de transcripción, con tokens especiales de idioma y tarea. El entrenamiento base de Whisper se realizó con supervisión débil a gran escala (paper arXiv:2212.04356).

La modificación respecto al modelo original es exclusivamente de vocabulario: se han eliminado 19.097 tokens (36,82% del vocabulario) usando la técnica de trimming, con minería sobre 200.000 textos del dataset `lbourdois/fineweb-2-trimming` para identificar los tokens relevantes para el amárico. No se indica en la información disponible que haya habido reentrenamiento adicional de los pesos tras el recorte, ni datos sobre RLHF, DPO o fine-tuning específico en amárico más allá de la selección de vocabulario.

## Capacidades

- Reconocimiento automático del habla (ASR) en amárico, con transcripción de audio a 16 kHz en ventanas de hasta 30 segundos.
- Soporte de tarea de transcripción (`task: transcribe`) y token de idioma fijado a `amharic` en la generación.
- Integración con la librería `transformers` mediante `AutoModelForSpeechSeq2Seq`, `AutoProcessor` y el pipeline `automatic-speech-recognition`.
- Compatible con endpoints del Hub (`endpoints_compatible` en los tags).
- No se documentan capacidades de traducción, identificación de idioma fiable, tool calling, agentes, visión ni audio más allá del ASR estándar de Whisper.
- El vocabulario reducido limita la generación a tokens presentes tras el trimming, por lo que no se recomienda su uso en otros idiomas.

## Casos de uso

- Transcripción de reuniones y llamadas en amárico: el pipeline de ASR procesa audio a 16 kHz y devuelve texto en amárico con un vocabulario de salida compacto (32.768 tokens), adecuado para actas y subtítulos internos.
- Subtitulado de vídeo y audio en amárico: integración en pipelines de postproducción que segmentan el audio en bloques de hasta 30 segundos y generan subtítulos sincronizados.
- Atención al cliente en amárico: transcripción de grabaciones o llamadas para análisis de calidad, búsqueda de palabras clave y generación de resúmenes posteriores con un LLM.
- Archivado y búsqueda de contenido oral: indexación de grabaciones históricas o radiofónicas en amárico para búsqueda por texto en bases documentales.
- Evaluación comparativa de trimming: uso como referencia para medir el impacto de la reducción de vocabulario en calidad de transcripción frente al Whisper medium original en amárico.
- Despliegue en entornos con memoria limitada: al ser un 2,56% más pequeño que el original y con vocabulario reducido, encaja en servidores modestos o GPUs de gama media para transcripción por lotes en amárico.
- Transcripción en dispositivos periféricos o edge: con cuantización adicional (no publicada por el autor) podría desplegarse en GPU consumer o CPU para dictado en amárico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32, ~3 GB de pesos): aproximadamente 4-6 GB de VRAM, incluyendo activaciones y buffers de audio.
- En fp16/bf16 (pesos ~1,5 GB): aproximadamente 2-3 GB de VRAM.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son válidas, aunque el modelo no aprovecha GPUs de gran capacidad por su tamaño reducido.
- Cabe en GPU consumer: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, GTX 1650 4 GB, RTX 3050, RTX 4060). En CPU es viable para transcripción por lotes con latencia mayor.
- Opciones de despliegue: `transformers` (pipeline `automatic-speech-recognition`), servidores compatibles con endpoints del Hub; no se documentan conversiones a GGUF ni soporte específico en llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/whisper-medium-amh-32768 | 744.302.592 | 30 s (Whisper) | Amárico | Apache 2.0 | Hugging Face |
| openai/whisper-medium | 763.857.920 | 30 s (Whisper) | Multilingüe (~99 idiomas) | Apache 2.0 | Hugging Face |
| openai/whisper-small | ~244 M | 30 s (Whisper) | Multilingüe | Apache 2.0 | Hugging Face |
| openai/whisper-large-v3 | ~1.550 M | 30 s (Whisper) | Multilingüe | Apache 2.0 | Hugging Face |

La diferencia clave frente a `openai/whisper-medium` es el vocabulario reducido (32.768 frente a 51.865 tokens) y el menor tamaño (2,56% menos de parámetros), a cambio de perder cobertura multilingüe. Frente a `whisper-small` es más grande pero potencialmente más preciso en amárico; frente a `whisper-large-v3` es sustancialmente más pequeño y ligero, aunque con menor capacidad general.

## Limitaciones y advertencias

- El vocabulario reducido elimina tokens no relevantes para el amárico: el modelo puede degradarse gravemente en otros idiomas, por lo que no debe usarse como ASR multilingüe.
- No se han publicado métricas de calidad (WER, CER) en amárico ni comparativas frente al Whisper medium original; el rendimiento real en producción es incierto.
- Riesgo de alucinación típico de Whisper en audio con ruido, silencios largos o habla no amárica.
- La minería de vocabulario se hizo sobre 200.000 textos de `fineweb-2-trimming`, lo que puede introducir sesgos de dominio (texto escrito frente a habla real).
- Licencia Apache 2.0: permite uso comercial con atribución y sin restricciones copyleft, pero el modelo base Whisper también es Apache 2.0, por lo que no hay conflicto conocido.
- El modelo tiene muy poca tracción (21 descargas, 0 likes) y no hay evidencia comunitaria de validación; conviene evaluarlo internamente antes de usarlo en producción.
- No se documentan cuantizaciones oficiales ni formatos alternativos (GGUF, ONNX), lo que limita el despliegue en algunos runtimes.
- La ventana de audio de Whisper es de 30 segundos; audios más largos requieren segmentación previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/whisper-medium-amh-32768
- Modelo base: https://huggingface.co/openai/whisper-medium
- Blog de trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Dataset de minería: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Paper de Whisper: https://arxiv.org/abs/2212.04356

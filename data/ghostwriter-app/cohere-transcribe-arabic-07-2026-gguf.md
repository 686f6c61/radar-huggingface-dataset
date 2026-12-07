# ghostwriter-app/cohere-transcribe-arabic-07-2026-gguf

## Resumen

Cohere Transcribe Arabic es un modelo de reconocimiento automático del habla (ASR) de 2.049 millones de parámetros desarrollado por Cohere y Cohere Labs, especializado en árabe (incluyendo dialectos) e inglés, con soporte explícito para code-switching árabe-inglés. La ficha que nos ocupa es una conversión a formato GGUF realizada por ghostwriter-app para su uso con el runtime transcribe.cpp, derivada del modelo base CohereLabs/cohere-transcribe-arabic-07-2026.

El modelo emplea una arquitectura Conformer como encoder junto con una cabeza encoder-decoder Transformer con atención cruzada y embeddings de tokens atados. Está pensado para transcripción offline de audio de 16 kHz mono en WAV, con decodificación autoregresiva y selección de idioma mediante un flag explícito. Es relevante ahora porque ofrece una alternativa abierta (Apache-2.0) y ligera para ASR en árabe, un idioma con cobertura históricamente limitada en modelos ASR abiertos, y porque la conversión GGUF permite ejecución local en CPU y GPU consumer.

La conversión incluye seis niveles de cuantización (BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) con degradación de WER mínima respecto al baseline BF16 en el conjunto FLEURS árabe. El modelo base está fijado al commit 0a8193c (2026-07-07) y validado contra la referencia de Transformers en el commit d89ecb7 de transcribe.cpp.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer encoder + Transformer encoder-decoder con atención cruzada y embeddings de tokens atados |
| Parámetros totales | 2.049.026.832 (≈2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Árabe (incluye dialectal) e inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |
| Entrada | WAV 16 kHz mono |
| Decodificación | Autoregresiva, greedy, sin LM externo |
| Streaming | No |
| Timestamps | No |
| Detección de idioma | No (requiere flag `-l ar` o `-l en`) |
| Traducción | No |
| Tamaño del repo | 15,9 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Cohere Transcribe 03-2026, adaptada al árabe. El encoder es de tipo Conformer, que combina convoluciones y auto-atención para capturar dependencias locales y globales en la señal de audio. Sobre él se sitúa una cabeza encoder-decoder Transformer con atención cruzada y embeddings de tokens atados entre entrada y salida, lo que reduce el número de parámetros y favorece la coherencia en la generación.

La decodificación es autoregresiva y greedy, sin modelo de lenguaje externo ni rescoring. El modelo no soporta streaming, timestamps ni detección automática de idioma: el idioma debe indicarse explícitamente. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base está fijado al commit 0a8193c del repositorio upstream.

## Capacidades

- Transcripción de voz a texto offline en árabe (incluyendo dialectal, con FLEURS árabe como `ar_eg`, dialecto egipcio) e inglés.
- Soporte de code-switching árabe-inglés dentro de una misma locución.
- Selección de idioma mediante flag explícito (`-l ar` o `-l en`).
- Procesamiento de audio WAV a 16 kHz mono; requiere conversión previa desde otros formatos con ffmpeg.
- Inferencia en CPU (con o sin aceleración Vulkan) y en GPU Apple Silicon vía Metal.
- No soporta streaming, timestamps, detección de idioma ni traducción.
- No soporta tool calling ni razonamiento multi-paso (es un modelo ASR puro).

## Casos de uso

- Transcripción de reuniones y entrevistas en árabe: el modelo procesa audio de 16 kHz mono y genera transcripciones con WER en torno al 11% en FLEURS árabe, adecuado para actas y resúmenes posteriores.
- Subtitulado de contenido audiovisual en árabe e inglés: útil para medios y plataformas que necesiten texto sincronizado, aunque sin timestamps nativos habría que alinear post hoc.
- Atención al cliente en centros de contacto: transcripción de llamadas en árabe dialectal para análisis de calidad y extracción de motivos de contacto.
- Investigación lingüística sobre dialectos árabes: el modelo está entrenado con foco en dialectal y code-switching, lo que lo hace útil para corpus de habla egipcia y mezcla de lenguas.
- Integración en pipelines de accesibilidad: generación de subtítulos en tiempo no real para vídeos y podcasts en árabe, ejecutándose localmente con cuantización Q4_K_M (1,56 GB).
- Despliegue en dispositivos de borde: gracias a las cuantizaciones pequeñas y al runtime transcribe.cpp, puede ejecutarse en CPU consumer y en Apple Silicon con Metal (RTF 76,44 en M4 Max).
- Preprocesado de datos para entrenamiento de otros modelos: transcripción masiva de audio árabe en lote (batch size 8 en las evaluaciones) para construir datasets de texto.

## Benchmarks y rendimiento

Resultados de WER publicados en la model card de la conversión GGUF:

| Cuantización | Tamaño | WER FLEURS ar | WER FLEURS en | WER LibriSpeech test-clean |
|---|---:|---:|---:|---:|
| BF16 | 4,11 GB | 11,02% | no disponible | 1,33% |
| F16 | 4,11 GB | 11,00% | no disponible | 1,33% |
| Q8_0 | 2,41 GB | 11,06% | 4,88% | 1,34% |
| Q6_K | 1,97 GB | 11,07% | no disponible | 1,34% |
| Q5_K_M | 1,77 GB | 10,95% | 4,88% | 1,34% |
| Q4_K_M | 1,56 GB | 11,18% | no disponible | 1,34% |

Referencia BF16 con Transformers nativo en el mismo manifiesto: 11,00% en FLEURS árabe. Todas las cuantizaciones caen dentro del intervalo de confianza del 95% de la referencia. FLEURS árabe corresponde a habla dialectal egipcia (`ar_eg`); los números del upstream en otros conjuntos árabes no son directamente comparables.

Rendimiento (RTF, menor es mejor):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 11,3 |
| Apple M4 Max | Metal | 76,44 |
| AMD Ryzen 4750U | CPU | 4,31 |
| AMD Ryzen 4750U | Vulkan | 8,3 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: desde ~1,56 GB (Q4_K_M) hasta ~4,11 GB (BF16/F16); Q8_0 ~2,41 GB, Q6_K ~1,97 GB, Q5_K_M ~1,77 GB.
- GPU recomendadas: no se especifican modelos concretos; el runtime soporta Metal (Apple Silicon) y Vulkan (AMD). Para GPU NVIDIA no se documentan backend ni cifras en la información disponible.
- Cabe en GPU consumer: sí, las cuantizaciones Q4_K_M a Q8_0 caben holgadamente en tarjetas con 4-8 GB de VRAM, y también en CPU.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 11,3 (CPU M4 Max), 76,44 (Metal M4 Max), 4,31 (CPU Ryzen 4750U) y 8,3 (Vulkan Ryzen 4750U). Un RTF mayor implica menor velocidad relativa; conviene validar la métrica exacta en la documentación del runtime.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas ASR | Licencia | Formato |
|---|---|---|---|---|---|
| Cohere Transcribe Arabic (este) | ~2B | no disponible | ar, en | Apache-2.0 | GGUF |
| Whisper large-v3 | ~1,55B | 30 s de audio | multilingüe (incl. ar) | MIT | safetensors, GGUF, etc. |
| MMS (Meta) | variable (~1B por idioma) | no disponible | multilingüe | CC-BY-NC | safetensors |

No se dispone de comparativas de WER directas entre estos modelos en la información proporcionada; los números de FLEURS árabe del modelo no son directamente comparables con los publicados por otros proyectos sin un mismo manifiesto y normalizador (aquí se usa Whisper BasicTextNormalizer).

## Limitaciones y advertencias

- No soporta streaming, timestamps ni detección automática de idioma; el idioma debe indicarse con un flag.
- No realiza traducción; solo transcribe en el idioma de la locución.
- El WER en árabe (~11% en FLEURS `ar_eg`) es sensiblemente superior al de inglés (~4,88% en FLEURS en, 1,34% en LibriSpeech test-clean); el rendimiento en otros dialectos árabes distintos del egipcio no está documentado.
- Riesgo de alucinación y errores en audio con ruido, solapamiento de hablantes o code-switching intenso; al ser decodificación greedy sin LM externo, no hay rescoring que corrija salidas improbables.
- Requiere audio WAV 16 kHz mono; la conversión desde otros formatos es responsabilidad del usuario.
- Licencia Apache-2.0 heredada del modelo base, permisiva para uso comercial; consultar el NOTICE y la model card upstream para trazas de derivación.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; validación limitada a la comparación con la referencia de Transformers en un único manifiesto.
- El modelo base está fijado a un commit concreto (0a8193c); cambios posteriores en upstream no están reflejados en esta conversión.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/cohere-transcribe-arabic-07-2026-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026
- Commit del modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-arabic-07-2026/commit/0a8193c
- Arquitectura de referencia (Cohere Transcribe 03-2026): https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit validado de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/d89ecb7
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/cohere-transcribe-arabic-07-2026.md
- Licencia: https://huggingface.co/handy-computer/cohere-transcribe-arabic-07-2026-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/cohere-transcribe-arabic-07-2026-gguf/blob/main/NOTICE
- Cohere Labs: https://cohere.com/research

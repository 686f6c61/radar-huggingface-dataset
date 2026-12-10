# ghostwriter-app/parakeet-rnnt-0.6b-gguf

## Resumen

parakeet-rnnt-0.6b-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla nvidia/parakeet-rnnt-0.6b, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo original fue desarrollado conjuntamente por los equipos de NVIDIA NeMo y Suno.ai, y se trata de una variante XL de la arquitectura FastConformer Transducer, con aproximadamente 600 millones de parámetros (616.736.257 según los pesos en safetensors del modelo base).

El modelo resuelve la transcripción de voz a texto en inglés, en minúsculas y sin puntuación, mediante decodificación greedy RNN-T sin modelo de lenguaje externo. Su relevancia actual radica en que esta conversión GGUF permite ejecutar un modelo ASR de calidad cercana al estado del arte en hardware de consumo, con cuantizaciones que van desde 476 MB (Q4_K_M) hasta 2,47 GB (F32), manteniendo un WER de 1,62 % en LibriSpeech test-clean en casi todas las variantes.

La ficha se centra en la conversión GGUF y su ecosistema de ejecución (transcribe.cpp), dado que el modelo base subyacente es el que determina las capacidades de transcripción. No es un modelo de lenguaje generativo ni un sistema multimodal: su única función es la transcripción offline de audio en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer-Large encoder + decoder RNN-T (transducer) |
| Parametros totales | 616.736.257 (aprox. 0,6 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no aplica ventana de contexto de texto) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura FastConformer Transducer: un encoder FastConformer-Large (variante optimizada del Conformer con atención por bloques y submuestreo agresivo) acoplado a un decoder RNN-T que realiza decodificación greedy sin modelo de lenguaje externo. El modelo base fue entrenado por NVIDIA NeMo y Suno.ai; la model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset, por lo que esos datos deben considerarse no disponibles en la información proporcionada.

La conversión GGUF se realizó a partir del commit c0c1f09 del modelo base (fijado el 2026-05-10) y se validó numéricamente contra la referencia NeMo en el commit 42528dd de transcribe.cpp el 2026-05-10. La innovación práctica de esta conversión es la preservación de la precisión tras la cuantización: las variantes Q8_0, Q6_K y Q5_K_M mantienen exactamente el WER de la referencia F32 (1,62 %), y solo Q4_K_M degrada ligeramente hasta 1,66 %. El modelo no soporta streaming ni traducción, y la detección de idioma está desactivada.

## Capacidades

- Transcripción de voz a texto en inglés, salida en minúsculas y sin puntuación.
- Decodificación greedy RNN-T sin modelo de lenguaje externo.
- Generación de timestamps a nivel de token (campo `timestamps: token` en la configuración transcribe.cpp).
- Procesamiento offline de audio (no streaming).
- No soporta traducción (`translate: false`).
- No soporta detección de idioma (`lang_detect: false`).
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, visión ni audio generativo.
- Capacidad multilingüe limitada exclusivamente al inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo convierte audio de 16 kHz mono en texto con un WER de 1,62 % en condiciones limpias, adecuado para generar actas automáticas en inglés.
- Subtitulado offline de vídeo: la generación de timestamps a nivel de token permite alinear el texto transcrito con el audio para producir subtítulos sincronizados.
- Indexación y búsqueda de archivos de audio: transcribir grandes volúmenes de grabaciones para hacerlas consultables mediante búsqueda de texto completo, ejecutando la inferencia en CPU con la cuantización Q4_K_M (476 MB).
- Aplicaciones de escritorio con privacidad local: al caber en 476-730 MB y ejecutarse en CPU (RTF 14,85 en Ryzen 4750U), permite dictado y transcripción sin enviar audio a la nube.
- Preprocesado de datasets de voz: generar transcripciones de referencia para corpus en inglés antes de entrenar otros modelos, con la ventaja de la validación numérica contra NeMo.
- Asistentes de accesibilidad: conversión de voz a texto en tiempo no real para personas con dificultades auditivas, con despliegue en hardware modesto gracias al formato GGUF.
- Automatización de pipelines de transcripción por lotes: integración en scripts mediante transcribe-cli, convirtiendo previamente el audio con ffmpeg a 16 kHz mono WAV.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|---:|
| WER LibriSpeech test-clean (%) | 1,62 | 1,62 | 1,62 | 1,62 | 1,62 | 1,66 |
| WER FLEURS en (%) | no disponible | no disponible | 4,57 | no disponible | no disponible | no disponible |

| Plataforma | Backend | RTF (real-time factor) |
|---|---|---:|
| Apple M4 Max | CPU | 37,67 |
| Apple M4 Max | Metal | 228,15 |
| AMD Ryzen 4750U | CPU | 14,85 |
| AMD Ryzen 4750U | Vulkan | 27,1 |

El WER de referencia F32 (1,62 %) es coherente con el 1,63 % reportado por NVIDIA en el mismo split. Las cifras de RTF indican velocidad de procesamiento relativa al tiempo real; valores superiores a 1 implican transcripción más rápida que el tiempo real.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 476 MB (Q4_K_M), 540 MB (Q5_K_M), 601 MB (Q6_K), 730 MB (Q8_0), 1,24 GB (F16) y 2,47 GB (F32).
- GPU recomendadas: no se especifican modelos concretos en la información disponible; el modelo se ha validado en Apple M4 Max con backend Metal y en AMD Ryzen 4750U con Vulkan.
- Cabe en cualquier GPU de consumo moderna e incluso en sistemas integrados, dado el reducido tamaño de las cuantizaciones.
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake) y su CLI `transcribe-cli`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo ASR y no de lenguaje.
- Latencia y throughput: RTF de 37,67 (CPU M4 Max), 228,15 (Metal M4 Max), 14,85 (CPU Ryzen 4750U) y 27,1 (Vulkan Ryzen 4750U).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | WER LibriSpeech test-clean | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-rnnt-0.6b-gguf (esta ficha) | 0,6 B | offline, inglés | 1,62 % (F32) | CC-BY-4.0 | GGUF |
| nvidia/parakeet-rnnt-0.6b (base) | 0,6 B | offline, inglés | 1,63 % (reportado por NVIDIA) | CC-BY-4.0 | safetensors |
| Otras variantes Parakeet de NVIDIA | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la información proporcionada de datos de benchmarks de modelos ASR alternativos (por ejemplo Whisper) para una comparación cuantitativa directa; esos datos deben considerarse no disponibles.

## Limitaciones y advertencias

- Solo transcribe inglés; no soporta otros idiomas ni traducción.
- Salida en minúsculas y sin puntuación, lo que requiere postprocesado para texto legible.
- No es un modelo de streaming: procesa audio completo de forma offline.
- No incluye detección de idioma.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; el WER de 1,62 % corresponde a condiciones limpias de LibriSpeech.
- El WER en FLEURS en (4,57 % con Q8_0) es notablemente superior al de LibriSpeech, lo que indica degradación en audio menos controlado.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y el NOTICE de derivación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la conversión procede de un autor no oficial (ghostwriter-app) aunque validada contra NeMo.
- Requiere audio de entrada en WAV mono a 16 kHz; es necesario convertirlo previamente con ffmpeg.

## Enlaces

- Hugging Face (esta conversión): https://huggingface.co/ghostwriter-app/parakeet-rnnt-0.6b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-rnnt-0.6b
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-rnnt-0.6b/commit/c0c1f09
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-rnnt-0.6b.md
- Documentación de arquitecturas ASR de NeMo: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Repositorio NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Suno.ai: https://www.suno.ai/
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Portal de desarrolladores de NVIDIA: https://developer.nvidia.com
- NVIDIA Riva Speech: https://developer.nvidia.com/riva

# ghostwriter-app/parakeet-rnnt-1.1b-gguf

## Resumen

Parakeet-rnnt-1.1b es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado conjuntamente por los equipos de NVIDIA NeMo y Suno.ai. Se trata de la variante XXL de la arquitectura FastConformer Transducer, con aproximadamente 1.100 millones de parámetros, y transcribe voz a texto en minúsculas sin puntuación. Esta ficha describe la conversión a formato GGUF publicada por ghostwriter-app para su uso con la librería transcribe.cpp, que permite ejecutar el modelo en CPU y GPU de forma local y sin dependencias de Python.

El modelo resuelve el problema de la transcripción offline de audio en inglés con una precisión alta: alcanza un WER del 1,41-1,46 % en LibriSpeech test-clean según la cuantización empleada, en línea con el 1,46 % reportado por NVIDIA. La conversión GGUF reduce el peso del modelo desde 4,28 GB en F32 hasta 825 MB en Q4_K_M, lo que lo hace viable en hardware de consumo.

La relevancia actual de esta ficha radica en que ofrece una vía práctica para desplegar un modelo ASR de calidad cercana al estado del arte en entornos sin GPU dedicada o con recursos limitados, usando decodificación greedy RNN-T sin modelo de lenguaje externo. No es un modelo de streaming ni traduce, y su salida carece de puntuación y mayúsculas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer-XL encoder con decodificador RNN-T (transducer) |
| Parámetros totales | 1.070.513.665 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, no de contexto textual) |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | inglés (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura FastConformer Transducer, una variante del transformer conformer optimizada para ASR que combina convoluciones y mecanismos de atención con reducción de la longitud de secuencia. El encoder es de tipo XL (aproximadamente 1.100 millones de parámetros) y se acopla a un decodificador RNN-T (transducer) que realiza decodificación greedy sin modelo de lenguaje externo. La conversión GGUF se realizó a partir del commit a07b19e del modelo base nvidia/parakeet-rnnt-1.1b, fijado el 2026-05-10, y se validó contra la referencia NeMo en el commit 42528dd de transcribe.cpp en la misma fecha.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo base fue desarrollado por NVIDIA NeMo y Suno.ai; la model card original no detalla el corpus de entrenamiento en el extracto disponible.

## Capacidades

- Transcripción de voz a texto en inglés, con salida en minúsculas y sin puntuación.
- Decodificación greedy RNN-T sin modelo de lenguaje externo.
- Generación de timestamps a nivel de token (según el campo `timestamps: token` de la model card).
- Ejecución offline, sin necesidad de conexión a servicios en la nube.
- Soporte de CPU y GPU mediante transcribe.cpp (aceleración Metal en Apple Silicon y Vulkan en GPUs compatibles).
- No soporta streaming (`streaming: false`).
- No soporta traducción (`translate: false`).
- No soporta detección de idioma (`lang_detect: false`).
- No soporta tool calling ni function calling (es un modelo ASR, no un LLM).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio de 16 kHz mono en WAV y genera texto plano en inglés, adecuado para actas automáticas y archivado de conversaciones, gracias a su WER inferior al 1,5 % en condiciones limpias.
- Subtitulado offline de vídeo: con timestamps a nivel de token, se pueden generar subtítulos sincronizados para contenido en inglés sin depender de APIs externas, ejecutando el modelo en local con transcribe.cpp.
- Dictado y notas de voz: integración en aplicaciones de escritorio que conviertan grabaciones de voz en texto, usando la cuantización Q4_K_M (825 MB) para caber en equipos con poca memoria.
- Análisis de llamadas de atención al cliente: transcripción por lotes de grabaciones para su posterior análisis de sentimiento o extracción de temas, aprovechando el procesamiento offline y la licencia CC-BY-4.0 para uso comercial.
- Investigación en ASR: base reproducible para experimentos de decodificación RNN-T y comparación de cuantizaciones, con métricas de WER publicadas por cuantización y validación contra NeMo.
- Despliegue en dispositivos de borde: al ejecutarse en CPU con un RTF de 8,59 en un Ryzen 4750U (Vulkan 16,09) y 21,95 en un M4 Max (Metal 153,57), es viable en portátiles y mini-PC sin GPU dedicada.
- Generación de corpus textual a partir de audio: transcripción masiva de archivos de audio en inglés para construir datasets de texto, con la ventaja de no requerir conexión ni coste por API.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean (%) | 1,45 | 1,45 | 1,46 | 1,43 | 1,43 | 1,41 |
| WER FLEURS en (%) | no disponible | no disponible | 4,45 | no disponible | no disponible | no disponible |

| Métrica de velocidad | CPU | Aceleración |
|---|---|---|
| RTF en M4 Max | 21,95 | 153,57 (Metal) |
| RTF en Ryzen 4750U | 8,59 | 16,09 (Vulkan) |

El WER de referencia de NVIDIA en LibriSpeech test-clean es del 1,46 %, comparable al 1,45 % en F32 de esta conversión. Las cifras de WER corresponden a la partición completa de LibriSpeech test-clean (2.620 enunciados), con batch size 1 y sin timestamps.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 4,28 GB en F32, 2,15 GB en F16, 1,27 GB en Q8_0, 1,04 GB en Q6_K, 936 MB en Q5_K_M y 825 MB en Q4_K_M.
- GPU recomendadas: no se especifican modelos concretos; la model card reporta aceleración Metal en Apple Silicon (M4 Max) y Vulkan en GPUs compatibles.
- Cabe en GPU de consumo: sí, especialmente en cuantizaciones Q4_K_M a Q8_0, que ocupan menos de 1,3 GB.
- Opciones de despliegue: transcribe.cpp (compilación desde fuente con CMake), con soporte de CPU, Metal y Vulkan. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: RTF de 21,95 en CPU M4 Max y 153,57 con Metal; RTF de 8,59 en CPU Ryzen 4750U y 16,09 con Vulkan. Un RTF superior a 1 indica procesamiento más rápido que tiempo real.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | WER LibriSpeech test-clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| parakeet-rnnt-1.1b (este, GGUF) | 1,07 B | no disponible | 1,41-1,46 % | CC-BY-4.0 | Hugging Face (GGUF) |
| nvidia/parakeet-rnnt-1.1b (base) | 1,1 B | no disponible | 1,46 % | CC-BY-4.0 | Hugging Face (safetensors) |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo transcribe inglés; no soporta otros idiomas ni detección de idioma.
- Salida en minúsculas y sin puntuación, lo que limita su uso directo en aplicaciones que requieran texto formateado.
- No es un modelo de streaming: requiere el audio completo o segmentos predefinidos.
- No traduce.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; el WER de 4,45 % en FLEURS en Q8_0 indica degradación en dominios distintos a LibriSpeech.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- La conversión GGUF es de un tercero (ghostwriter-app) y no está soportada oficialmente por NVIDIA; la validación se realizó contra NeMo en una fecha concreta.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica poca validación por parte de la comunidad.
- No se dispone de información sobre sesgos específicos del modelo base en la documentación proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/parakeet-rnnt-1.1b-gguf
- Modelo base: https://huggingface.co/nvidia/parakeet-rnnt-1.1b
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-rnnt-1.1b/commit/a07b19e
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-rnnt-1.1b.md
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
- Documentación NeMo FastConformer: https://docs.nvidia.com/deeplearning/nemo/user-guide/docs/en/main/asr/models.html#fast-conformer
- Artículo arXiv: https://arxiv.org/abs/2305.05084
- NVIDIA NeMo: https://github.com/NVIDIA/NeMo
- Suno.ai: https://www.suno.ai/
- NVIDIA Developer Portal: https://developer.nvidia.com

# ghostwriter-app/parakeet-unified-en-0.6b-gguf

## Resumen

Parakeet-unified-en-0.6b es un modelo de reconocimiento automático del habla (ASR) en inglés desarrollado por NVIDIA, basado en arquitectura transducer RNN-T con encoder FastConformer. Su particularidad es que unifica inferencia offline y streaming en un único modelo, con una latencia mínima de 160 ms, lo que permite usar el mismo conjunto de pesos tanto para transcripción por lotes como para dictado en tiempo real. El modelo transcribe voz en inglés de Estados Unidos a texto con puntuación y mayúsculas.

Esta ficha documenta la conversión a formato GGUF realizada por ghostwriter-app para su uso con transcribe.cpp, una implementación en C++ pensada para ejecución local eficiente en CPU, Metal y Vulkan. El port incluye cuantizaciones desde F32 (2,47 GB) hasta Q4_K_M (477 MB), con degradación de WER prácticamente nula (1,59 % en F32 frente a 1,62 % en Q4_K_M sobre LibriSpeech test-clean).

El modelo es relevante para desarrolladores que necesitan transcripción local sin dependencias de la nube, con un tamaño de 618 millones de parámetros que cabe en hardware de consumo y con un rendimiento en tiempo real muy superior al requerido (RTF de 37 sobre CPU Apple M4 Max y 208 con Metal). Su licencia NVIDIA Open Model License permite uso comercial bajo condiciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + RNN-T transducer (decoder) |
| Parametros totales | 618.309.121 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; streaming con chunk + contexto derecho de 160 a 2080 ms en pasos de 80 ms) |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en (inglés, en-US) |
| Licencia | nvidia-open-model-license |
| Formato de pesos | GGUF (librería transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo combina un encoder FastConformer con un decoder transducer RNN-T. La formulación "unified" permite ejecutar el mismo modelo en modo offline (procesando el audio completo) y en modo streaming con buffers, seleccionando la latencia mediante el tamaño de chunk y el contexto derecho, desde 2080 ms hasta 160 ms en incrementos de 80 ms. El decoder RNN-T se ejecuta con decodificación greedy y sin modelo de lenguaje externo.

El entrenamiento se realizó principalmente sobre la parte en inglés del dataset Granary, que contiene aproximadamente 250.000 horas de habla en inglés estadounidense con condiciones acústicas diversas. La model card original no detalla el número exacto de tokens ni si hubo etapas de RLHF o DPO; al tratarse de un modelo ASR, el ajuste se orienta a la precisión de transcripción y no a preferencias humanas. La conversión GGUF se realizó desde el commit upstream d4ac992 (fijado el 2026-05-10) y se validó numéricamente contra la referencia NeMo en el commit 42528dd de transcribe.cpp.

## Capacidades

- Transcripción de voz a texto en inglés con puntuación y mayúsculas.
- Inferencia offline sobre audio completo y streaming con buffering.
- Latencia de streaming configurable entre 160 ms y 2080 ms.
- Timestamps a nivel de token (campo `timestamps: token` en la metadata).
- Ejecución local en CPU, Metal (Apple Silicon) y Vulkan.
- No soporta traducción (`translate: false`).
- No soporta detección de idioma (`lang_detect: false`).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo puramente ASR).
- Salida limitada al alfabeto inglés, espacios y apóstrofos.

## Casos de uso

- Dictado en tiempo real en aplicaciones de escritorio: el modo streaming con latencia de 160 ms permite transcribir mientras el usuario habla, integrándose en editores de texto o herramientas de notas mediante transcribe.cpp.
- Subtitulado de reuniones y videollamadas: el modelo procesa audio de 16 kHz mono y genera transcripciones con puntuación, adecuado para generar actas o subtítulos en directo con timestamps por token.
- Transcripción por lotes de archivos de audio: el modo offline sobre audios completos ofrece el mejor WER (1,59 % en LibriSpeech test-clean) para pipelines de post-procesado de podcasts, entrevistas o archivos históricos.
- Asistentes de voz locales y privados: al ejecutarse íntegramente en local con cuantizaciones de 477 MB, permite construir asistentes que no envían audio a la nube, útil en entornos sanitarios o legales con requisitos de privacidad.
- Integración en aplicaciones móviles o embebidas: la versión Q4_K_M (477 MB) y el soporte Vulkan en GPUs integradas (RTF 25,28 en Ryzen 4750U) permiten desplegar transcripción en portátiles y dispositivos de gama media.
- Generación de índices y búsqueda sobre archivos de audio: la transcripción con timestamps por token facilita alinear texto y audio para búsqueda semántica o navegación dentro de grabaciones largas.
- Accesibilidad: conversión de voz a texto para personas con discapacidad auditiva en entornos presenciales, con procesamiento local que evita dependencias de conectividad.

## Benchmarks y rendimiento

| Benchmark | F32 | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---|---|---|---|---|---|
| WER LibriSpeech test-clean (%) | 1,59 | 1,59 | 1,60 | 1,61 | 1,58 | 1,62 |
| WER FLEURS en (%) | no disponible | no disponible | 3,99 | no disponible | no disponible | no disponible |

| Métrica de velocidad (RTF) | CPU | Acelerador |
|---|---|---|
| Apple M4 Max | 37,32 | 208,06 (Metal) |
| AMD Ryzen 4750U | 13,96 | 25,28 (Vulkan) |

El WER de referencia en F32 es 1,59 % sobre las 2.620 utterances de LibriSpeech test-clean, con batch size 1 y sin timestamps. NVIDIA reporta 1,63 % en la misma partición. La decodificación es greedy RNN-T sin modelo de lenguaje externo.

## Requisitos de hardware

- VRAM/RAM estimada: entre 477 MB (Q4_K_M) y 2,47 GB (F32) para los pesos; añadir overhead de buffers de audio y runtime.
- Cabe en GPUs de consumo: cualquier GPU con 2-3 GB de memoria libre es suficiente; también funciona en CPU exclusivamente.
- GPUs recomendadas: no requiere GPU dedicada; funciona en Apple Silicon (Metal) y en GPUs AMD/Intel con Vulkan. Para máximo throughput, Apple M4 Max alcanza RTF 208 con Metal.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que es un modelo ASR y no un LLM.
- Latencia y throughput: RTF de 37,32 en CPU M4 Max y 208,06 con Metal; 13,96 en CPU Ryzen 4750U y 25,28 con Vulkan. Un RTF superior a 1 indica procesamiento más rápido que tiempo real.
- Entrada de audio: WAV mono a 16 kHz (convertible con ffmpeg desde otros formatos).

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Licencia | Formato |
|---|---|---|---|---|---|
| parakeet-unified-en-0.6b (este) | 618 M | en | Sí (160-2080 ms) | NVIDIA Open Model License | GGUF (transcribe.cpp) |
| Whisper large-v3 | 1.550 M | multilingüe | No nativo | MIT | safetensors, GGUF, etc. |
| Whisper small | 244 M | multilingüe | No nativo | MIT | safetensors, GGUF, etc. |
| Parakeet-tdt-0.6b (variantes offline/streaming separadas) | ~600 M | en | Solo streaming u offline por separado | NVIDIA Open Model License | NeMo |

La comparativa con Whisper se basa en características públicas conocidas; no se dispone de cifras de WER comparables en la información proporcionada para establecer una comparación numérica rigurosa. La ventaja diferencial de este modelo frente a Whisper es el streaming nativo con latencia baja y el tamaño reducido; su limitación principal es el monolingüismo.

## Limitaciones y advertencias

- Solo inglés estadounidense: no transcribe otros idiomas ni detecta el idioma de entrada.
- Sin traducción: no convierte audio en inglés a texto en otro idioma.
- Salida restringida al alfabeto inglés, espacios y apóstrofos; puede fallar con nombres propios, siglas o términos extranjeros.
- Riesgo de errores en condiciones acústicas adversas (ruido, acentos no estadounidenses, solapamiento de hablantes), aunque el entrenamiento con 250.000 horas de Granary mitiga parte de este riesgo.
- La licencia NVIDIA Open Model License impone condiciones al uso comercial; es necesario revisar los términos completos antes de desplegar en producción.
- El repositorio GGUF tiene 0 descargas y 0 likes en el momento de la ficha; la validación se limita a la comparación numérica contra NeMo en el commit indicado.
- El WER de FLEURS solo está publicado para Q8_0 (3,99 %); no hay datos para el resto de cuantizaciones en esa partición.
- La conversión está fijada a un commit concreto del modelo base (d4ac992); actualizaciones upstream pueden no estar reflejadas.
- No es un modelo de propósito general: no genera texto libre, no razona y no soporta agentes ni tool calling.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ghostwriter-app/parakeet-unified-en-0.6b-gguf
- Modelo base en Hugging Face: https://huggingface.co/nvidia/parakeet-unified-en-0.6b
- Commit del modelo base: https://huggingface.co/nvidia/parakeet-unified-en-0.6b/commit/d4ac992
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/42528dd
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-unified-en-0.6b.md
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Paper FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper RNN-T (arXiv:2304.09325): https://arxiv.org/abs/2304.09325
- Referencia arXiv:2604.19079: https://arxiv.org/abs/2604.19079

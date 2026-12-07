# ghostwriter-app/cohere-transcribe-03-2026-gguf

## Resumen

Cohere Transcribe (cohere-transcribe-03-2026) es un modelo de reconocimiento automático del habla (ASR) de 2.049 millones de parámetros desarrollado por Cohere y Cohere Labs. Se trata de un modelo dedicado de audio a texto, offline y multilingüe, que cubre 14 idiomas y se distribuye bajo licencia Apache-2.0. La arquitectura combina un encoder Conformer con una cabeza Transformer encoder-decoder con atención cruzada y embeddings de tokens atados, con decodificación autorregresiva.

Esta ficha documenta la conversión a GGUF publicada por el usuario ghostwriter-app (y las conversiones equivalentes de handy-computer), pensada para su uso con el runtime transcribe.cpp. La conversión permite ejecutar el modelo en CPU y en GPU de consumo con cuantizaciones que van de BF16/F16 (4,11 GB) hasta Q4_K_M (1,56 GB), manteniendo una tasa de error de palabra (WER) prácticamente idéntica a la del modelo de referencia en LibriSpeech test-clean.

Su relevancia actual radica en que ofrece una alternativa local, sin dependencia de API, a los servicios de transcripción en la nube, con soporte para idiomas europeos, árabes y del este asiático y con un rendimiento en CPU que permite transcripción en tiempo real o más rápido según el hardware. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que es una conversión reciente y poco difundida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder Conformer + cabeza Transformer encoder-decoder con atención cruzada y embeddings de tokens atados |
| Parámetros totales | 2.049.026.832 (aprox. 2,05 B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR, no de texto; procesa audio de 16 kHz mono) |
| Tipos de cuantización | BF16, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, fr, de, es, it, pt, nl, pl, el, ar, ja, zh, vi, ko (14 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (transcribe.cpp); modelo base en safetensors |
| Entrada | Audio WAV mono a 16 kHz |
| Decodificación | Autorregresiva (greedy, sin LM externo) |
| Tamaño del repo | 15,9 GB |

## Arquitectura y entrenamiento

El modelo sigue un diseño encoder-decoder específico para ASR. El encoder es un Conformer, que combina convoluciones y auto-atención para capturar dependencias locales y globales en la señal acústica. Sobre él se sitúa una cabeza Transformer encoder-decoder con atención cruzada y embeddings de tokens atados (tied token embedding), que genera la transcripción de forma autorregresiva. La entrada es siempre audio WAV mono a 16 kHz, y la salida es texto plano sin marcas de tiempo.

La model card de la conversión no detalla el volumen de datos de entrenamiento, la composición del corpus ni si se aplicaron técnicas de RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa o atención lineal. El port a transcribe.cpp se realizó desde el commit 76b8b23 del modelo base (fijado el 2026-04-16) y se validó contra la referencia de Transformers en el commit bf0d0b7 (2026-04-18). La decodificación es greedy y no emplea modelo de lenguaje externo.

## Capacidades

- Transcripción de voz a texto offline en 14 idiomas: inglés, francés, alemán, español, italiano, portugués, neerlandés, polaco, griego, árabe, japonés, chino, vietnamita y coreano.
- Entrada de audio WAV mono a 16 kHz; requiere conversión previa con ffmpeg si el audio original tiene otra frecuencia o número de canales.
- Decodificación autorregresiva greedy sin LM externo, lo que simplifica el despliegue y reduce dependencias.
- No soporta streaming (streaming: false): procesa el audio completo, no en tiempo real por fragmentos.
- No soporta traducción (translate: false): transcribe en el idioma de origen, no traduce a otro idioma.
- No soporta detección automática de idioma (lang_detect: false): el idioma debe gestionarse externamente.
- No genera marcas de tiempo (timestamps: none).
- No dispone de tool calling, function calling ni capacidades de agente; es un modelo puramente ASR.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones WAV de 16 kHz en texto con WER bajo en inglés (1,27% en LibriSpeech test-clean con Q8_0), adecuado para actas y resúmenes posteriores procesados por un LLM.
- Subtitulado de vídeo en varios idiomas: al cubrir 14 idiomas con WER entre 3,24% (italiano) y 13,6% (árabe) en FLEURS, sirve para generar subtítulos en producciones multilingües sin depender de servicios en la nube.
- Atención al cliente y centros de contacto: la transcripción local de llamadas permite analítica de calidad y cumplimiento sin enviar audio sensible a terceros, gracias a la licencia Apache-2.0 y a la ejecución offline.
- Aplicaciones de accesibilidad: dictado y transcripción en tiempo real en el dispositivo (CPU con Vulkan o Metal) para usuarios con discapacidad auditiva o para documentación por voz.
- Investigación lingüística y corpus: generación de transcripciones de corpus orales en lenguas europeas y asiáticas, con la ventaja de poder ejecutarse en un portátil con GPU integrada.
- Despliegue en el borde (edge computing): la cuantización Q4_K_M (1,56 GB) permite ejecutar el modelo en dispositivos con poca memoria, como mini-PC o portátiles sin GPU dedicada, manteniendo un WER de 1,24% en LibriSpeech test-clean.
- Pipelines de datos para entrenamiento de LLM: transcripción masiva de audio a texto en servidores con CPU (RTF 4,31 en Ryzen 4750U con CPU, 8,09 con Vulkan) para construir datasets de habla.

## Benchmarks y rendimiento

Resultados de WER/CER en FLEURS con cuantización Q8_0 (los valores de japonés, coreano y chino son CER, no WER):

| Idioma | Métrica | Q8_0 |
|---|---|---|
| Árabe | WER | 13,6 |
| Alemán | WER | 5,06 |
| Griego | WER | 8,96 |
| Inglés | WER | 5,08 |
| Español | WER | 3,97 |
| Francés | WER | 5,23 |
| Italiano | WER | 3,24 |
| Japonés | CER | 5,13 |
| Coreano | CER | 6,57 |
| Neerlandés | WER | 7,16 |
| Polaco | WER | 6,15 |
| Portugués | WER | 5,18 |
| Vietnamita | WER | 7,39 |
| Chino | CER | 11,18 |

Resultados en LibriSpeech test-clean (2.620 enunciados, greedy, sin LM externo):

| Cuantización | Tamaño | WER |
|---|---:|---:|
| BF16 | 4,11 GB | 1,26% |
| F16 | 4,11 GB | 1,26% |
| Q8_0 | 2,41 GB | 1,27% |
| Q6_K | 1,97 GB | 1,27% |
| Q5_K_M | 1,77 GB | 1,25% |
| Q4_K_M | 1,56 GB | 1,24% |

El dato autodeclarado por Cohere en el mismo split es 1,25% (Open ASR Leaderboard, a fecha 2026-03-26), usando el Whisper EnglishTextNormalizer, por lo que la comparación es homogénea.

Rendimiento (factor de tiempo real, RTF):

| Hardware | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 11,36 |
| Apple M4 Max | Metal | 75,83 |
| AMD Ryzen 4750U | CPU | 4,31 |
| AMD Ryzen 4750U | Vulkan | 8,09 |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,56 GB (Q4_K_M) y 4,11 GB (BF16/F16), más el overhead del runtime transcribe.cpp.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; en el caso de NVIDIA, una RTX 3060 de 12 GB o superior es más que suficiente. No se requieren A100 ni H100.
- Cabe en GPU de consumo: sí, incluso en iGPU y en portátiles con 4 GB de memoria compartida usando Q4_K_M o Q5_K_M.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, ya que el modelo es ASR y no de texto.
- Latencia y throughput: RTF de 11,36 en CPU de M4 Max y 75,83 con Metal; 4,31 en CPU de Ryzen 4750U y 8,09 con Vulkan. Un RTF superior a 1 indica procesamiento más rápido que el tiempo real.
- Requisito de entrada: audio WAV mono a 16 kHz; conversión previa con `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | WER LibriSpeech test-clean |
|---|---:|---|---|---|---:|
| Cohere Transcribe 03-2026 (esta ficha) | 2,05 B | 14 | Apache-2.0 | GGUF / safetensors | 1,24–1,27% |
| Whisper large-v3 | aprox. 1,55 B | 99 | MIT | safetensors, GGUF (whisper.cpp) | No disponible en la información |
| Whisper large-v2 | aprox. 1,55 B | 99 | MIT | safetensors, GGUF | No disponible en la información |
| Parakeet TDT 0.6B v2 | 0,6 B | 1 (inglés) | CC-BY-4.0 | NeMo | No disponible en la información |

No se dispone de datos de benchmarks de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no es posible. La comparación se limita a parámetros, cobertura de idiomas, licencia y formato de distribución.

## Limitaciones y advertencias

- No soporta streaming: el audio debe procesarse completo, lo que limita su uso en transcripción en vivo por fragmentos.
- No realiza detección automática de idioma: el idioma debe especificarse o gestionarse externamente; un audio en un idioma no configurado puede degradar la transcripción.
- No traduce: solo transcribe en el idioma de origen.
- No genera marcas de tiempo, lo que dificulta la alineación con vídeo o la segmentación fina.
- Riesgo de alucinación: como todo modelo autorregresivo, puede generar texto plausible en segmentos de silencio o ruido; se recomienda validación en dominios ruidosos.
- Rendimiento desigual por idioma: el WER en árabe (13,6) y el CER en chino (11,18) son notablemente peores que en italiano (3,24) o español (3,97); conviene evaluar por idioma antes de producción.
- Sesgos: no se documentan en la información disponible; al ser un modelo entrenado con datos no especificados, pueden existir sesgos acústicos y dialectales no cuantificados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar el aviso de licencia y el NOTICE de derivación; el modelo base es la fuente autoritativa de los términos.
- Repositorio con 0 descargas y 0 likes: conversión reciente y sin validación comunitaria amplia; se recomienda verificar el commit de procedencia (76b8b23) y el commit de validación (bf0d0b7) antes de desplegar.
- Dependencia de transcribe.cpp: requiere compilar el runtime desde fuente; no hay integración documentada con otros runners.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/ghostwriter-app/cohere-transcribe-03-2026-gguf
- Modelo base: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026
- Commit del modelo base portado: https://huggingface.co/CohereLabs/cohere-transcribe-03-2026/commit/76b8b23
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/bf0d0b7
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/cohere-transcribe-03-2026.md
- Conversiones GGUF de handy-computer: https://huggingface.co/handy-computer/cohere-transcribe-03-2026-gguf
- Open ASR Leaderboard: https://huggingface.co/spaces/hf-audio/open_asr_leaderboard
- Cohere Labs: https://cohere.com/research

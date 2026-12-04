# handy-computer/gigaam-multilingual-v2-e2e-rnnt-gguf

## Resumen

GigaAM-Multilingual-v2-e2e-rnnt-gguf es la conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) ai-sage/GigaAM-Multilingual-v2, empaquetada por handy-computer para su uso con el motor transcribe.cpp. Se trata de un modelo de transcripción de voz a texto offline que cubre 21 idiomas, con puntuación y capitalización automáticas, desarrollado originalmente por ai-sage a partir de 10 millones de horas de audio sin etiquetar y 155.000 horas de voz supervisada.

La arquitectura combina un codificador Zapformer condicionado mediante un embedding de idioma con un decodificador RNN-T de doble cabeza (transcripción cruda y transcripción formateada de extremo a extremo). El modelo cuenta con 776 millones de parámetros y procesa audio de cualquier duración mediante ventanas solapadas de 25 segundos, lo que lo hace adecuado para ficheros largos sin necesidad de segmentación manual.

Su relevancia actual radica en que ofrece cobertura multilingüe amplia (incluyendo lenguas túrquicas y caucásicas poco representadas en otros sistemas) en un paquete de apenas 465 MB en cuantización Q4_K_M, con pérdida de precisión prácticamente nula respecto a F32. La licencia MIT del modelo base facilita su integración en productos comerciales. No es un modelo de streaming ni traduce entre idiomas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zapformer (encoder) + RNN-T (decoder), doble cabeza |
| Parámetros totales | 776.083.099 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas solapadas de 25 s de audio; sin límite de duración de grabación |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 21: ru, en, kk, ky, uz, be, fr, es, ba, ka, hy, ro, tk, az, tg, de, it, nl, pl, pt, tt |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Tamaño del repo | 7,1 GB |
| Librería | transcribe.cpp |
| Pipeline | automatic-speech-recognition |
| Modelo base | ai-sage/GigaAM-Multilingual-v2 (commit c21483b) |

## Arquitectura y entrenamiento

El modelo emplea un codificador Zapformer condicionado por un embedding de idioma, acoplado a un decodificador RNN-T con dos cabezas: una para transcripción cruda sin formato y otra para transcripción formateada de extremo a extremo con puntuación y mayúsculas. El audio se procesa en ventanas solapadas de 25 segundos, lo que permite transcribir grabaciones de duración arbitraria sin recortes. El idioma de origen se selecciona por llamada mediante el parámetro `--language` o se deja en modo automático.

El entrenamiento original de ai-sage partió de 10 millones de horas de audio sin etiquetar (preentrenamiento autosupervisado) y 155.000 horas de voz supervisada. La revisión RNN-T incluye tokenizadores SentencePiece emparejados. Esta conversión GGUF se validó numéricamente contra la implementación de referencia `modeling_gigaam.py` del repositorio upstream, fijada al commit c21483b. La decodificación es greedy RNN-T sin modelo de lenguaje externo.

## Capacidades

- Transcripción de voz a texto offline en 21 idiomas con puntuación y capitalización automáticas.
- Selección de idioma por llamada (`--language kk`, `--language hy`, etc.) o detección automática.
- Procesamiento de grabaciones de cualquier duración mediante ventanas solapadas de 25 s.
- Marcas de tiempo a nivel de token (`timestamps: token`).
- Dos salidas: transcripción cruda sin formato y transcripción formateada de extremo a extremo.
- Cobertura de lenguas túrquicas (kazajo, kirguís, uzbeko, turcomano, azerí, tártaro, bashkir) y caucásicas (georgiano, armenio), poco habituales en modelos ASR multilingües.
- No soporta streaming (`streaming: false`).
- No traduce (`translate: false`).
- No incluye detección de idioma integrada como capacidad separada (`lang_detect: false`).

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo procesa audio de cualquier duración en ventanas de 25 s con puntuación automática, lo que permite generar actas legibles sin postprocesado adicional.
- Subtitulado de vídeo multilingüe: con marcas de tiempo a nivel de token y 21 idiomas, se puede alinear la transcripción con la pista de vídeo en pipelines de postproducción.
- Atención al cliente en centros multilingües: la cobertura de ruso, kazajo, uzbeko, georgiano y otras lenguas de la región permite transcribir llamadas de soporte en un único modelo sin cambiar de motor.
- Archivado y búsqueda de audio: transcripción masiva de grabaciones históricas para indexación y búsqueda textual, aprovechando que el modelo Q4_K_M ocupa solo 465 MB y cabe en cualquier servidor.
- Investigación lingüística en lenguas de bajos recursos: el modelo ofrece WER competitivo en kazajo (4,79%), kirguís (5,9%) y bashkir, idiomas con pocos recursos ASR disponibles.
- Despliegue en dispositivos de borde: las cuantizaciones Q4_K_M y Q5_K_M, de menos de 600 MB, permiten ejecutar transcripción en CPU (factor de tiempo real de 7,79x en Ryzen 4750U) o en GPU integrada vía Vulkan/Metal.
- Accesibilidad: generación de transcripciones en tiempo diferido para contenido audiovisual con soporte de 21 idiomas en una sola pasada.

## Benchmarks y rendimiento

WER sobre LibriSpeech test-clean completo (2.620 enunciados, batch 8, pista de idioma `en`, decodificación en CUDA):

| Cuantización | Tamaño | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 3,10 GB | 1,95% |
| F16 | 1,55 GB | 1,94% |
| Q8_0 | 828 MB | 1,96% |
| Q6_K | 642 MB | 1,99% |
| Q5_K_M | 556 MB | 1,97% |
| Q4_K_M | 465 MB | 1,97% |

Referencia PyTorch sobre el mismo manifiesto: 1,94%. ai-sage no publica cifras propias de LibriSpeech ni FLEURS.

WER sobre FLEURS por idioma (cuantización Q8_0):

| Idioma | WER |
|---|---:|
| Español (es) | 2,93% |
| Italiano (it) | 2,04% |
| Alemán (de) | 3,87% |
| Ruso (ru) | 4,03% |
| Francés (fr) | 4,36% |
| Inglés (en) | 4,52% |
| Rumano (ro) | 4,22% |
| Neerlandés (nl) | 4,58% |
| Polaco (pl) | 4,64% |
| Portugués (pt) | 4,44% |
| Bielorruso (be) | 4,43% |
| Kazajo (kk) | 4,79% |
| Kirguís (ky) | 5,90% |
| Georgiano (ka) | 6,51% |
| Armenio (hy) | 4,50% |
| Azerí (az) | 6,67% |
| Tayiko (tg) | 8,00% |
| Uzbeko (uz) | 28,90% (6,5% con normalización de apóstrofos) |

El WER de uzbeko aparece inflado porque las referencias de FLEURS escriben oʻ y gʻ con U+02BB, que el normalizador conserva, mientras que el modelo escribe un apóstrofo que se descarta. Contabilizando ambos como equivalentes, el WER de uzbeko en Q8_0 es del 6,5%.

Factor de tiempo real (RTF):

| Plataforma | CPU | Aceleración |
|---|---:|---:|
| Apple M1 | 10,16 | Metal: 35,94 |
| Apple M4 Max | 30,62 | Metal: 166,17 |
| AMD Ryzen 4750U | 7,79 | Vulkan: 9,69 |

## Requisitos de hardware

- VRAM/RAM estimada: 465 MB (Q4_K_M) a 3,10 GB (F32); el modelo completo en F16 ocupa 1,55 GB.
- Cabe en cualquier GPU de consumo: RTX 3060, RTX 4090, así como GPU integradas Apple Silicon y AMD vía Metal o Vulkan.
- Funciona íntegramente en CPU: RTF de 7,79x en Ryzen 4750U y 10,16x en Apple M1.
- Aceleración por Metal en Apple Silicon (RTF 35,94 en M1, 166,17 en M4 Max) y por Vulkan en AMD (RTF 9,69 en Ryzen 4750U).
- Despliegue mediante transcribe.cpp, que requiere compilación desde fuente con CMake.
- Requiere audio de entrada en WAV mono a 16 kHz; la conversión previa con ffmpeg es responsabilidad del usuario.
- No se dispone de datos de latencia absoluta ni de throughput en GPU dedicada (A100, H100) en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Contexto de audio |
|---|---|---|---|---|---|
| GigaAM-Multilingual-v2 (este) | 776 M | 21 | MIT | GGUF | ventanas de 25 s, sin límite |
| Whisper large-v3 | 1.550 M | ~99 | MIT | safetensors, GGUF | 30 s por ventana |
| Whisper small | 244 M | ~99 | MIT | safetensors, GGUF | 30 s por ventana |
| Vosk / Kaldi | variable | variable | Apache 2.0 | varios | streaming |

Frente a Whisper, GigaAM-Multilingual-v2 ofrece menor tamaño (776 M frente a 1.550 M de large-v3) y cobertura específica de lenguas túrquicas y caucásicas que Whisper trata con menor precisión, aunque con un número de idiomas mucho menor (21 frente a ~99). No se dispone de comparaciones directas de WER entre ambos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de streaming: la model card indica explícitamente `streaming: false`, aunque el modelo base upstream soporta modos de streaming de 160, 320 y 640 ms que esta conversión no expone.
- No traduce: solo transcribe en el idioma de origen.
- No incluye detección de idioma como capacidad separada (`lang_detect: false`); la selección es por llamada o automática dentro del propio modelo.
- El WER en uzbeko es elevado (28,9%) por discrepancias de normalización en las referencias de FLEURS; conviene validar con datos propios antes de producción.
- Riesgo de alucinación en segmentos de silencio o ruido, comportamiento habitual en modelos ASR sin modelo de lenguaje externo.
- La decodificación es greedy sin LM externo, lo que limita la corrección contextual frente a sistemas con rescoring.
- Requiere audio en WAV mono a 16 kHz; no acepta directamente otros formatos ni tasas de muestreo.
- Solo se ha validado contra la implementación de referencia en un commit concreto de transcribe.cpp; cambios en el motor pueden afectar a la paridad numérica.
- La licencia MIT se hereda del modelo base, lo que permite uso comercial, pero conviene revisar los términos upstream por si hubiera condiciones adicionales sobre los datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/handy-computer/gigaam-multilingual-v2-e2e-rnnt-gguf
- Modelo base: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Commit upstream fijado: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2/commit/c21483b
- Repositorio transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/d704775e
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/gigaam-multilingual-v2-e2e-rnnt.md

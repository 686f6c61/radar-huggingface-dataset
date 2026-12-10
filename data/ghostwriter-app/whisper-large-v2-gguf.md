# ghostwriter-app/whisper-large-v2-gguf

## Resumen

whisper-large-v2-gguf es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v2, publicada por el usuario ghostwriter-app para su uso con el runtime transcribe.cpp. El modelo original lo desarrolló OpenAI y se distribuye bajo licencia Apache 2.0. La conversión mantiene la arquitectura encoder-decoder transformer de Whisper y ofrece seis niveles de cuantización (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que reducen el peso desde 6,18 GB hasta 997 MB.

El modelo resuelve tres tareas sobre audio: transcripción multilingüe (audio en cualquiera de los 99 idiomas soportados a texto en ese mismo idioma), detección automática del idioma y traducción de voz a inglés (audio en cualquier idioma soportado a texto en inglés). Opera sobre ventanas de 30 segundos con decodificación por fragmentos para audio de larga duración, y no soporta streaming según los metadatos del autor.

La relevancia de esta ficha es práctica: permite ejecutar un modelo ASR de 1.543 millones de parámetros en hardware modesto, incluidos equipos de consumo, mediante cuantizaciones de 4 a 8 bits. Los datos de WER publicados por el autor sobre LibriSpeech test-clean muestran una degradación mínima respecto al modelo en precisión completa, y se incluyen métricas WER/CER por idioma sobre FLEURS que permiten evaluar su idoneidad antes de desplegarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 1.543.321.440 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Ventanas de audio de 30 segundos; decodificacion por fragmentos para audio largo |
| Tipos de cuantizacion | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (runtime transcribe.cpp) |
| Tamano del repositorio | 14,4 GB |
| Modelo base | openai/whisper-large-v2 (commit ae46427, fijado el 2026-04-25) |
| Version de transcribe.cpp validada | commit 0a26478 (validada el 2026-09-13) |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v2 de OpenAI, un transformer encoder-decoder entrenado para ASR multitarea. El encoder procesa espectrogramas Mel de audio en ventanas de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales de control para la tarea (transcripción o traducción), el idioma y las marcas de tiempo. El modelo tiene 1.543 millones de parámetros y se distribuye en seis cuantizaciones GGUF que van de 6,18 GB (F32) a 997 MB (Q4_K_M).

Esta publicación concreta no aporta información sobre el dataset de entrenamiento original, el número de tokens ni el proceso de alineación (RLHF/DPO); esos detalles corresponden a la model card de openai/whisper-large-v2 y no se incluyen en la información disponible. La innovación de esta conversión es el empaquetado GGUF para transcribe.cpp, con validación contra la referencia de transformers y metadatos que documentan las capacidades del runtime: `streaming: false`, `translate: true`, `lang_detect: true` y `timestamps: segment`.

## Capacidades

- Transcripción multilingüe de voz a texto en 99 idiomas.
- Detección automática del idioma del audio (`lang_detect: true`).
- Traducción de voz a inglés desde cualquier idioma soportado (`translate: true`).
- Marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Procesamiento de audio largo mediante decodificación por fragmentos sobre ventanas de 30 segundos.
- No soporta streaming (`streaming: false`): requiere audio completo o fragmentos cerrados.
- No es un modelo de texto general: no genera texto libre, código ni razonamiento; su única salida es transcripción o traducción de audio.

## Casos de uso

- Subtitulado automático de vídeo y pódcast: el modelo genera marcas de tiempo por segmento, lo que permite alinear subtítulos con el audio sin postprocesado adicional; la cuantización Q5_K_M mantiene un WER de 2,71 % en LibriSpeech test-clean.
- Transcripción de reuniones y actas: con ventanas de 30 segundos y decodificación por fragmentos puede procesar grabaciones de horas; la detección automática de idioma simplifica entornos multilingües.
- Traducción de contenido audiovisual a inglés: la tarea `translate` convierte audio en cualquier idioma soportado directamente a texto en inglés, útil para indexación y búsqueda de archivos de audio.
- Despliegue en equipos de consumo: la cuantización Q4_K_M (997 MB) permite ejecutar el modelo en portátiles sin GPU dedicada; el autor reporta un factor de tiempo real (RTF) de 0,96 en CPU Ryzen 4750U.
- Procesamiento por lotes en servidores: la versión F16 (3,11 GB) ofrece un WER de 2,68 %, prácticamente idéntico al F32, con la mitad de memoria, adecuada para pipelines de transcripción masiva.
- Accesibilidad: generación de transcripciones para personas con discapacidad auditiva en aplicaciones de vídeo, con cobertura de idiomas como español (WER 3,3 % en FLEURS), italiano (3,59 %), portugués (4,4 %) y alemán (4,53 %).
- Análisis de llamadas y atención al cliente: transcripción de conversaciones telefónicas para extracción de métricas y control de calidad, con la advertencia de que el WER en algunos idiomas es elevado.

## Benchmarks y rendimiento

WER sobre LibriSpeech test-clean (2.620 enunciados, batch size 1, sin marcas de tiempo), según el autor:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 6,18 GB | 2,67 % |
| F16 | 3,11 GB | 2,68 % |
| Q8_0 | 1,67 GB | 2,97 % |
| Q6_K | 1,30 GB | 2,83 % |
| Q5_K_M | 1,16 GB | 2,71 % |
| Q4_K_M | 997 MB | 2,46 % |

WER/CER seleccionados sobre FLEURS (cuantización Q8_0), según el autor:

| Idioma | Metrica | Valor |
|---|---|---:|
| Espanol | WER | 3,30 |
| Ingles | WER | 4,21 |
| Italiano | WER | 3,59 |
| Aleman | WER | 4,53 |
| Frances | WER | 5,81 |
| Portugues | WER | 4,40 |
| Catalan | WER | 5,56 |
| Ruso | WER | 5,61 |
| Japones | CER | 5,56 |
| Coreano | CER | 4,99 |
| Chino | CER | 15,39 |
| Tailandes | CER | 12,42 |
| Arabe | WER | 17,06 |
| Hindi | WER | 23,27 |
| Tamil | WER | 20,12 |
| Amharico | WER | 140,81 |
| Camboyano | CER | 150,84 |

Rendimiento de velocidad (RTF, factor de tiempo real), según el autor:

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 3,66 |
| Apple M4 Max | Metal | 20,24 |
| AMD Ryzen 4750U | CPU | 0,96 |
| AMD Ryzen 4750U | Vulkan | 2,01 |

No se han publicado en la información disponible resultados comparativos con otros modelos ASR (por ejemplo, comparaciones directas con whisper-large-v3 o modelos de otras familias).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en Q4_K_M, 1,2 GB en Q5_K_M, 1,3 GB en Q6_K, 1,7 GB en Q8_0, 3,1 GB en F16 y 6,2 GB en F32, según los tamanos de archivo publicados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de memoria para cuantizaciones de 4 a 8 bits; para F32 se recomienda una GPU de 8 GB o más.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M (997 MB) y Q5_K_M (1,16 GB) caben en prácticamente cualquier GPU de consumo; F16 y F32 requieren GPUs de gama media o superior.
- Opciones de despliegue: transcribe.cpp (runtime nativo del formato); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: RTF de 0,96 en CPU Ryzen 4750U (ligeramente más rápido que tiempo real) y 3,66 en CPU M4 Max; con Metal en M4 Max el RTF es 20,24 y con Vulkan en Ryzen 4750U es 2,01. Valores mayores indican mayor velocidad de procesamiento respecto al tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato | Disponibilidad |
|---|---:|---|---:|---|---|---|
| whisper-large-v2-gguf (esta ficha) | 1.543 M | Ventanas de 30 s | 99 | Apache 2.0 | GGUF | Hugging Face |
| openai/whisper-large-v2 | 1.543 M | Ventanas de 30 s | 99 | Apache 2.0 | Safetensors/PyTorch | Hugging Face |
| openai/whisper-large-v3 | no disponible en la informacion | Ventanas de 30 s | 99 | Apache 2.0 | Safetensors/PyTorch | Hugging Face |

No se dispone en la información proporcionada de datos de benchmarks comparativos entre estas variantes ni de otras alternativas ASR; los valores de WER de esta ficha corresponden únicamente a la conversión GGUF.

## Limitaciones y advertencias

- No soporta streaming: requiere audio completo o fragmentos cerrados, lo que limita su uso en aplicaciones de transcripción en vivo.
- El WER es muy elevado en varios idiomas: amhárico (140,81), camboyano (CER 150,84), birmano (CER 149,11), sindhi (148,34), canarés (47,64) y otros; no es fiable para producción en esos idiomas sin evaluación previa.
- Riesgo de alucinación en audio con ruido, silencios largos o música; el modelo puede generar texto no presente en el audio.
- Sesgos heredados del dataset de entrenamiento original de Whisper, no documentados en esta conversión.
- La licencia Apache 2.0 permite uso comercial, pero el autor de la conversión no ofrece garantías sobre la validación en dominios específicos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la conversión fue validada contra un commit concreto de transcribe.cpp (0a26478); cambios posteriores del runtime pueden afectar a la compatibilidad.
- Las cifras de WER publicadas sin commit asociado fueron registradas antes de que se documentara la procedencia, según indica el propio autor.
- El modelo no realiza razonamiento, tool calling ni generación de texto libre; cualquier expectativa en ese sentido es incorrecta.

## Enlaces

- Hugging Face: https://huggingface.co/ghostwriter-app/whisper-large-v2-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v2
- Commit del modelo base: https://huggingface.co/openai/whisper-large-v2/commit/ae46427
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit validado de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper: https://arxiv.org/abs/2212.04356

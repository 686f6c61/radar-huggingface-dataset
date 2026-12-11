# ghostwriter-app/whisper-large-v3-turbo-gguf

## Resumen

whisper-large-v3-turbo-gguf es una conversión al formato GGUF del modelo openai/whisper-large-v3-turbo, publicada por el usuario ghostwriter-app para su uso con transcribe.cpp, un runtime de inferencia de reconocimiento automático del habla. El modelo original es un encoder-decoder transformer de OpenAI especializado en transcripción de audio multilingüe y detección de idioma, y esta conversión permite ejecutarlo en entornos ligeros sin depender del stack de PyTorch.

La relevancia de esta ficha radica en que ofrece una variante "turbo" del Whisper large-v3, con un tamaño de tan solo 808,9 millones de parámetros (frente a los 1.550 millones del large-v3 completo), lo que reduce drásticamente los requisitos de cómputo y memoria manteniendo una calidad de transcripción muy alta en los idiomas principales. El repositorio incluye cinco niveles de cuantización (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) con tamaños que van desde 1,63 GB hasta 536 MB.

La licencia MIT y la disponibilidad de pesos en GGUF lo convierten en una opción atractiva para integrar transcripción de voz en aplicaciones de producción, especialmente en castellano, donde el modelo reporta un WER de 3,12 % en FLEURS. No obstante, hay que señalar que esta variante no soporta traducción de voz (speech translation) y que el soporte de streaming está desactivado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder transformer (Whisper) |
| Parametros totales | 808.904.208 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | Ventanas de audio de 30 segundos con decodificación por chunks para audio largo |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT |
| Formato de pesos | GGUF |
| Entrada de audio | Mel spectrogram de 128 bins |
| Deteccion de idioma | Si |
| Timestamps | A nivel de segmento |
| Traduccion de voz | No soportada |
| Streaming | No soportado |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de Whisper: un transformer encoder-decoder que procesa espectrogramas mel de 128 bins como entrada y genera tokens de texto de forma autorregresiva. La variante turbo reduce el número de capas del decoder respecto al large-v3 completo, lo que explica la caída de parámetros de 1.550 M a 808,9 M. El modelo trabaja con ventanas de audio de 30 segundos y, para audio de mayor duración, emplea decodificación por chunks con timestamps a nivel de segmento.

La familia v3 introduce el soporte de cantonés (yue) y utiliza una entrada mel de 128 bins. Esta conversión GGUF se generó a partir del commit upstream 41f01f3 de openai/whisper-large-v3-turbo (fijado el 2026-04-25) y se validó contra la referencia de transformers en el commit 0a26478 de transcribe.cpp (validación del 2026-09-13). No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento, el número de tokens o si se aplicaron técnicas de RLHF o DPO.

## Capacidades

- Transcripción automática de voz (ASR) multilingüe en 99 idiomas, incluidos castellano, catalán, gallego y euskera.
- Detección automática del idioma del audio (lang_detect activado).
- Generación de timestamps a nivel de segmento para alinear la transcripción con el audio.
- Procesamiento de audio largo mediante decodificación por chunks sobre ventanas de 30 segundos.
- Manejo de entrada de audio con espectrograma mel de 128 bins, característico de la familia v3.
- No soporta traducción de voz a texto (translate desactivado).
- No soporta transcripción en streaming (streaming desactivado).
- No incluye capacidades de tool calling, function calling ni razonamiento multi-paso, al ser un modelo puramente ASR.

## Casos de uso

- Subtitulado automático de vídeo en castellano: el modelo puede transcribir pistas de audio y generar timestamps por segmento, lo que facilita la creación de subtítulos alineados temporalmente con un WER de 3,12 % en FLEURS para español.
- Actas y notas de reuniones: con ventanas de 30 segundos y decodificación por chunks, puede procesar grabaciones de reuniones largas y producir transcripciones en bruto que luego se revisan o resumen con otro modelo.
- Atención al cliente basada en voz: integrado en un pipeline de ASR, permite transcribir llamadas o mensajes de voz de usuarios para su posterior análisis o enrutamiento, con detección automática de idioma para clientes multilingües.
- Indexación y búsqueda de archivos de audio: al generar transcripciones con timestamps, se puede construir un índice de búsqueda sobre podcasts, clases o archivos de archivo histórico.
- Aplicaciones de accesibilidad: transcripción en tiempo casi real de conversaciones presenciales o de contenido audiovisual para personas con discapacidad auditiva, ejecutable en hardware de consumo gracias a las cuantizaciones Q4_K_M (536 MB) y Q5_K_M (620 MB).
- Procesamiento por lotes en servidores sin GPU: la cuantización Q8_0 (886 MB) y el soporte de CPU en transcribe.cpp permiten desplegar transcripción masiva en máquinas sin acelerador, con un RTF de 1,43 en un Ryzen 4750U.
- Análisis de contenido multilingüe: con 99 idiomas y detección automática, sirve para transcribir y clasificar audio de redes sociales o medios en distintos idiomas sin seleccionar manualmente el idioma de entrada.

## Benchmarks y rendimiento

Resultados de WER (word error rate) en LibriSpeech test-clean (2.620 enunciados, batch size 1, sin timestamps) según la información del autor:

| Cuantizacion | Tamano | WER LibriSpeech test-clean |
|---|---:|---:|
| F16 | 1,63 GB | 2,01 % |
| Q8_0 | 886 MB | 2,01 % |
| Q6_K | 693 MB | 2,01 % |
| Q5_K_M | 620 MB | 2,03 % |
| Q4_K_M | 536 MB | 2,04 % |

Resultados de WER en FLEURS (cuantización Q8_0) para idiomas seleccionados:

| Idioma | WER FLEURS (Q8_0) |
|---|---:|
| Español (es) | 3,12 % |
| Italiano (it) | 2,77 % |
| Inglés (en) | 4,38 % |
| Alemán (de) | 4,54 % |
| Francés (fr) | 5,51 % |
| Portugués (pt) | 4,17 % |
| Neerlandés (nl) | 5,98 % |
| Polaco (pl) | 5,81 % |
| Ruso (ru) | 5,93 % |
| Catalán (ca) | 5,42 % |
| Ucraniano (uk) | 7,31 % |
| Turco (tr) | 6,97 % |
| Vietnamita (vi) | 9,48 % |
| Árabe (ar) | 15,48 % |
| Hindi (hi) | 18,85 % |
| Cantonés (yue) | CER 34,62 % |
| Chino (zh) | CER 8,5 % |
| Japonés (ja) | CER 4,82 % |
| Coreano (ko) | CER 5,24 % |

Rendimiento (real-time factor, RTF):

| Plataforma | Acelerador | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 4,97 |
| Apple M4 Max | Metal | 43,66 |
| AMD Ryzen 4750U | CPU | 1,43 |
| AMD Ryzen 4750U | Vulkan | 3,09 |

Los idiomas con peor rendimiento en FLEURS incluyen am (146,29 %), sd (122,1 %), my (CER 121,67 %), sn (110,94 %), ka (109,21 %), tg (106,06 %), uz (102,52 %), mn (101,49 %), so (101,29 %), as (101,22 %), pa (99,53 %), yo (99,38 %), ml (98,75 %) y ha (97,24 %), lo que indica que la calidad cae drásticamente fuera de los idiomas con más recursos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M, 0,6 GB con Q5_K_M, 0,7 GB con Q6_K, 0,9 GB con Q8_0 y 1,6 GB con F16.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; funciona en RTX 4090, A100, H100 y GPUs integradas. También se ha validado en Apple Silicon con Metal.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM; el modelo es especialmente adecuado para GPUs integradas y equipos portátiles.
- Opciones de despliegue: transcribe.cpp (runtime nativo para GGUF), con soporte de CPU, Metal y Vulkan según los datos del autor. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: RTF de 1,43 en CPU (Ryzen 4750U) y 4,97 en CPU (M4 Max); con aceleración, RTF de 3,09 en Vulkan (Ryzen 4750U) y 43,66 en Metal (M4 Max). Un RTF superior a 1 indica procesamiento más rápido que el tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto de audio | Idiomas | Licencia | Formato |
|---|---:|---|---|---|---|
| whisper-large-v3-turbo-gguf (este) | 808,9 M | Ventanas de 30 s, chunks | 99 | MIT | GGUF |
| openai/whisper-large-v3-turbo (original) | 808,9 M | Ventanas de 30 s, chunks | 99 | MIT | safetensors |
| openai/whisper-large-v3 | 1.550 M | Ventanas de 30 s, chunks | 99 | MIT | safetensors |
| openai/whisper-large-v2 | 1.550 M | Ventanas de 30 s, chunks | 99 | MIT | safetensors |

La diferencia principal frente al original es el formato GGUF optimizado para transcribe.cpp, con cuantizaciones que reducen el tamaño hasta 536 MB. Frente a whisper-large-v3 completo, esta variante turbo tiene aproximadamente la mitad de parámetros y pierde la capacidad de traducción de voz, pero mantiene una calidad de transcripción muy similar en los idiomas principales.

## Limitaciones y advertencias

- No soporta traducción de voz a texto (translate desactivado), a diferencia de whisper-large-v3 completo.
- No soporta streaming; la transcripción se realiza sobre ventanas de 30 segundos y decodificación por chunks, lo que añade latencia en aplicaciones en tiempo real.
- Calidad muy desigual entre idiomas: WER superior al 90 % en idiomas como am, sd, ka, uz, mn, so, as, pa, yo, ml y ha, lo que desaconseja su uso en esos idiomas sin evaluación previa.
- El WER en castellano (3,12 % en FLEURS) es bueno, pero debe validarse en el dominio concreto de producción (acentos, ruido, jerga).
- Riesgo de alucinación en segmentos de silencio o audio de baja calidad, comportamiento conocido en la familia Whisper.
- Sesgos potenciales heredados del dataset de entrenamiento original de OpenAI, no documentados en esta conversión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no hay evidencia comunitaria de uso en producción.
- La licencia MIT permite uso comercial, pero conviene revisar las condiciones del modelo base original de OpenAI.
- Los benchmarks de FLEURS solo están disponibles para la cuantización Q8_0; no se han publicado resultados para F16, Q6_K, Q5_K_M ni Q4_K_M en esos idiomas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/whisper-large-v3-turbo-gguf
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Commit upstream del modelo base: https://huggingface.co/openai/whisper-large-v3-turbo/commit/41f01f3
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper (arXiv 2212.04356): https://arxiv.org/abs/2212.04356

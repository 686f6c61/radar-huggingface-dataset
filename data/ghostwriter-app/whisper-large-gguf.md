# ghostwriter-app/whisper-large-gguf

## Resumen

whisper-large-gguf es una conversión a formato GGUF del modelo de reconocimiento automático del habla (ASR) openai/whisper-large, publicada por el usuario ghostwriter-app y pensada para su uso con el runtime transcribe.cpp. No se trata de un modelo entrenado desde cero, sino de una cuantización del checkpoint original de OpenAI (fijado en el commit 4ef9b41, de 2026-04-25) validada contra la referencia de transformers en el commit 0a26478 de transcribe.cpp. El modelo resuelve transcripción multilingüe, detección de idioma y traducción de voz a texto en inglés.

La arquitectura subyacente es un transformer encoder-decoder con 1.543.321.440 parámetros totales (aproximadamente 1,55 mil millones), que procesa audio en ventanas de 30 segundos con decodificación por trozos para audio de larga duración. El repositorio ocupa 14,4 GB e incluye varias cuantizaciones (F32, F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) que van desde 6,18 GB hasta 997 MB, lo que permite desplegarlo en hardware muy diverso, desde servidores hasta equipos de consumo.

Su relevancia actual radica en que ofrece el rendimiento del Whisper large original con licencia Apache 2.0 y en un formato optimizado para inferencia local eficiente mediante transcribe.cpp, con soporte de aceleración por CPU, Metal y Vulkan. Los datos de WER en LibriSpeech test-clean (2,62-2,84 % según cuantización) son prácticamente idénticos a los 2,73 % reportados por OpenAI, lo que demuestra que la cuantización no degrada la calidad de forma apreciable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parámetros totales | 1.543.321.440 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | ventanas de audio de 30 segundos con decodificación por trozos para audio largo |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (transcribe.cpp) |

## Arquitectura y entrenamiento

El modelo es una conversión directa del checkpoint openai/whisper-large, un transformer encoder-decoder entrenado por OpenAI con 680.000 horas de audio etiquetado y sin etiquetar, según el paper Whisper (arXiv:2212.04356). El encoder procesa espectrogramas de mel de 30 segundos y el decoder genera tokens de texto de forma autorregresiva, con tokens especiales para detección de idioma, transcripción y traducción al inglés.

Esta publicación no aporta entrenamiento adicional: es una cuantización del modelo original. La innovación técnica relevante está en el formato y el runtime: transcribe.cpp implementa la inferencia del grafo Whisper sobre GGUF, con kernels para CPU, Metal (Apple Silicon) y Vulkan. La model card indica que el streaming no está soportado (`streaming: false`), pero sí la traducción (`translate: true`), la detección de idioma (`lang_detect: true`) y marcas de tiempo a nivel de segmento (`timestamps: segment`).

## Capacidades

- Transcripción automática de voz a texto en 99 idiomas.
- Detección automática del idioma del audio.
- Traducción de voz a texto en inglés desde cualquier idioma soportado.
- Generación de marcas de tiempo a nivel de segmento.
- Procesamiento de audio de larga duración mediante decodificación por trozos de 30 segundos.
- Inferencia local en CPU, Metal y Vulkan a través de transcribe.cpp.
- No soporta streaming en tiempo real (según la model card).
- No es un modelo de texto general: no hace razonamiento, código ni tool calling; su única tarea es ASR y traducción de voz.

## Casos de uso

- Transcripción de reuniones y entrevistas: el modelo convierte grabaciones de audio en texto con marcas de tiempo por segmento, adecuado para actas automáticas y búsqueda posterior en el contenido hablado.
- Subtitulado de vídeo multilingüe: con detección de idioma y marcas de tiempo de segmento, se puede generar pistas de subtítulos en el idioma original o traducidas al inglés para plataformas de contenido.
- Archivado y accesibilidad de audio histórico: transcripción de fondos de audio y bibliotecas de podcasts en 99 idiomas, con cuantizaciones Q4_K_M de menos de 1 GB que permiten procesar grandes volúmenes en CPU.
- Asistentes de voz en aplicaciones de escritorio: integración local mediante transcribe.cpp sin dependencia de la nube, útil en entornos con requisitos de privacidad o sin conectividad.
- Traducción de contenido hablado para investigación: conversión de entrevistas o grabaciones de campo en otros idiomas a texto en inglés para su análisis posterior.
- Pipelines de transcripción en servidores sin GPU: la cuantización Q8_0 (1,67 GB) y el soporte de CPU permiten desplegar el modelo en máquinas modestas con un rendimiento aceptable (RTF 0,96 en CPU Ryzen 4750U).
- Preprocesado de datos de voz para entrenamiento de otros modelos: generación de transcripciones a gran escala sobre corpus de audio con coste de hardware reducido.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 utterances, batch size 1, sin marcas de tiempo):

| Cuantización | WER LibriSpeech test-clean | Tamaño |
|---|---:|---:|
| F32 | 2,72 % | 6,18 GB |
| F16 | 2,72 % | 3,11 GB |
| Q8_0 | 2,71 % | 1,67 GB |
| Q6_K | 2,62 % | 1,30 GB |
| Q5_K_M | 2,84 % | 1,16 GB |
| Q4_K_M | 2,67 % | 997 MB |

El dato autoinformado por OpenAI en la misma partición es 2,73 %.

WER/CER en FLEURS (cuantización Q8_0) para una selección de idiomas:

| Idioma | Métrica | Valor |
|---|---|---:|
| Español | WER | 3,55 % |
| Italiano | WER | 3,67 % |
| Inglés | WER | 4,46 % |
| Portugués | WER | 4,49 % |
| Alemán | WER | 5,04 % |
| Ruso | WER | 6,49 % |
| Francés | WER | 6,95 % |
| Catalán | WER | 7,01 % |
| Polaco | WER | 7,44 % |
| Neerlandés | WER | 8,48 % |
| Turco | WER | 8,73 % |
| Indonesio | WER | 8,93 % |
| Ucraniano | WER | 9,87 % |
| Malayo | WER | 11,28 % |
| Sueco | WER | 11,50 % |
| Vietnamita | WER | 11,51 % |
| Noruego (bokmål) | WER | 11,98 % |
| Finés | WER | 12,73 % |
| Rumano | WER | 17,52 % |
| Danés | WER | 17,82 % |
| Checo | WER | 18,77 % |
| Griego | WER | 18,79 % |
| Croata | WER | 18,32 % |
| Búlgaro | WER | 19,89 % |
| Árabe | WER | 19,47 % |
| Gallego | WER | 20,10 % |
| Húngaro | WER | 21,97 % |
| Tamil | WER | 21,70 % |
| Bosnio | WER | 22,20 % |
| Macedonio | WER | 22,81 % |
| Urdu | WER | 26,28 % |
| Estonio | WER | 27,31 % |
| Hindi | WER | 29,10 % |
| Esloveno | WER | 29,94 % |
| Hebreo | WER | 30,18 % |
| Letón | WER | 30,18 % |
| Azerí | WER | 30,38 % |
| Serbio | WER | 35,57 % |
| Galés | WER | 36,33 % |
| Lituano | WER | 37,58 % |
| Persa | WER | 37,88 % |
| Kazajo | WER | 47,29 % |
| Maratí | WER | 48,22 % |
| Islandés | WER | 49,76 % |
| Suajili | WER | 52,38 % |
| Maorí | WER | 54,38 % |
| Armenio | WER | 54,73 % |
| Nepalí | WER | 55,71 % |
| Bielorruso | WER | 58,26 % |
| Bengalí | WER | 105,08 % |
| Canarés | WER | 74,18 % |
| Occitano | WER | 76,72 % |
| Tayiko | WER | 79,55 % |
| Lingala | WER | 81,13 % |
| Javanés | WER | 86,31 % |
| Hausa | WER | 90,12 % |
| Luxemburgués | WER | 91,22 % |
| Uzbeko | WER | 96,56 % |
| Pastún | WER | 98,52 % |
| Telugu | WER | 99,27 % |
| Malabar | WER | 101,20 % |
| Punyabí | WER | 102,98 % |
| Gujarati | WER | 104,29 % |
| Somalí | WER | 105,45 % |
| Asamés | WER | 105,09 % |
| Amárico | WER | 133,86 % |
| Sindi | WER | 176,25 % |
| Cachemir (sn) | WER | 142,46 % |
| Yiddish | WER | 113,72 % |
| Georgiano | WER | 119,65 % |
| Mongol | WER | 115,92 % |
| Coreano | CER | 5,25 % |
| Japonés | CER | 6,95 % |
| Tailandés | CER | 13,88 % |
| Chino | CER | 19,32 % |
| Jemer | CER | 118,15 % |
| Lao | CER | 102,35 % |
| Birmano | CER | 128,00 % |

Rendimiento en tiempo real (RTF, factor de tiempo real):

| Plataforma | Backend | RTF |
|---|---|---:|
| Apple M4 Max | CPU | 3,68 |
| Apple M4 Max | Metal | 20,05 |
| AMD Ryzen 4750U | CPU | 0,96 |
| AMD Ryzen 4750U | Vulkan | 2,00 |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 997 MB (Q4_K_M), 1,16 GB (Q5_K_M), 1,30 GB (Q6_K), 1,67 GB (Q8_0), 3,11 GB (F16), 6,18 GB (F32).
- GPU recomendadas: cualquier GPU compatible con Metal (Apple Silicon) o Vulkan; en el caso de Apple M4 Max el backend Metal alcanza un RTF de 20,05, muy por encima del tiempo real.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben holgadamente en GPUs con 4-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, etc.), e incluso las versiones Q4_K_M y Q8_0 caben en memoria de sistemas integrados.
- Opciones de despliegue: transcribe.cpp (runtime oficial de este formato), con backends CPU, Metal y Vulkan. No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: el RTF mide la relación entre tiempo de proceso y duración del audio; valores superiores a 1 indican procesamiento más rápido que el tiempo real. En Ryzen 4750U con CPU el RTF es 0,96 (ligeramente por debajo del tiempo real) y con Vulkan 2,00 (el doble de rápido que el tiempo real). En Apple M4 Max el RTF es 3,68 en CPU y 20,05 en Metal.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| whisper-large-gguf (este) | 1.543 M | 99 | Apache 2.0 | GGUF | Cuantizado para transcribe.cpp; WER LibriSpeech 2,62-2,84 % |
| openai/whisper-large (original) | 1.543 M | 99 | Apache 2.0 | safetensors/PyTorch | Referencia; WER LibriSpeech 2,73 % autoinformado |
| openai/whisper-large-v3 | no disponible en la información | 99 | Apache 2.0 | safetensors/PyTorch | Versión posterior de la familia Whisper; sin datos en esta ficha |
| whisper-medium | no disponible en la información | 99 | Apache 2.0 | varios | Tamaño inferior de la familia Whisper; sin datos en esta ficha |

## Limitaciones y advertencias

- El modelo hereda los sesgos del corpus de entrenamiento de Whisper: puede tener peor rendimiento en variedades dialectales, acentos no representados y audio con ruido o solapamiento de hablantes.
- Riesgo de alucinación: Whisper puede generar texto inventado en segmentos de silencio, música o audio ininteligible; es un comportamiento conocido del modelo base y no se corrige con la cuantización.
- Diferencias enormes de calidad entre idiomas: el WER en FLEURS va del 3,55 % en español al 176,25 % en sindi o al 133,86 % en amárico; los idiomas de bajos recursos no son fiables para producción.
- No soporta streaming en tiempo real (`streaming: false`), solo procesamiento por ventanas de 30 segundos y decodificación por trozos.
- La traducción solo se realiza hacia inglés; no traduce entre dos idiomas distintos del inglés.
- El repositorio pertenece a un autor no oficial (ghostwriter-app) y los enlaces de descarga de la model card apuntan a otro repositorio (handy-computer); conviene verificar la procedencia antes de usarlo en producción.
- Licencia Apache 2.0: permite uso comercial, pero se recomienda revisar los términos del modelo base original de OpenAI y citar adecuadamente.
- El rendimiento depende fuertemente del backend: en CPU modesta (Ryzen 4750U) el RTF es 0,96, lo que implica que la transcripción puede no ir más rápido que el tiempo real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ghostwriter-app/whisper-large-gguf
- Modelo base: https://huggingface.co/openai/whisper-large
- Commit del modelo base: https://huggingface.co/openai/whisper-large/commit/4ef9b41
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/0a26478
- Paper de Whisper: https://arxiv.org/abs/2212.04356
- Descarga F32: https://huggingface.co/handy-computer/whisper-large-gguf/resolve/main/whisper-large-F32.gguf
- Descarga F16: https://huggingface.co/handy-computer/whisper-large-gguf/resolve/main/whisper-large-F16.gguf
- Descarga Q8_0: https://huggingface.co/handy-computer/whisper-large-gguf/resolve/main/whisper-large-Q8_0.gguf
- Descarga Q6_K: https://huggingface.co/handy-computer/whisper-large-gguf/resolve/main/whisper-large-Q6_K.gguf
- Descarga Q5_K_M: https://huggingface.co/handy-computer/whisper-large-gguf/resolve/main/whisper-large-Q5_K_M.gguf
- Descarga Q4_K_M: https://huggingface.co/handy-computer/whisper-large-gguf/resolve/main/whisper-large-Q4_K_M.gguf

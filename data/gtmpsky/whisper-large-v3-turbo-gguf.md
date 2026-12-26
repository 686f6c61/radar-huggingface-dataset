# gtmpsky/whisper-large-v3-turbo-gguf

## Resumen

`gtmpsky/whisper-large-v3-turbo-gguf` es una conversión a formato GGUF del modelo de reconocimiento automático de voz `openai/whisper-large-v3-turbo`, empaquetada para su uso con el runtime [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp). El modelo original lo desarrolla OpenAI dentro de la familia Whisper v3, que introduce entrada mel de 128 bins y añade cantonés (yue); la variante *turbo* reduce el número de capas del decodificador y sacrifica la traducción de voz para ganar velocidad de inferencia.

El artefacto es relevante porque permite ejecutar ASR multilingüe de alta calidad en hardware modesto —incluidas CPU y Apple Silicon— gracias a cuantizaciones desde Q4_K_M (536 MB) hasta F16 (1,63 GB), con una degradación de precisión mínima en inglés: el WER en LibriSpeech test-clean pasa de 2,01 % en F16 a 2,04 % en Q4_K_M. La licencia MIT y los 99 idiomas declarados lo convierten en una opción práctica para aplicaciones de transcripción en producción, aunque con limitaciones claras en idiomas de bajos recursos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), ventana de 30 s con decodificación encadenada para audio largo |
| Parámetros totales | 808.904.208 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s por segmento) |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 99 idiomas (af, am, ar, as, az, ba, be, bg, bn, bo, br, bs, ca, cs, cy, da, de, el, en, es, et, eu, fa, fi, fo, fr, gl, gu, haw, ha, he, hi, hr, ht, hu, hy, id, is, it, ja, jw, ka, kk, km, kn, ko, la, lb, ln, lo, lt, lv, mg, mi, mk, ml, mn, mr, ms, mt, my, ne, nl, nn, no, oc, pa, pl, ps, pt, ro, ru, sa, sd, si, sk, sl, sn, so, sq, sr, su, sv, sw, ta, te, tg, th, tk, tl, tr, tt, uk, ur, uz, vi, yi, yo, yue, zh) |
| Licencia | MIT |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es el Whisper large-v3-turbo de OpenAI, un transformer encoder-decoder diseñado para transcripción de audio. La familia v3 emplea una entrada mel de 128 bins (frente a los 80 de versiones anteriores) y añade soporte para cantonés. La variante turbo recorta el decodificador a 4 capas (frente a las 32 del large-v3 completo), lo que reduce el número de parámetros a unos 809 millones y acelera la inferencia.

Los detalles de entrenamiento (tokens de audio, composición del dataset, uso de RLHF/DPO) no figuran en la información proporcionada. La conversión a GGUF se realizó a partir del commit upstream `41f01f3` de OpenAI (fijado el 2026-04-25) y se validó frente a la referencia de transformers en el commit `0a26478` de transcribe.cpp (2026-09-13).

## Capacidades

- Transcripción de voz multilingüe en 99 idiomas.
- Detección automática de idioma (`lang_detect: true`).
- Marcas de tiempo a nivel de segmento (`timestamps: segment`).
- Decodificación de audio largo mediante segmentación en ventanas de 30 s.
- Sin soporte de streaming (`streaming: false`).
- Sin traducción de voz (`translate: false`): a diferencia de large-v3 completo, la variante turbo no traduce a inglés.

## Casos de uso

- Transcripción de reuniones y notas de voz en dispositivos locales: con Q4_K_M (536 MB) el modelo cabe en portátiles sin GPU y permite generar subtítulos o actas en tiempo casi real sobre CPU moderna (RTF 1,43 en un Ryzen 4750U).
- Subtitulado de vídeo en múltiples idiomas: las marcas de tiempo por segmento y la detección automática de idioma simplifican la generación de pistas SRT para plataformas multilingües.
- Atención al cliente teléfonónica: transcripción de llamadas grabadas en castellano con WER ~3,12 % en FLEURS, integrable en un pipeline de análisis de calidad posterior.
- Investigación en lingüística computacional: corpus FLEURS permiten evaluar el modelo con WER por idioma; útil para estudios comparativos de ASR de bajos recursos.
- Dictado y accesibilidad: integración en aplicaciones de escritorio con Metal en macOS (RTF 43,66 en M4 Max) o Vulkan en Linux/Windows para dictado en tiempo real.
- Indexación y búsqueda de archivos de audio: transcripción masiva offline de archivos largos en servidor con CPU y almacenamiento de transcripciones para búsqueda semántica.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 enunciados, batch 1, sin marcas de tiempo):

| Cuantización | F16 | Q8_0 | Q6_K | Q5_K_M | Q4_K_M |
|---|---:|---:|---:|---:|---:|
| WER (%) | 2,01 | 2,01 | 2,01 | 2,03 | 2,04 |

WER/CER seleccionados en FLEURS (Q8_0):

| Idioma | Métrica | Valor |
|---|---|---:|
| es | WER | 3,12 |
| it | WER | 2,77 |
| en | WER | 4,38 |
| de | WER | 4,54 |
| fr | WER | 5,51 |
| pt | WER | 4,17 |
| zh | CER | 8,50 |
| ja | CER | 4,82 |
| ko | CER | 5,24 |
| ar | WER | 15,48 |
| hi | WER | 18,85 |
| ru | WER | 5,93 |
| am | WER | 146,29 |
| ka | WER | 109,21 |
| sd | WER | 122,10 |

Rendimiento (RTF, menor es mejor):

| Plataforma | CPU | GPU |
|---|---:|---:|
| Apple M4 Max | 4,97 | 43,66 (Metal) |
| AMD Ryzen 4750U | 1,43 | 3,09 (Vulkan) |

## Requisitos de hardware

- VRAM estimada: desde ~0,6 GB para Q4_K_M hasta ~1,8 GB para F16, incluyendo overhead del runtime.
- GPU recomendadas: cualquier GPU moderna con soporte Metal (Apple Silicon) o Vulkan (NVIDIA, AMD, Intel); el modelo no requiere GPU de centro de datos.
- Cabe holgadamente en GPU de consumo: RTX 3060 o superior y cualquier Apple Silicon (M1 en adelante).
- Opciones de despliegue: transcribe.cpp (runtime nativo para el que está empaquetado); no se documentan otros backends GGUF (llama.cpp, Ollama) en la información disponible.
- Latencia y throughput: RTF 1,43 en CPU Ryzen 4750U y 43,66 en Metal de M4 Max; el resto de cifras no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Formato | Notas |
|---|---|---:|---|---|---|
| whisper-large-v3-turbo-gguf (este) | 809 M | 99 | MIT | GGUF | Sin traducción, decodificador de 4 capas |
| openai/whisper-large-v3-turbo | 809 M | 99 | MIT | safetensors | Original PyTorch, requiere transformers |
| openai/whisper-large-v3 | ~1.550 M | 99 | MIT | safetensors | Con traducción de voz; mayor coste de cómputo |
| whisper-large-v2 | ~1.550 M | 99 | MIT | safetensors/GGUF | Entrada mel de 80 bins, sin cantonés |

## Limitaciones y advertencias

- Idiomas de bajos recursos con WER muy alto: am 146 %, sd 122 %, ka 109 %, tg 106 %; no apto para producción en esos idiomas sin validación específica.
- No soporta traducción de voz a inglés (a diferencia de large-v3 completo).
- No soporta streaming; la decodificación es por segmentos y puede introducir latencia en aplicaciones en tiempo real.
- Riesgo de alucinación en pasajes silenciosos o ruidosos, heredado de la arquitectura Whisper.
- Dependencia de un runtime concreto (transcribe.cpp); verificar compatibilidad si se migra a otro backend GGUF.
- La licencia MIT del repositorio cubre la conversión; verificar los términos del modelo base de OpenAI en caso de uso comercial.
- La ficha del repositorio indica 0 descargas y 0 likes y fue creada el 2026-12-26: el artefacto está recién publicado y sin validación comunitaria.

## Enlaces

- [Repositorio en Hugging Face](https://huggingface.co/gtmpsky/whisper-large-v3-turbo-gguf)
- [Modelo base: openai/whisper-large-v3-turbo](https://huggingface.co/openai/whisper-large-v3-turbo)
- [Commit upstream de referencia](https://huggingface.co/openai/whisper-large-v3-turbo/commit/41f01f3)
- [transcribe.cpp (GitHub)](https://github.com/handy-computer/transcribe.cpp)
- [Commit validado de transcribe.cpp](https://github.com/handy-computer/transcribe.cpp/tree/0a26478)
- [Paper Whisper (arXiv:2212.04356)](https://arxiv.org/abs/2212.04356)

# gnumanth/swanada

## Resumen

Swanada (स्वनद, "flujo acústico resonante" en sánscrito) es una suite de reconocimiento automático de voz (ASR) multilingüe para 16 kHz desarrollada por Hemanth (usuario `gnumanth` en Hugging Face). Su objetivo es ofrecer transcripción de voz en el navegador, Node.js y Python sin dependencias de nube, cubriendo sánscrito clásico, inglés indio y diez lenguas índicas (hindi, kannada, marathi, bengalí, tamil, telugu, malayalo, guyaratí, panyabí y oriya).

Técnicamente se trata de una arquitectura Conformer-CTC con cuantización INT8, distribuida en dos niveles: un modelo Mobile de 25,35 MiB (14 capas, dimensión 256, 23,56 M de parámetros) y un modelo Studio de 177,4 MiB (17 capas, dimensión 512, 115,2 M de parámetros). Ambos comparten cabezas por idioma de 515 KiB y una cabeza de identificación automática de idioma (LID) de 396 KiB, lo que permite enrutar el audio entre las 12 lenguas en una sola pasada del codificador.

La relevancia actual radica en su enfoque "zero-cloud": los pesos ONNX se ejecutan íntegramente en el cliente mediante ONNX Runtime Web (WASM/WebGPU), con soporte offline vía CacheStorage en navegadores móviles. Incluye detección automática de idioma en menos de 1 ms, code-switching inglés-índico y una puerta de no-habla que elimina las alucinaciones en silencios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Conformer-CTC (encoder compartido + cabezas CTC por idioma + cabeza LID) |
| Parámetros totales | Mobile: 23,56 M (encoder) + 515 KiB/cabeza; Studio: 115,2 M (encoder) + 515 KiB/cabeza |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (audio de 16 kHz; ventana de inferencia no especificada) |
| Tipos de cuantización | INT8 (ONNX); baseline FP32 mencionado en benchmarks |
| Idiomas soportados | sa, en (indio), hi, kn, mr, bn, ta, te, ml, gu, pa, or |
| Licencia | MIT |
| Formato de pesos | ONNX (INT8), cabezas en formato `.bin` |

## Arquitectura y entrenamiento

Swanada emplea un codificador Conformer compartido entre idiomas, con dos variantes de tamaño: Mobile (14 capas, d=256) y Studio (17 capas, d=512). Sobre el codificador se montan cabezas CTC específicas por idioma y una cabeza de identificación automática de idioma que aplica attentive statistics pooling (media y desviación típica) sobre los estados ocultos de la capa `layer_norm_84`, fusionándolos con la certeza acústica CTC para enrutar el audio entre las 12 lenguas en una única pasada. Esta arquitectura de "encoder compartido + cabezas ligeras" reduce drásticamente el peso total de la flota multi-idioma (31,8 MiB en Mobile, 183,8 MiB en Studio para las 12 lenguas).

Los datos de entrenamiento provienen de cuatro corpus públicos: `ai4bharat/IndicVoices`, `ai4bharat/vistaar`, `mozilla-foundation/common_voice_17_0` y `prathoshap/sushrota-sanskrit-asr`. No se especifica el número exacto de horas ni la composición detallada del dataset. La model card menciona un baseline FP32 frente al que la versión INT8 mejora el CER en varios idiomas (por ejemplo, inglés indio de 15,80% a 3,94%), lo que sugiere una cuantización consciente de la precisión. No se documenta el uso de RLHF ni DPO, algo esperable en un modelo CTC de ASR.

## Capacidades

- Transcripción de voz a texto en 12 lenguas: sánscrito clásico, inglés indio y diez lenguas índicas.
- Identificación automática de idioma (`language="auto"`) en menos de 1 ms con una sola pasada del codificador (100% de acierto en Studio, 95,4% en Mobile sobre 240 clips no vistos).
- Code-switching inglés-índico (`code_switch_en=True`): preserva palabras técnicas en inglés en escritura latina mientras mantiene las frases índicas en escritura brahmica nativa.
- Puerta de no-habla multietapa (espectral, modulación y formantes) que garantiza cero palabras inventadas en clips silenciosos, zumbidos y ruido térmico.
- Ejecución en navegador (ONNX Runtime Web con WASM/WebGPU), Node.js y Python, sin dependencias de servidor.
- Soporte offline en navegadores móviles mediante CacheStorage.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo puramente ASR.

## Casos de uso

- Transcripción de voz en el navegador sin nube: aplicaciones web de dictado o subtitulado que procesan audio localmente con el tier Mobile (25,35 MiB), adecuado para iOS Safari y Android Chrome con caché offline.
- Subtitulado en directo de contenido en lenguas índicas: el tier Studio (RTF 0,021x en CPU) permite transcribir streams de audio en tiempo real con latencia de primer token de 28,6 ms.
- Asistentes de voz para sánscrito clásico: único modelo de la comparativa con soporte explícito de `sa` (CER 4,50%), útil para digitalización de textos védicos o aplicaciones educativas.
- Atención al cliente multilingüe en India: la detección automática de idioma y el code-switching inglés-índico permiten gestionar conversaciones donde el usuario alterna lenguas sin configuración manual.
- Procesamiento por lotes en Python/Node.js: integración en pipelines de transcripción de archivos con el SDK multi-runtime del repositorio de GitHub.
- Aplicaciones de accesibilidad en dispositivos de gama baja: el tier Mobile cabe en 31,8 MiB totales para 12 lenguas, viable en móviles con recursos limitados y sin conexión.
- Investigación en ASR de bajos recursos: licencia MIT y pesos ONNX abiertos facilitan la experimentación y el ajuste fino sobre las cabezas por idioma.

## Benchmarks y rendimiento

Resultados publicados en la model card (N = 1.600 clips no vistos, intervalos de confianza bootstrap al 95%):

| Benchmark / métrica | Swanada Studio (177,4 MiB) | Swanada Mobile (25,35 MiB) | Shruti (Udgam Labs, 356,2 MB) |
|---|---|---|---|
| WER medio 10 lenguas índicas (FLEURS test) | 24,18% (10/10 victorias) | 50,15% | 32,20% |
| CER 12 lenguas (FLEURS + Wild, n=1.200) | 8,25% [7,41; 9,29] | 19,23% [18,16; 20,41] | No disponible |
| CER global 16 suites (n=1.600) | 10,44% [9,62; 11,30] | 22,14% [21,13; 23,11] | No disponible |
| LibriSpeech test-clean CER / WER | 5,90% / 13,90% | 14,30% / 33,75% | — / 5,95% |
| GLOBE multi-acento CER / WER | 9,89% / 23,76% | 21,92% / 47,81% | — / 22,47% |
| Precisión LID automática (n=240) | 100,00% (CER auto 8,45%) | 95,42% (CER auto 21,24%) | No disponible (selector manual) |
| Palabras inventadas en 100 clips silenciosos | 0 | 0 | 0 |

Resultados por idioma (Studio INT8 frente a baseline FP32, CER):

| Idioma | CER INT8 | WER INT8 | CER FP32 |
|---|---|---|---|
| Sánscrito (sa) | 4,50% | 24,95% | 8,20% |
| Inglés indio (en) | 3,94% | 9,42% | 15,80% |
| Hindi (hi) | 2,55% | 9,72% | 9,80% |
| Kannada (kn) | 6,09% | 34,28% | 14,50% |
| Marathi (mr) | 5,82% | No disponible | No disponible |

El resto de idiomas no aparece completo en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: el tier Mobile ocupa 25,35 MiB de encoder más 515 KiB de cabeza; el Studio, 177,4 MiB más 515 KiB. Cabe holgadamente en cualquier GPU consumer y en memoria de dispositivo móvil.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En navegador aprovecha WebGPU cuando está disponible; en servidor puede ejecutarse en A100, H100, RTX 4090 o cualquier CPU moderna.
- Cabe en GPU consumer: sí, en todas (RTX 3060, 4090, integradas).
- Opciones de despliegue: ONNX Runtime Web (WASM/WebGPU), Node.js, Python con ONNX Runtime; SDK propio del repositorio de GitHub. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a ASR).
- Latencia y throughput: RTF nativo de 0,009x (Mobile) y 0,021x (Studio) en CPU; TTFT p50 de 28,6 ms en ambos tiers; churn de commits del 0,00% (0/72).

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swanada Studio | 115,2 M encoder + cabezas (177,4 MiB) | 12 (sa, en, 10 índicas) | No disponible | MIT | Hugging Face, GitHub, demo web |
| Swanada Mobile | 23,56 M encoder + cabezas (25,35 MiB) | 12 | No disponible | MIT | Hugging Face, GitHub, demo web |
| Udgam Labs Shruti | 356,2 MB (12 lenguas) | 12 índicas | No disponible | No disponible | Referenciado en la model card |
| Whisper (OpenAI, referencia) | 39 M–1,55 B según variante | ~99 | 30 s de audio | MIT | Hugging Face, múltiples runtimes |

La comparativa directa con Shruti se limita a los benchmarks de la model card; no se dispone de datos de otros modelos ASR índicos en la información proporcionada.

## Limitaciones y advertencias

- El WER en lenguas como kannada (34,28%) y sánscrito (24,95%) es notablemente alto pese a CER bajos, lo que indica errores en la segmentación de palabras.
- El tier Mobile degrada sustancialmente la precisión (WER medio 50,15% en FLEURS frente a 24,18% del Studio); no es apto para producción de alta calidad.
- La información sobre sesgos demográficos, acentos regionales o variedades dialectales no está documentada.
- Riesgo de alucinación mitigado solo para no-habla; no se documenta comportamiento en audio con ruido de fondo intenso o solapamiento de hablantes.
- La licencia MIT permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre precisión en dominios no cubiertos por los corpus de entrenamiento.
- No se especifica la ventana máxima de audio procesable ni el comportamiento con utterances muy largas.
- El repositorio tiene un tamaño de 8,9 GB, aunque los pesos activos por tier son mucho menores; conviene descargar solo los artefactos necesarios.
- Dependencia de ONNX Runtime Web para el despliegue en navegador; el rendimiento en WebGPU puede variar según el dispositivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/gnumanth/swanada
- Repositorio GitHub y SDK multi-runtime: https://github.com/hemanth/swanada
- Playground en GitHub Pages: https://hemanth.github.io/swanada/
- AI Studio del autor: https://h3manth.com/ai/swanada/
- Paper referenciado (arXiv:2611.13814): no disponible como enlace directo en la información proporcionada
- Dataset IndicVoices: https://huggingface.co/datasets/ai4bharat/IndicVoices
- Dataset Vistaar: https://huggingface.co/datasets/ai4bharat/vistaar
- Dataset Common Voice 17: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
- Dataset Sushrota Sanskrit ASR: https://huggingface.co/datasets/prathoshap/sushrota-sanskrit-asr

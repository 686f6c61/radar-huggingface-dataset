# ghostwriter-app/parakeet-ultra-gguf

## Resumen

parakeet-ultra-gguf es una conversión al formato GGUF del modelo de reconocimiento automático del habla (ASR) moondream/parakeet-ultra, publicada por el usuario ghostwriter-app para su uso con transcribe.cpp, el runtime en C++ desarrollado por handy-computer. El modelo base es un post-entrenamiento de parakeet-tdt-0.6b-v3 de NVIDIA, desarrollado por Moondream, que mantiene la misma arquitectura, tokenizer y 0,6 mil millones de parámetros en precisión completa que el original, pero mejora los tasas de error en todos los grupos de benchmarks evaluados.

Se trata de un modelo offline (no streaming) de transcripción multilingüe que cubre 25 idiomas europeos, con detección automática de idioma, puntuación, capitalización y timestamps opcionales a nivel de token. La arquitectura combina un encoder FastConformer con un decodificador transducer TDT, e incorpora una pequeña cabeza de detección de actividad de voz (VAD) que segmenta grabaciones largas en fragmentos de como máximo 30 segundos cortando en pausas.

La relevancia de esta conversión radica en que permite ejecutar un modelo ASR de calidad competitiva en hardware de consumo: la cuantización Q4_K_M ocupa 486 MB y mantiene un WER de 1,82 % en LibriSpeech test-clean, prácticamente idéntico al F32 (1,80 %). El repo incluye seis cuantizaciones (F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M) validadas contra el runtime de referencia kestrel 0.9.1 (Photon).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer (encoder) + TDT transducer (decoder) + cabeza VAD |
| Parámetros totales | 627.265.543 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (segmentos de hasta 30 s vía VAD) |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt (25) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |
| Entrada de audio | WAV mono 16 kHz |
| Salida | Transcripción con puntuación, capitalización y timestamps opcionales a nivel de token |
| Streaming | no |
| Traducción | no |
| Detección de idioma | sí |
| Librería | transcribe.cpp |
| Tamaño del repo | 6,2 GB |

## Arquitectura y entrenamiento

El modelo es un post-entrenamiento de parakeet-tdt-0.6b-v3 de NVIDIA, por lo que conserva su arquitectura exacta: un encoder FastConformer seguido de un decodificador transducer TDT (Token-and-Duration Transducer), más una cabeza adicional de detección de actividad de voz que el modelo utiliza para segmentar grabaciones largas en pausas, generando segmentos de como máximo 30 segundos. El tokenizer y el recuento de parámetros (0,6B en precisión completa) son idénticos al modelo original.

La model card no detalla la composición del dataset de post-entrenamiento ni el número de tokens utilizados, ni si se emplearon técnicas de RLHF o DPO. La información disponible solo indica que el modelo supera al original en todos los grupos de benchmarks medidos. La conversión GGUF se realizó a partir del commit upstream 73175eb (fijado el 2026-10-04) y se validó contra la referencia kestrel 0.9.1 (Photon) en el commit 08f9e6f0 de transcribe.cpp el 2026-10-05. La decodificación es transducer greedy sin modelo de lenguaje externo.

## Capacidades

- Transcripción de voz a texto offline en 25 idiomas europeos: inglés, alemán, francés, español, italiano, portugués, ruso, ucraniano, croata, esloveno, letón, lituano, estonio, finés, sueco, danés, neerlandés, polaco, checo, eslovaco, húngaro, rumano, búlgaro, griego y maltés.
- Detección automática de idioma (lang_detect: true).
- Salida con puntuación y capitalización.
- Timestamps opcionales a nivel de token (timestamps: token).
- Segmentación de audio largo mediante cabeza VAD integrada, con cortes en pausas y segmentos de hasta 30 segundos.
- Procesamiento de audio WAV mono a 16 kHz como entrada.
- No soporta streaming ni traducción entre idiomas.

## Casos de uso

- Transcripción de reuniones y notas de voz: el modelo procesa audio mono a 16 kHz y devuelve texto puntuado y capitalizado, con timestamps a nivel de token que permiten alinear la transcripción con el audio original para su revisión.
- Subtitulado de vídeo y podcasts: los timestamps por token facilitan la generación de subtítulos sincronizados; la segmentación VAD en pausas de hasta 30 segundos simplifica el troceado de grabaciones largas sin cortes abruptos.
- Atención al cliente y análisis de llamadas: la detección automática de idioma permite enrutar y transcribir conversaciones en 25 idiomas europeos sin configuración previa, y la licencia CC-BY-4.0 permite uso comercial con atribución.
- Transcripción en el dispositivo (edge computing): con la cuantización Q4_K_M (486 MB) el modelo cabe en dispositivos de gama baja y en CPU, lo que permite transcribir audio localmente sin enviar datos a la nube, relevante para aplicaciones con requisitos de privacidad.
- Investigación lingüística y corpus multilingües: el modelo cubre lenguas con pocos recursos (letón, lituano, estonio, maltés, esloveno) y permite generar transcripciones de corpus de audio en estos idiomas, aunque con tasas de error superiores que en las lenguas mayoritarias.
- Accesibilidad y dictado: integración en herramientas de dictado o lectores de pantalla que necesiten transcripción local y de baja latencia en hardware de consumo, usando las cuantizaciones Q5_K_M o Q6_K como compromiso entre tamaño y precisión.
- Pipelines de CI/CD para procesamiento de audio: la CLI de transcribe.cpp permite invocar el modelo desde scripts; el formato GGUF y la ausencia de dependencias de Python facilitan su empaquetado en contenedores y su ejecución por lotes.

## Benchmarks y rendimiento

WER en LibriSpeech test-clean (2.620 utterances, batch 8, sin timestamps, hint de idioma `en`, decodificado en CUDA, transcribe.cpp commit 021aa17d):

| Cuantización | Tamaño | WER LibriSpeech test-clean |
|---|---:|---:|
| F32 | 2,51 GB | 1,80 % |
| F16 | 1,26 GB | 1,80 % |
| Q8_0 | 740 MB | 1,80 % |
| Q6_K | 611 MB | 1,81 % |
| Q5_K_M | 550 MB | 1,81 % |
| Q4_K_M | 486 MB | 1,82 % |

WER en FLEURS por idioma (cuantización Q8_0):

| Idioma | WER |
|---|---:|
| it | 2,34 % |
| es | 3,06 % |
| pt | 4,16 % |
| en | 4,26 % |
| de | 4,58 % |
| fr | 4,66 % |
| ru | 5,63 % |
| uk | 5,71 % |
| pl | 6,16 % |
| nl | 6,70 % |
| sk | 7,83 % |
| ro | 10,12 % |
| cs | 11,04 % |
| bg | 11,04 % |
| fi | 11,14 % |
| hr | 11,30 % |
| sv | 12,83 % |
| hu | 13,09 % |
| et | 14,44 % |
| da | 15,98 % |
| mt | 17,01 % |
| lt | 17,06 % |
| lv | 18,04 % |
| sl | 18,98 % |
| el | 32,25 % |

Long-form: en 11 charlas completas de TED-LIUM 3, segmentadas con la cabeza VAD del modelo como hace kestrel, F32 obtiene 2,22 % (idéntico a kestrel) y todas las cuantizaciones se mantienen dentro de 0,05 pp.

Rendimiento (RTF, factor de tiempo real):

| Plataforma | Backend | RTF |
|---|---|---:|
| M4 Max | CPU | 35,03 |
| M4 Max | Metal | 189,12 |
| Ryzen 4750U | CPU | 13,29 |
| Ryzen 4750U | Vulkan | 23,00 |

Nota: la model card de Moondream reporta 1,41 % en el mismo split de LibriSpeech con el normalizador del Open ASR Leaderboard; la diferencia con el 1,80 % se debe al normalizador empleado.

## Requisitos de hardware

- VRAM estimada: desde ~0,5 GB (Q4_K_M) hasta ~2,5 GB (F32) para los pesos; el consumo real depende del backend y del búfer de audio.
- GPU recomendadas: cualquier GPU con soporte Metal (Apple Silicon) o Vulkan; el modelo es lo bastante pequeño para ejecutarse en GPUs de consumo como la RTX 4090 sin problema de memoria.
- Cabe en GPU de consumo: sí, todas las cuantizaciones caben en GPUs con 2 GB o más de VRAM; Q4_K_M y Q5_K_M caben incluso en iGPU y en CPU.
- Despliegue: transcribe.cpp (CLI `transcribe-cli`), compilado desde fuente con CMake. No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, dado que es un modelo ASR y no un LLM.
- Latencia y throughput: RTF de 189,12 en Metal (M4 Max), 35,03 en CPU (M4 Max), 23,00 en Vulkan (Ryzen 4750U) y 13,29 en CPU (Ryzen 4750U); valores superiores a 1 indican procesamiento más rápido que tiempo real.
- Conversión de audio previa necesaria: `ffmpeg -i input.mp3 -ar 16000 -ac 1 output.wav`.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Streaming | Traducción | Licencia | Formato |
|---|---|---:|---|---|---|---|
| parakeet-ultra (este, GGUF) | 0,6B | 25 europeos | no | no | CC-BY-4.0 | GGUF |
| parakeet-tdt-0.6b-v3 (NVIDIA, base) | 0,6B | 25 europeos | no | no | no disponible en la información | no disponible |
| Whisper large-v3 (OpenAI) | 1,55B | ~99 | no | sí | MIT | safetensors, GGUF, etc. |

El modelo base parakeet-tdt-0.6b-v3 comparte arquitectura, tokenizer y tamaño con parakeet-ultra, pero este último reporta menores tasas de error en inglés y en todos los idiomas FLEURS medidos. Frente a Whisper large-v3, parakeet-ultra tiene menos de la mitad de parámetros, no traduce y cubre menos idiomas, pero su licencia CC-BY-4.0 permite uso comercial con atribución y su tamaño reducido facilita el despliegue en hardware de consumo. No se dispone de datos de benchmarks comparativos directos entre ambos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de streaming: requiere el audio completo (o segmentado por VAD) antes de transcribir.
- No traduce: solo transcribe en el idioma hablado.
- Diferencias de WER muy acusadas entre idiomas: griego (32,25 %), esloveno (18,98 %), letón (18,04 %) y lituano (17,06 %) presentan tasas de error muy superiores a las lenguas mayoritarias; no es adecuado para producción en esos idiomas sin revisión humana.
- Solo acepta WAV mono a 16 kHz; es necesario convertir el audio previamente con ffmpeg u otra herramienta.
- Riesgo de alucinación y errores en audio con ruido, acentos marcados o solapamiento de hablantes; no se documentan evaluaciones en estas condiciones.
- Sesgos: no se documentan sesgos específicos en la información disponible; al ser un modelo entrenado sobre corpus multilingües, pueden aparecer sesgos de dominio y de variedad dialectal.
- Licencia CC-BY-4.0: permite uso comercial con atribución; es necesario conservar el aviso de licencia y el NOTICE del repositorio.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que limita la validación por parte de la comunidad.
- La validación se realizó contra kestrel 0.9.1 y transcribe.cpp commit 08f9e6f0; cambios posteriores en el runtime pueden alterar los resultados.
- El modelo base está fijado al commit 73175eb (2026-10-04); actualizaciones upstream no están reflejadas en esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ghostwriter-app/parakeet-ultra-gguf
- Modelo base: https://huggingface.co/moondream/parakeet-ultra
- Commit upstream del modelo base: https://huggingface.co/moondream/parakeet-ultra/commit/73175eb
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Runtime transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/08f9e6f0
- Página del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-ultra.md
- Licencia: https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/main/LICENSE
- NOTICE: https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/main/NOTICE
- Descarga Q8_0: https://huggingface.co/handy-computer/parakeet-ultra-gguf/resolve/main/parakeet-ultra-Q8_0.gguf
- Descarga Q4_K_M: https://huggingface.co/handy-computer/parakeet-ultra-gguf/resolve/main/parakeet-ultra-Q4_K_M.gguf

# gtmpsky/parakeet-ultra-gguf

## Resumen

Parakeet Ultra es un modelo de reconocimiento automático del habla (ASR) multilingüe desarrollado por Moondream, fruto de un post-entrenamiento sobre NVIDIA parakeet-tdt-0.6b-v3. Mantiene la misma arquitectura, tokenizador y tamaño (0,6B parámetros en precisión completa), pero mejora las tasas de error de palabra (WER) en inglés y en todos los idiomas evaluados en FLEURS. La entrada es audio WAV mono a 16 kHz y la salida es una transcripción con puntuación, mayúsculas y timestamps opcionales a nivel de token.

La versión publicada en este repositorio, `gtmpsky/parakeet-ultra-gguf`, es una conversión a GGUF del modelo base `moondream/parakeet-ultra` para su uso con transcribe.cpp, portada desde el commit `73175eb` del upstream (fijado el 4 de octubre de 2026) y validada frente a la referencia kestrel 0.9.1 (motor de Photon) en el commit `08f9e6f0`. El conjunto de pesos totales asciende a 627.265.543 parámetros y el repositorio ocupa aproximadamente 0,7 GB.

Su relevancia radica en que cubre 25 idiomas europeos con errores significativamente más bajos que v3 en los idiomas principales (por ejemplo, WER de 3,06 % en español y 2,34 % en italiano en FLEURS a 8 bits), incluye una cabeza de detección de actividad vocal que segmenta grabaciones largas en fragmentos de hasta 30 segundos, y está disponible en cuantizaciones desde F32 hasta Q4_K_M con degradación mínima en calidad.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | FastConformer encoder + decodificador transducer TDT + cabeza de actividad vocal (VAD) |
| Parámetros totales | 627.265.543 (0,6B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible; segmentación automática en fragmentos de hasta 30 s |
| Tipos de cuantización | F32, F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | 25 idiomas europeos: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un sistema ASR end-to-end de tipo transducer: un encoder FastConformer que transforma el audio de entrada y un decodificador TDT (Token-and-Duration Transducer) que emite tokens junto con la duración de cada paso. Incluye además una pequeña cabeza de voice-activity detection que el motor utiliza para cortar grabaciones largas en pausas y producir segmentos de como máximo 30 segundos. La inferencia usa decodificación greedy del transducer sin modelo de lenguaje externo.

Parakeet Ultra es un post-entrenamiento de NVIDIA parakeet-tdt-0.6b-v3: comparte arquitectura, tokenizador y número de parámetros, pero se ha afinado para reducir errores en inglés y en todos los idiomas FLEURS medidos. El repositorio GGUF de `gtmpsky` no aporta detalles sobre la composición exacta del dataset de post-entrenamiento, el número de tokens empleados ni si se usaron técnicas de RLHF o DPO; esta información no está disponible.

## Capacidades

- Reconocimiento de voz offline multilingüe en 25 idiomas europeos.
- Transcripción con puntuación y mayúsculas automáticas.
- Detección de actividad vocal integrada para segmentar audio largo en pausas (fragmentos de hasta 30 s).
- Timestamps opcionales a nivel de token.
- Detección automática de idioma (lang_detect: true).
- Entrada de audio WAV mono a 16 kHz.
- Compatibilidad directa con transcribe.cpp mediante ficheros GGUF.
- El modelo no soporta streaming (streaming: false).
- El modelo no traduce (translate: false).

## Casos de uso

- Transcripción de videollamadas y reuniones: el modelo puede procesar grabaciones completas en los 25 idiomas europeos y produce transcripciones con puntuación y timestamps de token, lo que permite integrar subtítulos sincronizados en actas o buscadores de reuniones.
- Generación de subtítulos para vídeo: la combinación de puntuación, mayúsculas y timestamps a nivel de token encaja con pipelines de subtitulado automático para contenido en inglés, alemán, francés, español o italiano, donde el WER en FLEURS es inferior al 5 %.
- Atención al cliente con grabaciones de llamadas: la detección de idioma y el procesamiento multilingüe permiten enrutar y transcribir llamadas de distintos países europeos sin configurar idioma manualmente.
- Actas de seminarios y conferencias largas: la cabeza VAD integrada permite segmentar charlas TED-LIUM 3 completas sin un pipeline de VAD externo, con un WER de 2,22 % en F32 sobre el conjunto de validación del repositorio.
- Archivado y búsqueda de contenidos de audio: la salida tokenizada con timestamps facilita el indexado temporal y la búsqueda posterior en bibliotecas de audio o podcasts en varios idiomas.
- Despliegue en dispositivo o portátil sin GPU: las versiones Q4_K_M (486 MB) o Q5_K_M (550 MB) mantienen un WER de 1,82 % y 1,81 % en LibriSpeech test-clean y funcionan en CPU con transcribe.cpp.
- Transcripción de datos de investigación multilingües: respecto al modelo base, parakeet-ultra mejora el WER en todos los idiomas FLEURS medidos con q8_0, lo que reduce el coste de corrección manual en corpus de investigación.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor de la conversión GGUF (`gtmpsky/parakeet-ultra-gguf`), que reproduce la información de `handy-computer/parakeet-ultra-gguf`. No hay resultados comparativos frente a otros modelos publicados en la información disponible.

### WER en LibriSpeech test-clean por cuantización

Batch size 8, `timestamps none`, hint de idioma `en`, decodificado en cuda, decodificación greedey del transducer sin LM externo.

| Cuantización | Tamaño | WER (%) |
|---|---:|---:|
| F32 | 2,51 GB | 1,80 |
| F16 | 1,26 GB | 1,80 |
| Q8_0 | 740 MB | 1,80 |
| Q6_K | 611 MB | 1,81 |
| Q5_K_M | 550 MB | 1,81 |
| Q4_K_M | 486 MB | 1,82 |

La referencia kestrel 0.9.1 (Photon) obtiene 1,80 % en este mismo manifiesto; la tarjeta oficial de Moondream reporta 1,41 % en el mismo split con el normalizador de Open ASR Leaderboard. En transcripción de formato largo sobre 11 charlas TED-LIUM 3 completas, F32 obtiene 2,22 %, idéntico a kestrel, y todas las cuantizaciones se mantienen dentro de los 0,05 puntos porcentuales.

### WER en FLEURS con Q8_0

| Idioma | WER (%) | Idioma | WER (%) |
|---|---:|---|---:|
| en | 4,26 | de | 4,58 |
| fr | 4,66 | es | 3,06 |
| it | 2,34 | pt | 4,16 |
| ru | 5,63 | uk | 5,71 |
| nl | 6,70 | pl | 6,16 |
| sk | 7,83 | ro | 10,12 |
| cs | 11,04 | fi | 11,14 |
| hr | 11,30 | sv | 12,83 |
| hu | 13,09 | et | 14,44 |
| da | 15,98 | mt | 17,01 |
| lt | 17,06 | lv | 18,04 |
| sl | 18,98 | el | 32,25 |
| bg | 11,04 | — | — |

### Velocidad (factor de tiempo real, RTF)

| Plataforma | CPU | Metal | Vulkan |
|---|---:|---:|---:|
| Apple M4 Max | 35,03 | 189,12 | no disponible |
| AMD Ryzen 7 4750U | 13,29 | no disponible | 23,00 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB con Q4_K_M, 0,55 GB con Q5_K_M, 0,61 GB con Q6_K, 0,74 GB con Q8_0, 1,26 GB con F16 y 2,51 GB con F32, más el overhead del runtime de transcribe.cpp.
- GPU recomendadas: no hay recomendaciones específicas publicadas; el modelo es lo bastante pequeño para ejecutarse en CPU o en cualquier GPU consumer con al menos 1-3 GB de memoria libre según la cuantización.
- Cabe en GPU consumer: sí, en cualquier GPU consumer reciente con 4 GB o más de VRAM, y en versiones cuantizadas (Q4_K_M a Q8_0) en sistemas con 1 GB de VRAM libre.
- Backends de despliegue: transcribe.cpp (cliente CLI `transcribe-cli`), con soporte de cómputo en CPU, Metal (Apple Silicon) y Vulkan. El repositorio no documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 35,03 en CPU y 189,12 en Metal sobre Apple M4 Max; RTF de 13,29 en CPU y 23,0 en Vulkan sobre Ryzen 7 4750U. Cuanto mayor es el RTF, más rápido que tiempo real es la inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| parakeet-ultra-gguf (este repo) | 0,6B (627 M) | 25 europeos | CC-BY-4.0 | GGUF para transcribe.cpp | Post-entrenado de parakeet-tdt-0.6b-v3 |
| parakeet-tdt-0.6b-v3 | 0,6B | 25 europeos | No disponible | Transformers / NVIDIA NeMo | WER superior a Ultra en todos los idiomas FLEURS medidos según la model card de Ultra |
| moondream/parakeet-ultra (original) | 0,6B | 25 europeos | CC-BY-4.0 | Hugging Face (transformers) | Modelo base del que procede esta conversión |

No se dispone de resultados de benchmarks comparativos frente a otros modelos ASR (Whisper, Wav2Vec, etc.) en la información proporcionada.

## Limitaciones y advertencias

- No soporta streaming: el procesamiento es por lotes completos, lo que lo hace inadecuado para reconocimiento en tiempo real continuo.
- No traduce: solo transcribe en el idioma detectado o indicado.
- El WER se degrada notablemente en idiomas poco representados del este y norte de Europa: 32,25 % en griego, 18,98 % en esloveno, 18,04 % en letón, 17,06 % en lituano, 17,01 % en maltés y 15,98 % en danés.
- Requiere audio WAV mono a 16 kHz; si la fuente no cumple el formato hay que remuestrear previamente con herramientas como ffmpeg.
- La información sobre sesgos del modelo, tasa de alucinación y composición del dataset de post-entrenamiento no está publicada en la información disponible.
- La licencia CC-BY-4.0 permite uso comercial, pero obliga a atribuir y a conservar el aviso de licencia y el NOTICE de derivación del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe un histórico de uso ni validación comunitaria independiente.
- La versión GGUF proviene de un único portador (`gtmpsky`) con port fijado a un commit concreto del upstream (`73175eb`); los cambios posteriores en el modelo base no se reflejan automáticamente.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/gtmpsky/parakeet-ultra-gguf
- Modelo base en Hugging Face: https://huggingface.co/moondream/parakeet-ultra
- Repositorio original de la conversión GGUF (referenciado en la model card): https://huggingface.co/handy-computer/parakeet-ultra-gguf
- Commit del modelo base usado como referencia: https://huggingface.co/moondream/parakeet-ultra/commit/73175eb
- Licencia en el repositorio de referencia: https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/main/LICENSE
- NOTICE de derivación: https://huggingface.co/handy-computer/parakeet-ultra-gguf/blob/main/NOTICE
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Documentación del modelo en transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/blob/main/docs/models/parakeet-ultra.md
- Commit de validación de transcribe.cpp: https://github.com/handy-computer/transcribe.cpp/tree/08f9e6f0
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3

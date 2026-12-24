# mikwiseman/openramble-voice-v5-gguf

## Resumen

OpenRamble Voice v5 es una familia de modelos de reconocimiento automático del habla (ASR) offline con 25 idiomas, desarrollada por WaiWai, LLC a partir de Moondream Parakeet Ultra, una versión post-entrenada de NVIDIA Parakeet TDT 0.6B v3. Su particularidad técnica es el acondicionamiento en el codificador por hablante objetivo (TS-FastConformer): el encoder acepta un embedding de hablante opcional de 256 valores float, calculado localmente por WeSpeaker ResNet34-LM sobre ventanas de 80 ms, de forma que el dictado se dirige a la voz del usuario incluso cuando hay personas hablando cerca.

Este repositorio de Hugging Face distribuye los pesos en formato GGUF en dos versiones: Voice v5.1 (encoder de 32 capas), que es la versión actual descargada por todas las aplicaciones de OpenRamble, y Voice v5.2 (encoder FastConformer de 42 capas, candidato `c7_soup_85_15_v51`), que solo usó la release 0.58.0 para Windows y Linux y que ya no se descarga. El modelo tiene 833.746.951 parámetros y el repositorio ocupa 3,3 GB.

La relevancia práctica radica en que ataca el escenario de ASR en entornos ruidosos y con voces de fondo, donde modelos generalistas como Whisper v3 turbo o TheStage colapsan. Según la model card, v5.2 con el perfil de hablante activado logra la puntuación estrictamente mejor fuera del intervalo de confianza pareado del 95 % en los conjuntos de talk-over, pausas y testigos (bystandards) en inglés y ruso. La licencia es CC BY-SA 4.0 y la ejecución offline se realiza con el motor propio de OpenRamble (`ore`) en C y Metal.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer (TS-FastConformer) con acondicionamiento de hablante objetivo en el codificador; base Parakeet TDT |
| Parametros totales | 833.746.951 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo ASR; ventana por tramos de 80 ms, duración máxima no publicada) |
| Tipos de cuantizacion | Q8_0, Q4_plus_heads, Q4_plus_top8 (top 8 capas y heads en Q8_0) |
| Idiomas soportados | 25: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | GGUF (safetensors no disponible) |

## Arquitectura y entrenamiento

El modelo es un encoder FastConformer de 32 capas (v5.1) o 42 capas (v5.2) con cabeza TDT heredada de Parakeet TDT 0.6B v3, derivada a su vez de una versión post-entrenada de Moondream Parakeet Ultra. La innovación principal es la condicionalidad por hablante dentro del cochlear encoder: en lugar de un procesado externo de separación de fuentes, se inyecta un embedding de hablante de 256 valores float, calculado localmente por WeSpeaker ResNet34-LM (`weight.bin`, licencia CC BY 4.0) sobre características de 80 ms. Esto permite que el modelo atienda a la voz objetivo cuando hay solapamiento de hablantes o ruido ambiental de fondo.

No hay datos publicados sobre volumen de tokens de audio, composición del dataset ni si se aplicó RLHF o DPO. La model card indica únicamente que ninguno de los clips sellados de evaluación apareció en entrenamiento ni en selección de checkpoint, y que el modelo se evaluó con `jiwer==4.0.0` y 2.000 remuestreos bootstrap pareados agrupados por hablante o grabación.

## Capacidades

- Reconocimiento automático del habla offline en 25 idiomas europeos (incluido español, inglés, ruso, alemán, francés, italiano y portugués).
- Acondicionamiento por hablante objetivo (target-speaker ASR): sigue la voz del usuario aunque haya otras personas hablando en paralelo.
- Modo de perfil (`Profile ON` / `Profile OFF`): el embedding de hablante es opcional y activa/desactiva el filtrado por voz.
- Decodificación TDT (token-and-duration transducer) con beam search (beam width 4, token reward 0.0 en las pruebas publicadas).
- Ejecución en CPU x86_64 con 4 o 6 hilos y en plataformas con soporte de Metal (macOS, iOS).
- Soporte para plataformas de escritorio (Windows, Linux, macOS) y móvil (iOS, Android) mediante cuantizaciones específicas.
- No disponible: generación de texto libre, razonamiento, tool calling, capacidades multimodales (visión/audio aparte del ASR) ni agentes.

## Casos de uso

- Dictado en entornos abiertos: en una oficina o espacio compartido, el embedding de hablante inyectado permite que el dictado siga solo la voz del usuario apartando a los interlocutores. Los benchmarks de talk-over (WER 11,50 % en inglés frente a 71,76 % de Cohere-2) respaldan este uso.
- Transcripción de reuniones con múltiples hablantes y solapamiento: en grabaciones donde varias personas hablan a la vez, el modelo mantiene el perfil de hablante seleccionado y reduce el error frente a Whisper v3 turbo y TheStage en los conjuntos `CR-TalkOver` y `CR-Cafe`.
- Transcripción de audio de campo o contenido grabado con ruido: en grabaciones en cafetería, calle o viaje, el perfil de hablante reduce drásticamente la fuga de voces de fondo (por ejemplo, `CR-Bystander-EN` mide 24,24 wpm con `Profile ON` frente a 153,81 con `Profile OFF`).
- Subtitulado y transcripción offline en escritorio: la cuantización `Q8_0` (894 MB para v5.1) se puede distribuir en aplicaciones de escritorio sin depender de la nube, y el motor `ore` funciona en C y Metal.
- Dictado móvil en iOS y Android: la cuantización `Q4_plus_heads` (489 MB) está pensada para distribuirse en aplicaciones móviles con memoria limitada.
- Transcripción multilingüe en 25 idiomas europeos: cobertura amplia (eslavas, bálticas, nórdicas, lenguas romances y germánicas) sin cambiar de modelo; útil para herramientas de transcripción en Europa.
- Procesado en lotes offline en servidores CPU: con `v5.2 Q8_0` se alcanza un RTF de 0,0935 en 6 hilos x86_64, lo que permite transcribir por encima de 10 veces la duración del audio en tiempo real sin GPU.
- Evaluación comparativa de ASR robusto a ruido: conjunto sellado de benchmarks (`crowded-rooms-2026-12`, 12.491 clips abiertos + 2.000 clips ESC-50) para validar sistemas de reconocimiento en condiciones de solapamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card para v5.2, sobre conjuntos sellados `crowded-rooms-2026-12` (16 kHz WAV, `jiwer==4.0.0`, 2.000 remuestreos bootstrap). Las celdas en negrita corresponden a los conjuntos donde `v5.2 Q8_0 Profile ON` supera estrictamente a todos los modelos abiertos comparados (fuera del IC del 95 % pareado).

| Suite (clips, metrica) | v5.2 Q8 OFF | v5.2 Q8 ON | v5.1 Q8 ON | Cohere-2 | TheStage | Whisper-v3-turbo | GigaAM-v4 | v4 Q8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| CR-TalkOver-EN (500, WER %) | 72,38 | **11,50** | 13,42 | 71,76 | 54,08 | 53,69 | N/A | 82,37 |
| CR-TalkOver-RU (500, WER %) | 78,01 | **22,46** | 29,82 | 117,15 | 71,75 | 72,98 | 73,32 | 83,52 |
| CR-Ramble-Pause-EN (500, WER %) | 8,87 | **5,67** | 5,91 | 17,84 | 24,16 | 17,71 | N/A | 25,42 |
| CR-Ramble-Pause-RU (500, WER %) | 25,25 | **15,16** | 20,12 | 114,33 | 30,67 | 37,54 | 21,52 | 39,09 |
| CR-Bystander-EN (500, wpm) | 153,81 | **24,24** | 22,58 | 154,11 | 153,95 | 154,41 | N/A | 153,62 |
| CR-Bystander-RU (500, wpm) | 86,31 | **19,38** | 12,16 | 97,25 | 87,09 | 97,63 | 85,61 | 85,02 |
| CR-Pause-EN (500, wpm) | 77,24 | 28,47 | 3,37 | 164,11 | 179,63 | 186,16 | N/A | 4,45 |
| CR-Pause-RU (500, wpm) | 71,39 | 12,30 | 3,13 | 129,02 | 96,74 | 103,33 | 51,55 | 3,80 |
| CR-Cafe-EN (500, WER %) | 11,71 | 11,45 | 11,81 | 7,64 | 12,83 | 36,37 | N/A | 14,10 |
| CR-Cafe-RU (500, WER %) | 24,57 | 23,92 | 29,05 | 147,74 | 20,74 | 40,25 | 18,04 | 2,... (truncado) |

Nota: la model card está truncada en la última fila (`CR-Cafe-RU` para v4 Q8), por lo que el valor exacto no está disponible. El WER de `CR-Cafe` muestra que en entornos de café, Cohere-2 y TheStage pueden ser superiores en inglés y ruso.

Rendimiento medido de v5.2 (beam width 4, token reward 0.0): RTF estable de `0,1249` (4 hilos) y `0,0935` (6 hilos) para `Q8_0`; y `0,1069` (4 hilos) y `0,0837` (6 hilos) para `Q4_plus_top8` en CPU x86_64.

## Requisitos de hardware

- Tamaño de pesos: 894 MB (`v5.1 Q8_0`), 489 MB (`v5.1 Q4_plus_heads`), 1.166 MB (`v5.2 Q8_0`), 736 MB (`v5.2 Q4_plus_top8`).
- VRAM/RAM estimada para inferencia: no disponible como cifra exacta publicada; por tamaño de fichero, aproximadamente 1-2 GB en RAM/VRAM es suficiente para Q8_0 y alrededor de 0,5-1 GB para las cuantizaciones Q4.
- GPU recomendadas: no se publican requisitos de GPU. El motor `ore` está preparado para CPU x86_64 (4-6 hilos) y Metal (macOS/iOS).
- Compatibilidad con GPU de consumo: sí, cualquier GPU con al menos 2 GB de VRAM o incluso en CPU; las cuantizaciones Q4 son aptas para móvil (iOS/Android).
- Opciones de despliegue: motor propio de OpenRamble (`ore`) en C y Metal desde el repositorio `mikwiseman/openramble`; no consta soporte oficial en vLLM, llama.cpp, Ollama o TGI (el modelo usa tensores de acondicionamiento de hablante que los runtimes genéricos de Parakeet GGUF no procesan).
- Latencia/throughput: RTF 0,0935-0,1249 en x86_64 según cuantización e hilos; es decir, procesa entre ~8x y ~10,7x la duración del audio en tiempo real en CPU.
- Nota: para entornos que requieran GGUF de Parakeet estándar sin tensores de acondicionamiento de hablante, el autor recomienda `mikwiseman/openramble-voice-v4-gguf`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Rendimiento en solapamiento (TalkOver-EN WER %) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| OpenRamble Voice v5.2 (Q8, Profile ON) | 833 M | ASR offline | 25 | 11,50 | CC BY-SA 4.0 | Hugging Face + GitHub Releases |
| OpenRamble Voice v5.1 (Q8, Profile ON) | 833 M | ASR offline | 25 | 13,42 | CC BY-SA 4.0 | Hugging Face (versión actual) |
| Whisper v3 turbo | ~809 M (arquitectura Whisper) | 30 s ventana fija | ~99 (según release) | 53,69 | MIT (según publicación) | Abierto |
| TheStage | No disponible | ASR offline | No disponible | 54,08 | No disponible | Abierto |
| Cohere-2 | No disponible | ASR offline | No disponible | 71,76 | No disponible | Abierto |
| NVIDIA Parakeet TDT 0.6B v3 | ~600 M | ASR offline | No disponible aquí | No disponible | CC BY 4.0 (según la fuente) | Hugging Face |
| GigaAM-v4 | No disponible | ASR offline | Ruso | N/A en inglés (73,32 en ruso) | No disponible | Abierto |

Interpretación: OpenRamble Voice v5.2 domina en condiciones de solapamiento y hablante de fondo con el perfil activado, con una diferencia de 40-60 puntos de WER frente a Whisper v3 turbo en los conjuntos de talk-over. Sin embargo, en el conjunto `CR-Cafe` (ruido ambiental sin hablante objetivo) modelos como Cohere-2 y TheStage superan al modelo en inglés y ruso. Los parámetros de modelo base NVIDIA Parakeet TDT 0.6B v3 se facilitan como referencia del linaje.

## Limitaciones y advertencias

- Sesgos o comportamiento: no hay datos sobre sesgos demográficos o de acento publicados; los resultados se limitan a los conjuntos sellados del autor y no consta validación externa.
- Riesgo de alucinación: siendo un modelo ASR, no genera texto libre, pero puede producir transcripciones incorrectas en condiciones de solapamiento severo (por ejemplo, WER 22,46 % en talk-over en ruso pese al `Profile ON`).
- Condiciones adversas: en ruido de fondo sin hablante objetivo (`CR-Cafe`), el modelo no supera a Cohere-2 ni a TheStage, por lo que no es la opción óptima en esos escenarios.
- Licencia: CC BY-SA 4.0, con cláusula ShareAlike (derivadas deben compartirse bajo la misma licencia) y obligación de atribución. Para uso comercial hay que cumplir ambas condiciones.
- Acondicionamiento de hablante: requiere el fichero WeSpeaker ResNet34-LM (`weight.bin`, CC BY 4.0) para el modo `Profile ON`. Herramientas que esperan GGUF de Parakeet sin tensores de hablante (vLLM, llama.cpp, etc.) no funcionarán con este repositorio y deben usar `openramble-voice-v4-gguf`.
- Cohorte de versiones: v5.2 está descatalogada (solo la app 0.58.0 la usó); la versión recomendada para nuevas integraciones es v5.1 (32 capas). La migración entre v5.1 y v5.2 no es trivial por el número de capas del encoder.
- Idiomas: cobertura de 25 idiomas europeos, pero la validación pública se centra únicamente en inglés y ruso; no hay benchmarks publicados para español, francés, alemán u otros idiomas, por lo que las cifras de WER en esos idiomas no están verificadas.
- Dependencia del motor: la inferencia solo está soportada por el motor `ore` de OpenRamble; no hay integración documentada con motores estándar de ASR.
- Model card truncada: el último valor de `CR-Cafe-RU` para v4 Q8 no está visible; no se puede completar la matriz de comparación.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v5-gguf
- Repositorio GitHub de OpenRamble (motor `ore`): https://github.com/mikwiseman/openramble
- Motor en C y Metal: https://github.com/mikwiseman/openramble/tree/main/engine
- Releases con espejo de v5.2 (tag `models-36073af6`): https://github.com/mikwiseman/openramble
- Versión v4 sin acondicionamiento de hablante: https://huggingface.co/mikwiseman/openramble-voice-v4-gguf
- Modelo base Moondream Parakeet Ultra: https://huggingface.co/moondream/parakeet-ultra
- Modelo base NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- WeSpeaker ResNet34-LM (embedding de hablante, CC BY 4.0): no disponible como URL en la información proporcionada
- Papers/biblioteca `jiwer` (métrica WER): https://github.com/jitsi/jiwer

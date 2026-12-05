# mikwiseman/openramble-voice-v3

## Resumen

OpenRamble Voice v3 es un modelo de reconocimiento automático del habla (ASR) de 0,6 mil millones de parámetros desarrollado por mikwiseman, pensado para dictado local y transcripción en entornos reales con ruido. Se trata de un ajuste fino de moondream/parakeet-ultra, que a su vez deriva de nvidia/parakeet-tdt-0.6b-v3, y emplea la arquitectura Parakeet TDT (Token-and-Duration Transducer) con una cabeza de detección de actividad de voz integrada para segmentar audio largo.

El modelo resuelve un problema concreto: los fallos típicos del dictado en cafeterías, oficinas y grabaciones bilingües largas, donde el habla de fondo se cuela en el texto, el silencio con ruido genera palabras inventadas y los cambios de idioma degradan la transcripción. Soporta detección automática de idioma en 25 lenguas europeas y se distribuye bajo licencia CC-BY-4.0, con pesos en safetensors y versiones GGUF cuantizadas para despliegue local.

Es relevante porque demuestra que un ajuste fino dirigido sobre un modelo ASR de 0,6B puede reducir drásticamente las alucinaciones en silencio y el sangrado de hablantes de fondo, manteniendo una precisión competitiva en audio limpio. Todo el entrenamiento se realizó en una única GPU H100 en menos de 12 horas, lo que lo convierte en un caso práctico de especialización eficiente para aplicaciones de dictado en escritorio y móvil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Parakeet TDT (Token-and-Duration Transducer) con encoder, decoder y joint network; cabeza de actividad de voz integrada |
| Parametros totales | 627.270.663 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR por segmentos; soporta audio largo mediante segmentación por VAD) |
| Tipos de cuantizacion | GGUF Q4_K_M disponible en el repo mikwiseman/openramble-voice-v3-gguf; pesos originales en float32 |
| Idiomas soportados | 25: en, de, fr, es, it, pt, ru, uk, hr, sl, lv, lt, et, fi, sv, da, nl, pl, cs, sk, hu, ro, bg, el, mt |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors (float32, 729 tensores) y GGUF |

## Arquitectura y entrenamiento

El modelo es un transducer TDT de Parakeet con encoder, decoder y joint network, más una cabeza de actividad de voz que permite segmentar audio largo de forma automática. Los 729 tensores del checkpoint final, incluidas las estadísticas de BatchNorm y la cabeza VAD congelada, se conservan en `model.safetensors` en float32.

El entrenamiento se realizó en dos etapas desacopladas sobre una única GPU NVIDIA H100, con un total de 11,92 horas. La etapa A5 buscó precisión multilingüe limpia: 18.000 pasos con un 52% de ruso, 34% de inglés y 14% repartido entre las otras 23 lenguas, usando 1.223,3 horas de audio limpio (754,6 horas de ruso verificado con YODAS-RU, Russian LibriSpeech, SOVA RuDevices y FLEURS-RU; 264,6 horas de inglés; y datos FLEURS del resto). Se promediaron los cuatro últimos checkpoints y se mezcló un 75% de pesos entrenados con un 25% del Parakeet Ultra base. La etapa B5 aplicó destilación solo sobre el encoder, con decoder y joint network congelados, durante 12.000 pasos frente al profesor limpio de la etapa A5, con entradas corrompidas mediante respuestas al impulso de sala, de 1 a 8 hablantes de fondo entre 0 y 20 dB SNR, ruido MUSAN, cambios de nivel, habla de fondo antes y después del hablante principal y un 5,2% de clips de silencio reverberante multitlocutor. Golos y OpenSTT se excluyeron del entrenamiento y se reservaron como conjuntos de test no vistos.

## Capacidades

- Reconocimiento automático del habla multilingüe con detección automática de idioma entre 25 lenguas europeas.
- Transcripción de audio largo mediante segmentación con la cabeza de actividad de voz integrada.
- Supresión de hablantes de fondo durante las pausas, sin que se filtren al texto.
- Resistencia a alucinaciones en silencio y en ruido no verbal (perros, lluvia, aspiradoras, teclados).
- Manejo de grabaciones bilingües con cambios frecuentes de idioma (por ejemplo, ruso e inglés alternados).
- Dictado de uso diario orientado a minimizar ediciones posteriores del texto.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá del propio ASR.

## Casos de uso

- Dictado en escritorio y móvil: la app OpenRamble (Mac, iPhone, Windows, Linux) usa el modelo para transcribir voz a texto en local, con la ventaja de que las versiones GGUF Q4_K_M caben en equipos de consumo y no requieren red.
- Transcripción de reuniones y entrevistas en oficinas ruidosas: la destilación con hablantes de fondo a distintos SNR reduce el sangrado de conversaciones ajenas al texto, algo crítico cuando hay pausas con murmullos alrededor.
- Subtitulado y documentación de grabaciones largas: la cabeza VAD segmenta audio de una hora o más, y el modelo mantiene coherencia en archivos que alternan ruso e inglés (WER del 5,93% en el test de una hora alternando ambos idiomas).
- Notas de voz en dispositivos sin conectividad: al distribuirse en GGUF y ejecutarse con transcribe.cpp u Ollama, encaja en flujos de privacidad donde el audio no puede salir del equipo.
- Atención al cliente y centros de contacto con grabaciones multilingües: permite transcribir llamadas en varias lenguas europeas con detección automática, aunque conviene validar el rendimiento en cada idioma distinto del ruso y el inglés.
- Investigación en ASR multilingüe: sirve como punto de partida para estudiar destilación de encoder en condiciones de ruido, dado que el autor publica scripts y logs de evaluación en su repositorio.
- Accesibilidad: dictado por voz para usuarios con movilidad reducida en 25 lenguas, con la ventaja de funcionar sin conexión y sin enviar audio a servicios externos.

## Benchmarks y rendimiento

Los resultados proceden de la suite local de 42 pruebas del autor en Mac, ejecutando el GGUF Q4_K_M exportado desde estos pesos con el motor `ore` y sin acceso a red. Menos es mejor salvo en la tasa de dictado sin ediciones.

| Benchmark | Parakeet Ultra (base) | OpenRamble Voice v3 | FluidVoice Pro | Whisper Large-v3 Turbo | Apple Speech |
|---|---:|---:|---:|---:|---:|
| Pausas tras habla, -15 dB, tomas malas EN | 78,0% | 3,0% | 9,0% | 14,0% | 76,0% |
| Pausas tras habla, -15 dB, tomas malas RU | 93,0% | 4,0% | 9,0% | 25,0% | n/a |
| Pausas tras habla, -10 dB, tomas malas EN | 68,0% | 4,0% | 12,0% | 22,0% | 90,0% |
| Pausas tras habla, -10 dB, tomas malas RU | 91,0% | 5,0% | 13,0% | 36,0% | n/a |
| Pausas antes de habla, -15 dB, tomas malas EN | 69,0% | 2,0% | 10,0% | 6,0% | 93,0% |
| Pausas antes de habla, -15 dB, tomas malas RU | 89,0% | 4,0% | 7,0% | 12,0% | n/a |
| Silencio con 4 hablantes, EN (palabras/min) | 53,5 | 1,0 | 30,5 | 33,6 | 22,6 |
| Silencio con 4 hablantes, RU (palabras/min) | 67,8 | 2,5 | 48,9 | 27,9 | n/a |
| No habla grabada, 2.000 clips (palabras/min) | 1,7 | 0,0 | n/a | n/a | n/a |
| Google SVQ habla de fondo, WER EN | 14,39% | 11,72% | 10,93% | n/a | 27,91% |
| Google SVQ habla de fondo, WER RU | 20,57% | 13,88% | 16,60% | n/a | n/a |
| FLEURS limpio completo, WER EN | 4,86% | 5,30% | 4,85% | 4,95% | 8,05% |
| FLEURS limpio completo, WER RU | 4,84% | 5,13% | 4,68% | 5,07% | n/a |
| OpenSTT YouTube ruso no visto, WER | 18,77% | 18,32% | n/a | n/a | n/a |
| Archivo de 1 hora alternando RU y EN, WER | 13,20% | 5,93% | n/a | n/a | n/a |
| Dictation Bench (151 clips), tasa sin ediciones | 50,3% | 53,6% | 49,7% | n/a | n/a |
| Dictation Bench, caracteres a cambiar (AMEND CER) | 1,52% | 1,15% | 1,56% | n/a | n/a |

## Requisitos de hardware

- VRAM estimada: con 627 millones de parámetros en float32 los pesos ocupan unos 2,5 GB; en Q4_K_M el peso ronda los 0,4-0,5 GB, más overhead de activaciones y buffers de audio, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con 4 GB o más de VRAM sirve para Q4_K_M; para float32 conviene disponer de 6 GB o más. El entrenamiento se hizo en una H100, pero la inferencia no requiere hardware de datacenter.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso iGPU recientes con al menos 4 GB asignados; también puede ejecutarse en CPU.
- Opciones de despliegue: GGUF mediante transcribe.cpp y Handy, la app OpenRamble, y presumiblemente llama.cpp u Ollama por el formato GGUF; los pesos safetensors float32 quedan para pipelines propios en Python.
- Latencia y throughput: no disponibles en la información proporcionada; el autor no publica cifras de RTF ni de velocidad de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenRamble Voice v3 | 627 M | Segmentación por VAD, audio largo | 25 europeos | CC-BY-4.0 | Hugging Face (safetensors y GGUF) |
| Parakeet Ultra (base) | 0,6 B aprox. | Segmentación por VAD | multilingüe | según modelo base | Hugging Face |
| Whisper Large-v3 Turbo | ~809 M | ventana de 30 s por segmento | ~99 idiomas | MIT (según versión) | OpenAI, Hugging Face |
| FluidVoice Pro | no disponible | no disponible | no disponible | propietaria | comercial |

Frente a Parakeet Ultra, OpenRamble Voice v3 mejora de forma marcada en ruido y pausas (de 78% a 3% de tomas malas en inglés a -15 dB) a costa de una ligera pérdida en audio limpio (FLEURS EN de 4,86% a 5,30%). Frente a Whisper Large-v3 Turbo, gana en supresión de habla de fondo y alucinaciones en silencio, pero Whisper cubre muchas más lenguas y tiene un ecosistema de despliegue más amplio. FluidVoice Pro es una alternativa comercial cerrada con resultados intermedios en varios tests.

## Limitaciones y advertencias

- El propio autor reconoce un pequeño deterioro en condiciones de sala limpia como contrapartida de la destilación agresiva en ruido: FLEURS EN baja de 4,86% a 5,30% y FLEURS RU de 4,84% a 5,13% respecto al modelo base.
- La cobertura de entrenamiento está muy sesgada hacia ruso (754,6 h) e inglés (264,6 h); las otras 23 lenguas solo cuentan con datos FLEURS, por lo que su rendimiento en condiciones reales es menos fiable.
- Los benchmarks publicados son de la suite local del autor, ejecutados sobre GGUF Q4_K_M en Mac; no hay evaluación independiente ni resultados en otros formatos o motores.
- Riesgo de alucinación reducido pero no nulo: en silencio con cuatro hablantes aún produce 1,0 palabras/min en inglés y 2,5 en ruso.
- Licencia CC-BY-4.0: permite uso comercial con atribución, pero conviene revisar las condiciones del modelo base (moondream/parakeet-ultra y nvidia/parakeet-tdt-0.6b-v3) por si imponen restricciones adicionales.
- No se documentan sesgos demográficos ni de acento; al ser un ajuste sobre Parakeet, hereda los sesgos del corpus original, que no se detalla.
- No hay soporte documentado de puntuación, diarización ni marcas de tiempo; para esas funciones habría que combinar con otros componentes.
- El repositorio tiene muy poca tracción (26 descargas, 0 likes) y fue creado en diciembre de 2026, por lo que la comunidad y el soporte son limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mikwiseman/openramble-voice-v3
- Pesos GGUF: https://huggingface.co/mikwiseman/openramble-voice-v3-gguf
- Modelo base intermedio: https://huggingface.co/moondream/parakeet-ultra
- Modelo base original: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Código, scripts de entrenamiento y logs: https://github.com/mikwiseman/openramble
- Artículo técnico: https://waiwai.is/ramble/voice-v3
- App OpenRamble: https://waiwai.is/ramble
- Handy: https://github.com/cjpais/Handy
- transcribe.cpp: https://github.com/handy-computer/transcribe.cpp

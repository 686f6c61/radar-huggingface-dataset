# Daniel178452/parakeet-tdt-0.6b-v3-gguf

## Resumen

Parakeet TDT 0.6B v3 en formato GGUF es una conversión del modelo de reconocimiento automático de voz (ASR) `nvidia/parakeet-tdt-0.6b-v3` de NVIDIA, empaquetado para el motor de inferencia [transcribe.cpp](https://github.com/handy-computer/transcribe.cpp). El modelo original emplea una arquitectura FastConformer con decodificador TDT (Token-and-Duration Transducer) y 627 millones de parámetros, y está diseñado para transcripción multilingüe en 25 idiomas europeos con detección automática de idioma, puntuación y mayúsculas.

Esta publicación concreta, alojada por Daniel178452, es una copia fiel del repositorio `handy-computer/parakeet-tdt-0.6b-v3-gguf` (revisión `85ac09e`, mismo SHA-256) cuyo propósito es servir como espejo de descarga para la aplicación de dictado por voz `surr` en KDE Plasma. No introduce ninguna modificación sobre los pesos ni sobre la tokenización: solo redistribuye el archivo GGUF Q8_0 ya convertido.

Su relevancia práctica radica en que permite ejecutar ASR de calidad sobre CPU sin conexión a internet, con un único archivo de 740 MB y un rendimiento medido de 7,5 veces el tiempo real en un Ryzen 7 4750U. Para desarrolladores que necesitan transcripción local, privada y ligera en escritorio o en servidores sin GPU, es una opción directa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador TDT (Token-and-Duration Transducer) |
| Parametros totales | 627.052.166 (0,6 B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (único archivo publicado en este repo) |
| Idiomas soportados | 25 idiomas europeos: bg, hr, cs, da, nl, en, et, fi, fr, de, el, hu, it, lv, lt, mt, pl, pt, ro, ru, sk, sl, es, sv, uk |
| Licencia | CC-BY 4.0 |
| Formato de pesos | GGUF (para transcribe.cpp; el original de NVIDIA usa formato NeMo) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/parakeet-tdt-0.6b-v3`, un sistema ASR end-to-end basado en FastConformer (una variante de Conformer con atención por chunks que reduce el coste computacional en secuencias largas) combinado con un decodificador TDT. El decodificador TDT predice conjuntamente tokens y duraciones, lo que permite emitir varios tokens por paso y saltar fotogramas redundantes, acelerando la inferencia frente a transductores clásicos.

Los detalles concretos del entrenamiento del modelo original (número de horas de audio, composición del corpus, uso de aumentación de datos o ajuste fino supervisado) no están recogidos en la información disponible. Esta publicación es exclusivamente una conversión de formato y una redistribución: no se ha realizado ningún entrenamiento, destilación ni cuantización adicional más allá del Q8_0 ya existente en el repositorio de origen `handy-computer`.

## Capacidades

- Transcripción de voz a texto (speech-to-text) end-to-end.
- Detección automática del idioma entre los 25 idiomas europeos soportados.
- Generación de puntuación y mayúsculas en la salida.
- Funcionamiento completamente offline, sin envío de audio a servidores externos.
- Inferencia en CPU sin necesidad de GPU (aunque admite aceleración Vulkan).
- Procesamiento de archivos de audio y vídeo (vía extracción de audio a WAV 16 kHz mono).
- Salida en formatos de subtítulos (por ejemplo, SRT) a través de la CLI de `surr`.
- Integración como motor de dictado en tiempo real en el escritorio (KDE Plasma mediante `surr`).

## Casos de uso

- Dictado por voz en el escritorio: la aplicación `surr` captura el audio del micrófono, lo transcribe con este modelo y pega el texto en la posición del cursor, todo localmente. Adecuado por su baja latencia y porque el audio nunca abandona el equipo.
- Generación de subtítulos para vídeo: la CLI permite convertir un archivo de audio o vídeo en un `.srt` con `surr --transcribe entrada.mp4 --provider local --model parakeet-tdt-0.6b-v3-q8_0 --output salida.srt`, útil para creadores de contenido que trabajan con material en varios idiomas europeos.
- Transcripción de reuniones y notas de voz: con 25 idiomas y detección automática, un mismo pipeline puede procesar grabaciones de equipos distribuidos sin configurar el idioma manualmente.
- Subtitulado y accesibilidad en aplicaciones de escritorio: al ejecutarse en CPU sin GPU, puede integrarse en entornos de escritorio modestos o en estaciones de trabajo sin acelerador dedicado.
- Procesamiento por lotes en servidores sin GPU: un único binario de transcribe.cpp más el archivo GGUF de 740 MB permite montar un servicio de transcripción en un contenedor ligero, sin dependencias de CUDA.
- Investigación en ASR multilingüe: sirve como línea base reproducible y ligera para comparar WER en los 25 idiomas europeos sin necesidad de infraestructura de GPU.
- Privacidad y cumplimiento: sectores con requisitos de residencia de datos (sanidad, legal, administración pública) pueden transcribir audio sensible sin transferirlo a la nube.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los medidos por el proyecto `surr`:

| Metrica | Valor | Condiciones |
|---|---|---|
| WER en portugués de Brasil | 13,64 % | Media de tres conjuntos (FLEURS con 919 frases leídas, MuPe y CO…), RTX 3060, 30/11/2026 |
| Velocidad en CPU | 7,5× tiempo real | Ryzen 7 4750U, medición de handy-computer |
| Tamano del archivo Q8_0 | 740 MB (705 MiB) | — |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) para este modelo, ya que se trata de un modelo ASR y no de un modelo de lenguaje. Tampoco se detallan los WER por idioma más allá del portugués de Brasil.

## Requisitos de hardware

- VRAM estimada: no requiere GPU; en caso de usar aceleración Vulkan, el archivo Q8_0 de 740 MB cabe holgadamente en cualquier GPU con 2 GB o más.
- GPU recomendadas: cualquier GPU compatible con Vulkan (por ejemplo, GTX 1060, RTX 3060, RTX 4090); la medición de referencia se hizo en una RTX 3060.
- CPU: funciona en procesadores de consumo; el rendimiento medido es de 7,5× tiempo real en un Ryzen 7 4750U (8 núcleos, 15 W).
- Cabe en cualquier GPU de consumo y en equipos sin GPU dedicada.
- Opciones de despliegue: transcribe.cpp (CLI `transcribe-cli`), aplicación `surr` (paquete `.deb` para Kubuntu). No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, ya que el formato GGUF de este repositorio es específico de transcribe.cpp y no es intercambiable con llama.cpp.
- Latencia y throughput: 7,5× tiempo real en CPU (Ryzen 7 4750U); no se publican cifras de throughput en GPU más allá del WER medido en RTX 3060.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Parakeet TDT 0.6B v3 (este repo, GGUF) | 0,6 B | 25 europeos | GGUF (transcribe.cpp) | CC-BY 4.0 | Copia del repo de handy-computer; Q8_0 de 740 MB |
| nvidia/parakeet-tdt-0.6b-v3 (original) | 0,6 B | 25 europeos | NeMo | CC-BY 4.0 | Modelo base de NVIDIA; requiere NeMo para inferencia |
| Parakeet Ultra (Moondream) | 0,6 B | no disponible | GGUF | no disponible | Según la model card, es este mismo modelo posentrenado con menor error; enlace en el repositorio de Daniel178452 |
| Whisper large-v3 (OpenAI) | 1,55 B | ~99 | múltiples (incl. GGUF vía whisper.cpp) | MIT | Alternativa multilingüe más amplia; no se dispone de comparación de WER en la información proporcionada |

No se dispone de datos de benchmarks comparativos directos entre estos modelos en la información disponible.

## Limitaciones y advertencias

- Es una copia sin modificaciones: los méritos del entrenamiento corresponden a NVIDIA y los de la conversión a GGUF a handy-computer; esta publicación solo actúa como espejo.
- El formato GGUF es específico de transcribe.cpp; no es compatible con llama.cpp, Ollama ni otras herramientas que consumen GGUF convencional.
- Solo se publica la cuantización Q8_0; no hay variantes Q4, Q5 ni FP16 en este repositorio.
- El rendimiento medido en portugués de Brasil (13,64 % WER) puede no extrapolarse al resto de los 25 idiomas; no se publican WER por idioma.
- El motor espera WAV de 16 kHz mono; es necesario remuestrear el audio de entrada (por ejemplo, con ffmpeg) antes de la transcripción.
- La licencia CC-BY 4.0 permite uso comercial, pero exige atribución a NVIDIA (y, razonablemente, a handy-computer por la conversión).
- No se dispone de información sobre sesgos acústicos, dialectos o variedades regionales más allá del portugués de Brasil.
- Riesgo de alucinación en pasajes de audio con ruido, silencios largos o solapamiento de hablantes: no se documentan mecanismos de mitigación en la información disponible.
- No se especifica la longitud máxima de audio procesable ni el tamaño de contexto efectivo del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/parakeet-tdt-0.6b-v3-gguf
- Modelo original de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Repositorio de origen de la conversión GGUF: https://huggingface.co/handy-computer/parakeet-tdt-0.6b-v3-gguf
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Aplicación surr (dictado para KDE Plasma): https://github.com/DanielFreitasDev/surr
- Parakeet Ultra (posentrenamiento de Moondream): https://huggingface.co/Daniel178452/parakeet-ultra-gguf
- Papers referenciados en los tags: arxiv:2509.14128, arxiv:2505.13404, arxiv:2304.06795, arxiv:2305.05084

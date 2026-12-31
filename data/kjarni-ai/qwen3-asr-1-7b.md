# kjarni-ai/Qwen3-ASR-1.7B

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba, con unos 2.038 millones de parámetros. Combina un codificador de audio con un modelo de lenguaje Qwen3 que genera la transcripción, y detecta por sí mismo el idioma del audio. Esta ficha corresponde a la réplica alojada por kjarni-ai, cuyo único cambio respecto al original es el README: los ficheros de pesos son idénticos byte a byte a Qwen/Qwen3-ASR-1.7B-hf.

El modelo cubre 30 idiomas (entre ellos castellano, inglés, chino, árabe, hindi y japonés) además de 22 dialectos chinos, y su relevancia radica en que puede ejecutarse localmente sin Python, PyTorch, vLLM ni CUDA mediante la librería nativa Kjarni, que ofrece enlaces de lenguaje para Python, Rust, C#, C++23, Go y línea de comandos. El repositorio ocupa 4,1 GB y se descarga en el primer uso. La licencia es Apache 2.0, lo que facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + modelo de lenguaje Qwen3 (transcripcion) |
| Parametros totales | 2.038.052.480 (aprox. 2,0 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio procesado en tramos de hasta un minuto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 30: ar, yue, zh, cs, da, nl, en, fil, fi, fr, de, el, hi, hu, id, it, ja, ko, mk, ms, fa, pl, pt, ro, ru, es, sv, th, tr, vi; ademas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria kjarni; repositorio de 4,1 GB) |

## Arquitectura y entrenamiento

La arquitectura se compone de un codificador de audio y un decodificador basado en un modelo de lenguaje Qwen3 que escribe la transcripción. El modelo nombra el idioma que escucha y permite forzarlo mediante el parámetro `language` con cualquiera de los 30 códigos admitidos. Para grabaciones largas, el audio se trocea en fragmentos de hasta un minuto, cortando en los puntos de mayor silencio.

No se dispone de información detallada sobre los datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) ni sobre innovaciones técnicas específicas en la información proporcionada. La model card remite a la documentación original de Qwen para esos detalles.

## Capacidades

- Transcripción de voz a texto en 30 idiomas y 22 dialectos chinos.
- Detección automática del idioma del audio, o fijación manual del idioma de entrada.
- Lectura directa de WAV, MP3, FLAC, Ogg Vorbis, M4A, MP4 y AAC sin necesidad de ffmpeg.
- Exportación de transcripción a formato SRT desde la línea de comandos.
- Segmentación de grabaciones largas en tramos de hasta un minuto, cortados en los silencios.
- Marcas de tiempo a nivel de palabra y diarización de hablantes mediante el modelo auxiliar Qwen3-ForcedAligner-0.6B, disponible para chino, cantonés, inglés, francés, alemán, italiano, portugués, ruso, español, coreano (desde Kjarni 0.9.6) y japonés (desde 0.9.7).
- Transcripción, sin traducción: la model card indica explícitamente que no traduce.
- Ejecución sin Python, PyTorch, vLLM ni CUDA, con enlaces nativos para Python, Rust, C#, C++23, Go y CLI.
- Aceleración por GPU mediante Vulkan, Metal o DirectX 12, compatible con GPUs AMD, Intel, Apple y NVIDIA sin CUDA.

## Casos de uso

- Transcripción offline de reuniones: el modelo procesa grabaciones completas localmente, segmentando en tramos de hasta un minuto, y puede exportar el resultado a SRT para tener actas indexables sin enviar audio a servicios externos.
- Subtitulado de vídeo con marcas de tiempo: combinado con Qwen3-ForcedAligner-0.6B, genera SRT con tiempos a nivel de palabra en nueve idiomas europeos y asiáticos, adecuado para flujos de distribución de contenido.
- Atención al cliente multilingüe: la detección automática de idioma entre 30 lenguas permite transcribir llamadas de usuarios sin configurar el idioma por canal, y el soporte de diarización distingue agente y cliente.
- Aplicaciones de escritorio y móviles sin entorno Python: el enlace nativo de Kjarni (Rust, C#, C++, Go) permite integrar reconocimiento de voz en aplicaciones compiladas que no quieren empaquetar PyTorch ni depender de CUDA.
- Procesamiento por lotes de archivos de audio en servidores modestos: al leer MP3, M4A, FLAC y AAC sin ffmpeg y funcionar sobre CPU o GPUs Vulkan/Metal/DirectX 12, puede desplegarse en hardware AMD, Intel o Apple sin NVIDIA.
- Normalización y accesibilidad de archivos históricos: transcripción y detección de idioma en archivos multilingües, útil para bibliotecas, medios y archivos sonoros que digitalizan fondos con mezcla de 30 idiomas.
- Dictado en tiempo real con marcas de palabra: las marcas por palabra del ForcedAligner permiten resaltar el texto sincronizado con el audio en aplicaciones de accesibilidad o edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el repositorio de pesos ocupa 4,1 GB en safetensors, lo que da una referencia del orden de magnitud para cargar el modelo en memoria.
- Encoder + LM de ~2 mil millones de parámetros: cabe en GPUs de consumo como la RTX 4090 o la RTX 3090 en inferencia con precisión estándar, aunque no hay cifras oficiales de VRAM.
- GPUs recomendadas: la model card cita una NVIDIA RTX A2000 como referencia, con unos 2 segundos para un clip de 15 segundos.
- Cómputo por GPU: Kjarni usa Vulkan, Metal o DirectX 12 (no CUDA), por lo que funcionan AMD, Intel y Apple además de NVIDIA.
- Opciones de despliegue: librería nativa Kjarni (Python, Rust, C#, C++23, Go, CLI); no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ~2 segundos para un clip de 15 segundos en RTX A2000; no se ofrecen más cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / tramo de audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kjarni-ai/Qwen3-ASR-1.7B (este) | 2,038 mil millones | Tramos de hasta 1 minuto | 30 + 22 dialectos chinos | Apache 2.0 | Hub HF, librería Kjarni, pesos idénticos a Qwen3-ASR-1.7B-hf |
| Qwen/Qwen3-ASR-1.7B (original) | 2,038 mil millones | Tramos de hasta 1 minuto | 30 + 22 dialectos chinos | Apache 2.0 | Hub HF (verificado como base de este repositorio) |
| Qwen3-ForcedAligner-0.6B | ~0,6 mil millones | Alineamiento a nivel de palabra | 9 idiomas con marcas de palabra | no disponible en esta ficha | Hub HF (modelo auxiliar) |
| Otros modelos ASR comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

La única alternativa documentada en la información disponible es el propio modelo original de Qwen, con pesos y licencia idénticos. La diferencia de este repositorio es el empaquetado para Kjarni y su ejecución sin Python, PyTorch, vLLM ni CUDA.

## Limitaciones y advertencias

- La model card indica explícitamente que el modelo transcribe pero no traduce.
- El troceado de audio en tramos de hasta un minuto implica que grabaciones largas se procesan por partes; no se documentan efectos en consistencia entre tramos.
- Las marcas de tiempo por palabra solo están disponibles en los idiomas cubiertos por Qwen3-ForcedAligner-0.6B; en el resto, los segmentos carecen de palabras individuales.
- No hay información sobre sesgos, tasas de alucinación ni calidad por idioma en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero se advierte de que kjarni-ai no está afiliada ni respaldada por Alibaba ni por Qwen.
- El modelo requiere descargar 4,1 GB en el primer uso (más el ForcedAligner si se usan marcas de tiempo o diarización), lo que limita entornos con poca conectividad o disco.
- No se detallan requisitos de VRAM ni cuantizaciones; la calidad en precisiones reducidas no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/kjarni-ai/Qwen3-ASR-1.7B
- Modelo original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de pesos base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B-hf
- Repositorio Qwen3-ASR: https://github.com/QwenLM/Qwen3-ASR
- Página de Kjarni: https://kjarni.ai
- Guía: https://kjarni.ai/blog/qwen3-asr-python-cpu/
- Repositorio Kjarni: https://github.com/kjarni-ai/kjarni
- Releases de Kjarni: https://github.com/kjarni-ai/kjarni/releases/latest
- Cliente Go: https://github.com/kjarni-ai/kjarni-go
- Qwen3-ForcedAligner-0.6B: https://huggingface.co/kjarni-ai/Qwen3-ForcedAligner-0.6B

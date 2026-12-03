# Daniel178452/Qwen3-ASR-1.7B-gguf

## Resumen

Qwen3-ASR-1.7B es un modelo de reconocimiento automático del habla (ASR) desarrollado por el equipo Qwen de Alibaba, que combina un codificador de audio con un LLM Qwen3 en lugar de la arquitectura codificador-decodificador clásica de Whisper o del transductor de Parakeet. Este repositorio concreto, publicado por Daniel178452, es una copia fiel sin modificaciones de la conversión a GGUF realizada por handy-computer para el motor transcribe.cpp, orientada a inferencia local sin conexión.

El modelo transcribe 30 idiomas y 22 dialectos chinos con detección automática del idioma, y está pensado para ejecutarse en el propio equipo del usuario. La cuantización disponible es Q8_0, con un tamaño de 2,19 GB, lo que lo sitúa como una opción "pesada" dentro del catálogo del proyecto surr (dictado por voz para KDE Plasma), reservada a equipos con GPU.

Su relevancia actual radica en que demuestra un patrón distinto de ASR: un LLM por dentro que procesa la salida del codificador de audio, con buen rendimiento en habla espontánea en portugués de Brasil (19,50 % de WER en CORAA, el mejor de su banco de pruebas) y licencia Apache 2.0, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio + LLM Qwen3 (no codificador-decodificador) |
| Parametros totales | 2.038.078.608 (2,04 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (unico archivo publicado) |
| Idiomas soportados | 30 idiomas: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, ro, hu, mk; mas 22 dialectos chinos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q8_0); pesos originales en safetensors en el modelo base |

## Arquitectura y entrenamiento

La arquitectura sigue el patrón de "modelo de audio con un LLM por dentro": un codificador de audio procesa la señal y alimenta un LLM basado en Qwen3, en contraste con el esquema codificador-decodificador de Whisper o el transductor de Parakeet. El repositorio no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO; esa información correspondería a la model card del modelo base Qwen/Qwen3-ASR-1.7B, que no se incluye aquí.

La innovación destacable es precisamente el enfoque híbrido audio-LLM, que permite aprovechar las capacidades lingüísticas de Qwen3 sobre la transcripción. El motor transcribe.cpp lee WAV de 16 kHz mono y puede compilarse con soporte Vulkan para aceleración por GPU. El paquete qwen-asr y vLLM, según la model card, requieren los pesos originales, no el GGUF.

## Capacidades

- Transcripción de voz a texto (speech-to-text) en 30 idiomas.
- Detección automática del idioma de entrada.
- Cobertura de 22 dialectos chinos además del mandarín estándar.
- Buen rendimiento en habla espontánea y conversacional (no solo lectura de textos).
- Funcionamiento completamente local y sin conexión a internet.
- Salida de transcripciones y subtítulos (por ejemplo, formato SRT a través de surr).
- Integración con el motor transcribe.cpp y con la aplicación de dictado surr para KDE Plasma.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión ni audio más allá de la transcripción.

## Casos de uso

- Dictado por voz en el escritorio: mediante surr, el usuario mantiene pulsada una tecla, habla y el texto se pega en la posición del cursor, sin que el audio salga del equipo; encaja por su integración nativa con KDE Plasma y su ejecución local.
- Transcripción de reuniones y notas de voz: la CLI de surr permite procesar un archivo de audio o vídeo y generar subtítulos SRT (`surr --transcribe reuniao.mp3 --output reuniao.srt`), útil para documentar conversaciones sin subir datos a la nube.
- Subtitulado de contenido audiovisual: la salida SRT y la cobertura de 30 idiomas lo hacen adecuado para generar subtítulos en varios idiomas a partir de una única pista de audio.
- Aplicaciones de accesibilidad: conversión de voz a texto en tiempo real en el propio equipo para usuarios con dificultades de escritura, con la ventaja de que el audio no abandona el sistema.
- Procesamiento por lotes en pipelines locales: con transcribe.cpp compilado con Vulkan, se pueden transcribir lotes de WAV de 16 kHz mono en una GPU de consumo como la RTX 3060 empleada en las mediciones.
- Investigación en ASR multilingüe: su arquitectura audio-LLM y su licencia Apache 2.0 permiten usarlo como base de comparación o de experimentación en entornos académicos y comerciales.
- Transcripción de habla espontánea en portugués de Brasil: con 19,50 % de WER en CORAA y 13,64 % de error global en pt-BR según la model card, es adecuado para conversaciones informales donde otros modelos empeoran.

## Benchmarks y rendimiento

La model card incluye mediciones de WER (menor es mejor) realizadas por surr el 30/11/2026 en una RTX 3060 sobre tres conjuntos de portugués de Brasil: FLEURS (919 frases leídas), MuPe y CORAA (1.500 fragmentos de habla espontánea cada uno). La información disponible solo muestra la fila del modelo Qwen3-ASR y trunca la tabla comparativa, por lo que no se pueden presentar los resultados de los modelos rivales.

| Modelo | Motor | FLEURS | MuPe | CORAA | Media |
|---|---|---:|---:|---:|---:|
| Qwen3-ASR 1.7B | transcribe.cpp (Q8_0) | no disponible | no disponible | 19,50 % | no disponible |

Dato adicional de la model card: error global en portugués de Brasil del 13,64 %. No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks estándar de LLM, ya que se trata de un modelo ASR.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q8_0 ocupa 2,19 GB (2,03 GiB); se necesita al menos esa cantidad de memoria, más overhead del motor, por lo que un presupuesto de 3-4 GB de VRAM es razonable.
- GPU recomendadas: RTX 3060 (medida de referencia en la model card) y, en general, GPUs de consumo con 4 GB o más de VRAM; GPUs de datacenter como A100 o H100 no se mencionan en la información disponible.
- Cabe en GPU de consumo: sí, con 4 GB o más de VRAM; también puede ejecutarse en CPU mediante transcribe.cpp, aunque la model card lo describe como "pesado" y lo reserva para equipos con GPU.
- Opciones de despliegue: transcribe.cpp (con soporte Vulkan opcional mediante `-DTRANSCRIBE_VULKAN=ON`), la aplicación surr (versión 0.6 o superior) para dictado en KDE Plasma; el paquete qwen-asr y vLLM requieren los pesos originales, no el GGUF.
- Latencia y throughput: no disponible; la model card solo indica que las mediciones de WER se hicieron en una RTX 3060, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen3-ASR 1.7B (este repo) | 2,04 mil millones | no disponible | 30 + 22 dialectos | Apache 2.0 | GGUF Q8_0 |
| Whisper (familia, referencia citada) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| Parakeet (referencia citada) | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

La model card menciona Whisper y Parakeet como arquitecturas alternativas (codificador-decodificador y transductor, respectivamente), pero no aporta sus parámetros, contexto, licencia ni resultados comparativos en la información disponible. Tampoco se dispone de cifras de WER de esos modelos para completar la comparación.

## Limitaciones y advertencias

- Este repositorio es una copia fiel del de handy-computer en la revisión `92282af`; el mérito del entrenamiento y de la conversión corresponde a Qwen y a handy-computer, no al autor de la copia.
- Solo se publica una cuantización (Q8_0); no hay variantes más pequeñas para equipos con poca memoria.
- El modelo se describe como "pesado" (2,19 GB en Q8_0) y está pensado para equipos con GPU; en CPU la experiencia puede ser lenta.
- El motor transcribe.cpp solo lee WAV de 16 kHz mono, por lo que es necesario convertir el audio previamente con herramientas como ffmpeg.
- No se documentan sesgos conocidos, tasas de alucinación ni limitaciones específicas de contexto o idioma en la información disponible.
- El rendimiento medido se limita al portugués de Brasil en tres conjuntos concretos; no hay datos de WER para el resto de los 30 idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo NOTICE de handy-computer sobre la conversión a GGUF.
- Para producción con vLLM o el paquete qwen-asr hay que usar los pesos originales, no este GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Daniel178452/Qwen3-ASR-1.7B-gguf
- Modelo base original: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Repositorio de la conversión GGUF original: https://huggingface.co/handy-computer/Qwen3-ASR-1.7B-gguf
- Proyecto surr (dictado por voz para KDE Plasma): https://github.com/DanielFreitasDev/surr
- Motor transcribe.cpp: https://github.com/handy-computer/transcribe.cpp
- Licencia Apache 2.0 en el repositorio: https://huggingface.co/Daniel178452/Qwen3-ASR-1.7B-gguf/blob/main/LICENSE
- Paper referenciado en los tags (arXiv:2601.21337): https://arxiv.org/abs/2601.21337

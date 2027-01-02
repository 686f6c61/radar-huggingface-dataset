# FunAudioLLM/Fun-ASR-Nano-GGUF

## Resumen

Fun-ASR-Nano GGUF es la distribucion en formato GGUF del modelo de reconocimiento automatico del habla (ASR) Fun-ASR-Nano, desarrollado por FunAudioLLM (QwenAudio). Empaqueta el codificador de audio y un decodificador Qwen3-0.6B en ficheros GGUF separados para su ejecucion en CPU o GPU mediante la libreria llama.cpp con el binario `llama-funasr-cli`, sin necesidad de Python ni de stack de PyTorch.

Resuelve la transcripcion de voz y la generacion de subtitulos SRT en local para chino y ingles, con un consumo de memoria reducido (el paquete minimo codificador + decodificador Q4_K_M ocupa unos 955 MB) y soporte opcional de deteccion de actividad de voz (FSMN-VAD) y de cabecera CTC para marcas de tiempo por token. Su relevancia actual radica en la disponibilidad de una ruta offline, reproducible y portable (Windows, Linux, macOS y Apple silicon) para pipelines de transcripcion en produccion sin depender de APIs en la nube.

El modelo suma 233.741.920 parametros en total segun los metadatos del Hub, con un repositorio de 2,4 GB que incluye tres cuantizaciones del decodificador y el codificador en F16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de audio con adaptador + decodificador Qwen3-0.6B (transformer) en llama.cpp/ggml |
| Parametros totales | 233.741.920 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (codificador); Q4_K_M, Q5_K_M y Q8_0 (decodificador) |
| Idiomas soportados | zh, en |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ggml), compatible con llama.cpp |

## Arquitectura y entrenamiento

La distribucion sigue un esquema tandem encodador-decodificador: un codificador de audio con adaptador (`funasr-encoder-f16.gguf`, 469 MB) proyecta las características acusticas y un decodificador derivado de Qwen3-0.6B genera los tokens de transcripcion (`qwen3-0.6b-q4km.gguf`, 484 MB; `q5km`, 551 MB; `q8_0`, 805 MB). El cambio de cuantizacion se realiza sustituyendo unicamente el fichero del decodificador, manteniendo el codificador fijo.

Se acompaña de complementos opcionales: un detector de actividad de voz FSMN-VAD (`fsmn-vad-GGUF`) que delimita segmentos de habla para SRT y conserva los offsets en ficheros largos, y una cabecera CTC entrenada de 77 MiB (`funasr-ctc-f16.gguf`) que solo se usa con `--timestamps` para obtener marcas temporales por token en una rejilla aproximada de 60 ms. No se detalla en la informacion disponible el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO. La model card referencia el paper arXiv:2407.04051.

## Capacidades

- Reconocimiento automatico del habla en chino mandarin e ingles.
- Generacion de subtitulos SRT con tiempos de inicio y fin por segmento gracias al VAD.
- Marcas de tiempo por token mediante la cabecera CTC opcional (requiere compilar el CLI desde fuentes; no esta en los binarios v0.2.6).
- Deteccion de actividad de voz integrada (FSMN-VAD) para segmentar grabaciones largas.
- Ejecucion completamente local sin Python, usando binarios `llama-funasr-cli`.
- Inferencia en CPU, con soporte documentado en Apple silicon (runtime v0.2.6).
- Procesamiento por lotes de ficheros (modo fichero) con `--srt` y `--vad`.
- Salida estructurada JSON con `token`, `start_time` y `end_time`.
- No dispone de tool calling, capacidades de agente, vision ni modo thinking.

## Casos de uso

- Subtitulado offline de grabaciones: generar ficheros SRT desde ficheros WAV/MP3 con `--vad` y `--srt`, util para archivado de reuniones y contenido audiovisual en chino e ingles sin salida a la nube.
- Busqueda de frases en audio: con `--timestamps` y la cabecera CTC se obtienen anclas temporales por token (por ejemplo, localizar una palabra concreta en torno a un segundo determinado), lo que permite indexar y revisar grabaciones extensas.
- Despliegue en equipos sin GPU: el paquete minimo (codificador F16 + decodificador Q4_K_M + FSMN-VAD) ronda los 955 MB, por lo que es viable en portatiles y estaciones de trabajo con CPU, incluso en macOS con Apple silicon.
- Transcripcion en Windows sin Python: usando el ejecutable precompilado de `llama-funasr-cli` desde `cmd.exe` con los tres ficheros GGUF colocados junto al binario, se convierte un MP3 en SRT en entornos donde no se permite instalar entornos de ejecucion.
- Pipelines reproducibles con control de integridad: el flujo documentado fija commits concretos y hashes SHA-256, de modo que la transcripcion se puede versionar y auditar en CI o en entornos regulados.
- Integracion en aplicaciones de terceros: la guia de CapsWriter-Offline permite cambiar el motor a `fun_asr_nano`, empleando el modelo como backend local para dictado o transcripcion de escritorio.
- Evaluacion comparativa de cuantizaciones: el benchmark de 184 clips en mandarin permite medir el impacto de Q4_K_M, Q5_K_M y Q8_0 en CER antes de fijar una configuracion en produccion.

## Benchmarks y rendimiento

Resultados de micro-CER publicados en la model card para 184 clips en mandarin (evaluacion anterior):

| Cuantizacion del decodificador | micro-CER |
|---|---|
| Q4_K_M | 8,35 % |
| Q5_K_M | 8,25 % |
| Q8_0 | 8,30 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el paquete minimo (codificador F16 de 469 MB + decodificador Q4_K_M de 484 MB + FSMN-VAD) ocupa unos 955 MB en disco y puede ejecutarse en CPU con una huella de memoria del orden de 1-2 GB; con Q8_0 el decodificador sube a 805 MB.
- GPU recomendadas: no se especifican en la informacion disponible; la ruta documentada es CPU y Apple silicon (runtime v0.2.6), con binarios para Windows x64, Linux y macOS.
- Cabe en GPU de consumo: si, por el tamano del modelo (233,7 M parametros totales) deberia caber en cualquier GPU con 2-4 GB de VRAM; no obstante, no se publican datos especificos por modelo de GPU (RTX 4090, A100, H100, etc.).
- Opciones de despliegue: `llama-funasr-cli` (binarios oficiales por plataforma o compilacion desde `runtime/llama.cpp`), y el runtime `llama.cpp`/ggml; la variante de fichero unico `Fun-ASR-Nano-2512-GGUF` esta pensada para `audiocpp_cli`.
- Latencia y throughput: el ejemplo de 6 segundos de audio produce un SRT con un unico cue de 5,21 s de duracion (00:00:00,770 --> 00:00:05,980); no se publican cifras de throughput ni latencia por segundo de audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Fun-ASR-Nano GGUF | 233,7 M | no disponible | zh, en | Apache 2.0 | GGUF |
| Fun-ASR-Nano-2512-GGUF | no disponible | no disponible | zh, en | Apache 2.0 | GGUF (fichero unico) |
| Fun-ASR-Nano-2512 | no disponible | no disponible | zh, en | Apache 2.0 | checkpoint original |
| Alternativas de ASR de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La informacion disponible solo permite comparar con las otras distribuciones del mismo modelo; no se aportan datos de modelos comparables de otros autores.

## Limitaciones y advertencias

- Cobertura linguistica limitada a chino mandarin e ingles declarados; el rendimiento en otros idiomas no esta documentado.
- Los resultados de CER (en torno al 8,25-8,35 %) corresponden a una evaluacion antigua sobre 184 clips en mandarin; pueden no reflejar el comportamiento en dominios, acentos o audio con ruido diferentes.
- Riesgo de alucinacion o de transcripciones incorrectas habitual en modelos ASR neuronales, especialmente en audio ruidoso o con solapamiento de voces; no se documentan mecanismos de confianza por token en esta distribucion.
- Las marcas de tiempo por token son anclas aproximadas sobre una rejilla de 60 ms y solo funcionan en modo fichero, no en streaming.
- La opcion `--timestamps` no esta incluida en los binarios v0.2.6: requiere compilar el CLI desde el repositorio `runtime/llama.cpp`.
- Licencia Apache 2.0, permisiva para uso comercial, con las obligaciones habituales de atribucion y conservacion de avisos.
- Depende de la compatibilidad del ejecutable `llama-funasr-cli` con los ficheros GGUF citados; mezclar versiones de runtime y pesos puede romper la inferencia.
- El codificador solo se distribuye en F16 en esta informacion, por lo que el ahorro de memoria se limita al decodificador.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-GGUF
- Checkpoint original: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512
- Distribucion de fichero unico para `audiocpp_cli`: https://huggingface.co/FunAudioLLM/Fun-ASR-Nano-2512-GGUF
- Detector de actividad de voz FSMN-VAD GGUF: https://huggingface.co/FunAudioLLM/fsmn-vad-GGUF
- Fun-ASR en GitHub: https://github.com/QwenAudio/Fun-ASR
- Runtime llama.cpp en FunASR: https://github.com/modelscope/FunASR/tree/main/runtime/llama.cpp
- Guia de runtime por plataforma: https://www.funasr.com/en/deploy/llama-cpp.html
- Benchmark de 184 clips en mandarin: https://github.com/modelscope/FunASR/blob/main/runtime/llama.cpp/BENCHMARKS.md
- Pasos de subtitulos en Windows: https://github.com/QwenAudio/Fun-ASR#windows-subtitles
- Guia de CapsWriter-Offline (proyecto de terceros): https://github.com/modelscope/FunASR/blob/main/docs/community_projects.md#capswriter-offline
- Muestra de audio: https://www.funasr.com/en/blog/speech-30-days/day-01.html
- Ejemplo en ModelScope: https://modelscope.cn/models/FunAudioLLM/Fun-ASR-Nano-GGUF
- Paper citado (arXiv:2407.04051): https://arxiv.org/abs/2407.04051

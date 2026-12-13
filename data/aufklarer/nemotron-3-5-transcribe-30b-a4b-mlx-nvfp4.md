# aufklarer/Nemotron-3.5-Transcribe-30B-A4B-MLX-NVFP4

## Resumen

Nemotron 3.5 Transcribe 30B-A4B MLX NVFP4 es un paquete offline del checkpoint original de NVIDIA adaptado para su uso con MLX Audio sobre Apple Silicon. Lo publica el usuario aufklarer y reproduce byte a byte los pesos del modelo de NVIDIA (revision 66c6adc4), anadiendo la configuracion necesaria para que la libreria mlx-audio pueda cargarlo en Macs con chip de la serie M. Se trata de un modelo de reconocimiento automatico del habla (ASR) multilingue que cubre 40 idiomas y conserva los componentes auxiliares para marcas de tiempo por palabra y decodificacion especulativa.

La arquitectura es un modelo de lenguaje aumentado con percepcion de audio, con estructura de mezcla de expertos (MoE) de clase 30B y aproximadamente 4B de parametros activos. El checkpoint combina precisiones mixtas (NVFP4, FP8 y BF16), y MLX expande los componentes FP8 a BF16 en el momento de la carga. El contexto es de 65.536 tokens, lo que permite transcribir audios largos sin segmentacion manual agresiva.

Su relevancia actual radica en que permite ejecutar un modelo ASR de gran tamano en hardware de consumo de Apple con un rendimiento medido y reproducible: en un M5 Pro con 48 GiB de memoria unificada alcanza un WER del 6,03% en 50 clips de FLEURS en ingles, con un factor de tiempo real de 0,0867 y un pico de memoria fisica de 23,89 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos aumentada con voz (speech-augmented MoE), clase 30B con unos 4B activos |
| Parametros totales | 18.710.697.253 (segun safetensors; el autor lo describe como clase 30B) |
| Parametros activos | Aproximadamente 4B (segun la model card) |
| Longitud de contexto | 65.536 tokens |
| Tipos de cuantizacion | Mixta: NVFP4, FP8 y BF16 (MLX expande FP8 a BF16 al cargar) |
| Idiomas soportados | 40: ar, bg, bn, cs, da, de, el, en, es, et, fi, fr, he, hi, hr, hu, id, it, ja, ko, lt, lv, mr, mt, nl, pl, pt, ro, ru, sk, sl, sv, ta, te, th, tl, tr, uk, vi, zh |
| Licencia | OpenMDW 1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (con configuracion de cuantizacion mixta en hf_quant_config.json) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de modelo de lenguaje con percepcion de audio: un backbone de lenguaje en estructura de mezcla de expertos de clase 30B con unos 4B de parametros activos, acompanado de un codificador de audio y de hablante (perception.safetensors, 838 MB) y de un modulo CTC en BF16 para la alineacion y las marcas de tiempo por palabra (model-ctc-bf16.safetensors, 202 MB). Incluye ademas un modulo de decodificacion especulativa en FP8 (model-mtp-fp8.safetensors, 1,34 GB), lo que permite acelerar la generacion manteniendo la calidad del decodificado codicioso.

La entrada de audio es PCM mono a 16 kHz; MLX Audio se encarga del remuestreo desde los formatos de fichero habituales. El checkpoint conserva las precisiones mixtas originales de NVIDIA: los pesos del modelo de lenguaje se reparten en dos shards de aproximadamente 10 GB y 9,2 GB, mientras que los componentes auxiliares se mantienen en BF16 o FP8. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; la model card se limita a describir el empaquetado y el benchmark local. La innovacion tecnica destacable de este paquete es la preservacion de la decodificacion especulativa y de las marcas de tiempo por palabra en un formato ejecutable sobre Apple Silicon mediante MLX.

## Capacidades

- Transcripcion automatica del habla en 40 idiomas, incluidos espanol, ingles, aleman, frances, arabe, chino, japones, coreano, hindi y la mayoria de lenguas europeas.
- Generacion de marcas de tiempo por palabra (word timestamps) mediante el modulo CTC, util para subtitulado y alineacion.
- Decodificacion especulativa opcional para reducir la latencia de generacion.
- Procesamiento de audio largo gracias a una ventana de contexto de 65.536 tokens.
- Identificacion de hablante a traves del codificador de hablante incluido en perception.safetensors.
- Ejecucion local en Apple Silicon sin dependencia de servicios en la nube.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, vision ni audio-vision.

## Casos de uso

- Subtitulado automatico de video: el modelo puede transcribir audio y generar marcas de tiempo por palabra con el modulo CTC, lo que permite producir ficheros SRT o VTT alineados a nivel de palabra para plataformas de video.
- Transcripcion de reuniones y entrevistas: con 65.536 tokens de contexto puede procesar grabaciones largas en una sola pasada, reduciendo la necesidad de segmentar manualmente el audio y facilitando actas con marcas temporales.
- Atencion al cliente y analitica de llamadas: permite transcribir conversaciones telefonicas en 40 idiomas para su posterior analisis de sentimiento o extraccion de temas, ejecutandose en local para mantener la confidencialidad de los datos.
- Investigacion linguistica y creacion de corpus: la cobertura de 40 idiomas y las marcas de tiempo por palabra lo hacen adecuado para construir corpus anotados y estudiar variacion fonetica o lexical.
- Accesibilidad: generacion de transcripciones y subtitulos en tiempo real o diferido para personas con discapacidad auditiva, aprovechando el factor de tiempo real de 0,0867 medido en M5 Pro, que permite procesar audio mucho mas rapido que en tiempo real.
- Archivado y busqueda de contenido audiovisual: transcripcion masiva de archivos de audio o video para indexar y permitir busqueda textual sobre el contenido hablado, con despliegue totalmente offline en equipos Mac.
- Prototipado en estaciones de trabajo Apple: desarrolladores que necesitan validar pipelines ASR en un Mac antes de desplegar en infraestructura con GPU NVIDIA pueden usar este paquete como referencia funcional.

## Benchmarks y rendimiento

Benchmark local publicado por el autor sobre un Apple M5 Pro con 48 GiB de memoria unificada, con MLX Audio 0.6.10 y MLX 0.32.5, decodificacion codiciosa y prompt por defecto, tras un clip de calentamiento. Se transcribieron 50 clips de FLEURS en ingles con un total de 481,34 segundos; el calculo de errores normaliza mayusculas y elimina puntuacion.

| Metrica | Valor |
|---|---|
| WER | 6,03% |
| CER | 4,18% |
| Factor de tiempo real | 0,0867 |
| Primer token p50 / p95 | 232 ms / 604 ms |
| RSS pico | 2,01 GiB |
| Huella fisica pico | 23,89 GiB |

El autor indica ademas que una transcripcion separada del clip de calentamiento exercised la decodificacion especulativa y produjo 17 marcas de tiempo por palabra. No se han publicado en la informacion disponible resultados de benchmarks comparativos con otros modelos ASR (por ejemplo, MMLU, HumanEval o GSM8K no aplican a esta tarea).

## Requisitos de hardware

- Memoria unificada: el benchmark reporta una huella fisica pico de 23,89 GiB y un RSS pico de 2,01 GiB, por lo que se recomienda un equipo con al menos 32 GiB de memoria unificada y preferiblemente 48 GiB o mas para margen.
- GPU: disenado para Apple Silicon (serie M). El benchmark se realizo en un M5 Pro con 48 GiB. No se documenta soporte para GPU NVIDIA en este paquete concreto, aunque el checkpoint base de NVIDIA esta pensado para su ecosistema.
- Cabe en GPU de consumo: si, en Macs con chip M y memoria unificada suficiente; no se indica compatibilidad con RTX 4090 u otras GPU discretas para este empaquetado MLX.
- Despliegue: MLX Audio 0.6.10 y MLX 0.32.5 mediante el comando `python -m mlx_audio.stt.generate` o la API Python `mlx_audio.stt.load`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para este paquete.
- Latencia y throughput: factor de tiempo real de 0,0867 y primer token p50 de 232 ms en M5 Pro con 48 GiB, segun el benchmark del autor.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de benchmarks ni de especificaciones de modelos alternativos comparables. La model card cita como referencias el checkpoint original de NVIDIA (nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4) y menciona la licencia de Qwen3-ASR entre las licencias de terceros, pero no ofrece una comparacion cuantitativa con Whisper, Qwen3-ASR ni otros sistemas ASR. Por tanto, la comparativa se considera no disponible.

## Limitaciones y advertencias

- El benchmark publicado se limita a 50 clips de FLEURS en ingles; no hay datos de WER ni CER para el resto de los 40 idiomas, por lo que el rendimiento multilingue no esta verificado en la informacion disponible.
- Riesgo de alucinacion y de errores en audio con ruido, acentos marcados, solapamiento de hablantes o vocabulario tecnico especializado; no se documentan evaluaciones en estos escenarios.
- La licencia OpenMDW 1.1 (etiquetada como "other") impone condiciones especificas; es necesario revisar el fichero LICENSE y THIRD_PARTY_NOTICES.md antes de un uso comercial.
- El paquete esta orientado exclusivamente a Apple Silicon con MLX; no es portable a otros backends sin conversion adicional.
- La cuantizacion mixta NVFP4/FP8/BF16 puede introducir perdidas de precision respecto al checkpoint original en BF16; no se cuantifica esa diferencia en la model card.
- El modelo base es de NVIDIA y este paquete es una reproduccion no oficial por parte de un tercero (aufklarer); la responsabilidad sobre el mantenimiento y las actualizaciones recae en el autor del empaquetado.
- No se documentan sesgos conocidos ni evaluaciones de robustez; se recomienda validacion propia antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aufklarer/Nemotron-3.5-Transcribe-30B-A4B-MLX-NVFP4
- Checkpoint base de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4
- Revision concreta del checkpoint base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Transcribe-30B-A4B-NVFP4/tree/66c6adc4020179567074d0399cda2a4eeb2bb347
- Repositorio MLX Audio: https://github.com/Blaizzy/mlx-audio/blob/v0.6.10/mlx_audio/stt/models/nemotron_transcribe/README.md
- Speech Swift: https://github.com/soniqo/speech-swift
- Documentacion de Soniqo: https://soniqo.audio/getting-started
- Soniqo: https://soniqo.audio
- Blog de Soniqo: https://soniqo.audio/blog
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs

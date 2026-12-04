# moonbox-dev/nemotron-3.5-asr-streaming-0.6b-MLX

## Resumen

Nemotron 3.5 ASR Streaming 0.6B MLX es una conversión a formato MLX del modelo de reconocimiento automático del habla (ASR) Nemotron 3.5 ASR Streaming 0.6B desarrollado originalmente por NVIDIA. La conversión la mantiene moonbox-dev, un tercero que publica builds optimizados para Apple Silicon (chips M-series) usando la librería mlx-audio. El modelo original es un sistema ASR en streaming basado en arquitectura FastConformer con decodificador RNNT, disenado para transcripcion en tiempo real con baja latencia.

El modelo resuelve el problema de la transcripcion de voz incremental: procesa audio conforme llega, sin esperar a tener la frase completa, lo que lo hace adecuado para subtitulado en vivo, asistentes por voz y dictado. Cubre 40 pares idioma-localidad con puntuacion y capitalizacion automaticas, segun la model card del autor. El repo de MLX incluye varias precisiones (bf16, fp16, 8bit, 6bit y 4bit) con verificacion de fidelidad frente al modelo PyTorch original.

La relevancia de esta ficha esta en que permite ejecutar un modelo ASR de NVIDIA en hardware Apple sin GPU dedicada, gracias a la cuantizacion. Las builds bf16, fp16 y 8bit mantienen practicamente el mismo WER que el original (3,07 %), mientras que las de 6bit y 4bit degradan la calidad y el autor las marca como experimentales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FastConformer con decodificador RNNT, streaming cache-aware |
| Parametros totales | 0,6 B (segun nombre del modelo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR, ventana de audio en streaming) |
| Tipos de cuantizacion | bf16, fp16, 8bit, 6bit (experimental), 4bit (experimental) |
| Idiomas soportados | 40 pares idioma-localidad (segun model card del autor) |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo original es un FastConformer-RNNT cache-aware para streaming. FastConformer es una variante del transformer Conformer con atencion de submuestreo que reduce la longitud de secuencia en la entrada, lo que abarata el coste computacional en audio largo. El decodificador RNNT (Recurrent Neural Network Transducer) permite emitir tokens de forma incremental sin necesidad de un modelo de lenguaje externo, lo que encaja con el modo streaming. La variante cache-aware mantiene estado entre fragmentos de audio para no reprocesar el contexto previo.

La model card del autor indica soporte de 40 pares idioma-localidad con puntuacion y capitalizacion. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o ajuste fino especifico. La conversion a MLX no modifica la arquitectura: solo cambia el formato de pesos y la precision, y el autor reporta verificacion de fidelidad frente al modelo PyTorch original en cada build.

## Capacidades

- Reconocimiento automatico del habla en modo streaming (transcripcion incremental conforme llega el audio).
- Transcripcion por lotes de audio previamente grabado.
- Puntuacion y capitalizacion automaticas en la salida.
- Cobertura de 40 pares idioma-localidad, segun la model card del autor.
- Decodificacion RNNT integrada, sin modelo de lenguaje externo.
- Ejecucion en Apple Silicon mediante MLX y la libreria mlx-audio.
- Multiples precisiones para equilibrar calidad y huella de memoria.

## Casos de uso

- Subtitulado en directo: el modo streaming permite emitir texto parcial mientras se reproduce el audio, adecuado para retransmisiones o reuniones con latencia baja.
- Dictado por voz en macOS: al ejecutarse sobre MLX en Apple Silicon, puede integrarse en aplicaciones nativas que transcriben microfono en tiempo real sin enviar audio a la nube.
- Transcripcion de reuniones: procesar grabaciones por lotes con la build 8bit para reducir memoria manteniendo el WER del original.
- Asistentes de voz locales: la decodificacion RNNT y el modo streaming encajan en pipelines de comandos por voz con respuesta inmediata.
- Accesibilidad: generacion de subtitulos para personas con discapacidad auditiva en contenido audiovisual, con soporte multilingue de 40 pares idioma-localidad.
- Archivado y busqueda de audio: transcripcion masiva de podcasts o archivos de audio para indexacion y busqueda textual, usando la build bf16 o fp16 cuando la precision es prioritaria.
- Prototipado en portatiles Apple: desarrolladores que quieren evaluar un ASR de NVIDIA sin disponer de GPU CUDA pueden usar estas builds directamente con mlx-audio.

## Benchmarks y rendimiento

El autor reporta metricas de fidelidad de cada build frente al modelo PyTorch original sobre las mismas entradas:

| Precision | Tamano del peso | WER | CER | Palabras distintas vs original |
|---|---|---|---|---|
| bf16 | 1,28 GB | 3,07 % | 6,44 % | 0,0 % / 0,5 % |
| fp16 | 1,28 GB | 3,07 % | 6,44 % | 0,0 % / 0,5 % |
| 8bit | 755,6 MB | 3,07 % | 5,45 % | 0,2 % / 1,5 % |
| 6bit (experimental) | 616,8 MB | 3,07 % | 7,92 % | 0,4 % / 2,6 % |
| 4bit (experimental) | 478,0 MB | 4,80 % | 15,84 % | 6,0 % / 9,7 % |

El original PyTorch reporta WER 3,07 % y CER 6,44 % en la misma evaluacion. No se han publicado en la informacion disponible resultados comparativos con otros modelos ASR (MLS, LibriSpeech, FLEURS u otros).

## Requisitos de hardware

- VRAM/ memoria unificada estimada: entre 0,5 GB (4bit) y 1,3 GB (bf16/fp16) solo para pesos; anadir margen para buffers de audio y runtime de MLX.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- No esta pensado para GPU NVIDIA/AMD en esta build; para CUDA se debe usar el modelo original de NVIDIA.
- Cabe en cualquier Mac con memoria unificada de 8 GB o superior, incluso con la build bf16.
- Despliegue: libreria mlx-audio; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron 3.5 ASR Streaming 0.6B MLX (esta ficha) | 0,6 B | streaming cache-aware | 40 pares idioma-localidad | openmdw-1.1 | Hugging Face, MLX |
| Nemotron 3.5 ASR Streaming 0.6B (original NVIDIA) | 0,6 B | streaming cache-aware | 40 pares idioma-localidad | openmdw-1.1 | Hugging Face, PyTorch |
| Whisper large-v3 (referencia de la categoria) | 1,55 B | ventana de 30 s, no streaming nativo | multilingue | MIT | Hugging Face, multiples runtimes |
| Parakeet/Canary de NVIDIA (familia ASR) | variable | variable | variable | variable | Hugging Face |

La comparativa con Whisper y otros modelos de NVIDIA es orientativa: no se dispone en la informacion proporcionada de resultados de benchmarks cruzados que permitan afirmar superioridad en WER. La ventaja concreta de esta build es la ejecucion en Apple Silicon y el modo streaming nativo.

## Limitaciones y advertencias

- Las builds de 6bit y 4bit estan marcadas como experimentales por el autor: el 4bit sube el WER a 4,80 % y el CER a 15,84 %, con un 6,0 % de palabras distintas frente al original.
- Es una conversion de terceros (moonbox-dev), no oficial de NVIDIA; para produccion conviene validar contra el modelo original.
- Solo funciona en el ecosistema MLX/Apple Silicon; no es portable a CUDA sin volver al modelo original.
- Riesgo de alucinacion y errores en audio con ruido, acentos no cubiertos o solapamiento de hablantes; no se documentan en la informacion disponible los sesgos especificos.
- La cobertura de 40 pares idioma-localidad proviene de la model card del autor; no se detalla el rendimiento por idioma.
- Licencia openmdw-1.1: conviene revisar los terminos en el enlace oficial antes de uso comercial.
- No se documentan requisitos de latencia ni throughput, por lo que las garantias en tiempo real deben medirse en el hardware objetivo.
- El repo ocupa 4,4 GB porque incluye todas las precisiones; descargar solo la carpeta de la precision deseada.

## Enlaces

- Repo MLX en Hugging Face: https://huggingface.co/moonbox-dev/nemotron-3.5-asr-streaming-0.6b-MLX
- Modelo base original: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Paper de referencia FastConformer (arXiv:2305.05084): https://arxiv.org/abs/2305.05084
- Paper de referencia RNNT/streaming (arXiv:2312.17279): https://arxiv.org/abs/2312.17279

# drakulavich/parakeet-tdt-0.6b-ultra-onnx

## Resumen

`drakulavich/parakeet-tdt-0.6b-ultra-onnx` es una exportacion a ONNX del modelo de reconocimiento automatico del habla (ASR) Parakeet Ultra 0.6B, un post-entrenamiento de `nvidia/parakeet-tdt-0.6b-v3` realizado por moondream y redistribuido por el usuario drakulavich como copia fijada para su proyecto kesha-voice-kit. El repositorio mantiene los grafos ONNX de `istupakov/parakeet-tdt-0.6b-v3-onnx` con todos los inicializadores sustituidos por los pesos de Parakeet Ultra, de modo que nombres de fichero, tensores, E/S y comportamiento DirectML son identicos a la exportacion v3 y carga en onnx-asr y WinSTT sin cambios.

El modelo emplea la arquitectura Token-and-Duration Transducer (TDT) con aproximadamente 0,6 mil millones de parametros (600M) y decodificador conjunto, orientada a transcripcion de voz de alta precision. El repo ocupa 3,2 GB e incluye variantes en fp32, fp16 e int8 dinamico, ademas de un `encoder-model.int8.onnx` propio del autor (655 MB) cuantizado con onnxruntime 1.31.1 que reduce el pico de memoria de 2,5 GB a 1,1 GB con una degradacion minima de WER (FLEURS `ru_ru` 4,74 % frente a 4,59 % en fp32).

Su relevancia radica en que ofrece una alternativa ONNX portable, ejecutable en CPU x86 sin VNNI y en DirectML, de un modelo ASR competitivo de NVIDIA con licencia permisiva CC-BY-4.0, lo que facilita su integracion en aplicaciones de escritorio y pipelines de voz sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Token-and-Duration Transducer (TDT), encoder convolucional + decoder joint; exportada a ONNX |
| Parametros totales | ~0,6B (0.6b) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32, fp16 (pesos fp16, E/S fp32) e int8 dinamico (QUInt8 per-tensor); ademas `encoder-model.int8.onnx` con QUInt8 per-channel y 29 nodos Conv en fp32 |
| Idiomas soportados | no disponibles (medidas en kesha sobre FLEURS `ru_ru` y `en_us`; el modelo base v3 es multilingue segun NVIDIA) |
| Licencia | cc-by-4.0 |
| Formato de pesos | ONNX (`.onnx` + `encoder-model.onnx.data` en fp32) |

## Arquitectura y entrenamiento

Parakeet Ultra 0.6B deriva de `nvidia/parakeet-tdt-0.6b-v3`, un modelo ASR de arquitectura RNN-T con decodificacion Token-and-Duration (TDT): el encoder procesa el audio mediante convoluciones depthwise y capas LSTM, y el decoder joint predice simultaneamente el token y la duracion, lo que reduce la longitud de la secuencia decodificada frente a un RNN-T clasico. El modelo base fue entrenado por NVIDIA; moondream realizo un post-entrenamiento sobre ese checkpoint y drakulavich exporto los pesos resultantes a grafos ONNX obtenidos de `istupakov/parakeet-tdt-0.6b-v3-onnx`.

La exportacion reemplaza cada inicializador por los pesos de Parakeet Ultra, vuelve a plegar las BatchNorm en las convoluciones depthwise y reordena las puertas LSTM al orden de ONNX. El mapeo se valido reproduciendo los inicializadores de la exportacion v3 a partir del checkpoint de NVIDIA con un error relativo maximo de 1,3e-7, lo que garantiza equivalencia numerica con el modelo original. No se incluye en la exportacion la cabeza de VAD del checkpoint fuente. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla (transcripcion speech-to-text) con modelo TDT de 600M de parametros.
- Decodificacion joint con prediccion de duracion, que acelera la inferencia al emitir varios tokens por paso.
- Ejecucion portable en ONNX Runtime: CPU x86, CPUs sin VNNI (con la variante unsigned int8 del autor) y GPUs via DirectML.
- Compatibilidad directa con `onnx-asr` y WinSTT sin adaptar los archivos.
- Variantes de cuantizacion para equilibrar memoria (1,1 GB de pico con int8 frente a 2,5 GB en fp32).
- Capacidades multilingues: la model card no lista idiomas explicitos, pero el modelo base v3 de NVIDIA es multilingue y en kesha se miden FLEURS `ru_ru` y `en_us`.
- No incluye soporte de tool calling, agentes, vision ni audio generativo; es un modelo exclusivamente ASR.

## Casos de uso

- Aplicaciones de escritorio de dictado y transcripcion offline: con los grafos ONNX en fp16 o int8 el modelo corre en CPU o DirectML sin CUDA, lo que permite empaquetar transcripcion en tiempo real en herramientas nativas para Windows y Linux.
- Transcripcion de subtitulos y notas de reunion: el checkpoint optimizado por moondream mantiene la precision del v3 de NVIDIA (WER FLEURS `en_us` 4,84 %/4,92 % y `ru_ru` 4,59 %/4,74 % segun precision) dentro de un presupuesto de memoria de 1,1–2,5 GB.
- Pipelines de voz en produccion con recursos limitados: servidores x86 sin VNNI pueden usar `encoder-model.int8.onnx` (655 MB) junto con el decoder joint en fp32, evitando el fallo de la variante int8 signed que devolvia texto vacio.
- Integracion en kits de desarrollo de voz como kesha-voice-kit: al fijar una revision concreta (99b09f030a5a6efeaa13cf2cf54592100ce2c3f1) se evitan roturas por cambios en el upstream.
- Investigacion ASR multilingue: permite comparar variantes de cuantizacion (fp32 frente a int8, signed frente a QUInt8) sobre corpus como FLEURS sin reentrenar.
- Aplicaciones en navegador o entornos WebAssembly/ONNX donde no se dispone de GPU: los grafos ONNX simplifican el despliegue frente a dependencias CUDA o TensorRT.
- Evaluacion rapida de modelos de voz con onnx-asr: los nombres y E/S identicos a la exportacion v3 permiten intercambiar pesos manteniendo el codigo de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks exhaustivos en la informacion disponible. El unico dato cuantitativo aportado en la model card son las mediciones de WER de kesha sobre FLEURS:

| Metrica (kesha) | fp32 | int8 propio (`encoder-model.int8.onnx`) | Diferencia |
|---|---|---|---|
| WER FLEURS `ru_ru` | 4,59 % | 4,74 % | +0,15 pp |
| WER FLEURS `en_us` | 4,84 % | 4,92 % | +0,08 pp |
| Pico de memoria | 2,5 GB | 1,1 GB | -1,4 GB |

No hay cifras de MMLU, HumanEval ni otros benchmarks al ser un modelo exclusivamente ASR.

## Requisitos de hardware

- Pico de memoria en inferencia: 2,5 GB con fp32 y 1,1 GB con `encoder-model.int8.onnx` (mediciones de kesha), segun arquitectura y batch.
- Tamano de ficheros: `encoder-model.int8.onnx` 655 MB; el repo completo 3,2 GB (fp32 con datos externos, fp16 e int8).
- CPU: puede ejecutarse enteramente en CPU x86, incluidos procesadores sin VNNI (la cuantizacion QUInt8 evita el problema de la variante signed de 8 bits).
- GPU: compatible con DirectML; la model card no lista GPUs recomendadas ni requisitos de VRAM especificos.
- Consumer GPU: por el tamano de pesos (0,6B) cabe en cualquier GPU de consumo moderna, pero los requisitos exactos no constan en la informacion disponible.
- Despliegue: onnxruntime (incluido onnxruntime 1.31.1 usado para cuantizar), onnx-asr y WinSTT de forma nativa; no se documentan otras vias como vLLM, llama.cpp ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | WER FLEURS (en_us / ru_ru) | Licencia | Formatos |
|---|---|---|---|---|---|
| `drakulavich/parakeet-tdt-0.6b-ultra-onnx` | ~0,6B | no disponible | 4,84 % fp32 / 4,92 % int8 (en_us); 4,59 % / 4,74 % (ru_ru) | CC-BY-4.0 | ONNX fp32, fp16, int8 |
| `Masterx/parakeet-tdt-0.6b-ultra-onnx` (upstream copiado) | ~0,6B | no disponible | no disponible | CC-BY-4.0 | ONNX (fp32 byte a byte) |
| `istupakov/parakeet-tdt-0.6b-v3-onnx` | ~0,6B | no disponible | no disponible | CC-BY-4.0 (heredada de NVIDIA) | ONNX (grafo base) |
| `nvidia/parakeet-tdt-0.6b-v3` | ~0,6B | no disponible | no disponible | CC-BY-4.0 | Checkpoint NVIDIA (safetensors segun repo original; no confirmado) |

La comparativa de rendimiento con otras familias ASR (Whisper, Wav2Vec 2.0, Conformer) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluaciones de robustez fuera de FLEURS en dos idiomas.
- Riesgo de alucinacion y de transcripciones incorrectas en audio ruidoso o con acento no evaluado; los WER reportados solo cubren `ru_ru` y `en_us`.
- No se incluye la cabeza de VAD del checkpoint fuente, por lo que la deteccion de actividad de voz debe resolverse aparte.
- La cuantizacion signed int8 del encoder producia texto vacio en CPUs x86 sin VNNI; el autor sustituyo ese fichero por una variante QUInt8 per-channel. Otros consumidores que usen el `encoder-model.int8.onnx` original de Masterx pueden verse afectados.
- Las cifras de WER y memoria corresponden a mediciones internas de kesha, no a una evaluacion independiente del repositorio.
- Licencia CC-BY-4.0: permite uso comercial pero exige atribucion a moondream y a NVIDIA (`nvidia/parakeet-tdt-0.6b-v3`) y al exporter original; la copia no es el modelo de referencia para citas academicas.
- El repositorio no publica el idioma o el alcance multilingue de forma explicita; conviene verificar el soporte de cada idioma en el modelo v3 original.
- Los ficheros fp32 son byte a byte los del revision `99b09f030a5a6efeaa13cf2cf54592100ce2c3f1`, pero el `encoder-model.int8.onnx` propio del autor no proviene del upstream y debe validarse con su SHA-256 `8124da5362adb8d340a02c0a7a4d5f02946592401651a3f3e75beb6f245181f1`.
- El modelo es solo ASR: no hay tool calling, agentes, vision ni generacion de texto general.

## Enlaces

- Hugging Face: https://huggingface.co/drakulavich/parakeet-tdt-0.6b-ultra-onnx
- Repositorio upstream copiado: https://huggingface.co/Masterx/parakeet-tdt-0.6b-ultra-onnx/tree/99b09f030a5a6efeaa13cf2cf54592100ce2c3f1
- Modelo base de NVIDIA: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- Post-entrenamiento de moondream: https://huggingface.co/moondream/parakeet-ultra
- Exportacion ONNX de referencia: https://huggingface.co/istupakov/parakeet-tdt-0.6b-v3-onnx
- onnx-asr: https://github.com/istupakov/onnx-asr
- kesha-voice-kit: https://github.com/drakulavich/kesha-voice-kit
- Issare de fijado de descarga: https://github.com/drakulavich/kesha-voice-kit/issues/1740
- Mediciones de cuantizacion: https://github.com/drakulavich/kesha-voice-kit/issues/1767

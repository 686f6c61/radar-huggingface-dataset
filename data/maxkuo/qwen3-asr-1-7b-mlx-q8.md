# Maxkuo/Qwen3-ASR-1.7B-mlx-q8

## Resumen
Qwen3-ASR-1.7B-mlx-q8 es una cuantizacion en 8 bits del modelo de reconocimiento automatico del habla Qwen/Qwen3-ASR-1.7B, publicada por el usuario Maxkuo para la libreria MLX de Apple. El artefacto convierte cada capa lineal y de embedding del decodificador de texto y del codificador de audio a enteros de 8 bits con tamano de grupo 64, manteniendo el resto de tensores flotantes en float16. El resultado reduce el peso de descarga de 4,4 GB (fp16) a 2,0 GB sin perdida de calidad medible en la evaluacion aportada.

El modelo esta pensado para inferencia en Apple Silicon a traves del paquete mlx-qwen3-asr (version 0.4.1 o superior), que reimplementa Qwen3-ASR desde cero en MLX sin depender de PyTorch ni de transformers. Esta orientado a transcripcion de voz multilingue (diez idiomas: ingles, chino, japones, coreano, aleman, frances, espanol, ruso, arabe e hindi) en equipos Mac, tanto en linea de comandos como en modo servidor HTTP. Su relevancia actual radica en que permite ejecutar un modelo ASR de 1.700 millones de parametros en hardware de consumo con marcas de tiempo por palabra y decodificacion especulativa opcional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo ASR con codificador de audio y decodificador de texto, segun la model card) |
| Parametros totales | 1,7 mil millones (segun el identificador del modelo base) |
| Parametros activos | No disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 8 bits, cuantizacion afin con group size 64 (mlx.nn.quantize); tensores flotantes en float16 |
| Idiomas soportados | en, zh, ja, ko, de, fr, es, ru, ar, hi (10 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Pesos MLX cuantizados (libreria mlx); tamano del repo 2,2 GB; descarga 2,0 GB |

## Arquitectura y entrenamiento
El artefacto deriva del modelo base Qwen/Qwen3-ASR-1.7B, que combina un codificador de audio y un decodificador de texto; la model card no detalla la arquitectura interna del modelo original, ni el volumen de tokens de entrenamiento, ni la composicion del dataset, ni si se aplico RLHF o DPO.

La innovacion de esta variante es el proceso de cuantizacion: se aplica cuantizacion afin a 8 bits con group size 64 sobre todas las capas `Linear` y `Embedding` del decodificador de texto y del codificador de audio. El resto de tensores (escalas, sesgos, normalizaciones y el stem convolucional) permanece en float16, de modo que la inferencia se ejecuta de principio a fin en float16. La matriz `lm_head` esta atada a los embeddings de tokens del modelo fuente y no se almacena duplicada; el cargador la vuelve a atar en tiempo de carga. La decodificacion especulativa es posible mediante el modelo borrador Qwen3-ASR-1.7B-EchoDraft, que segun la model card acelera la decodificacion 2,1 veces en un Apple M5.

## Capacidades
- Reconocimiento automatico del habla multilingue en 10 idiomas (en, zh, ja, ko, de, fr, es, ru, ar, hi).
- Generacion de marcas de tiempo a nivel de palabra mediante la opcion `--timestamps`.
- Ejecucion en modo servidor HTTP con `mlx-qwen3-asr serve`.
- Compatibilidad con el paquete `mlx-qwen3-asr` (Python) y con su interfaz de linea de comandos.
- Decodificacion especulativa opcional con el modelo borrador EchoDraft.
- No se describen en la informacion disponible capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento explicito.
- No disponible: capacidades de diarizacion de locutores, puntuacion o traduccion automatica.

## Casos de uso
- Transcripcion de reuniones en un Mac: el modelo puede transcribir audio en diez idiomas y devolver marcas de tiempo por palabra, lo que permite generar actas segmentadas y subtitulos sin servicios en la nube.
- Subtitulacion de video con marcas de tiempo: la opcion `--timestamps` genera alineaciones palabra a palabra aptas para archivos SRT en flujos de edicion sobre Apple Silicon.
- Servicio de transcripcion interno: el modo servidor HTTP expone el modelo como API local, adecuado para integrar requisitos de soberania de datos en pipelines de documentacion.
- Procesamiento por lotes de notas de voz: al pesar 2,0 GB y ejecutarse en MLX, se puede automatizar la transcripcion de conjuntos de audios archivados en un Mac de escritorio.
- Evaluacion comparativa de calidad ASR: el artefacto sirve como referencia cuantizada frente a fp16 para reproducir las metricas WER/CER en LibriSpeech test-clean (1,94 % WER y 0,57 % CER identicos al modelo original en 100 clips equilibrados por locutor).
- Prototipado de aplicaciones de voz en local: la API de Python (`mlx_qwen3_asr.transcribe`) permite integrar el modelo en asistentes o prototipos sin enviar audio a servidores externos.
- Decodificacion acelerada en tiempo real: combinado con EchoDraft, la decodificacion 2,1 veces mas rapida en M5 facilita transcripcion casi en directo en equipos portatiles.

## Benchmarks y rendimiento

| Modelo | WER | CER |
|---|---:|---:|
| Qwen/Qwen3-ASR-1.7B (fp16) | 1,94 % | 0,57 % |
| Qwen3-ASR-1.7B-mlx-q8 (8 bits, group size 64) | 1,94 % | 0,57 % |

Datos medidos en LibriSpeech test-clean con 100 clips equilibrados por locutor, decodificacion voraz, en Apple M4 Pro con MLX 0.30.6. Segun la model card, las hipotesis son identicas a fp16 en los 100 clips. En la matriz de cuantizacion del repositorio para el modelo 0.6B, la variante de 8 bits es aproximadamente 2,4 veces mas rapida que fp16 en un clip de 10 segundos. No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Descarga de 2,0 GB (frente a 4,4 GB en fp16), ejecutable en memoria unificada de Apple Silicon.
- Requiere Apple Silicon y la libreria MLX; no se describe compatibilidad con GPU CUDA, ROCm ni CPU de otras plataformas.
- El paquete `mlx-qwen3-asr` debe ser version 0.4.1 o superior.
- Opciones de despliegue: linea de comandos `mlx-qwen3-asr`, API de Python `mlx_qwen3_asr`, y servidor HTTP `mlx-qwen3-asr serve`.
- Latencia: en M4 Pro, la versiOn de 8 bits es unas 2,4 veces mas rapida que fp16 para un clip de 10 s (dato de la matriz de cuantizacion con el modelo 0.6B); con EchoDraft se indica una decodificacion 2,1 veces mas rapida en M5.
- VRAM: no disponible (no se publican cifras de memoria en uso).
- No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Contexto | Licencia | Calidad ASR | Hardware |
|---|---|---|---|---|---|---|
| Qwen3-ASR-1.7B-mlx-q8 | 1,7 M | MLX 8 bits | No disponible | Apache-2.0 | 1,94 % WER (LibriSpeech test-clean, 100 clips) | Apple Silicon |
| Qwen/Qwen3-ASR-1.7B (fp16) | 1,7 M | fp16 | No disponible | Apache-2.0 | 1,94 % WER (mismos 100 clips) | GPU con soporte PyTorch/transformers |
| Qwen3-ASR-1.7B-EchoDraft | No disponible (borrador) | No disponible | No disponible | No disponible | Modelo auxiliar para decodificacion especulativa | Apple Silicon |

## Limitaciones y advertencias
- La evaluacion de calidad se limita a LibriSpeech test-clean con 100 clips y decodificacion voraz; no hay datos publicados en otros dominios (ruido, acentos, conversacional) ni en los otros nueve idiomas.
- No se proporcionan resultados de WER/CER por idioma, por lo que el rendimiento en zh, ja, ko, de, fr, es, ru, ar o hi no esta verificado en la informacion disponible.
- El artefacto esta restringido a MLX/Apple Silicon; no funcionara directamente en GPU NVIDIA o CPU Linux.
- No se describen sesgos, riesgo de alucinacion ni limitaciones de contexto en la model card.
- Licencia Apache-2.0 heredada del modelo fuente, sin restricciones adicionales declaradas para uso comercial.
- El repositorio tiene solo 45 descargas y 0 me gusta; su ecosistema de mantenimiento depende del proyecto `mlx-qwen3-asr` de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-mlx-q8
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo borrador EchoDraft: https://huggingface.co/Maxkuo/Qwen3-ASR-1.7B-EchoDraft
- Repositorio mlx-qwen3-asr: https://github.com/moona3k/mlx-qwen3-asr
- Referencia de artefacto fuente: https://huggingface.co/moona3k/mlx-qwen3-asr-1.7b-8bit

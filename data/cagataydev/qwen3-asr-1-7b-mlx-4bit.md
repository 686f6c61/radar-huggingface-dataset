# cagataydev/qwen3-asr-1.7b-mlx-4bit

## Resumen

Qwen3-ASR-1.7B en formato MLX 4-bit es una cuantizacion del modelo de reconocimiento automatico del habla Qwen3-ASR-1.7B desarrollado por el equipo Qwen de Alibaba. Esta version concreta la publica el usuario cagataydev y convierte los pesos originales al formato MLX de Apple con cuantizacion de 4 bits, lo que reduce el peso del repositorio a 1,6 GB (1603 MB segun la model card) frente a los 2463 MB de la variante de 8 bits del mismo autor. El objetivo es permitir la transcripcion de voz en hardware Apple Silicon, incluidos dispositivos iOS, mediante la libreria mlx-audio.

El modelo resuelve el problema de la transcripcion de voz a texto multilingue en entornos locales de Apple, sin depender de servicios en la nube. La model card reporta evaluaciones sobre las primeras 100 muestras del test set de FLEURS en turco e ingles, con una tasa de error por palabra (WER) del 10,0 % en turco y del 3,5 % en ingles para esta version de 4 bits, frente al 7,7 % y 3,0 % del modelo original sin cuantizar.

Es relevante para desarrolladores que necesitan STT offline en Mac, iPad o iPhone con un consumo de memoria contenido. La licencia Apache 2.0 del modelo base se mantiene. No se dispone de informacion sobre idiomas soportados mas alla de los evaluados (turco e ingles) ni sobre arquitectura interna, datos de entrenamiento o benchmarks publicados por el autor original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen3-ASR-1.7B; arquitectura interna no detallada en la informacion disponible) |
| Parametros totales | 1.7B (segun el nombre del modelo base; recuento sin verificar) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits (esta version); existe variante de 8 bits del mismo autor |
| Idiomas soportados | no disponible oficialmente; evaluado en turco e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX (safetensors); tamano del repo 1,6 GB |
| Libreria | mlx, mlx-audio |
| Pipeline | automatic-speech-recognition |
| Modelo base | Qwen/Qwen3-ASR-1.7B |
| Relacion con el base | quantized |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen3-ASR-1.7B en la informacion proporcionada. Se trata de un modelo de reconocimiento automatico del habla (speech-to-text) del que la model card solo indica el nombre, el tamano nominal de 1.7B parametros y la licencia Apache 2.0. No se detallan el tipo de encoder de audio, el decoder de texto, el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF, DPO u otras.

La aportacion de esta ficha concreta es la conversion a MLX y la cuantizacion a 4 bits realizada por cagataydev. La model card indica que la deteccion de idioma la realiza el propio modelo. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El proceso de cuantizacion introduce una degradacion medible: el WER en turco pasa del 7,7 % (original) al 10,0 % (4 bits), y en ingles del 3,0 % al 3,5 %.

## Capacidades

- Reconocimiento automatico del habla (speech-to-text) a partir de ficheros de audio.
- Deteccion automatica del idioma: la model card indica que el idioma lo detecta el propio modelo.
- Transcripcion multilingue: evaluado en turco e ingles; el conjunto completo de idiomas soportados no esta disponible.
- Ejecucion local en hardware Apple mediante MLX y mlx-audio.
- Integracion en aplicaciones iOS segun las etiquetas del repositorio.
- Generacion de transcripcion con puntuacion y mayusculas (la evaluacion las ignora al medir, pero el modelo las produce).
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion de reuniones en Mac: cargar el modelo con mlx-audio y procesar grabaciones locales sin enviar audio a la nube, aprovechando el peso reducido de 1603 MB para mantenerlo en memoria durante la sesion.
- Subtitulado de video en turco e ingles: generar transcripciones con el modelo y sincronizarlas posteriormente; el WER medido (10,0 % en turco, 3,5 % en ingles) es aceptable para subtitulos revisables por humanos.
- Dictado en aplicaciones iOS: integrar el modelo en una app nativa de Apple gracias al soporte MLX y al tamano contenido, permitiendo dictado offline en el dispositivo.
- Notas de voz a texto en dispositivos con memoria limitada: la version de 4 bits ocupa menos que la de 8 bits (1603 MB frente a 2463 MB), lo que la hace adecuada para equipos con RAM ajustada.
- Prototipado rapido de pipelines ASR: usar la API `mlx_audio.stt.load` para validar un flujo de transcripcion en minutos antes de decidir entre la version de 4 bits y la de 8 bits segun el equilibrio precision/memoria.
- Procesamiento por lotes de audio en local: transcribir colecciones de clips en un Mac sin coste por API, aceptando la ligera perdida de precision de la cuantizacion.
- Investigacion en ASR comparada: usar esta version como referencia cuantizada para estudiar el impacto de la cuantizacion 4-bit frente al modelo original y al de 8 bits.

## Benchmarks y rendimiento

La model card reporta la tasa de palabras erroneas (WER, menor es mejor) medida con mlx-audio 0.6.10 sobre las primeras 100 muestras de cada test set de FLEURS (frases leidas, audio limpio), con idioma detectado por el modelo, ignorando mayusculas y puntuacion:

| Version | Turco (WER) | Ingles (WER) |
|---|---|---|
| Original sin cuantizar | 7,7 % | 3,0 % |
| 8 bits | 7,8 % | 2,9 % |
| 4 bits (esta version) | 10,0 % | 3,5 % |

La propia model card advierte que, con solo 100 clips, las diferencias de aproximadamente un punto pueden deberse al azar. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que se trata de un modelo ASR y no de un modelo de lenguaje general.

## Requisitos de hardware

- VRAM/memoria unificada estimada: alrededor de 1,6 GB para los pesos en 4 bits (1603 MB segun la model card); la memoria real de inferencia es superior por el estado de activaciones y el buffer de audio, aunque no se especifica en la informacion disponible.
- Hardware objetivo: Apple Silicon (chips M-series) mediante MLX; tambien dispositivos iOS segun las etiquetas del repositorio.
- GPU NVIDIA (A100, H100, RTX 4090): no es el objetivo de esta version, que esta empaquetada para MLX; para CUDA habria que usar el modelo original o convertirlo.
- Cabe en GPU de consumo Apple: si, en cualquier Mac con Apple Silicon, dado el tamano reducido de los pesos.
- Opciones de despliegue: mlx-audio (API `mlx_audio.stt.load`); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Cuantizacion | WER turco | WER ingles | Licencia | Formato |
|---|---|---|---|---|---|---|
| cagataydev/qwen3-asr-1.7b-mlx-4bit (esta ficha) | 1.7B | 4 bits | 10,0 % | 3,5 % | Apache 2.0 | MLX |
| cagataydev/qwen3-asr-1.7b-mlx-8bit | 1.7B | 8 bits | 7,8 % | 2,9 % | Apache 2.0 | MLX |
| Qwen/Qwen3-ASR-1.7B (original) | 1.7B | sin cuantizar | 7,7 % | 3,0 % | Apache 2.0 | safetensors (original) |

La comparativa se limita a las tres variantes documentadas en la informacion disponible. No se dispone de datos de otros modelos ASR comparables (Whisper, etc.) en la informacion proporcionada para establecer una comparacion con cifras verificables.

## Limitaciones y advertencias

- La cuantizacion a 4 bits degrada la precision: el WER en turco sube del 7,7 % al 10,0 % respecto al original, una perdida de 2,3 puntos porcentuales.
- Las metricas se basan en solo 100 clips de FLEURS por idioma; la propia model card advierte que diferencias de un punto pueden ser ruido estadistico.
- La evaluacion usa audio limpio de frases leidas; el rendimiento en audio real (ruido, acentos, habla espontanea) no esta documentado.
- Solo se han evaluado turco e ingles; el resto de idiomas soportados por el modelo base no esta disponible en la informacion proporcionada.
- No se detalla el comportamiento del modelo ante sesgos, alucinaciones en transcripcion o limitaciones de contexto/duracion de audio.
- Esta version esta empaquetada para MLX; no es directamente usable en CUDA, vLLM o llama.cpp sin conversion adicional.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar los terminos del modelo base Qwen3-ASR-1.7B por si hubiera condiciones adicionales no reflejadas en la informacion disponible.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni validacion independiente de las cifras.

## Enlaces

- Repositorio de esta version: https://huggingface.co/cagataydev/qwen3-asr-1.7b-mlx-4bit
- Variante de 8 bits del mismo autor: https://huggingface.co/cagataydev/qwen3-asr-1.7b-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B

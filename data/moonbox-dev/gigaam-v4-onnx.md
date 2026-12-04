# moonbox-dev/GigaAM-v4-ONNX

## Resumen

GigaAM-v4-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla GigaAM-v4, desarrollado originalmente por Sber (ai-sage) y empaquetado por moonbox-dev para su ejecucion en dispositivos mediante ONNX Runtime. El modelo base es un reconocedor RNN-T de arquitectura Zapformer con 238 millones de parametros, entrenado sobre 7 millones de horas de audio y capaz de transcribir ruso e ingles. Esta version ONNX resuelve el problema de desplegar el modelo fuera del ecosistema PyTorch, permitiendo inferencia en CPU, CUDA y DirectML con un pipeline minimo en numpy.

El repositorio ofrece dos precisiones: fp16 (con almacenamiento fp16 y calculo fp32) e int4 (MatMuls en 4 bits y convoluciones en int8). La version fp16 mantiene exactamente los mismos resultados que el modelo original en el conjunto de evaluacion (WER de 2,19 % en ingles y 3,84 % en ruso, con las 700 transcripciones identicas), mientras que la int4 sacrifica una pequena fraccion de precision a cambio de reducir el encoder de 477 MB a 155 MB. El modelo base incorpora dos cabezas de salida: una "e2e" con texto formateado, puntuacion y mayusculas, y otra "raw" con texto plano en minusculas.

La relevancia de esta ficha radica en que permite integrar un ASR bilingue de calidad en entornos sin GPU dedicada o con requisitos estrictos de tamano, manteniendo la licencia MIT del modelo original y un pipeline de inferencia autocontenido que solo depende de numpy, onnxruntime, sentencepiece y soundfile.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer con decodificacion RNN-T (transducer) |
| Parametros totales | 238 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (audio de entrada completo por llamada; sin streaming en este port) |
| Tipos de cuantizacion | fp16 (almacenamiento fp16, calculo fp32) e int4 (MatMuls 4 bits, convoluciones int8) |
| Idiomas soportados | Ruso e ingles |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos encoder.onnx y advance.onnx) mas tokenizadores SentencePiece |
| Entrada de audio | 16 kHz mono, log-mel de 64 bandas HTK, hop de 10 ms |
| Tamano del encoder | 477,3 MB (fp16) / 155,6 MB (int4) |
| Tamano del repo | 0,6 GB |

## Arquitectura y entrenamiento

El modelo base GigaAM-v4 es un reconocedor RNN-T construido sobre un encoder Zapformer, una variante de transformer disenada para secuencias de audio. La entrada son caracteristicas log-mel de 64 bandas HTK calculadas con ventanas Hann periodicas de 320 muestras cada 160 muestras (sin centrado), con logaritmo natural limitado al rango [1e-9, 1e9]. El encoder produce proyecciones por cabeza de salida y el decodificador RNN-T realiza una decodificacion greedy de ambas cabezas simultaneamente, con un maximo de 10 simbolos por frame.

El modelo original fue preentrenado sobre 7 millones de horas de audio segun la model card del autor. No se detalla en la informacion disponible la composicion exacta del dataset, el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO (poco habituales en ASR). La innovacion principal de este port es la exportacion mediante el propio exportador de contexto completo del modelo (`to_onnx` en `modeling_gigaam.py`), que separa la inferencia en dos grafos: `encoder.onnx` (audio a proyecciones de ambas cabezas) y `advance.onnx` (bucle de decodificacion greedy RNN-T). El pipeline en Python gestiona las caracteristicas, el prompt y el bucle de decodificacion.

## Capacidades

- Reconocimiento automatico del habla en ruso e ingles con un unico modelo bilingue.
- Doble salida: cabeza "e2e" con texto formateado (puntuacion y mayusculas) y cabeza "raw" con texto plano en minusculas.
- Decodificacion RNN-T greedy integrada en el grafo ONNX `advance.onnx`, con hasta 10 simbolos por frame.
- Inferencia en CPU, CUDA y DirectML mediante ONNX Runtime.
- Ejecucion en dispositivo (on-device) gracias al reducido tamano del encoder en int4 (155,6 MB).
- Procesamiento de clips completos en una sola llamada al encoder.
- No incluye soporte de streaming en este port (el VAD del modelo original para `transcribe_longform` no esta portado).
- No dispone de tool calling, capacidades de agente ni vision; es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones y notas de voz en ruso e ingles: el modelo procesa el clip completo en una llamada al encoder y devuelve texto con puntuacion mediante la cabeza e2e, adecuado para generar actas automaticas sin infraestructura GPU.
- Subtitulado de contenido audiovisual bilingue: la salida "raw" en minusculas facilita el post-procesado para generar subtitulos SRT, y la salida "e2e" sirve para subtitulos con formato directo.
- Asistentes de voz en aplicaciones de escritorio: con ONNX Runtime y DirectML se puede ejecutar en Windows sin GPU dedicada, integrando el reconocimiento en tiempo casi real (RTF 0.012 en CUDA para el build fp16).
- Transcripcion en dispositivos moviles o embebidos: la variante int4 de 155,6 MB cabe en memoria de dispositivos con recursos limitados, manteniendo un WER de 2,31 % en ingles y 4,36 % en ruso.
- Procesamiento por lotes de archivos de audio en servidores CPU: el pipeline basado en numpy y onnxruntime permite desplegar el ASR en contenedores sin dependencias de PyTorch ni CUDA.
- Investigacion en ASR y evaluacion de cuantizacion: el repositorio incluye metricas comparativas entre fp16 e int4 (WER y porcentaje de palabras leidas de forma distinta), util para estudiar el impacto de la cuantizacion en modelos transducer.
- Transcripcion de llamadas de atencion al cliente en centros bilingues: al soportar ruso e ingles con un solo modelo, simplifica el enrutamiento y el analisis posterior de conversaciones.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de evaluacion de Moonbox (400 utterances de LibriSpeech test-clean de los 40 hablantes, mas 200 utterances de AISHELL-1 para modelos que hablan chino):

| Precision | WER ingles | WER ruso | Transcripciones identicas al original | RTF (CUDA) |
|---|---|---|---|---|
| Original PyTorch | 2,19 % | 3,84 % | referencia | 0,028 |
| fp16 (almacenamiento fp16, calculo fp32) | 2,19 % | 3,84 % | 700 de 700 | 0,012 |
| int4 (MatMuls 4 bits, conv. int8) | 2,31 % | 4,36 % | 464 de 700 (0,88 % / 1,56 % de palabras distintas) | 0,012 |

La version fp16 reproduce exactamente las transcripciones del modelo original y ademas duplica la velocidad de inferencia en CUDA (RTF 0,012 frente a 0,028). La version int4 introduce una degradacion moderada: 0,12 puntos de WER en ingles y 0,52 en ruso, con un 33,7 % de transcripciones que difieren en al menos una palabra.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB para el encoder fp16 (477,3 MB) y alrededor de 200-300 MB para int4 (155,6 MB), mas los buffers de activacion.
- GPU recomendadas: cualquier GPU compatible con CUDA u ONNX Runtime GPU; el modelo es lo suficientemente pequeno para tarjetas de gama baja. En CPU funciona sin GPU dedicada.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) e incluso en iGPU mediante DirectML.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, DirectML) con el `pipeline.py` incluido; requiere numpy, onnxruntime u onnxruntime-gpu, sentencepiece y soundfile.
- Latencia y throughput: RTF de 0,012 en CUDA para fp16 e int4 (aproximadamente 83 veces mas rapido que tiempo real); el RTF en CPU no se especifica en la informacion disponible.
- Almacenamiento: el repositorio completo ocupa 0,6 GB; cada precision ocupa aproximadamente 0,5 GB (fp16) o 0,17 GB (int4).

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato | Licencia | WER (referencia) |
|---|---|---|---|---|---|
| GigaAM-v4-ONNX (este) | 238 M | Ruso, ingles | ONNX | MIT | 2,19 % EN / 3,84 % RU (fp16) |
| GigaAM-v4 (original) | 238 M | Ruso, ingles | PyTorch | MIT | 2,19 % EN / 3,84 % RU |
| Whisper large-v3 | 1.550 M | Multilingue (99 idiomas) | PyTorch, ONNX, GGML | MIT | no disponible en esta ficha |
| Whisper small | 244 M | Multilingue (99 idiomas) | PyTorch, ONNX, GGML | MIT | no disponible en esta ficha |

Frente al modelo original, la version ONNX ofrece el mismo rendimiento con el doble de velocidad en CUDA y la posibilidad de ejecucion en CPU/DirectML. Frente a Whisper, GigaAM-v4 es mas pequeno (238 M frente a 1.550 M de large-v3) y esta especializado en ruso e ingles, mientras que Whisper cubre mas idiomas. No se dispone en la informacion proporcionada de resultados de benchmarks de Whisper en el mismo conjunto de evaluacion, por lo que la comparacion directa de WER no es posible.

## Limitaciones y advertencias

- Solo soporta ruso e ingles; no es un modelo multilingue general.
- No incluye streaming: el clip completo debe pasar por el encoder en una sola llamada, por lo que las grabaciones largas deben segmentarse previamente. El VAD del modelo original (`transcribe_longform`) no esta portado.
- La version int4 degrada la precision: un 33,7 % de las transcripciones difieren del original, con un 0,88 % de palabras distintas en ingles y un 1,56 % en ruso.
- Riesgo de alucinacion en audio con ruido, silencios largos o acentos no representados en el entrenamiento; no se documentan en la informacion disponible los sesgos especificos del modelo base.
- El modelo base fue preentrenado sobre 7 millones de horas de audio, pero no se detalla la composicion del dataset ni la representacion de acentos o dialectos, lo que puede introducir sesgos no cuantificados.
- La licencia MIT permite uso comercial, pero se recomienda verificar las condiciones del modelo base ai-sage/GigaAM-v4 y de los datos de entrenamiento originales.
- El pipeline depende de `torchaudio` para el calculo de caracteristicas mel (segun la descripcion del `pipeline.py`), lo que anade una dependencia de PyTorch al despliegue aunque la inferencia sea ONNX.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion comunitaria independiente del port.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/moonbox-dev/GigaAM-v4-ONNX
- Modelo base: https://huggingface.co/ai-sage/GigaAM-v4
- Archivo del encoder fp16: https://huggingface.co/moonbox-dev/GigaAM-v4-ONNX/blob/main/fp16/encoder.onnx
- Archivo del encoder int4: https://huggingface.co/moonbox-dev/GigaAM-v4-ONNX/blob/main/int4/encoder.onnx
- Pipeline de inferencia: https://huggingface.co/moonbox-dev/GigaAM-v4-ONNX/blob/main/fp16/pipeline.py
- Licencia: https://huggingface.co/moonbox-dev/GigaAM-v4-ONNX/blob/main/fp16/LICENSE

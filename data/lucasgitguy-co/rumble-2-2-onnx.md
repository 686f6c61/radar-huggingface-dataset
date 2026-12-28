# Lucasgitguy-co/Rumble-2.2-ONNX

## Resumen

Rumble-2.2-ONNX es la version en formato ONNX del modelo de reconocimiento automatico del habla (ASR) Rumble-2.2, desarrollado por Lucasgitguy-co. Empaqueta la red en el esquema de grafos de sherpa-onnx para modelos Qwen3-ASR, de modo que pueda ejecutarse con sherpa-onnx (probado con la version 2.0.3) sin depender de PyTorch en tiempo de inferencia. El modelo base es Rumble-2.2, a su vez derivado de Reson8/Rumble-2-Flash, y se distribuye bajo licencia Apache 2.0.

El objetivo del modelo es la transcripcion de voz en 16 idiomas (entre ellos castellano, ingles, aleman, frances, neerlandes, japones y chino, ademas de wales y swahili). Segun la propia model card, el autor evalua el modelo como la mejor opcion medida para wales y para swahili sobre Common Voice, mientras que para el resto de idiomas considera que el modelo original Rumble-2-Flash es igual o mejor. El repo ocupa 3,0 GB e incluye versiones FP32 e INT8 de encoder y decoder, ademas de un frontend convolucional y el tokenizador.

La relevancia practica esta en que permite desplegar ASR de forma ligera en CPU o en entornos embebidos mediante sherpa-onnx, con un decoder de cache KV fija de 512 posiciones que limita la entrada a unos 25 segundos de audio por utterance.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red de reconocimiento del habla en esquema Qwen3-ASR: frontend convolucional + encoder + decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 posiciones de cache KV fija en el decoder (compartida entre prompt, tokens de audio y salida); audio de hasta unos 25 segundos por utterance |
| Tipos de cuantizacion | FP32 (original) e INT8 (cuantizacion dinamica de pesos aplicada por el script de exportacion) |
| Idiomas soportados | 16: cy (wales), sw (swahili), ar, de, el, en, es, fr, it, ja, ko, nl, pl, pt, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.onnx, encoder.int8.onnx, decoder.onnx, decoder.int8.onnx) + archivos de tokenizador |

Tamano de ficheros indicado en la model card:

| Fichero | Tamano |
|---|---:|
| conv_frontend.onnx | 42 MB |
| encoder.onnx / encoder.int8.onnx | 669 MB / 169 MB |
| decoder.onnx / decoder.int8.onnx | 1,6 GB / 407 MB |
| tokenizer/ | archivos del tokenizador |

## Arquitectura y entrenamiento

La model card de esta version ONNX no detalla la arquitectura interna ni los datos de entrenamiento; se limita a indicar que los grafos se exportaron desde los safetensors BF16 fusionados del modelo base Rumble-2.2. La exportacion se realizo con `scripts/qwen3-asr/export_onnx.py` de sherpa-onnx (Apache 2.0, commit a6c85a24), con los parametros `--max-total-len 512 --verify`. El paso de verificacion comprobo paridad con PyTorch: la mayor diferencia en los logits del decoder fue de 0,0004.

La cuantizacion INT8 corresponde a la cuantizacion dinamica de pesos integrada en dicho script. El decoder trabaja con una cache KV de 512 posiciones compartida entre prompt, tokens de audio y salida, lo que fija un limite practico de unos 25 segundos de audio por tramo procesado. Los datasets asociados al repo son google/fleurs, espnet/yodas2.1 y fixie-ai/common_voice_17_0, que se emplearon para la evaluacion del modelo base; no se detalla en esta ficha el numero de tokens de entrenamiento ni el proceso de alineacion o RLHF, que no estan disponibles en la informacion proporcionada.

## Capacidades

- Reconocimiento automatico del habla en 16 idiomas: wales, swahili, arabe, aleman, griego, ingles, castellano, frances, italiano, japones, coreano, neerlandes, polaco, portugues, vietnamita y chino.
- Transcripcion de utterances cortas (hasta aproximadamente 25 segundos por tramo, limitado por la cache KV de 512 posiciones).
- Decodificacion greedy con idioma especificado explicitamente en tiempo de inferencia (`set_option("language", ...)`).
- Ejecucion offline con sherpa-onnx en versiones FP32 e INT8 (la version INT8 reduce el peso del encoder de 669 MB a 169 MB y el del decoder de 1,6 GB a 407 MB).
- Compatibilidad con audio de 16 kHz mono (librosa.load con sr=16000, mono=True en el ejemplo de la model card).
- No hay indicios en la informacion disponible de soporte de tool calling, agentes, vision, audio adicional (diarizacion, marcas de tiempo) ni de modo de razonamiento extendido.

## Casos de uso

- Subtitulado y transcripcion de grabaciones cortas en entornos sin GPU: los grafos ONNX INT8 suman unos 2,1 GB en disco y pueden ejecutarse en CPU con sherpa-onnx (num_threads configurable), lo que encaja en servidores modestos o dispositivos embebidos.
- Procesado por lotes de clips de FLEURS/Common Voice en pipelines de investigacion: el modelo fue evaluado sobre estos datasets y sirve como referencia reproducible para comparar precision entre FP32 e INT8.
- Transcripcion en castellano dentro de aplicaciones web o de escritorio que no quieran cargar PyTorch: basta enlazar sherpa-onnx y los grafos ONNX, con una huella de memoria sensiblemente menor que el modelo en safetensors.
- Reconocimiento de idiomas minoritarios, en particular wales y swahili: la model card lo senala como la mejor opcion medida para wales y para swahili sobre Common Voice, lo que lo hace adecuado para proyectos de documentacion linguistica.
- Integracion en servicios de dictado o entrada de voz de baja latencia para utterances cortas (entrevistas, notas de voz, comandos), donde el limite de 25 segundos por tramo requires segmentacion previa del audio.
- Comparativa de precisión FP32 frente a INT8 en produccion: el autor publica tasas de error por idioma para ambos formatos, por lo que es util para decidir el compromiso tamano/precision antes de desplegar.
- Apoyo a transcripcion de reuniones con segmentacion externa (VAD o troceado manual) que convierta cada intervencion en un fragmento de menos de 25 segundos antes de pasarlo al modelo.

## Benchmarks y rendimiento

Tasa de error en porcentaje sobre los mismos 20 clips de prueba de FLEURS por idioma (semilla 2101), decodificacion greedy y con el idioma indicado. Para japones la metrica es CER en lugar de WER. La muestra de 20 clips es pequena, por lo que el autor advierte que diferencias de uno o dos puntos entre filas son, en su mayoria, ruido.

| Runtime y ficheros | Wales | Swahili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37,90 | 26,86 | 4,63 | 4,10 | 6,23 | 3,55 |
| ONNX FP32 (sherpa-onnx) | 43,75 | 27,82 | 5,63 | 4,10 | 5,90 | 3,55 |
| ONNX INT8 (sherpa-onnx) | 41,33 | 28,06 | 5,63 | 4,30 | 7,12 | 3,55 |
| OpenVINO FP16 (ov_transcribe.py) | 38,91 | 26,86 | 4,63 | 4,10 | 6,67 | 3,55 |

La model card precisa que sherpa-onnx queda entre 3 y 6 puntos por detras de Transformers en wales con estos clips, mientras que la fila de OpenVINO (que ejecuta los mismos grafos convertidos con el procesador de Transformers para features y prompt) iguala a Transformers. Segun el autor, la brecha en wales proviene del frontend de audio y del prompt de sherpa-onnx, no de los pesos exportados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: alrededor de 2,3 GB para la version FP32 (42 MB de frontend + 669 MB de encoder + 1,6 GB de decoder) y en torno a 0,6 GB para la version INT8 (42 MB + 169 MB + 407 MB), sin contar el overhead del runtime.
- GPU recomendadas: no hay datos especificos de GPU en la model card; la inferencia evaluada se ejecuto con sherpa-onnx (runtime CPU-oriented) y con MPS fp16 bajo Transformers. Cualquier GPU con al menos unos 3-4 GB de VRAM libre sería suficiente para la variante FP32, aunque el dato no esta publicado.
- Cabe en GPU consumer: si, la variante INT8 cabe incluso en GPUs de gama baja y en CPU; la FP32 requiere aproximadamente 2,5-3 GB de memoria.
- Opciones de despliegue: sherpa-onnx 2.0.3 (verificado), con la API `OfflineRecognizer.from_qwen3_asr`; tambien existen grafos equivalentes convertidos a OpenVINO en el repo Rumble-2.2-OpenVINO, con su runner `ov_transcribe.py`, y el modelo base en safetensors se puede ejecutar con Transformers.
- Latencia y throughput: no disponibles. La model card solo indica `num_threads=4` y `max_new_tokens=400` como configuracion de ejemplo, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Formato | Licencia | Tamano | Notas |
|---|---|---|---|---|
| Rumble-2.2-ONNX (este repo) | ONNX (FP32/INT8) | Apache 2.0 | 3,0 GB en repo | Evaluado con sherpa-onnx; mejor opcion medida en wales y swahili (Common Voice) |
| Rumble-2.2 (modelo base) | safetensors | Apache 2.0 | no disponible | Mismo modelo en Transformers; referencia de precision en la tabla comparativa |
| Rumble-2.2-OpenVINO | OpenVINO | Apache 2.0 | no disponible | Mismos grafos convertidos; iguala a Transformers en wales |
| Rumble-2-Flash (Reson8) | no disponible | Apache 2.0 | no disponible | Modelo base original; el autor indica que es igual o mejor en el resto de idiomas |

No hay en la informacion disponible comparaciones con otros sistemas ASR (Whisper, etc.) ni datos de parametros para construir una tabla mas amplia.

## Limitaciones y advertencias

- La propia model card marca "Gate: FAILED": el modelo no supera el criterio del autor para su uso general. Solo se recomienda para wales y para swahili sobre Common Voice; para swahili en FLEURS recomienda Rumble-2.1 y para el resto de idiomas el original Rumble-2-Flash.
- Limitacion de longitud: la cache KV fija de 512 posiciones obliga a trocear el audio en utterances de unos 25 segundos como maximo; audios mas largos requieren segmentacion previa.
- Brecha de precision con sherpa-onnx: entre 3 y 6 puntos de WER adicionales en wales respecto a Transformers, atribuida al frontend de audio y al prompt de sherpa-onnx.
- Riesgo de alucinacion en ASR: no hay datos publicados sobre comportamiento en silencios, ruido o audio fuera de dominio; las tasas de error se midieron sobre 20 clips por idioma, una muestra pequena que el propio autor califica de ruidosa.
- Idiomas: la evaluacion publica solo cubre wales, swahili, neerlandes, aleman, japones e ingles; el rendimiento en los otros diez idiomas declarados no esta documentado en esta ficha.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y conservacion del aviso de licencia; no se especifican restricciones adicionales en la informacion disponible.
- Produccion: no hay cifras de latencia ni throughput publicadas, ni detalles sobre sesgos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Repositorio Rumble-2.2-OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo base original Reson8/Rumble-2-Flash: https://huggingface.co/Reson8/Rumble-2-Flash
- Codigo, scripts de entrenamiento y evaluacion: https://github.com/Gitguy268/rumble
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Datasets de evaluacion referenciados: google/fleurs, espnet/yodas2.1, fixie-ai/common_voice_17_0

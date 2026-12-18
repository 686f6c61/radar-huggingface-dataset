# Lucasgitguy-co/Rumble-2.2-ONNX

## Resumen

Rumble-2.2-ONNX es la exportacion a grafos ONNX del modelo de reconocimiento automatico del habla (ASR) Rumble-2.2, desarrollado por el usuario Lucasgitguy-co y derivado a su vez del modelo base Reson8/Rumble-2-Flash. El repositorio sigue el formato de despliegue de sherpa-onnx para modelos de la familia Qwen3-ASR, lo que permite ejecutar la inferencia sin PyTorch ni Transformers, unicamente con el runtime de sherpa-onnx.

El modelo se distribuye en cuatro componentes: un frontend convolucional (conv_frontend.onnx, 42 MB), un encoder (669 MB en FP32 / 169 MB en INT8) y un decoder (1,6 GB en FP32 / 407 MB en INT8), ademas del tokenizador. El decoder emplea una cache KV fija de 512 posiciones compartida entre el prompt, los tokens de audio y la salida, por lo que el uso previsto son fragmentos de audio de hasta unos 25 segundos.

Su relevancia es limitada pero concreta: segun la propia model card, el modelo supera a sus predecesores en gales y en swahili sobre Common Voice, aunque el autor advierte explicitamente de que la puerta de calidad ("Gate") ha fallado y de que, para la mayoria de idiomas, Rumble-2-Flash rinde igual o mejor. Es, por tanto, un artefacto de despliegue especializado mas que un modelo generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder tipo Qwen3-ASR con frontend convolucional (conv_frontend + encoder + decoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 posiciones de cache KV (compartida entre prompt, audio y salida); audio de hasta ~25 s |
| Tipos de cuantizacion | FP32 y INT8 (cuantizacion dinamica de pesos del script de exportacion) |
| Idiomas soportados | no disponible en metadatos; la model card evalua gales, swahili, neerlandes, aleman, japones e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (conv_frontend.onnx, encoder.onnx/encoder.int8.onnx, decoder.onnx/decoder.int8.onnx) |

## Arquitectura y entrenamiento

La arquitectura corresponde al diseno Qwen3-ASR: un frontend convolucional que extrae caracteristicas del audio, un encoder que las procesa y un decoder autorregresivo con cache KV fija de 512 posiciones. El modelo se exporto desde los safetensors BF16 fusionados de Rumble-2.2 mediante el script `scripts/qwen3-asr/export_onnx.py` de sherpa-onnx (commit a6c85a24, licencia Apache 2.0), con los parametros `--max-total-len 512 --verify`. El paso de verificacion comparo la salida con PyTorch y obtuvo una diferencia maxima en los logits del decoder de 0,0004.

La cuantizacion INT8 se genero con la cuantizacion dinamica de pesos incluida en el propio script de exportacion. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en modo offline.
- Seleccion explicita de idioma mediante la opcion `language` del stream (por ejemplo, "Welsh").
- Ejecucion con sherpa-onnx 2.0.3 o superior, sin dependencia de PyTorch en tiempo de inferencia.
- Variantes FP32 e INT8 para equilibrar precision y huella de memoria.
- Procesamiento de audio de hasta aproximadamente 25 segundos por utterance.
- No se documentan capacidades de traduccion, diarizacion, marcas de tiempo ni tool calling.

## Casos de uso

- Transcripcion de audio en gales: es el caso donde el modelo obtiene su mejor resultado relativo frente a alternativas (37,90 % de WER con Transformers frente a 26,86 % en swahili), por lo que resulta adecuado para proyectos de ASR en lengua galesa con audio de utterance corta.
- Transcripcion de swahili en corpus tipo Common Voice: el autor lo senala como la mejor opcion medida para swahili en ese corpus, util para pipelines de transcripcion de voz comunitaria.
- Despliegue en entornos sin GPU: la variante INT8 (169 MB encoder + 407 MB decoder) permite ejecutar ASR en CPU con sherpa-onnx, adecuado para dispositivos embebidos o servidores sin acelerador.
- Integracion en aplicaciones de escritorio o moviles: al ser grafos ONNX y no requerir PyTorch, se puede incrustar en aplicaciones nativas con un runtime ligero.
- Procesamiento por lotes de clips cortos: con audio de hasta 25 segundos y cache KV de 512 posiciones, encaja en tareas de transcripcion de notas de voz o mensajes cortos.
- Evaluacion comparativa de runtimes: el repositorio incluye mediciones frente a Transformers, OpenVINO FP16 y sherpa-onnx, util para decidir el backend de inferencia en funcion de la precision requerida.

## Benchmarks y rendimiento

Tasa de error (%) sobre las mismas 20 clips de test de FLEURS por idioma (semilla 2101), decodificacion greedy y idioma proporcionado. La muestra es pequena (20 clips), por lo que diferencias de uno o dos puntos son mayoritariamente ruido.

| Runtime y ficheros | Gales | Swahili | Neerlandes | Aleman | Japones (CER) | Ingles |
|---|---:|---:|---:|---:|---:|---:|
| Transformers (safetensors, MPS fp16) | 37,90 | 26,86 | 4,63 | 4,10 | 6,23 | 3,55 |
| ONNX FP32 (sherpa-onnx) | 43,75 | 27,82 | 5,63 | 4,10 | 5,90 | 3,55 |
| ONNX INT8 (sherpa-onnx) | 41,33 | 28,06 | 5,63 | 4,30 | 7,12 | 3,55 |
| OpenVINO FP16 (ov_transcribe.py) | 38,91 | 26,86 | 4,63 | 4,10 | 6,67 | 3,55 |

Segun la model card, sherpa-onnx queda entre 3 y 6 puntos por detras de Transformers en gales, mientras que OpenVINO FP16, que ejecuta los mismos grafos convertidos con el procesador de Transformers, iguala a Transformers. La conclusion del autor es que la brecha en gales proviene del frontend de audio y del prompt de sherpa-onnx, no de los pesos exportados.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,3 GB en FP32 (42 MB + 669 MB + 1,6 GB) y unos 620 MB en INT8 (42 MB + 169 MB + 407 MB), sin contar el tokenizador ni el audio de entrada.
- GPU recomendadas: no se especifican; el modelo esta pensado para sherpa-onnx, que funciona en CPU y tambien con aceleracion ONNX Runtime (CUDA, CoreML, etc. segun build).
- Cabe en GPU de consumo: si, la variante INT8 cabe en cualquier GPU consumer con 1 GB o mas de VRAM; la FP32 requiere alrededor de 3 GB.
- Opciones de despliegue: sherpa-onnx (probado con 2.0.3), ONNX Runtime, y OpenVINO FP16 mediante el repositorio Rumble-2.2-OpenVINO.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rumble-2.2-ONNX | no disponible | 512 posiciones KV (~25 s audio) | Gales 37,90-43,75 % WER; ingles 3,55 % WER | Apache 2.0 | ONNX en Hugging Face |
| Rumble-2.2 (original) | no disponible | no disponible | Igual o mejor que ONNX en gales (37,90 % WER) | Apache 2.0 | Safetensors en Hugging Face |
| Rumble-2.1 | no disponible | no disponible | Mejor en swahili sobre FLEURS segun el autor | no disponible | Hugging Face |
| Rumble-2-Flash | no disponible | no disponible | Igual o mejor en la mayoria de idiomas segun el autor | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia familia Rumble, ya que la informacion disponible no incluye datos de modelos ASR de otros desarrolladores.

## Limitaciones y advertencias

- La model card declara explicitamente "Gate: FAILED": el modelo no supera la puerta de calidad del autor y solo se recomienda para gales y para swahili sobre Common Voice.
- Para el resto de idiomas, el autor indica que Rumble-2-Flash es igual o mejor.
- La ventana de audio es corta (unos 25 segundos) debido a la cache KV fija de 512 posiciones; no es adecuado para audios largos sin segmentacion previa.
- En gales, sherpa-onnx pierde entre 3 y 6 puntos de WER frente a Transformers por diferencias en el frontend de audio y el prompt; para maxima precision conviene usar OpenVINO FP16 o Transformers.
- Los benchmarks se basan en 20 clips por idioma, una muestra demasiado pequena para diferencias finas.
- La cuantizacion INT8 degrada ligeramente el rendimiento (por ejemplo, japones pasa de 5,90 a 7,12 % CER).
- No se dispone de informacion sobre sesgos, riesgo de alucinacion en ASR ni cobertura de idiomas fuera de los evaluados.
- La licencia Apache 2.0 permite uso comercial, pero el estado de "Gate: FAILED" desaconseja su uso en produccion sin evaluacion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-ONNX
- Modelo base Rumble-2.2: https://huggingface.co/Lucasgitguy-co/Rumble-2.2
- Repositorio OpenVINO: https://huggingface.co/Lucasgitguy-co/Rumble-2.2-OpenVINO
- Modelo base original: https://huggingface.co/Reson8/Rumble-2-Flash
- sherpa-onnx (GitHub): https://github.com/k2-fsa/sherpa-onnx

# litert-community/LFM3-Omni-2B-LiteRT

## Resumen

LFM3-Omni-2B es un modelo multimodal any-to-any de 2,17 mil millones de parametros desarrollado por LiquidAI, capaz de procesar texto, imagenes, video y audio y de responder tanto en texto como en voz. Este repositorio, publicado por la comunidad litert-community, ofrece la conversion del modelo base al formato LiteRT de Google (archivos `.litertlm` y grafos `.tflite`) pensada para inferencia en dispositivo (on-device) en moviles y hardware edge.

La relevancia de esta ficha radica en que demuestra que un modelo omni de 2B puede ejecutarse en un smartphone moderno: segun la model card, en un Galaxy S26 con GPU y LiteRT-LM 0.18.1 se midieron 27,0 tokens/s de decodificacion con respuestas identicas a las obtenidas en un Mac en las 14 pruebas realizadas. La conversion mantiene el decodificador en int8 (3,23 GB para el bundle principal) e incluye los encoders de vision y audio dentro del propio archivo.

El modelo base esta disponible tambien en formato GGUF, por lo que esta variante LiteRT se orienta especificamente a despliegues Android/edge con el runtime LiteRT-LM, incluyendo paquetes precompilados para NPU (Google Tensor G6 y Qualcomm SM8850) y soporte de salida de voz mediante grafos separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LiquidAI/LFM3-Omni-2B; se menciona una convolucion corta de anchura 7 en el decodificador) |
| Parametros totales | 2,17 B (modelo base en BF16) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (decodificador); float32 y float16 en subgrafos de vision/voz; paquetes NPU AOT y CPU dynamic-int8 |
| Idiomas soportados | Ingles (en) |
| Licencia | lfm1.0 (other, con enlace a LICENSE en el repo) |
| Formato de pesos | `.litertlm` (LiteRT-LM), `.tflite` (grafos), `.npy` (ventana de overlap-add), `tokenizer.json` |

## Arquitectura y entrenamiento

No se proporcionan detalles del entrenamiento del modelo base en la informacion disponible (numero de tokens, composicion del dataset, uso de RLHF/DPO). La model card de esta conversion indica que el modelo base fue convertido en la revision `ce2458cb` con 2,17 B de parametros en BF16, y que el decodificador se cuantiza a int8 para los bundles `.litertlm`.

Un detalle tecnico relevante es que el decodificador emplea una convolucion corta de anchura 7, lo que impone restricciones de compatibilidad con el runtime: LiteRT-LM 0.20.1 rechaza el archivo GPU porque su kernel de GPU admite como maximo anchura 4, y se requiere LiteRT-LM 0.21.0 o posterior para el bundle `LFM3-Omni-2B_int8_gpu.litertlm`. La salida de voz se implementa con grafos separados que incluyen un decodificador de profundidad (depth decoder) que genera 12 codigos por trama de 80 ms, un embedding de trama y un decodificador de codec de audio; el grafo `depth_frame2` incorpora la temperatura (0,4) y la penalizacion de repeticion (1,2) como constantes.

## Capacidades

- Entrada de texto, imagen, audio y video (los primeros 13 s de un video, una imagen por segundo con su audio).
- Salida en texto y en voz (text-to-speech y respuestas habladas mediante grafos LiteRT y un runner en Python).
- Pipeline any-to-any: preguntas sobre imagenes, descripcion de imagenes, comprension de audio y video.
- Ejecucion on-device en CPU, GPU y NPU (paquetes AOT para Tensor G6 y Qualcomm SM8850).
- Compatibilidad con el runtime LiteRT-LM de Google y con el ecosistema de muestras Android (`photo_voice_chat`).
- Capacidades multilingues: solo ingles.
- No se documenta soporte de tool calling ni de agentes multi-paso en la informacion disponible.

## Casos de uso

- Asistente de voz en movil sin conexion: el modelo puede recibir audio y responder con voz generada localmente mediante los grafos de speech, lo que permite conversaciones habladas en el dispositivo sin enviar datos a la nube.
- Descripcion de imagenes en tiempo real en Android: con el bundle int8 y LiteRT-LM, una app puede tomar una foto y obtener una descripcion textual en GPU o CPU, util para accesibilidad o catalogacion rapida.
- Analisis de video corto en el dispositivo: el bucle Kotlin de la muestra Android procesa los primeros 13 s de un video (una imagen por segundo con audio); en un Galaxy S26 un video de 12 s estuvo listo para preguntas en 11,0 s y en un Pixel 11 Pro en 23,6 s (medias de cuatro lecturas).
- Preguntas y respuestas sobre audio grabado: el encoder de audio integrado en el `.litertlm` permite transcribir o responder preguntas sobre clips sin salir del telefono.
- Prototipado de asistentes edge en Python: el runner y el ejemplo `examples/run_omni.py` permiten probar el ciclo completo de texto y voz en un Mac antes de portar la logica a Android.
- Despliegue en NPU para dispositivos de nueva generacion: los paquetes AOT para Tensor G6 y SM8850 permiten ejecutar el modelo en la NPU, reduciendo el consumo energetico frente a GPU/CPU.
- Evaluacion comparativa de runtimes: al existir version GGUF del modelo base y version LiteRT, es un caso adecuado para medir latencia y calidad entre llama.cpp y LiteRT-LM en el mismo dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento son mediciones de inferencia: 27,0 tokens/s de decodificacion en un Galaxy S26 (GPU, LiteRT-LM 0.18.1) con un archivo `LFM3-Omni-2B_int8.litertlm` anterior, y tiempos de preparacion de video de 11,0 s (Galaxy S26) y 23,6 s (Pixel 11 Pro) para un clip de 12 s.

## Requisitos de hardware

- Tamano del bundle principal: 3,23 GB (`LFM3-Omni-2B_int8.litertlm`) y 3,24 GB (`LFM3-Omni-2B_int8_gpu.litertlm`); el repo completo ocupa 34,3 GB por los grafos de voz, paquetes NPU y fixtures.
- VRAM/RAM estimada: no disponible de forma explicita; el decodificador en int8 de 2,17 B parametros sugiere del orden de 2-3 GB de memoria para los pesos, mas los encoders de vision y audio.
- GPU recomendadas: no se listan GPU de escritorio; las mediciones se han hecho en Galaxy S26 (GPU y CPU) y Pixel 8a (GPU), y la muestra Android se ha probado en Galaxy S26 y Pixel 11 Pro.
- Cabe en GPU consumer: no disponible; el enfoque del repo es movil y edge, no escritorio.
- Opciones de despliegue: LiteRT-LM (`litert-lm-api` 0.21.0 o posterior, requiere Python 3.11+), runner Python incluido para voz, muestra Android `photo_voice_chat`, y paquetes precompilados AOT para NPU (Tensor G6, Qualcomm SM8850) y CPU dynamic-int8.
- Latencia y throughput: 27,0 tokens/s en Galaxy S26 GPU; 11,0 s y 23,6 s para preparar un video de 12 s en Galaxy S26 y Pixel 11 Pro respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT (esta ficha) | 2,17 B | No disponible | Texto, imagen, audio, video; salida texto y voz | lfm1.0 | `.litertlm`, `.tflite` |
| LiquidAI/LFM3-Omni-2B (base) | 2,17 B (BF16) | No disponible | Texto, imagen, audio, video; salida texto y voz | lfm1.0 | Safetensors (BF16) |
| LiquidAI/LFM3-Omni-2B-GGUF | 2,17 B | No disponible | Texto, imagen, audio, video; salida texto y voz | lfm1.0 | GGUF |

No se dispone de datos de benchmarks que permitan comparar el rendimiento frente a alternativas de otros fabricantes; la comparativa se limita a las tres distribuciones del mismo modelo base.

## Limitaciones y advertencias

- Solo soporta ingles; no hay soporte multilingue documentado.
- La longitud de contexto no esta especificada en la informacion disponible.
- Compatibilidad de runtime fragil: LiteRT-LM 0.20.1 rechaza el archivo GPU por la convolucion de anchura 7; en Android deben evitarse las versiones 0.18.0 y 0.18.1; en CPU con LiteRT-LM 0.21.0 el archivo GPU quedo atrapado repitiendo dos palabras en una descripcion de imagen.
- La salida de voz requiere el archivo `LFM3-Omni-2B_int8.litertlm` (el archivo GPU no expone los estados ocultos que lee el runner de voz).
- El bundle original `LFM3-Omni-2B_int8.litertlm` es solo CPU/GPU; la NPU requiere los paquetes AOT especificos por chip.
- La licencia lfm1.0 es "other": es necesario revisar el archivo LICENSE del repositorio antes de cualquier uso comercial.
- El procesamiento de video se limita a los primeros 13 s (una imagen por segundo con audio) en la implementacion de la muestra Android.
- El repositorio ocupa 34,3 GB, muy por encima de los 3,2 GB del bundle de inferencia, por lo que conviene descargar solo los archivos necesarios.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de 2B, la fiabilidad en tareas complejas sera limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Version GGUF del modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Licencia: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LICENSE
- Muestra Android photo_voice_chat: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/photo_voice_chat

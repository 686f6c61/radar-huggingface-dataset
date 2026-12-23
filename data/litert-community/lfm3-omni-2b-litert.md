# litert-community/LFM3-Omni-2B-LiteRT

## Resumen

LFM3-Omni-2B-LiteRT es la conversión al formato LiteRT (`.litertlm` y grafos `.tflite`) del modelo multimodal any-to-any LiquidAI/LFM3-Omni-2B, publicada por la comunidad `litert-community`. El modelo base, de 2,17 B de parámetros en BF16, acepta texto, imagen, vídeo y audio como entrada y responde en texto o en voz; esta conversión cubre entrada de texto, imagen y audio con salida de texto, más un conjunto de grafos LiteRT y un runner en Python para la salida de voz.

La relevancia de esta ficha está en que permite ejecutar un modelo omni-modal de 2 B en dispositivos móviles (Galaxy S26, Pixel 8a, Pixel 11 Pro) mediante el runtime LiteRT-LM de Google, con decodificación medida a 27,0 tokens/s en la GPU de un Galaxy S26 (LiteRT-LM 0.18.1, fichero int8 previo). El repositorio incluye además paquetes AOT precompilados para NPU (Google Tensor G6 y Qualcomm SM8850) y un paquete CPU portable.

La conversión parte de la revisión `ce2458cb` del modelo base. El proveedor original también publica una versión GGUF (LiquidAI/LFM3-Omni-2B-GGUF); este repositorio es la variante LiteRT. La licencia es `lfm1.0` (etiquetada como `other`), y el idioma declarado es únicamente inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (modelo base LiquidAI/LFM3-Omni-2B; la conversión menciona una convolución corta de anchura 7 en el decodificador) |
| Parametros totales | 2,17 B (BF16 en el modelo base) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (decodificador en int8 en los `.litertlm`); float32 y float16 en grafos de voz y en el adaptador/encoder de visión de la muestra Android; dynamic-int8 en el paquete CPU portable |
| Idiomas soportados | en (inglés) |
| Licencia | lfm1.0 (etiqueta `other`), enlace a LICENSE en el repo |
| Formato de pesos | `.litertlm` (LiteRT-LM), `.tflite` (grafos LiteRT), `.npy` (ventana de overlap-add), `tokenizer.json` |

Tamaños de fichero relevantes:

| Fichero | Contenido | Tamano |
|---|---|---|
| `LFM3-Omni-2B_int8.litertlm` | Texto desde texto, imagen o audio (CPU/GPU) | 3,23 GB |
| `LFM3-Omni-2B_int8_gpu.litertlm` | Igual, para GPU con LiteRT-LM 0.21.0+ | 3,24 GB |
| `speech/LFM3-Omni-2B_depth_step_f32.tflite` | Un paso del decodificador de profundidad (12 códigos por frame de 80 ms en tres llamadas) | 435 MB |
| `speech/LFM3-Omni-2B_depth_frame2_f32.tflite` | Decodificador de profundidad completo por frame (tres pasadas y muestreo de los 12 códigos dentro del grafo) | 435 MB |
| `speech/LFM3-Omni-2B_frame_embed_f32.tflite` | Embedding de los 12 códigos de un frame | 198 MB |
| `speech/LFM3-Omni-2B_codec_decoder_f12_f32.tflite`, `..._f1_f32.tflite` | Decodificador del códec de audio (12 frames = 0,96 s, o 1 frame por llamada) | 152 MB cada uno |
| `speech/codec_window_f32.npy` | Ventana overlap-add de la salida del códec | 5 KB |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de que es un modelo multimodal "any-to-any" de LiquidAI (familia LFM3) con 2,17 B de parámetros y que el decodificador incluye una convolución corta de anchura 7. La conversión LiteRT separa el decodificador (int8) de los encoders de visión y audio, que van embebidos en el `.litertlm` para la salida de texto. La salida de voz se implementa como un pipeline separado de grafos `.tflite`: decodificador de profundidad (que genera 12 códigos por frame de 80 ms), embedding de frame y decodificador del códec de audio con ventana de overlap-add.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas como RLHF o DPO. Tampoco se detalla si el modelo usa atención lineal, decodificación especulativa u otras innovaciones. Sí se documenta una peculiaridad técnica relevante de la conversión: el grafo de voz `depth_frame2` lleva fijados como constantes temperatura 0,4 y penalización de repetición 1,2, y la aplicación pasa un sorteo aleatorio por codebook y los códigos usados en los últimos 64 frames, escalando cada sorteo por la suma de probabilidades de su codebook.

## Capacidades

- Generación de texto a partir de texto, imagen o audio (el `.litertlm` cubre estas tres entradas con salida de texto).
- Salida de voz (text-to-speech y respuestas habladas) mediante los grafos LiteRT y el runner en Python, que leen los estados ocultos del decodificador.
- Entrada de vídeo en la muestra Android `photo_voice_chat`: los primeros 13 s del vídeo, una imagen por segundo con su audio.
- Modelo any-to-any del proveedor original (texto, imagen, vídeo y audio como entrada; texto o voz como salida).
- Ejecución on-device en móvil (CPU, GPU y NPU con paquetes precompilados).
- Capacidades multilingües: no disponibles; el modelo declara únicamente inglés.
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo "thinking": no disponible en la información.

## Casos de uso

- Asistentes de voz en móvil sin conexión: el pipeline de voz (decodificador de profundidad + códec de audio) permite generar respuestas habladas localmente; en un Galaxy S26 la muestra Android ejecuta el bucle Kotlin sobre los ficheros del repo con el decodificador de profundidad en GPU.
- Descripción y pregunta-respuesta sobre imágenes en el dispositivo: `LFM3-Omni-2B_int8.litertlm` responde en texto a partir de una imagen, con el encoder de visión embebido, sin enviar datos a la nube.
- Análisis de audio corto (notas de voz, clips): el modelo acepta audio como entrada y responde en texto, adecuado para transcripción con comprensión semántica en apps de mensajería.
- Comprensión de vídeo corto en Android: la muestra `photo_voice_chat` prepara un vídeo de 12 s para preguntas en 11,0 s (Galaxy S26) y 23,6 s (Pixel 11 Pro), en media de cuatro lecturas, lo que sirve para resúmenes de clips breves grabados por el usuario.
- Despliegue en NPU de móviles de gama alta: los paquetes AOT precompilados para Google Tensor G6 y Qualcomm SM8850 permiten integrar el modelo en apps Android con aceleración NPU y subgrafos de voz emparejados.
- Prototipado y evaluación en escritorio: el runner Python y `examples/run_omni.py` permiten probar texto y voz en un Mac antes de portar a móvil, con los fixtures incluidos (prompts, respuestas grabadas y clips redistribuibles) para validar la conversión.
- Integración en pipelines de aplicaciones edge con LiteRT-LM 0.21.0+: el fichero `_gpu.litertlm` permite ejecutar en GPU con el runtime actual, útil para apps que ya usan `litert-lm-api` y quieren añadir multimodalidad sin salir del ecosistema LiteRT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son mediciones de la conversión:

| Medicion | Valor |
|---|---|
| Decodificacion en Galaxy S26 (GPU, LiteRT-LM 0.18.1, fichero int8 previo) | 27,0 tokens/s |
| Consistencia con Mac (14 prompts de prueba) | Mismas respuestas en los 14 prompts |
| Preparacion de video de 12 s para preguntas (Galaxy S26) | 11,0 s (media de 4 lecturas) |
| Preparacion de video de 12 s para preguntas (Pixel 11 Pro) | 23,6 s (media de 4 lecturas) |

## Requisitos de hardware

- VRAM/RAM para inferencia: el `.litertlm` int8 ocupa 3,23 GB (3,24 GB la variante GPU); los grafos de voz suman aproximadamente 435 + 435 + 198 + 152 MB (más la ventana de 5 KB).
- GPU recomendadas: no hay lista oficial; las pruebas se hicieron en GPU de Galaxy S26 y Pixel 8a (móvil). En escritorio, el runner Python se probó en un Mac.
- Cabe en GPU de consumo: no hay datos específicos para GPUs de escritorio; el formato objetivo es on-device móvil, no servidor.
- Opciones de despliegue: LiteRT-LM (CPU o GPU; versión 0.21.0+ para el fichero GPU, que requiere Python 3.11 o posterior en `litert-lm-api`), runner Python para voz, muestra Android `photo_voice_chat`, paquetes AOT NPU (Google Tensor G6 y Qualcomm SM8850) y paquete CPU portable dynamic-int8.
- Latencia y throughput estimados: 27,0 tokens/s en GPU de Galaxy S26 con LiteRT-LM 0.18.1 (fichero previo); 11,0 s y 23,6 s para preparar un vídeo de 12 s en Galaxy S26 y Pixel 11 Pro respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodalidad | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT (esta ficha) | 2,17 B | No disponible | Texto, imagen, audio (y vídeo en muestra Android) | lfm1.0 | LiteRT-LM, `.tflite`, NPU AOT |
| LiquidAI/LFM3-Omni-2B (base) | 2,17 B | No disponible | Texto, imagen, vídeo, audio; salida texto o voz | lfm1.0 | Pesos del modelo original (BF16) |
| LiquidAI/LFM3-Omni-2B-GGUF | 2,17 B | No disponible | Igual que el base | lfm1.0 | GGUF |

No se dispone de datos de benchmarks que permitan comparar rendimiento entre estas variantes ni con modelos de otros proveedores. La diferencia práctica entre ellas es el runtime objetivo: LiteRT para móvil y NPU, GGUF para llama.cpp y similares.

## Limitaciones y advertencias

- Idioma: el modelo declara únicamente inglés; no hay soporte multilingüe documentado.
- Cobertura de la conversión: el `.litertlm` cubre texto, imagen y audio con salida de texto; la entrada de vídeo solo está medida en la muestra Android `photo_voice_chat` y limitada a los primeros 13 s (una imagen por segundo con su audio).
- Compatibilidad de runtime: LiteRT-LM 0.20.1 rechaza el fichero `_gpu.litertlm` porque la convolución corta tiene anchura 7 y el kernel GPU de esa versión admite como máximo 4; en Android se recomienda evitar 0.18.0 y 0.18.1.
- Elección de fichero: en CPU con LiteRT-LM 0.21.0 el fichero GPU quedó atrapado repitiendo dos palabras en una descripción de imagen; la salida de voz requiere el fichero `int8` (no el GPU), porque el runner de voz lee los estados ocultos del decodificador que el fichero GPU no emite.
- Parámetros fijados en el grafo de voz: temperatura 0,4 y penalización de repetición 1,2 son constantes de `depth_frame2`; no son configurables sin modificar el grafo.
- Riesgo de alucinación y sesgos: no hay información publicada en la model card; al ser un modelo de 2 B, cabe esperar las limitaciones típicas de ese tamaño, pero no se documentan.
- Licencia: `lfm1.0` con etiqueta `other`; es necesario revisar el fichero LICENSE del repositorio antes de uso comercial.
- Tamaño del repositorio: 43,5 GB en total, por lo que conviene descargar solo los ficheros necesarios.
- Estado del proyecto: la conversión es de la comunidad `litert-community`, no del proveedor original; las mediciones corresponden a versiones concretas de LiteRT-LM y a ficheros que pueden haber cambiado.

## Enlaces

- Hugging Face: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Versión GGUF del proveedor: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Licencia: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LICENSE
- Muestra Android `photo_voice_chat`: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/photo_voice_chat

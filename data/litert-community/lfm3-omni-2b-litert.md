# litert-community/LFM3-Omni-2B-LiteRT

## Resumen
LFM3-Omni-2B-LiteRT es la version convertida a LiteRT (formato `.litertlm`) del modelo multimodal any-to-any LFM3-Omni-2B de LiquidAI, publicada por la comunidad litert-community. El modelo original recibe texto, imagen, video y audio y responde tanto en texto como en voz; esta conversion cubre las entradas de texto, imagen y audio con salida de texto mediante LiteRT-LM, y anade grafos TFLite y un runner en Python para la salida de voz.

El origen es el checkpoint LiquidAI/LFM3-Omni-2B (revision `ce2458cb`, 2.17 B parametros en BF16), cuantizado a int8 para ejecucion en dispositivo (telefonos y CPU/GPU). Su relevancia radica en que permite ejecutar un modelo omni-modal directamente en moviles: en una Galaxy S26 con LiteRT-LM 0.18.1 se mediron 27,0 tokens/s en GPU, con respuestas identicas a Mac en los 14 prompts de prueba. Incluye ademas paquetes precompilados para NPU (Snapdragon SM8850 y Google Tensor G6).

La licencia es `lfm1.0` (etiquetada como `other` en el repo) y el idioma declarado es exclusivamente ingles (`en`).

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base LiquidAI/LFM3-Omni-2B, multimodal any-to-any; menciona convolucion corta de anchura 7 en el decodificador) |
| Parametros totales | 2,17 B (BF16 en el checkpoint base); 2B nominal |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (decodificador en int8; encoders de vision y audio integrados). El repo publica ademas grafos en float32 y float16 segun variante |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `lfm1.0` (campo `license: other`, `license_name: lfm1.0`) |
| Formato de pesos | `.litertlm` (LiteRT-LM), `.tflite` (grafos para vision, audio y voz) y `tokenizer.json` |

## Arquitectura y entrenamiento
El modelo base es LiquidAI/LFM3-Omni-2B, un modelo multimodal any-to-any que entiende texto, imagenes, video y audio y genera respuestas en texto o voz. La model card de esta conversion no detalla la arquitectura interna (mas alla de referenciar una convolucion corta de anchura 7 que limita la compatibilidad con kernels GPU de versiones antiguas de LiteRT-LM) ni los datos de entrenamiento, numero de tokens, composicion del dataset o metodos de alineacion (RLHF/DPO). Tampoco se describen innovaciones tecnicas concretas del entrenamiento.

La contribucion de este repositorio es la conversion al runtime LiteRT-LM y la organizacion de artefactos para edge: dos bundles `.litertlm` (int8 para CPU y int8 para GPU con LiteRT-LM 0.21.0+), grafos `.tflite` para la salida de voz (decodificador de profundidad de 80 ms por frame, embedding de frames y codec de audio en ventanas de 1 o 12 frames) y un runner en Python. El pipeline de voz usa 12 codes por frame de 80 ms, temperatura 0,4 y penalizacion de repeticion 1,2 fijadas en el grafo. Para la entrada de video se toma una imagen por segundo junto con su audio (los primeros 13 s) en el ejemplo Android.

## Capacidades
- Generacion de texto a partir de texto, imagen y audio (entrada any-to-any parcial).
- Generacion de voz (text to speech) mediante grafos TFLite y el runner de Python; se ha medido en Mac y en telefonos Galaxy S26 y Pixel 11 Pro.
- Entrada de video en el sample Android `photo_voice_chat` (una imagen por segundo con su audio, primeros 13 s).
- Razonamiento multimodal: el modelo base es Liquid LFM3 Omni, apto para preguntas sobre imagenes y audio.
- Multilingue: no; idioma declarado `en`.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Ejecucion on-device en CPU, GPU y NPU precompilada (Snapdragon SM8850, Google Tensor G6).

## Casos de uso
- Asistente de voz en movil: integrar `LFM3-Omni-2B_int8.litertlm` y el runner de voz para conversaciones habladas (texto o audio a voz) sin nube, con latencias de dispositivo medradas en Galaxy S26 y Pixel 11 Pro.
- Descripcion de imagenes offline: usar `LFM3-Omni-2B_int8_gpu.litertlm` en GPU de telefono o Mac para preguntar sobre fotos sin conexion, adaptado a un modelo de 2 B en int8 (3,24 GB).
- Analisis de videoclips cortos: el sample Android procesa los primeros 13 s (una imagen por segundo con audio) y deja el modelo listo para preguntas; en Galaxy S26 un video de 12 s estuvo listo 11,0 s despues de elegirlo.
- Transcripcion y comprension de audio en edge: la entrada de audio se maneja en el bundle int8 y permite resumir o responder preguntas sobre notas de voz en el propio telefono.
- Prototipado de asistentes multimodales con NPU: usar los paquetes precompilados AOT para Snapdragon SM8850 o Tensor G6 y los subgrafos `speech/` para explotar la NPU en lugar de CPU/GPU.
- Evaluacion rapida en escritorio (Mac): el runner en Python permite generar respuestas habladas y seguir el contrato de grafos en local, util para investigacion o pruebas de integracion antes de portar a Android.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta mediciones de rendimiento de ejecucion: 27,0 tokens/s en la GPU de una Galaxy S26 con LiteRT-LM 0.18.1 (14 de 14 prompts con respuestas equivalentes a las de Mac), y 11,0 s para preparar un video de 12 s (media de cuatro lecturas) en el sample Android de Galaxy S26.

## Requisitos de hardware
- VRAM / almacenamiento: bundle int8 de 3,23 GB (CPU) y 3,24 GB (GPU); necesita al menos ~3,3 GB de RAM o memoria limitada por cuantizacion int8.
- Salida de voz: grafos adicionales de 435 MB (decodificador de profundidad), 198 MB (embedding de frame) y 152 MB por codec; conviene disponer de ~4 GB libres para la pila completa.
- GPU de escritorio: modelos de este tamano solo requieren GPUs con al menos ~3,3 GB de VRAM; las variantes de servidor deben usar LiteRT-LM 0.21.0 o posterior para el archivo GPU (0.20.1 lo rechaza por la convolucion de anchura 7).
- Moviles: medido en Galaxy S26 (GPU y CPU) y Pixel 8a (GPU); NPU precompilada para Snapdragon SM8850 y Tensor G6.
- Opciones de despliegue: LiteRT-LM (`.litertlm`), runner Python y sample Android `photo_voice_chat`. No se ofrece GGUF en este repo (el proveedor publica LiquidAI/LFM3-Omni-2B-GGUF). No hay datos de vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput: 27,0 tokens/s en Galaxy S26 GPU; preparacion de video de 12 s en 11,0 s. El resto no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| LFM3-Omni-2B-LiteRT | 2,17 B (BF16 base, int8 en ejecucion) | no disponible | lfm1.0 | `.litertlm`, `.tflite` | Conversion on-device para movil, entrada texto/imagen/audio, salida texto/voz |
| LiquidAI/LFM3-Omni-2B | 2,17 B | no disponible | lfm1.0 | pesos originales (BF16) | Modelo base any-to-any completo (incluye video) |
| LiquidAI/LFM3-Omni-2B-GGUF | 2,17 B (cuantizado) | no disponible | lfm1.0 | GGUF | Variante del proveedor para llama.cpp/otras herramientas |

## Limitaciones y advertencias
- Idioma: solo ingles declarado; no hay evidencia de soporte multilingue en esta conversion.
- Licencia `lfm1.0` con campo `other`: revisar el archivo LICENSE antes de uso comercial; no es una licencia abierta estandar.
- La entrada de video en esta conversion depende del sample Android `photo_voice_chat` y cubre solo los primeros 13 s (una imagen por segundo con audio), no video arbitrario.
- Compatibilidad de versiones: LiteRT-LM 0.20.1 rechaza el bundle GPU por la convolucion de anchura 7; en Android se recomienda evitar 0.18.0 y 0.18.1 para el archivo GPU; usar 0.21.0+ para GPU.
- El bundle original `LFM3-Omni-2B_int8.litertlm` es solo CPU/GPU; la NPU exige los paquetes precompilados especificos de chip (SM8850, Tensor G6).
- La salida de voz depende de muestreo con parametros fijados en los grafos (temperatura 0,4 y penalizacion de repeticion 1,2) y podria no ser ajustable facilmente.
- Riesgo de alucinacion y sesgos: no disponible informacion en la model card; en modelos de 2 B es recomendable validacion en produccion.
- No hay informacion sobre tool calling, function calling, agentes ni razonamiento multi-paso; no asumir esas capacidades.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT
- Modelo base: https://huggingface.co/LiquidAI/LFM3-Omni-2B
- Variante GGUF del proveedor: https://huggingface.co/LiquidAI/LFM3-Omni-2B-GGUF
- Licencia: https://huggingface.co/litert-community/LFM3-Omni-2B-LiteRT/blob/main/LICENSE
- Sample Android photo_voice_chat: https://github.com/google-ai-edge/litert-samples/tree/main/samples/litert/photo_voice_chat

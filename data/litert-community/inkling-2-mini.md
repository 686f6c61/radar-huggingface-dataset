# litert-community/Inkling-2-Mini

## Resumen

Inkling-2-Mini en formato LiteRT-LM es una conversión del modelo base `thinkingmachines/Inkling-2-Mini` realizada por la comunidad `litert-community`, empaquetada para ejecutarse en el runtime LiteRT-LM de Google en dispositivos propios (on-device). El modelo es multimodal (entrada de texto e imagen), de arquitectura MoE (mixture of experts) y está orientado a inferencia local en GPU o CPU.

La relevancia de esta ficha radica en que el repositorio distribuye tres ficheros `.litertlm` cuantizados (dos variantes GPU en int4 mixto y una variante CPU en int8) con tamaños de entre 19,91 GB y 27,74 GB, lo que permite ejecutar un modelo MoE multimodal de gran tamaño en estaciones de trabajo con 128 GB de memoria unificada (medido en un Apple M4 Max). El modelo base pertenece a `thinkingmachines` y la conversión se publica bajo licencia Apache 2.0.

No se dispone de información sobre el número de parámetros totales, la longitud de contexto nativa, los idiomas soportados ni los datos de entrenamiento del modelo base en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts), multimodal vision-language, convertida a LiteRT-LM |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (benchmark con prompt de 1.024 tokens) |
| Tipos de cuantizacion | int4 mixto (GPU, dos variantes), int8 (CPU) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | LiteRT-LM (`.litertlm`) |
| Tamano del repo | 67,8 GB |
| Ficheros distribuidos | `Inkling-2-Mini_mixed_int4_moe_gpu.litertlm` (19,91 GB), `Inkling-2-Mini_mixed_int4_gpu.litertlm` (20,17 GB), `Inkling-2-Mini_int8.litertlm` (27,74 GB) |
| Runtime | LiteRT-LM (Google AI Edge) |
| Modelo base | thinkingmachines/Inkling-2-Mini |

## Arquitectura y entrenamiento

El modelo es de tipo MoE con capacidades de vision-language (pipeline `image-text-to-text`). La conversión a LiteRT-LM mantiene la arquitectura MoE del modelo base y ofrece ficheros específicos para backend GPU (con kernels MoE optimizados en la variante `moe_gpu`) y para backend CPU (int8). No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable en esta conversión es la variante `mixed_int4_moe_gpu`, que según las mediciones del autor alcanza 39,70 tok/s de decodificación y 676,75 tok/s de prefill en un Apple M4 Max (128 GB, macOS 27.0) con `litert-lm-nightly` 0.21.0.dev20261213, frente a 8,81 y 86,94 tok/s de la variante GPU anterior. El modelo también expone un modo de razonamiento interno: la salida imprime el pensamiento entre etiquetas think antes de la respuesta final.

## Capacidades

- Generación de texto y razonamiento multimodal (texto e imagen como entrada).
- Descripción y análisis de imágenes (vision-language), con soporte de adjuntos de imagen mediante `--attachment`.
- Modo de pensamiento explícito: genera un bloque de razonamiento entre etiquetas think antes de la respuesta.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Ejecución on-device mediante LiteRT-LM en GPU (Metal en Apple) y CPU.

## Casos de uso

- Descripción y análisis de imágenes en local: el modelo acepta una imagen como adjunto y genera una descripción detallada; adecuado para aplicaciones de accesibilidad o catalogación de imágenes sin enviar datos a la nube.
- Asistentes de escritorio con privacidad: al ejecutarse con LiteRT-LM en el propio dispositivo, permite procesar texto e imágenes sin conexión a servicios externos.
- Prototipado de pipelines vision-language: útil para evaluar un MoE multimodal en estaciones de trabajo Apple Silicon con memoria unificada amplia (128 GB) antes de escalar a producción.
- Procesamiento de documentos con imágenes: extracción de descripciones o resúmenes de capturas, fotos o diagramas en flujos locales.
- Investigación en cuantización y runtimes on-device: el repositorio documenta comparativas entre variantes int4 mixto e int8 y entre versiones del runtime, útil para estudiar el impacto de la cuantización en MoE.
- Inferencia en CPU para entornos sin GPU: la variante int8 permite ejecutar el modelo en CPU, aunque con mayor consumo de disco (54,77 GB con cachés) y sin datos de velocidad publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Sí se publican mediciones de rendimiento del runtime en Apple M4 Max (128 GB, macOS 27.0), prompt de 1.024 tokens y 256 tokens generados, con `litert-lm-nightly` 0.21.0.dev20261213:

| Fichero | Backend | Decode (tok/s) | Prefill (tok/s) |
|---|---|---:|---:|
| `mixed_int4_moe_gpu` | GPU | 39,70 | 676,75 |
| `mixed_int4_gpu` (anterior) | GPU | 8,81 | 86,94 |

No hay datos de rendimiento en CPU ni de la variante int8.

## Requisitos de hardware

- VRAM/memoria: los ficheros GPU ocupan 19,91 GB y 20,17 GB; el fichero int8 ocupa 27,74 GB. Con cachés, el consumo en disco es de 36,92 GB (MoE-op GPU), 34,46 GB (GPU anterior) y 54,77 GB (int8 CPU).
- GPU recomendadas: no se especifican modelos concretos; las mediciones se realizaron en Apple M4 Max con 128 GB de memoria unificada.
- GPU de consumo: no hay datos que confirmen que quepa en GPUs de consumo con 24 GB o menos; el tamaño de los ficheros (≈20 GB) sugiere que no cabe en GPUs de 16 GB.
- Móviles: no probado; los tres ficheros superan los 12 GB de memoria de un Snapdragon Galaxy S26.
- Opciones de despliegue: LiteRT-LM (`litert-lm` 0.19.2, 0.20.0, 0.20.1 y `litert-lm-nightly` 0.21.0.dev20261213). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks (39,70 tok/s decode y 676,75 tok/s prefill en M4 Max con la variante MoE-op GPU).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La única comparación disponible es interna entre las tres variantes del propio modelo:

| Variante | Tamano | Backend | Estado |
|---|---:|---|---|
| `mixed_int4_moe_gpu` | 19,91 GB | GPU | Requiere `litert-lm-nightly` 0.21.0.dev20261213; con `litert-lm` 0.20.1 falla (responde solo con `!`) |
| `mixed_int4_gpu` | 20,17 GB | GPU | Verificado con `litert-lm` 0.19.2 y 0.20.0 |
| `int8` | 27,74 GB | CPU | Verificado con `litert-lm` 0.19.2 |

## Limitaciones y advertencias

- La variante `mixed_int4_moe_gpu` no funciona con `litert-lm` 0.20.1 estable: abre, no da error y responde con 4.068 caracteres `!`. Hasta que exista una release estable compatible, debe usarse la variante GPU anterior con 0.19.2 o 0.20.0.
- No se ha probado en móviles: los ficheros superan la memoria de dispositivos como el Snapdragon Galaxy S26 (12 GB).
- El comportamiento de los ficheros GPU ejecutados en CPU solo se comprobó con la versión nightly en una máquina Linux x86-64, sin medir velocidad; en CPU se recomienda el fichero int8.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto nativa.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base es de `thinkingmachines` y esta es una conversión de la comunidad; conviene verificar las condiciones del modelo base.
- El tamaño del repositorio (67,8 GB) y los ficheros individuales (≈20-28 GB) implican requisitos de almacenamiento y memoria elevados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/litert-community/Inkling-2-Mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Fichero GPU MoE-op: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_moe_gpu.litertlm
- Fichero GPU anterior: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_mixed_int4_gpu.litertlm
- Fichero CPU int8: https://huggingface.co/litert-community/Inkling-2-Mini/blob/main/Inkling-2-Mini_int8.litertlm
- Imagen de ejemplo del benchmark: https://huggingface.co/datasets/huggingface/documentation-images/resolve/main/pipeline-cat-chonk.jpeg

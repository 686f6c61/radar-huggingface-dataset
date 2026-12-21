# mlboydaisuke/Inkling-2-Mini-Base-LiteRT-LM

## Resumen

Inkling-2-Mini-Base-LiteRT-LM es una conversión al formato LiteRT-LM del modelo base de preentrenamiento thinkingmachines/Inkling-2-Mini-Base, realizada por el usuario mlboydaisuke. El objetivo es permitir la ejecución local del modelo en ordenadores personales mediante el runtime LiteRT-LM de Google AI Edge, sin necesidad de infraestructura de servidor ni de PyTorch. Se distribuyen dos ficheros: uno optimizado para GPU (Metal/WebGPU en macOS) con cuantización mixta int4 para las capas MoE, y otro en int8 para CPU.

El modelo subyacente es un transformer de arquitectura MoE (mixture of experts) de tipo base, es decir, preentrenado sin ajuste conversacional: continúa texto en lugar de responder como asistente. La conversión conserva el comportamiento del original en texto, aunque el fichero de GPU incluye también el codificador de imágenes del modelo original (no probado según la model card). El repositorio ocupa 46,2 GB y los ficheros pesan 19,91 GB (GPU) y 26,24 GB (CPU), lo que refleja el tamaño del modelo original en precisión bf16.

Su relevancia radica en que demuestra una vía práctica de despliegue on-device de un MoE grande con cuantización mixta int4 y backend GPU en Apple Silicon, con métricas de velocidad y fidelidad frente al modelo original publicadas por el autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), con convoluciones cortas que mantienen estado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens en el fichero CPU; 4.096 tokens en el fichero GPU (el modelo original se entrenó con hasta 512K) |
| Tipos de cuantizacion | int4 mixto (capas MoE, fichero GPU) e int8 (fichero CPU) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | LiteRT-LM (.litertlm) |
| Modelo base | thinkingmachines/Inkling-2-Mini-Base |
| Tamano del repositorio | 46,2 GB |
| Libreria | litert-lm |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada del modelo base thinkingmachines/Inkling-2-Mini-Base. La arquitectura del original es un transformer con capas de mezcla de expertos (MoE) y convoluciones cortas que mantienen un estado recurrente entre pasos, lo que obliga a crear un Engine nuevo por cada texto para evitar contaminación de estado entre conversaciones (el autor cita el issue LiteRT-LM#3165 como precedente). El modelo original fue entrenado con ventanas de hasta 512K tokens, aunque la conversión a LiteRT-LM reduce drásticamente el contexto efectivo: 2.048 tokens compartidos entre prompt y continuación en el fichero CPU, y 4.096 tokens en el fichero GPU (solo se probaron prompts de hasta 1.024 tokens).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO. La model card indica explícitamente que el modelo base no recibió post-entrenamiento de seguridad, por lo que no rechaza contenido dañino. La conversión emplea cuantización mixta int4 para las capas MoE en el fichero de GPU y cuantización int8 para el fichero de CPU, con el objetivo de reducir el peso a 19,91 GB y 26,24 GB respectivamente.

## Capacidades

- Generación de texto autoregresiva en modo continuación (modelo base, no chat).
- Razonamiento y matemáticas básicas: en las pruebas del autor completó correctamente la secuencia de números primos y su suma.
- Generación de código: una de las cuatro pruebas de fidelidad usó una función de Python como prefijo.
- Capacidad multimodal potencial en el fichero GPU: contiene el codificador de imágenes del modelo original, aunque la entrada de imagen no fue probada.
- Soporte de tool calling / function calling: no disponible (es un modelo base sin post-entrenamiento de instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad entrenada; el modelo solo continúa texto.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible.

## Casos de uso

- Investigación y experimentación con modelos base: el fichero permite estudiar el comportamiento de continuación de texto de un MoE grande en local sin montar un stack de PyTorch, útil para analizar sesgos o dinámicas de generación.
- Evaluación de cuantización on-device: comparar la fidelidad de int4 mixto e int8 frente al original en bf16 usando las métricas publicadas (123/128 y 126/128 de coincidencia en el siguiente token) como referencia reproducible.
- Prototipado de aplicaciones de autocompletado: al ser un modelo de continuación, encaja en escenarios de completar prefijos (listas, código, texto técnico) siempre que el prompt quepa en 2.048 o 4.096 tokens.
- Desarrollo de pipelines de fine-tuning: el modelo base en LiteRT-LM sirve como punto de partida para experimentos de ajuste o destilación antes de portar el resultado a otro runtime.
- Benchmarking de hardware Apple Silicon y Linux x86-64: las cifras de prefill y decode publicadas (666,93 tok/s y 39,90 tok/s en Metal) permiten comparar el rendimiento de LiteRT-LM entre máquinas.
- Generación de datos sintéticos de continuación: en entornos controlados y con revisión posterior, puede usarse para producir continuaciones de texto técnico, dado su carácter de modelo base sin filtros de seguridad.
- Integración en aplicaciones de escritorio con LiteRT-LM: el runtime permite incrustar el modelo en una app local con backend GPU o CPU, aunque para chat habría que usar la variante litert-community/Inkling-2-Mini.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí publica métricas de velocidad y fidelidad de la conversión:

| Metrica | Valor |
|---|---|
| Prefill, GPU Metal (litert-lm-nightly 0.21.0.dev20261213) | 666,93 tok/s |
| Decode, GPU Metal (litert-lm-nightly 0.21.0.dev20261213) | 39,90 tok/s |
| Prefill, GPU WebGPU (litert-lm 0.21.0) | 569,37 tok/s |
| Decode, GPU WebGPU (litert-lm 0.21.0) | 35,04 tok/s |
| Coincidencia de siguiente token, fichero GPU | 123 / 128 |
| Coincidencia de siguiente token, fichero CPU | 126 / 128 |
| Coincidencia de continuación libre, fichero GPU | 72 / 128 |
| Coincidencia de continuación libre, fichero CPU | 69 / 128 |

Las cifras de velocidad se midieron en un Apple M4 Max (128 GB, macOS 27.0) con un prompt de 1.024 tokens y 256 tokens generados, mediana de 3 procesos, el 2026-12-20. Las métricas de fidelidad comparan contra el modelo original en PyTorch bf16 sobre CPU, con cuatro prefijos de texto y 32 tokens greedy cada uno.

## Requisitos de hardware

- VRAM/memoria para inferencia: 19,8-20,2 GB de pico con el fichero GPU int4 en Apple M4 Max; hasta 27,3 GB de memoria en Linux x86-64 con el fichero CPU int8, más una caché de 1,17 GB escrita en el primer arranque.
- GPU recomendadas: Apple Silicon con Metal (probado en M4 Max de 128 GB); WebGPU también funciona con litert-lm 0.21.0. No hay datos de GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: el fichero GPU de 19,91 GB requiere al menos ~20 GB de memoria unificada o VRAM, por lo que encaja en Mac con 32 GB o más; en GPUs dedicadas de consumo no hay pruebas publicadas.
- Opciones de despliegue: LiteRT-LM (litert-lm-nightly 0.21.0.dev20261213 para ambos ficheros, o litert-lm 0.21.0 solo para el fichero GPU). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: prefill de 569-667 tok/s y decode de 35-40 tok/s en M4 Max según backend (Metal o WebGPU).
- El fichero CPU no funciona con backend GPU (falla al crear el Engine en macOS).
- No probado en teléfonos: los ficheros de 19,91 GB y 26,24 GB lo hacen inviable en dispositivos móviles actuales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-Base-LiteRT-LM (este) | no disponible (MoE) | 2.048 (CPU) / 4.096 (GPU) | apache-2.0 | .litertlm | Hugging Face, 28 descargas |
| thinkingmachines/Inkling-2-Mini-Base (original) | no disponible (MoE) | hasta 512K en entrenamiento | no disponible en la informacion | PyTorch bf16 | Hugging Face |
| litert-community/Inkling-2-Mini (chat) | no disponible (MoE) | no disponible | no disponible en la informacion | .litertlm | Hugging Face |

La comparativa se limita a las variantes del mismo modelo base, ya que no hay datos de parámetros ni de benchmarks de alternativas de la misma categoría en la información proporcionada. La diferencia clave entre este modelo y la variante de chat es que esta última tiene post-entrenamiento conversacional y responde como asistente, mientras que la presente solo continúa texto.

## Limitaciones y advertencias

- Modelo base sin post-entrenamiento de seguridad: continúa texto dañino en lugar de rechazarlo; la model card original no recomienda su uso directo en producción ni en aplicaciones orientadas al usuario.
- Contexto efectivo muy reducido frente al original: 2.048 tokens compartidos entre prompt y continuación en CPU, 4.096 en GPU, frente a los 512K de entrenamiento. Un prompt más largo provoca un error RESOURCE_EXHAUSTED.
- Estado recurrente entre pasos: las convoluciones cortas mantienen estado, por lo que conviene crear un Engine nuevo por cada texto; hay un precedente de contaminación entre conversaciones en LiteRT-LM#3165.
- Incompatibilidad con litert-lm 0.20.1: el fichero GPU no se probó en esa versión; el fichero CPU carga pero produce texto distinto al de la nightly.
- El fichero CPU falla al crear el Engine con backend GPU en macOS.
- Riesgo de alucinación: no evaluado; al ser un modelo base, la fidelidad factual depende del prompt y no hay mecanismo de verificación.
- Idiomas soportados no documentados.
- Licencia apache-2.0: permite uso comercial, pero la ausencia de post-entrenamiento de seguridad traslada la responsabilidad de filtrado al desarrollador.
- Aviso de stderr: el fichero GPU emite unas 500 advertencias "Failed to get buffer requirements for tensor" durante la ejecución, aunque termina con código 0.
- Solo se probó en un Apple M4 Max (macOS 27.0) y en Linux x86-64; no hay validación en otras plataformas.

## Enlaces

- Hugging Face: https://huggingface.co/mlboydaisuke/Inkling-2-Mini-Base-LiteRT-LM
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini-Base
- Variante de chat: https://huggingface.co/litert-community/Inkling-2-Mini
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue LiteRT-LM#3165: https://github.com/google-ai-edge/LiteRT-LM/issues/3165

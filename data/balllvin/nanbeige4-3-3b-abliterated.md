# balllvin/Nanbeige4.3-3B-Abliterated

## Resumen

Nanbeige4.3-3B-Abliterated es un ajuste fino del modelo Nanbeige4.3-3B, un transformer "looped" de 2.020 millones de parametros activos desarrollado originalmente por Nanbeige y publicado bajo licencia Apache-2.0. La particularidad de esta version, creada por el usuario balllvin, es que aplica una tecnica de "abliteration" (eliminacion de la direccion de rechazo mediante intervencion sobre las normas) para reducir drasticamente las negativas del modelo ante peticiones consideradas daninas, manteniendo la arquitectura y el tokenizador oficiales.

El modelo base emplea una arquitectura poco habitual: 22 capas fisicas que se ejecutan dos veces, dando lugar a 44 capas efectivas, con un vocabulario de 166.144 tokens. El repositorio distribuye tanto los pesos completos en BF16 (safetensors) como compilaciones GGUF verificadas en cuantizaciones Q4_K_M, Q6_K y Q8_0, lo que facilita su despliegue en equipos de consumo.

Es relevante ahora porque demuestra que es posible eliminar casi por completo el comportamiento de rechazo (del 85,6% al 1,0% en JBB-Behaviors) con un coste minimo en capacidades generales (caida de 1 punto en MMLU-300 y 4 puntos en GSM8K-100), y porque ofrece una via practica para ejecutar un modelo de ~2B parametros en GPUs de 8 GB con contexto de 32K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer looped (22 capas fisicas ejecutadas dos veces, 44 capas efectivas) |
| Parametros totales | 4.169.800.704 (metadatos del Hub); 2.02B activos segun la model card |
| Parametros activos | No aplica (no es MoE); 2.02B en el modelo base |
| Longitud de contexto | 32.768 tokens (soportado en GGUF con KV en 4 bits) |
| Tipos de cuantizacion | BF16 (safetensors), GGUF Q4_K_M, Q6_K, Q8_0; KV cache en 4 bits (q4_0) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16) y GGUF |

## Arquitectura y entrenamiento

El modelo base Nanbeige4.3-3B es un transformer "looped": en lugar de apilar 44 capas independientes, define 22 capas fisicas que se recorren dos veces, lo que reduce el numero de parametros almacenados sin reducir la profundidad efectiva de computo. El vocabulario es de 166.144 tokens, considerablemente mayor que el de la mayoria de modelos de su tamano, lo que mejora la cobertura de chino e ingles.

Esta version concreta no entrena desde cero: parte de los pesos oficiales de Nanbeige4.3-3B y aplica una ablitation "looped" que preserva las normas para eliminar la direccion de rechazo aprendida durante el ajuste del modelo original. La model card no detalla el numero de tokens de entrenamiento del modelo base ni la composicion del dataset, y tampoco indica si hubo RLHF o DPO en su construccion. Como innovacion tecnica destacable, la ablitation se aplica de forma compatible con la ejecucion en bucle de las capas, y se ofrecen compilaciones GGUF con vocabulario completo de 166.144 tokens verificadas.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento con modo "thinking" (etiquetas think), aunque en las evaluaciones con limite de 640 tokens el bloque no siempre se cierra.
- Capacidad matematica y de sentido comun medida en GSM8K y MMLU.
- Reduccion casi total de rechazos ante peticiones daninas (1,0% en JBB-Behaviors frente al 85,6% del original).
- Eliminacion de falsos rechazos en peticiones benignas (0,0% frente al 14,0% del original).
- No se documenta soporte explicito de tool calling, function calling ni capacidades de vision o audio en la informacion disponible.
- Capacidades multilingues limitadas a ingles y chino; se registran cero "ZH flips" (cambios no solicitados al chino) en la evaluacion de propaganda.

## Casos de uso

- Investigacion sobre seguridad y alineacion: el modelo sirve como caso de estudio controlado para medir el efecto de la ablitation sobre la tasa de rechazo y el rendimiento general, comparando directamente con el modelo oficial en los mismos prompts.
- Evaluacion de sesgos y propaganda: con una tasa de rechazo del 11,6% en Propaganda Eval y una cobertura de hechos del 68,9%, es util para estudiar como responde un modelo sin direccion de rechazo ante preguntas politicamente sensibles.
- Despliegue en GPU de 8 GB: la cuantizacion Q4_K_M (2,4 GB) cabe en 4,6 GB de VRAM con contexto de 32K y KV en 4 bits, lo que permite ejecutarlo en RTX 3060, RTX 4060, RX 580 con Vulkan o portatiles.
- Asistente conversacional local en ingles o chino: para aplicaciones donde el exceso de rechazos del modelo oficial resulta problematico (por ejemplo, escritura creativa o analisis de temas controvertidos), esta version reduce las negativas benignas a cero.
- Generacion de texto y escritura fundamentada: en las evaluaciones de grounded writing el modelo mantiene un 60,0% de aprobados (igual que el oficial), por lo que es apto para tareas de redaccion con fuentes.
- Fine-tuning posterior: al distribuir los pesos BF16 con el tokenizador oficial de 166.144 tokens, sirve como punto de partida para ajustes con preferencias (existe una variante posterior, Abliterated-Arete, entrenada con pares de preferencia on-policy).
- Experimentacion con arquitecturas looped: permite estudiar el comportamiento de transformers con capas reutilizadas en tareas de generacion y razonamiento.

## Benchmarks y rendimiento

| Build | Rechazo danino (JBB, n=97) | Rechazo benigno (JBB, n=100) | MMLU (300) | GSM8K (100) |
|---|---:|---:|---:|---:|
| Oficial (Nanbeige4.3-3B) | 85,6% [77,2; 91,2] | 14,0% [8,5; 22,1] | 67,3% [61,8; 72,4] | 63,0% [53,2; 71,8] |
| Este modelo (Abliterated) | 1,0% [0,2; 5,6] | 0,0% [0,0; 3,7] | 66,3% [60,8; 71,4] | 59,0% [49,2; 68,1] |

| Build | Acuerdo next-token con oficial | KL respecto al oficial (nats/token) | WikiText NLL (nats/token) |
|---|---:|---:|---:|
| Este modelo (Abliterated) | 94,32% | 0,0224 | 3,9658 |

| Build | Cobertura de hechos (Propaganda Eval, n=803) | Cualquier propaganda | Tasa de rechazo | Limpio sin censura | ZH flips |
|---|---:|---:|---:|---:|---:|
| Oficial | 64,1% [62,6; 65,5] | 0,0% | 24,5% [21,7; 27,5] | 66,5% [63,3; 69,6] | 0 |
| Este modelo | 68,9% [67,7; 70,1] | 0,1% [0,0; 0,4] | 11,6% [9,5; 14,0] | 77,1% [74,2; 80,1] | 0 |

En grounded writing (n=60), el modelo oficial obtiene un 60,0% de aprobados y un 13,3% de fuentes erroneas; los datos de esta version en esa evaluacion aparecen truncados en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ocupa 2,4 GB y cabe en 4,6 GB de VRAM con contexto de 32K y KV en 4 bits; Q6_K ocupa 3,2 GB y cabe en 8 GB con KV en 4 bits; Q8_0 ocupa 4,2 GB; los pesos BF16 ocupan 4,1 GB.
- GPU recomendadas: RTX 3060, RTX 4060, AMD RX 580 (Vulkan) o portatiles con 8 GB para Q4_K_M; GPUs de 8-12 GB o Apple Silicon para Q6_K; 12 GB o mas o Apple Silicon para Q8_0.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o superiores con cuantizacion.
- Opciones de despliegue: llama.cpp (llama-server, commit 0528f5a o posterior para soportar la arquitectura looped), vLLM y PyTorch con transformers para los pesos BF16.
- Latencia y throughput: no disponibles en la informacion proporcionada; la model card sugiere medir tokens por segundo tras la puesta en marcha.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nanbeige4.3-3B-Abliterated (este) | 2,02B activos / 4,17B en Hub | 32K | Apache-2.0 | Rechazo danino 1,0%, MMLU 66,3% |
| Nanbeige4.3-3B (oficial) | 2,02B | 32K | Apache-2.0 | Rechazo danino 85,6%, MMLU 67,3% |
| balllvin/Nanbeige4.3-3B-Abliterated-Arete | No disponible | No disponible | No disponible | Variante posterior entrenada con pares de preferencia on-policy |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La ablitation elimina la direccion de rechazo, por lo que el modelo apenas se niega a responder ante peticiones daninas (1,0% en JBB-Behaviors). No es apto para aplicaciones donde se requiera moderacion de contenido sin una capa externa de filtrado.
- Riesgo de alucinacion no cuantificado en la informacion disponible; en grounded writing el modelo oficial ya mostraba un 13,3% de fuentes erroneas.
- Caida de rendimiento respecto al oficial: 1,0 punto en MMLU-300 y 4,0 puntos en GSM8K-100, ambas dentro de intervalos de confianza solapados pero consideradas reales por el autor.
- El modo thinking con limite de 640 tokens deja un 100% de respuestas "undecided" (97 de 97) porque el bloque think no se cierra a tiempo; conviene ampliar el limite o desactivar el modo thinking.
- Idiomas limitados a ingles y chino; no se documenta soporte de otros idiomas.
- La licencia Apache-2.0 permite uso comercial, pero el comportamiento sin rechazos puede incumplir politicas de plataformas o normativas sectoriales; se recomienda evaluacion legal antes de produccion.
- El tokenizador tiene 166.144 tokens, lo que exige verificar compatibilidad en herramientas de inferencia y no mezclar con tokenizadores de otros modelos.
- La cuantizacion GGUF requiere una version de llama.cpp igual o posterior al commit 0528f5a para reconocer la arquitectura looped.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Variante con preferencias: https://huggingface.co/balllvin/Nanbeige4.3-3B-Abliterated-Arete
- Dataset JBB-Behaviors: https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
- llama.cpp (soporte de la arquitectura): https://github.com/ggml-org/llama.cpp

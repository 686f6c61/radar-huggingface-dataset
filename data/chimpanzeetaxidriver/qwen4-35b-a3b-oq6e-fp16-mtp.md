# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ6e-fp16-mtp es una cuantización mixta del modelo Qwen4-35B-A3B, un transformer de tipo MoE (mixture of experts) con 35.038B parámetros en el modelo de lenguaje y 20.480B en una tabla de embeddings N-gram, lo que da un total de 56.823B parámetros lógicos. La cuantización ha sido realizada por el usuario chimpanzeetaxidriver mediante la herramienta oQ (oMLX v0.8.5), una técnica de cuantización de precisión mixta orientada al ecosistema MLX de Apple Silicon.

El checkpoint combina capas en 6 bits afines (grupo 64) para la mayor parte de los pesos del lenguaje, capas en 8 bits para un subconjunto reducido, FP16 para un pequeño porcentaje y FP32 para componentes sensibles, con un promedio efectivo de 6.984 bits por peso en el checkpoint completo. Incluye además una cabeza MTP (multi-token prediction) de 0.859B parámetros y un módulo de visión de 0.447B, lo que sugiere capacidades multimodales.

El interés de esta ficha es doble: por un lado documenta una técnica de cuantización mixta poco habitual (combinación de 6 y 8 bits con grupos de distinto tamaño), y por otro permite ejecutar un modelo MoE de gran tamaño en hardware Apple Silicon con un peso en disco de 49.6 GB. No obstante, la información pública disponible es muy limitada: el autor no ha publicado licencia, idiomas, benchmarks ni detalles de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con cabeza MTP y módulo de visión |
| Parametros totales | 56.823.261.843 (35.038B lenguaje + 20.480B N-gram + 0.447B visión + 0.859B MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit grupo 64, affine 8-bit grupo 128, affine 8-bit grupo 64, FP16, FP32, N-gram affine 6-bit grupo 32; promedio 6.984 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |
| Tamano del repo | 49.6 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE (etiqueta `qwen4_moe`), lo que implica que solo una fracción de los parámetros totales se activa por token, aunque el dato de parámetros activos no está publicado. La nomenclatura "35B-A3B" sugiere 35B parámetros totales y aproximadamente 3B activos, pero esta inferencia no está confirmada en la información disponible. El checkpoint incluye una cabeza MTP (multi-token prediction), una innovación que permite predecir varios tokens por paso y que suele emplearse para decodificación especulativa y mejora del throughput.

La cuantización aplicada por oQ distribuye la precisión de forma no uniforme: el 58.1% de los pesos lógicos (33.018B) se almacena en affine 6-bit con grupo 64, el 36.0% (20.480B) corresponde a la tabla N-gram en affine 6-bit con grupo 32, el 4.8% (2.726B) en affine 8-bit grupo 64, el 0.8% (0.447B) en FP32 (probablemente el módulo de visión), y porcentajes mínimos en FP16 y affine 8-bit grupo 128. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto y razonamiento: el modelo de lenguaje de 35B parámetros soporta tareas generativas generales, aunque no hay benchmarks publicados que lo confirmen.
- Capacidades multimodales: la presencia de un módulo de visión de 0.447B parámetros indica soporte de entrada de imágenes, aunque no se detalla su alcance.
- Predicción multi-token (MTP): la cabeza MTP de 0.859B permite decodificación especulativa y potencialmente mayor throughput en inferencia.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint está en formato MLX y cuantizado a ~7 bits efectivos, lo que permite ejecutar un MoE de 35B en Macs con memoria unificada de 64 GB o superior, usando la librería MLX.
- Prototipado de aplicaciones multimodales: el módulo de visión integrado permite experimentar con tareas imagen-texto en local sin depender de APIs externas, útil para investigadores que necesitan privacidad de datos.
- Evaluación de técnicas de cuantización mixta: el checkpoint sirve como referencia para estudiar el impacto de combinar 6 y 8 bits con distintos tamaños de grupo en la calidad de un MoE, comparándolo con el modelo base en FP16.
- Investigación sobre decodificación especulativa: la cabeza MTP incluida permite experimentar con multi-token prediction para reducir latencia en generación de texto.
- Despliegue de asistentes conversacionales en local: para desarrolladores que necesitan un LLM de gran tamaño sin conexión a internet, aunque la falta de datos sobre contexto e idiomas limita la planificación.
- Fine-tuning ligero sobre el checkpoint cuantizado: aunque la cuantización complica el ajuste, es posible usar técnicas como LoRA sobre las capas en mayor precisión para adaptar el modelo a dominios concretos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~49.6 GB de peso en disco; para inferencia se necesita memoria suficiente para cargar el checkpoint completo más el espacio de activaciones y caché KV, por lo que se recomienda un mínimo de 64 GB de memoria unificada.
- GPU recomendadas: el formato MLX está diseñado para Apple Silicon (series M1/M2/M3/M4 con memoria unificada); no es compatible directamente con CUDA sin conversión.
- ¿Cabe en GPU consumer? En GPUs NVIDIA consumer (RTX 4090 con 24 GB) no cabe sin cuantización adicional; en Apple Silicon con 64 GB o más, sí.
- Opciones de despliegue: MLX (librería nativa), mlx-lm para generación; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ6e-fp16-mtp | 56.823B totales (35B lenguaje) | no disponible | no disponible | safetensors MLX | Hugging Face, 0 descargas |
| Qwen4-35B-A3B (base, hipotético) | 35B | no disponible | no disponible | no disponible | no disponible en la información |
| Otros MoE cuantizados en MLX | no disponible | no disponible | no disponible | MLX | no disponible |

No se dispone de información suficiente para establecer una comparativa rigurosa con alternativas concretas de la misma categoría.

## Limitaciones y advertencias

- La licencia no está publicada, lo que impide determinar si el uso comercial está permitido; es un riesgo crítico para producción.
- No hay información sobre idiomas soportados, sesgos conocidos ni tasas de alucinación del modelo base.
- La cuantización mixta a ~7 bits efectivos puede degradar la calidad respecto al modelo en FP16, especialmente en tareas de razonamiento matemático o código; no se han publicado evaluaciones que lo cuantifiquen.
- El checkpoint tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-04), por lo que no ha sido validado por la comunidad.
- El formato MLX limita el despliegue a hardware Apple Silicon; no es directamente portable a CUDA sin conversión.
- La tabla N-gram de 20.480B parámetros representa el 36% de los pesos lógicos y está cuantizada a 6 bits con grupo 32; su impacto en la calidad final no está documentado.
- No se dispone de información sobre la longitud de contexto, lo que impide planificar aplicaciones que requieran ventanas largas.
- El modelo base Qwen4-35B-A3B no está descrito en la información proporcionada; no se puede confirmar su procedencia, entrenamiento ni rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ6e-fp16-mtp
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx

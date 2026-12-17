# chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp

## Resumen

ThinkingCap-Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp es una version cuantizada en formato MLX del modelo Qwen4-35B-A3B, una arquitectura MoE (mixture of experts) de la familia Qwen4 con 35.038B parametros en el modelo de lenguaje y 0.859B en la cabeza MTP. El checkpoint lo publica el usuario `chimpanzeetaxidriver` mediante la herramienta oQ (oMLX v0.8.6rc2) de cuantizacion de precision mixta, y esta disenado para ejecutarse en Apple Silicon a traves de la libreria MLX.

La particularidad de esta variante es la combinacion de tres tecnicas: cuantizacion mixta con una media efectiva de 6.976 bits por peso (excluyendo la tabla de embeddings N-gram), una tabla de embeddings N-gram de 20.480B parametros almacenada en FP16 que ocupa 38.148 GiB, y una cabeza MTP (multi-token prediction) de 0.859B. El checkpoint completo pesa 72.650 GB (67.661 GiB) y tiene un promedio de 10.228 bits por peso.

El modelo es relevante como ejemplo de despliegue de un MoE de ~35B en hardware de consumo Apple mediante cuantizacion agresiva con precision mixta, manteniendo los tensores sensibles en FP16 y cuantizando el grueso de los pesos a 6 bits. No hay informacion publicada sobre el modelo base original, su licencia o sus idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (qwen4_moe) con cabeza MTP y tabla de embeddings N-gram |
| Parametros totales | 56.823B (35.038B LM + 20.480B N-gram + 0.447B vision + 0.859B MTP) |
| Parametros activos | No disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: affine 6-bit group 64, affine 8-bit group 128, affine 8-bit group 64, FP16, FP32, I64 |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de la familia Qwen4 con el identificador `qwen4_moe`. El checkpoint incluye cuatro componentes diferenciados: el modelo de lenguaje (35.038B parametros, 27.187 GiB), una tabla de embeddings N-gram (20.480B parametros, 38.148 GiB en FP16), un modulo de vision (0.447B parametros, 1.664 GiB en FP32) y una cabeza MTP (0.859B parametros, 0.663 GiB). La inclusion de vision y MTP indica que el modelo base soporta entrada multimodal y decodificacion especulativa mediante prediccion multi-token.

La cuantizacion se realizo con oQ (oMLX v0.8.6rc2) en modo de precision mixta. El reparto de bits es: 58.106% de los pesos logicos en affine 6-bit group 64 (6.50 bits efectivos), 4.798% en affine 8-bit group 64 (8.50 bits), 0.227% en affine 8-bit group 128 (8.25 bits), 36.083% en FP16 (16 bits) y 0.786% en FP32 (32 bits). El grueso del modelo de lenguaje se cuantiza a 6 bits, mientras que la tabla N-gram y los tensores criticos se mantienen en FP16/FP32. No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de RLHF/DPO.

## Capacidades

- Generacion de texto y razonamiento (inferido de la arquitectura Qwen4, sin confirmar en la model card).
- Soporte de vision: el checkpoint incluye un modulo de vision de 0.447B parametros.
- Decodificacion especulativa via cabeza MTP (multi-token prediction) de 0.859B parametros.
- Capacidad N-gram: tabla de embeddings N-gram de 20.480B parametros, orientada a mejorar la prediccion de tokens frecuentes o dominios especificos.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking: no disponible.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint esta en formato MLX y cuantizado a 6 bits en el LM, lo que permite ejecutar un MoE de ~35B en Macs con memoria unificada de 64-96 GB, usando la libreria MLX de Apple.
- Decodificacion especulativa de baja latencia: la cabeza MTP integrada permite generar varios tokens por paso de verificacion, reduciendo la latencia en generacion autoregresiva sobre Apple Silicon.
- Aplicaciones con vocabulario o dominio repetitivo: la tabla N-gram de 20.480B parametros puede aprovecharse para tareas con patrones de tokens muy repetitivos (codigo, plantillas, logs) donde la prediccion N-gram complementa al transformer.
- Procesamiento multimodal en local: el modulo de vision de 0.447B parametros permite tareas de imagen-texto en el mismo checkpoint, sin necesidad de un modelo de vision separado.
- Experimentacion en investigacion: como checkpoint de referencia para estudiar el impacto de la cuantizacion mixta 6-bit/8-bit/FP16 en la calidad de un MoE Qwen4.
- Despliegue en entornos sin GPU NVIDIA: alternativa para equipos Apple donde vLLM o TGI no estan disponibles, usando MLX como runtime nativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: el checkpoint completo ocupa 67.661 GiB (72.650 GB), por lo que se necesita un Mac con al menos 96 GB de memoria unificada para cargarlo completo con margen para el contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 96 GB o superior (M2 Ultra, M3 Ultra, M4 Max de 128 GB). No es compatible con GPU NVIDIA en su formato actual, al estar en MLX.
- Cabe en consumer GPU: no en GPUs NVIDIA de consumo por el formato MLX y el tamano del checkpoint; en Apple Silicon de gama alta si.
- Opciones de despliegue: MLX (libreria nativa), mlx-lm, oMLX. No compatible directamente con vLLM, llama.cpp, Ollama ni TGI sin conversion previa de formato.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| ThinkingCap-Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp | 56.823B totales (35.038B LM) | No disponible | No disponible | MLX safetensors | Hugging Face (0 descargas) |
| Qwen4-35B-A3B (base) | ~35B LM | No disponible | No disponible | safetensors | No confirmado en la informacion |
| Alternativas MoE de ~35B en MLX | No disponible | No disponible | No disponible | MLX | No disponible |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que verificar la licencia del modelo base Qwen4-35B-A3B antes de usarlo en produccion.
- Modelo con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni de calidad verificada.
- Tamano del checkpoint (72.650 GB) muy elevado para un modelo de ~35B, debido a la tabla N-gram en FP16 (38.148 GiB) y a los tensores en FP16/FP32 (36.083% y 0.786% de los pesos).
- Formato exclusivo MLX: no se puede cargar directamente en vLLM, llama.cpp, Ollama ni TGI sin conversion.
- Riesgo de alucinacion y sesgos: no disponible, al no haber model card del modelo base ni evaluaciones publicadas.
- Contexto e idiomas no documentados: no se puede garantizar el soporte multilingue ni la ventana de contexto.
- La cuantizacion mixta a 6 bits puede degradar tareas de razonamiento o codigo frente al modelo en FP16; no hay benchmarks que lo cuantifiquen.
- El identificador del modelo (`Qwen4`) no corresponde a una familia publicada y verificable en la informacion disponible; conviene confirmar la procedencia del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/ThinkingCap-Qwen4-35B-A3B-oQ6e-fp16-ngram-mtp
- Repositorio oQ / oMLX: https://github.com/jundot/omlx

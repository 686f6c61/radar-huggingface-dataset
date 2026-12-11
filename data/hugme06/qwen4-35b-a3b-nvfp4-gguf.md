# Hugme06/Qwen4-35B-A3B-NVFP4-GGUF

## Resumen

Qwen4-35B-A3B-NVFP4-GGUF es una conversión al formato GGUF del checkpoint RadixArk/Qwen4-35B-A3B-NVFP4, que a su vez es una cuantización en NVFP4 del modelo Qwen4-35B-A3B de Alibaba. Se trata de un modelo de mezcla de expertos (MoE) con arquitectura híbrida que combina Gated DeltaNet (atención lineal) con Qwen Sparse Attention (QSA), orientado a inferencia eficiente con un subconjunto reducido de parámetros activos por token.

El repositorio lo publica el usuario Hugme06 y su función es empaquetar los pesos cuantizados en GGUF para permitir su ejecución en llama.cpp, incluyendo soporte para tensores NVFP4 en rutas de cómputo Metal y CPU. El checkpoint mantiene la mezcla de precisión original: los expertos enrutados en NVFP4 (W4A4) y el resto de componentes en BF16.

Es relevante porque permite desplegar un modelo MoE de gran tamaño con pesos de 4 bits en hardware de consumo, manteniendo sin cuantizar las partes sensibles (atención, routers, normas, embeddings y capa MTP). El repo ocupa unos 46 GB repartidos en 7 ficheros, todos necesarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention (QSA) + hyper-connections |
| Parametros totales | 56.376.752.001 (dato real de safetensors); el nombre comercial indica 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4, grupo 16, escalas de bloque FP8-E4M3) en expertos enrutados; FP8-E4M3 en tabla PLE n-gram; BF16 en el resto |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (7 ficheros, ~46 GB en total) |

## Arquitectura y entrenamiento

El modelo base es una MoE con 40 capas MoE y arquitectura híbrida: combina capas de Gated DeltaNet (atención lineal con estado recurrente) con capas de Qwen Sparse Attention, que incluye un indexer para selección dispersa de tokens. Incorpora además hyper-connections, un experto compartido, routers y una capa MTP (multi-token prediction), presumiblemente para decodificación especulativa.

La cuantización se realizó con NVIDIA Model Optimizer sobre el checkpoint original de Alibaba. En esta conversión GGUF se preserva bit a bit la mezcla de precisión del checkpoint NVFP4: los expertos enrutados de las 40 capas MoE van en NVFP4 con escalas por experto (`F32` `.scale` e `.input_scale`), la tabla PLE n-gram de la capa 1 va en FP8-E4M3 con escala escalar, y el resto (atención lineal, atención QSA e indexer, hyper-connections, experto compartido, routers, normas, embedding de tokens, `lm_head` y capa MTP) permanece en BF16. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con arquitectura MoE de activación dispersa (3B activos según nomenclatura).
- Capacidad de decodificación multi-token mediante la capa MTP incluida en el checkpoint.
- Soporte de atención de contexto largo potencial gracias a la combinación de atención lineal (Gated DeltaNet) y atención dispersa (QSA), si bien la longitud exacta de contexto no está disponible.
- Ejecución en llama.cpp con soporte NVFP4 (Metal `mul_mm_id_tensor_nvfp4`, CPU `vec_dot_nvfp4_q8_0`).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling y uso agéntico: no confirmados en la información disponible.

## Casos de uso

- Despliegue local en estaciones de trabajo con GPU de consumo: al mantener los expertos en NVFP4, el modelo puede ejecutarse con llama.cpp en equipos con memoria unificada o VRAM suficiente, reduciendo el coste frente a un checkpoint BF16.
- Inferencia en Apple Silicon: la ruta Metal con `mul_mm_id_tensor_nvfp4` está específicamente soportada, lo que permite aprovechar la memoria unificada de los chips M-series para un MoE de ~56B parámetros totales.
- Servicio de generación de texto en CPU: la ruta `vec_dot_nvfp4_q8_0` habilita despliegues sin GPU para cargas de baja concurrencia.
- Prototipado e investigación de arquitecturas híbridas: útil para estudiar el comportamiento de Gated DeltaNet + QSA en un entorno GGUF reproducible.
- Evaluación de cuantización NVFP4: sirve como referencia para medir la degradación de calidad de W4A4 con escalas FP8 frente al checkpoint original.
- Integración en pipelines de generación con decodificación especulativa: la capa MTP preservada en BF16 permite experimentar con multi-token prediction en llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño en disco: ~46 GB en 7 ficheros GGUF, todos necesarios.
- VRAM estimada para inferencia: al menos ~46 GB para cargar el modelo completo; con overhead de contexto y caché KV, se recomienda 48-64 GB.
- GPU recomendadas: A100 80 GB, H100, o GPUs con 48 GB o más (RTX 6000 Ada, A6000). En GPUs de 24 GB no cabe el modelo completo.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090 sin offloading parcial a RAM del sistema; sí puede ejecutarse en Apple Silicon con memoria unificada de 64 GB o más.
- Opciones de despliegue: llama.cpp con build que soporte NVFP4 (Metal y CPU). vLLM, TGI u Ollama no están confirmados para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales | Activos | Contexto | Cuantizacion | Licencia | Formato |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4-GGUF (este) | 56,4B | 3B (nominal) | no disponible | NVFP4 + FP8 + BF16 | Apache-2.0 | GGUF |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 56,4B | 3B (nominal) | no disponible | NVFP4 + FP8 + BF16 | Apache-2.0 | safetensors |
| Qwen4-35B-A3B (original Alibaba) | 56,4B | 3B (nominal) | no disponible | BF16 | Apache-2.0 (presumible) | safetensors |

No se dispone de datos de benchmarks ni de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Requiere una build de llama.cpp con soporte NVFP4 específico (Metal `mul_mm_id_tensor_nvfp4`, CPU `vec_dot_nvfp4_q8_0`); builds estándar no cargarán los tensores correctamente.
- Los 7 ficheros GGUF son obligatorios; no es posible ejecutar con un subconjunto.
- La cuantización W4A4 en expertos puede degradar la calidad frente al checkpoint BF16 original; no se han publicado evaluaciones comparativas.
- El nombre "35B-A3B" no coincide con los 56,4B parámetros totales reales del safetensors; conviene verificar el significado exacto de la nomenclatura antes de dimensionar hardware.
- No hay información sobre idiomas soportados, sesgos, tasas de alucinación ni contexto máximo efectivo.
- Licencia Apache-2.0 permite uso comercial, pero se recomienda revisar los términos del modelo base original de Alibaba y del checkpoint RadixArk.
- Repositorio con 0 descargas y creado recientemente: sin validación comunitaria ni reportes de calidad en producción.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/Hugme06/Qwen4-35B-A3B-NVFP4-GGUF
- Modelo base (RadixArk): https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4

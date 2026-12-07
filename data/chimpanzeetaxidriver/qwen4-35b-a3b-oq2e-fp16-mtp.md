# chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-mtp

## Resumen

Qwen4-35B-A3B-oQ2e-fp16-mtp es una cuantizacion mixta de precision del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario chimpanzeetaxidriver. Se trata de un checkpoint cuantizado con la herramienta oQ (oMLX v0.8.5) y empaquetado en formato MLX, pensado para ejecutar un modelo MoE de gran tamano en hardware Apple Silicon con un consumo de memoria reducido. El checkpoint completo ocupa 28,2 GB en disco y mantiene un pipeline image-text-to-text, por lo que conserva la torre de vision del modelo original.

El modelo base es un Mixture of Experts con 35.038B parametros logicos en el language model y 0.859B en la cabeza MTP (multi-token prediction), ademas de una torre de vision de 0.447B y una tabla de embeddings N-gram de 20.480B. El checkpoint empaquetado suma 56.823B parametros totales segun safetensors. La cuantizacion aplica 2 bits afines (grupo 64) al 56,7% de los pesos, 4 bits a la tabla N-gram y 8 bits a una fraccion pequena de tensores sensibles, con un promedio efectivo de 3.381 bits/peso excluyendo la tabla N-gram y 3.964 bits/peso sobre el checkpoint completo.

Su relevancia es practica: permite desplegar un MoE multimodal de ~35B activos en un Mac con memoria unificada de 32-64 GB, algo inviable con los pesos en FP16. No obstante, es un artefacto de cuantizacion de un tercero, no un modelo oficial de Qwen, y requiere Trust Remote Code para cargar tokenizer y plantilla de chat.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer multimodal (qwen4_moe) con cabeza MTP |
| Parametros totales | 56.823.261.843 (checkpoint empaquetado) |
| Parametros activos | no disponible (el nombre del modelo base sugiere ~3B activos, no confirmado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 2-bit g64, 4-bit g64, 8-bit g128, 8-bit g64, FP16, FP32; tabla N-gram affine 4-bit g32 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion del modelo base Qwen4-35B-A3B, que segun la nomenclatura corresponde a una arquitectura Mixture of Experts con aproximadamente 35B parametros en el language model y ~3B activos por token. El checkpoint anade una cabeza MTP (multi-token prediction) de 0.859B parametros, una torre de vision de 0.447B y una tabla de embeddings N-gram de 20.480B, lo que sugiere un esquema de decodificacion especulativa o prediccion multi-token apoyado en esa tabla. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO.

La innovacion tecnica de este artefacto es la cuantizacion mixta de oQ: los pesos del language model se comprimen a 2 bits afines en grupo de 64 (32.212B parametros, 9.375 GiB), se preservan en 8 bits los tensores mas sensibles (2.677B en g64 y 0.129B en g128) y se mantienen en FP32 los 0.447B de la torre de vision y en FP16 0.023B. La tabla N-gram se cuantiza a 4 bits en grupo de 32 (11.921 GiB). El resultado es un checkpoint de 26.224 GiB de almacenamiento real con un promedio de 3.964 bits/peso. La carga requiere Trust Remote Code porque el tokenizer y la plantilla de chat incluyen codigo Python en el repositorio.

## Capacidades

- Generacion de texto y razonamiento en el language model cuantizado a 2 bits en su mayoria.
- Procesamiento de imagen y texto (pipeline image-text-to-text), conservando la torre de vision en FP32.
- Prediccion multi-token mediante la cabeza MTP, potencialmente util para decodificacion especulativa.
- Soporte de plantilla de chat propia incluida en el repositorio (requiere Trust Remote Code).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, function calling y comportamiento agentico: no confirmados en la informacion disponible.
- No se documentan modos de razonamiento explicito ni capacidades de audio.

## Casos de uso

- Inferencia local en Apple Silicon: el checkpoint de 26.224 GiB permite cargar un MoE multimodal en Macs con 32-64 GB de memoria unificada usando MLX, sin necesidad de GPU dedicada.
- Prototipado de asistentes multimodales: al conservar la torre de vision en FP32, puede usarse para experimentar con tareas de image-text-to-text en local antes de pasar a un despliegue mayor.
- Evaluacion de tecnicas de cuantizacion agresiva: sirve como referencia para medir la degradacion de un MoE a ~3.96 bits/peso frente al modelo base en FP16.
- Investigacion sobre decodificacion especulativa: la cabeza MTP y la tabla N-gram permiten experimentar con prediccion multi-token en entornos MLX.
- Pruebas de pipelines de chat con plantilla personalizada: util para validar el renderizado de conversaciones y el tokenizer incluidos en el repositorio.
- Despliegue de bajo coste en estaciones de trabajo Mac para tareas de generacion de texto con contexto moderado, aceptando la perdida de calidad propia de 2 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: ~26,2 GiB de pesos mas overhead de activaciones y cache KV; se recomienda un minimo de 32 GB de memoria unificada y 48-64 GB para contextos largos.
- GPU recomendadas: hardware Apple Silicon con memoria unificada (M2 Pro/Max, M3 Pro/Max, M4 Pro/Max); no es un checkpoint para CUDA por su formato MLX.
- Cabe en GPU consumer: si, en Macs con 32 GB o mas de memoria unificada; no en GPUs consumer NVIDIA por incompatibilidad de formato.
- Opciones de despliegue: libreria MLX (mlx-lm / mlx-vlm segun soporte de vision); requiere Trust Remote Code activado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-oQ2e-fp16-mtp (este) | 56.823B empaquetados, ~35B LM | no disponible | MLX safetensors, ~3.96 bits/peso | apache-2.0 | Hugging Face, 116 descargas |
| Qwen/Qwen4-35B-A3B (base) | ~35B LM | no disponible | safetensors FP16/BF16 | apache-2.0 | Hugging Face |
| Otras cuantizaciones del mismo base (GGUF, AWQ) | ~35B LM | no disponible | GGUF / varios | apache-2.0 | no disponible en la informacion |

## Limitaciones y advertencias

- Cuantizacion muy agresiva: el 56,7% de los pesos esta a 2 bits, lo que previsiblemente degrada calidad, coherencia y razonamiento frente al modelo base; no hay benchmarks que lo cuantifiquen.
- Requiere Trust Remote Code: el tokenizer y la plantilla de chat ejecutan codigo Python del repositorio, lo que implica un riesgo de seguridad si no se audita.
- Formato MLX: no es directamente utilizable en CUDA, vLLM, TGI ni llama.cpp.
- Es un artefacto de un tercero (chimpanzeetaxidriver), no una publicacion oficial de Qwen; no hay garantias de mantenimiento.
- Idiomas soportados no documentados; el comportamiento multilingue puede diferir del modelo base.
- Riesgo de alucinacion inherente al modelo base, potencialmente amplificado por la cuantizacion.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de las herramientas de cuantizacion.
- Solo 116 descargas y 0 likes: poca validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/chimpanzeetaxidriver/Qwen4-35B-A3B-oQ2e-fp16-mtp
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta de cuantizacion oQ (oMLX): https://github.com/jundot/omlx

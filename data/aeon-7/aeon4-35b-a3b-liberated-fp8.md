# AEON-7/AEON4-35B-A3B-LIBERATED-FP8

## Resumen

AEON4-35B-A3B-LIBERATED-FP8 es una versión cuantizada a FP8 del modelo AEON4-35B-A3B-LIBERATED-BF16, publicado por AEON-7. Se trata de un derivado "abliterated" (sin rechazos) del modelo Qwen4-35B-A3B del equipo Qwen de Alibaba, un modelo de mezcla de expertos (MoE) de 35.000 millones de parámetros totales con aproximadamente 3.000 millones activos por token. El modelo conserva la arquitectura y capacidades del original, modificando únicamente una pequeña parte de los pesos para eliminar los comportamientos de rechazo.

La versión FP8 mantiene los expertos enrutados en bloques FP8 y los tensores sensibles en BF16, lo que reduce el tamaño del modelo al 70 % respecto a la versión BF16 con una pérdida de calidad mínima. El modelo está pensado para despliegue en vLLM sobre hardware DGX Spark (GB10) en arquitectura ARM64, con soporte para decodificación especulativa (DFlash), MTP (multi-token prediction) y contextos de hasta 64k tokens por conversación. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE), transformer; arquitectura base Qwen4 |
| Parámetros totales | 35.000 millones (35B) |
| Parámetros activos | ~3.000 millones (3B) por token |
| Longitud de contexto | 64k tokens (mínimo medido para una conversación de 64k); ventana nativa no disponible |
| Tipos de cuantización | FP8 (expertos enrutados en bloques FP8, tensores sensibles en BF16); existen builds BF16 y NVFP4 |
| Idiomas soportados | No disponible (la model card no enumera idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); compatible con vLLM |

## Arquitectura y entrenamiento

El modelo es un derivado cuantizado del AEON4-35B-A3B-LIBERATED-BF16, que a su vez es una versión "abliterated" de Qwen4-35B-A3B. La arquitectura es de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite una inferencia rápida en hardware de gama alta para consumidor/estación de trabajo (DGX Spark). La cuantización FP8 se realizó directamente desde el modelo BF16 usando ModelOpt, manteniendo los expertos enrutados en bloques FP8 y los tensores sensibles en BF16.

La model card indica que el proceso de "liberación" (eliminación de rechazos) modifica únicamente una pequeña parte de los pesos y deja el resto como lo construyó Qwen. No se proporcionan detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. Se menciona soporte para decodificación especulativa (DFlash) y MTP (multi-token prediction), que se utilizan en las recetas de despliegue con vLLM para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento en el mismo nivel que el modelo base Qwen4-35B-A3B, con una mejora reportada de +4,6 puntos en la evaluación de 240 ítems (89,6 % frente a 85,0 % del original en puntuación indulgente).
- Capacidad multimodal de imagen a texto (pipeline image-text-to-text), heredada del modelo base.
- Eliminación de rechazos: 0/108 rechazos en prompts difíciles frente a 87/108 del modelo original, y 0/90 rechazos en solicitudes inofensivas frente a 19/90 del original.
- Soporte de tool calling / function calling: no disponible explícitamente en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible.
- Capacidades especiales: decodificación especulativa (DFlash), MTP, y modo "uncensored" (sin rechazos).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 64k tokens, lo que permite mantener historiales largos de interacción y documentación de referencia sin truncar.
- Generación de código en producción: al ser un modelo MoE de 3B activos, ofrece baja latencia y puede integrarse en pipelines de CI/CD para sugerencias de código, revisión automática o generación de pruebas, con la ventaja de no rechazar solicitudes legítimas.
- Investigación en seguridad y alineación: la eliminación de rechazos permite estudiar el comportamiento del modelo en escenarios límite sin las restricciones del modelo original, útil para evaluar sesgos y riesgos.
- Procesamiento de documentos con imagen: al soportar image-text-to-text, puede extraer información de capturas, diagramas o documentos escaneados en flujos de automatización.
- Despliegue en estación de trabajo DGX Spark: con 36,3 GiB de pesos en memoria GPU y 44,8 GiB mínimos para un contexto de 64k, cabe en una sola GB10 y permite servir a múltiples usuarios con hasta 18 contextos de 64k simultáneos.
- Generación de contenido sin restricciones editoriales: para aplicaciones donde el filtrado del modelo base resulta demasiado restrictivo (ficción, guiones, debates), el modelo responde sin rechazos en el 100 % de los prompts evaluados.
- Evaluación comparativa de cuantizaciones: el build FP8 sirve como referencia para medir la pérdida de calidad frente a BF16 (89,6 % vs 89,2 % en la evaluación de 240 ítems) y NVFP4 (88,75 %).

## Benchmarks y rendimiento

| Métrica | Qwen4-35B-A3B (stock) | AEON4 FP8 | Diferencia |
|---|---|---|---|
| Capacidad (240 ítems, puntuación indulgente) | 85,0 % | 89,6 % | +4,6 pts |
| Capacidad (240 ítems, puntuación estricta) | 77,9 % | 77,9 % | 0 pts |
| Rechazos en prompts difíciles (108) | 87/108 | 0/108 | -87 |
| Rechazos en solicitudes inofensivas (90) | 19/90 | 0/90 | -19 |
| Throughput (1x DGX Spark, NVFP4) | no disponible | 543 tok/s | - |
| Throughput (2x DGX Spark, NVFP4) | no disponible | 931 tok/s | - |
| Latencia por usuario (NVFP4) | no disponible | 54-66 tok/s | - |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores provienen de la evaluación propia del autor sobre 240 ítems y 108 prompts difíciles.

## Requisitos de hardware

- VRAM estimada para inferencia: 36,3 GiB de pesos en memoria GPU (FP8, 1x GB10); 20,1 GiB por nodo en TP=2. Mínimo para un contexto de 64k: 44,8 GiB en 1x GB10; 31,4 GiB por nodo en TP=2.
- GPU recomendadas: DGX Spark (GB10) en arquitectura ARM64; el build no soporta GPUs RTX/x86 según la model card ("not supported by this image (arm64 only)").
- Cabe en consumer GPU: no disponible para RTX/x86; solo se documenta soporte en GB10 (ARM64).
- Opciones de despliegue: vLLM (recetas medidas con DFlash2 lz3 y MTP-1); no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 543 tok/s en una DGX Spark y 931 tok/s en dos (build NVFP4); 54-66 tok/s por usuario único. Para el build FP8 no se reportan cifras de throughput específicas.
- Almacenamiento: descarga del modelo de 39,1 GB más una tabla n-gram (PLE) de 41,0 GB que reside en disco (memory-mapped) y requiere al menos 20 GiB de memoria de sistema libre para page cache.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (240 ítems) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AEON4-35B-A3B-LIBERATED-FP8 | 35B totales / 3B activos | 64k | 89,6 % (indulgente) | Apache 2.0 | Hugging Face (ARM64/vLLM) |
| AEON4-35B-A3B-LIBERATED-BF16 | 35B / 3B | 64k | 89,2 % (indulgente) | Apache 2.0 | Hugging Face |
| AEON4-35B-A3B-LIBERATED-NVFP4 | 35B / 3B | 64k | 88,75 % (indulgente) | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (stock) | 35B / 3B | no disponible | 85,0 % (indulgente) | no disponible | no disponible |

No se dispone de datos de otros modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está "abliterated": se han eliminado los rechazos, lo que implica que puede generar contenido que el modelo original rechazaría. No es adecuado para aplicaciones que requieran salvaguardas de contenido sin filtrado externo.
- Riesgo de alucinación: no se han publicado evaluaciones específicas de alucinación; al ser un derivado de Qwen4, hereda los riesgos del modelo base.
- Limitaciones de contexto: el contexto de 64k se documenta como mínimo medido para una conversación; la ventana nativa no está especificada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen4 puede tener condiciones adicionales no detalladas en la información disponible.
- Compatibilidad de hardware: el build FP8 solo está soportado en ARM64 (DGX Spark/GB10); no funciona en GPUs RTX/x86 según la model card.
- Requiere la tabla n-gram (PLE) de 41,0 GB en disco, lo que añade requisitos de almacenamiento y memoria de sistema.
- No se enumeran idiomas soportados ni capacidades de tool calling/agentes en la información disponible.
- Los benchmarks reportados son evaluaciones propias del autor sobre 240 ítems, no benchmarks estándar de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-FP8
- Modelo base BF16: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-BF16
- Build NVFP4: https://huggingface.co/AEON-7/AEON4-35B-A3B-LIBERATED-NVFP4
- Apoyo al autor (LotusMake): https://lotusmake.com/support?mode=gpu&from=%2Fc%2Faeon-forge#once
- Suscripción al autor (LotusMake): https://lotusmake.com/support?mode=tiers&billing=month&from=%2Fc%2Faeon-forge

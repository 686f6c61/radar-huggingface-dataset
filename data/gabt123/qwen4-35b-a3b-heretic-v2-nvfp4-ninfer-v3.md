# Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3

## Resumen

Qwen4-35B-A3B-Heretic V2 NVFP4 NInfer V3 es un artefacto de inferencia empaquetado por Gabt123 a partir del checkpoint abliterado `synthetic0x/Qwen4-35B-A3B-Heretic`, un derivado de Qwen4-35B-A3B con las direcciones de rechazo suprimidas mediante búsqueda multiobjetivo de Pareto (técnica heredada de Heretic). El modelo base es un transformer de tipo mezcla de expertos (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, y añade una torre de visión de 27 bloques para entrada image-text-to-text.

Este repositorio concreto no distribuye pesos en safetensors ni GGUF, sino un artefacto nativo `.ninfer` versión 3 pensado para el motor NInfer sobre GPUs Blackwell (`sm_120a`, objetivo `rtx5090`). Incluye el texto cuantizado en NVFP4 para los expertos enrutados y FP8 con escalado por fila para las lineales densas, la torre de visión en BF16 y un drafter DFlash2 para decodificación especulativa. La versión V2 incorpora un LoRA DenseOnly fusionado en los pesos que corrige los problemas de rechazo detectados en la V1.

Su relevancia es doble: por un lado demuestra un pipeline de cuantización agresiva (NVFP4 + FP8 + NF4 para la tabla PLE) que permite servir un MoE de 35B en una GPU de 32 GB; por otro, documenta de forma inusualmente transparente el postmortem de la evaluación de abliteración de la V1, incluyendo la corrección de una métrica errónea. La licencia es Apache 2.0 y los idiomas declarados son inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Qwen4MoeForCausalLM), 40 capas, 256 expertos por capa, top-8; atención híbrida con GDN/QSA; torre de visión ViT de 27 bloques |
| Parametros totales | 35B (aproximado, segun nomenclatura del modelo base) |
| Parametros activos | 3B (aproximado, segun nomenclatura del modelo base) |
| Longitud de contexto | 1.048.576 tokens nativos; 786.432 con `--kv-dtype fp8`, 1.048.576 con `--kv-dtype k8v4` |
| Tipos de cuantizacion | NVFP4 (expertos enrutados, `batched_block_scale_k16_m128x4_v1`), FP8 E4M3 con escala por fila en BF16 (lineales GDN/QSA/HC/shared/final, embedding y cabeza principal), NF4 (tabla PLE, `row_paged_g16_4k_v1`, 10,9 GiB), Q4 (cabeza de propuesta de vocabulario completo), BF16 (visión y drafter DFlash2) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefacto nativo `.ninfer` versión 3 (no safetensors ni GGUF); 1335 objetos, 33.698.574.340 bytes en dos ficheros |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 capas con 256 expertos por capa y enrutamiento top-8, lo que explica la relación 35B/3B entre parámetros totales y activos. La arquitectura incorpora lineales denominadas GDN, QSA y HC junto con expertos compartidos, y una tabla PLE (probablemente de embeddings posicionales o de lookup extendido) que en este artefacto se almacena en NF4 con paginación por filas. La torre de visión es un ViT de 27 bloques con anchura 1152 y proyección fusionada a 2048 en BF16. El drafter DFlash2 (`RadixArk/Qwen4-35B-A3B-Dflash2`) se incluye en BF16 para decodificación especulativa con K=7 tokens por defecto.

El entrenamiento original del modelo base no está documentado en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO: no disponible). Lo que sí está documentado es el proceso de abliteración: la V1 aplicó una búsqueda multiobjetivo de Pareto que minimiza simultáneamente rechazos y divergencia KL, implementada por synthetic0x como una versión específica para `qwen4_moe` de la herramienta Heretic. La V2 aplica un LoRA DenseOnly de rango 3 y alpha 3,0 sobre 52 módulos en las capas 8 a 33 (`linear_attn.out_proj`, `mlp.shared_expert.down_proj`, `self_attn.o_proj`), fusionado en FP32 y almacenado en BF16 con un delta relativo por tensor de aproximadamente el 4 %. No se tocan los bancos de expertos.

La innovación técnica destacable del artefacto es la combinación de cuantizaciones heterogéneas por componente (NVFP4 para expertos, FP8 para densas, NF4 para PLE, Q4 para la cabeza de propuesta) junto con decodificación especulativa DFlash2 y una cabeza de propuesta de vocabulario completo optimizada, todo orquestado por el planificador de memoria de NInfer para encajar en 32 GB.

## Capacidades

- Generación de texto y razonamiento en inglés y chino, con modo de pensamiento (thinking) activable o desactivable.
- Procesamiento de imágenes: pipeline image-text-to-text con torre ViT de 27 bloques, activable mediante el flag `--vision`.
- Generación de código y matemáticas, evidenciada por el smoke test aritmético (`17*23` → `391` con thinking desactivado).
- Decodificación especulativa mediante el drafter DFlash2 incluido, con 7 tokens de borrador por defecto.
- Cabeza de propuesta de vocabulario completo en Q4 para acelerar la verificación especulativa.
- Soporte de contexto extremadamente largo (hasta 1.048.576 tokens con KV en `k8v4`).
- Comportamiento sin rechazos (abliterado): el objetivo declarado del checkpoint es eliminar las respuestas de negativa, con correcciones específicas en V2 para el modo thinking.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: gracias a la ventana de hasta 1.048.576 tokens y a la torre de visión, se puede ingerir un corpus completo de informes escaneados, contratos o papers con figuras y hacer preguntas sobre el conjunto sin trocear el contexto.
- Asistencia técnica sobre bases de código completas: el contexto de un millón de tokens permite cargar repositorios enteros y mantener conversaciones multi-turno sobre ellos, con generación de parches y explicaciones.
- Procesamiento por lotes en una sola GPU de 32 GB: el artefacto ocupa 20,2 GiB de pesos, lo que deja margen para KV y permite desplegar el servicio en una RTX 5090 o RTX PRO 4500 Blackwell sin clúster.
- Investigación sobre alineación y abliteración: el repositorio documenta el proceso de supresión de rechazos con métricas de rechazo y divergencia KL, lo que lo convierte en material de estudio para quienes investigan direcciones de rechazo en modelos MoE.
- Generación de contenido creativo sin filtros en inglés y chino: el modelo está diseñado explícitamente para no rechazar peticiones, útil en entornos de escritura asistida donde los filtros estándar interrumpen el flujo.
- Evaluación comparativa de cuantizaciones: al publicar el artefacto con SHA-256 y validación de carga (25,6 s, pesos 20,2 GiB), sirve como referencia reproducible para medir el impacto de NVFP4 frente a FP8 en un MoE de 35B.
- Despliegue de agentes con decodificación especulativa: la combinación de DFlash2 con K=7 y la cabeza de propuesta Q4 reduce la latencia de generación, adecuada para bucles de agente que requieren muchas llamadas cortas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se midieron aquí la puntuación de tool-eval ni la tasa de aceptación de DFlash2, y que la V1 del artefacto midió 88,7 / 89,7 en una métrica truncada en el texto original. Las cifras de rechazo citadas (50,0 % en `en_off` y 37,5 % en `ru_off` para la V1) son mediciones de synthetic0x sobre la V1, no re-medidas para este artefacto, y la propia card declara no hacer ninguna afirmación de rechazo propia.

## Requisitos de hardware

- VRAM: pesos de 20,2 GiB (20,5 GiB según el planificador); el artefacto completo ocupa 33,7 GB en disco pero se carga parcialmente.
- GPU objetivo: clase 32 GB, validado en RTX PRO 4500 Blackwell (SM120, 32 GiB) y pensado para `rtx5090` (`sm_120a`).
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) y RTX PRO 4500 Blackwell; no cabe en GPUs de 24 GB sin recurrir a memoria de host.
- Memoria de host: solo necesaria para la tabla PLE (10,9 GiB) salvo que se use `--ple-placement disk`, en cuyo caso no se requiere RAM adicional pero sí `io_uring` en contenedores (`--security-opt seccomp=unconfined`).
- Motor de despliegue: exclusivamente NInfer (`Neroued/ninfer`) en el commit `dc60e8e9` o posterior, compilado para `sm_120a`. No hay soporte para vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: tiempo de carga medido de 25,6 s; tiempo de conversión de 225,6 s. Throughput de generación: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Motor |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Heretic V2 NVFP4 NInfer V3 (este) | 35B totales / 3B activos | 1.048.576 | NVFP4 + FP8 + NF4 + Q4 | Apache 2.0 | NInfer (Blackwell) |
| Qwen4-35B-A3B-Heretic NVFP4 NInfer V3 (V1) | 35B totales / 3B activos | 1.048.576 | NVFP4 + FP8 + NF4 + Q4 | Apache 2.0 | NInfer (Blackwell) |
| synthetic0x/Qwen4-35B-A3B-Heretic (base) | 35B totales / 3B activos | no disponible | BF16 (presumible) | Apache 2.0 | no disponible |

La comparativa se limita a las variantes del mismo checkpoint porque la información proporcionada no incluye otros modelos de la misma categoría con datos verificables. La diferencia principal entre la V1 y la V2 es la fusión del LoRA DenseOnly, que corrige los rechazos en modo thinking; la V2 no toca los bancos de expertos.

## Limitaciones y advertencias

- El modelo está abliterado: se ha eliminado deliberadamente la capacidad de rechazar peticiones, lo que implica que puede generar contenido dañino, ilegal o NSFW sin filtros. No es apto para despliegues orientados al público sin capas de moderación externas.
- La evaluación de rechazos de la V1 resultó ser un artefacto de medición (límite de 80 tokens en las ejecuciones con etiquetas think y grading por regex). Las cifras de la V2 provienen de synthetic0x y no se han re-medido para este artefacto.
- Riesgo de alucinación: no cuantificado en la información disponible; es un riesgo inherente a los modelos de lenguaje de esta escala.
- Idiomas: solo inglés y chino declarados; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La licencia Apache 2.0 permite uso comercial, pero el comportamiento abliterado puede contravenir políticas de plataformas o legislación local; la responsabilidad recae en el desplegador.
- Dependencia total del motor NInfer y de GPUs Blackwell (`sm_120a`): no hay portabilidad a otros backends ni a GPUs Hopper o Ampere en la información disponible.
- Con `--kv-dtype fp8` no se puede arrancar a 1.048.576 tokens (el planificador agota el presupuesto de KV y recurre a expertos en CPU, que esta build rechaza); hay que usar `k8v4`, que trunca los valores KV a 4 bits y puede degradar la calidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-08; no hay validación comunitaria independiente.
- La fecha de creación (diciembre de 2026) es posterior a la fecha actual habitual de referencia; conviene verificar la integridad de los SHA-256 publicados antes de usar el artefacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-V2-NVFP4-NInfer-V3
- Artefacto V1: https://huggingface.co/Gabt123/Qwen4-35B-A3B-Heretic-NVFP4-NInfer-V3
- Modelo base: https://huggingface.co/synthetic0x/Qwen4-35B-A3B-Heretic
- Drafter DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
- Motor NInfer: https://github.com/Neroued/ninfer
- Heretic (herramienta de abliteración): https://github.com/p-e-w/heretic
- Perfil de p-e-w: https://github.com/p-e-w

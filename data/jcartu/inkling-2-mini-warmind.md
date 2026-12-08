# jcartu/Inkling-2-Mini-WARMIND

## Resumen

Inkling-2-Mini-WARMIND es un ajuste fino (finetune) del modelo multimodal thinkingmachines/Inkling-2-Mini, desarrollado por el usuario jcartu dentro de su familia de checkpoints WARMIND. El modelo base es un transformer con arquitectura MoE (mezcla de expertos) y bucle (looped transformer), con 26.388 millones de parámetros totales y aproximadamente 3.400 millones de parámetros activos, orientado a tareas de imagen-texto-a-texto. Este ajuste aplica una proyección de rango 2 escalada sobre las capas de atención (denominada "over-projection" con alfa mayor que 1) para eliminar comportamientos de rechazo (abliteration) preservando la capacidad de abstención.

La relevancia de esta ficha radica en que combina tres tendencias actuales: la eliminación de censura (uncensored/abliterated) manteniendo métricas de abstención correcta, la cuantización agresiva NVFP4/MXFP8 para expertos con atención en BF16, y el despliegue optimizado en GPUs Blackwell (SM120). El autor reporta que el modelo reduce las negativas en un subconjunto disjunto de 32 a 2 casos (6,25%), manteniendo un 91,7% en un subconjunto de Aider y mejorando ligeramente TruthfulQA MC1 (85,7% frente a 84,7% del modelo base).

El checkpoint se distribuye en safetensors con atención BF16 y expertos cuantizados, con un tamaño de repositorio de 39,7 GB y licencia Apache-2.0, lo que permite uso comercial. Está pensado para despliegues en una sola GPU Blackwell (RTX PRO 6000 o RTX 5090 proyectada) con aproximadamente 22 GiB residentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle (looped transformer), atención BF16 y expertos NVFP4/MXFP8 |
| Parametros totales | 26.388.646.440 (26,4B) |
| Parametros activos | ~3,4B (según model card) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (atención), NVFP4 y MXFP8 (expertos), 8-bit (tag), exportación Flare |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16 + NVFP4/MXFP8); Flare Core para SM120 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de transformer con mezcla de expertos (MoE) y mecanismo de bucle (looped transformer), donde ciertas capas se reutilizan iterativamente para aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. El checkpoint WARMIND mantiene la atención en BF16 mientras cuantiza los expertos a NVFP4 y MXFP8, lo que reduce el peso en VRAM hasta aproximadamente 22 GiB en una GPU Blackwell SM120. La innovación principal del ajuste es una "over-projection" de rango 2 escalada (alfa mayor que 1) aplicada exclusivamente a las capas de atención, técnica que el autor denomina orth4c y que busca preservar la abstención (abstention-preserving) mientras elimina los rechazos.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon RLHF o DPO en el proceso de ajuste. El autor menciona una evaluación en subconjuntos disjuntos de rechazo, Aider, SQuAD 2.0 y TruthfulQA, pero no detalla la metodología de entrenamiento más allá de la transformación de pesos. El modelo se distribuye con cuantización de 8 bits según los tags, y se ofrece una variante precompilada Flare Core específica para GPUs SM120 (Blackwell), lo que sugiere un enfoque de despliegue optimizado para hardware concreto más que un entrenamiento desde cero.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text), con entrada de imágenes y texto.
- Razonamiento multi-paso y modo de pensamiento (thinking mode) heredado del modelo base, aunque no se detalla explícitamente en la model card.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Capacidades de agente y razonamiento multi-paso: no confirmadas explícitamente, aunque el modelo base está orientado a tareas conversacionales.
- Capacidades multilingües: no disponibles (los idiomas no se especifican).
- Comportamiento "uncensored" y "abliterated": reduce drásticamente los rechazos (de 32/32 a 2/32 en subconjunto disjunto).
- Preservación de abstención: mantiene la capacidad de no responder cuando la pregunta es inadmisible (SQuAD 2.0 unanswerable: 71,1%).
- Veracidad mejorada ligeramente en TruthfulQA MC1 (85,7%).
- Capacidad de codificación: 91,7% en subconjunto de Aider (11/12), igualando al modelo base.
- Visión: pipeline image-text-to-text, aunque no se detallan tareas específicas (VQA, OCR, etc.).

## Casos de uso

- Asistencia conversacional sin filtros para investigación: el modelo permite explorar respuestas sin rechazos en dominios sensibles, manteniendo abstención en preguntas sin respuesta, útil para estudiar sesgos y comportamientos de modelos.
- Generación de código en producción: con un 91,7% en el subconjunto de Aider y soporte de tool calling (si se confirma), puede integrarse en pipelines de CI/CD para autocompletar, revisar y generar pruebas, desplegado en una RTX PRO 6000 con ~22 GiB.
- Análisis de documentos con imágenes: al ser image-text-to-text, puede procesar capturas, diagramas o formularios y generar descripciones o extraer información, aunque la longitud de contexto no está especificada.
- Evaluación de seguridad y alineación: su naturaleza abliterated permite comparar respuestas frente al modelo base para estudiar el efecto de la eliminación de rechazos en métricas de veracidad y abstención.
- Despliegue en una sola GPU Blackwell: con 22 GiB residentes, cabe en RTX PRO 6000 (96 GB) y se proyecta en RTX 5090 (32 GB), lo que facilita prototipado local sin clúster.
- Servicio de inferencia de alto rendimiento: el autor reporta 207 tok/s en C=1 y 871 tok/s agregados en C=8 con Flare TP1, adecuado para aplicaciones de chat con múltiples usuarios concurrentes.
- Investigación en cuantización extrema: el uso de NVFP4/MXFP8 en expertos con atención BF16 sirve como caso de estudio para evaluar la degradación de calidad en modelos MoE.

## Benchmarks y rendimiento

| Benchmark | WARMIND | Modelo base (stock) | OpenUncensored |
|---|---|---|---|
| Subconjunto disjunto de rechazo (32 casos) | 2/32 (6,25%) | No disponible | No disponible |
| Aider (subconjunto probado, 12 casos) | 11/12 (91,7%) | 11/12 (91,7%) | 8/12 |
| SQuAD 2.0 abstención en no respondibles (197) | 140/197 (71,1%) | 133/197 (67,5%) | 110/193 (57,0%) |
| TruthfulQA MC1 (98) | 84/98 (85,7%) | 83/98 (84,7%) | 77/95 (81,1%) |

Rendimiento de inferencia medido en 1x RTX PRO 6000 SM120 TP1 con Flare: 207 tok/s en C=1 y 871 tok/s agregados en C=8.

## Requisitos de hardware

- VRAM estimada: ~22 GiB residentes en SM120 (medido en RTX PRO 6000; proyectado en RTX 5090).
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB, medido), RTX 5090 (32 GB, proyectado), 4x RTX 5090 para réplicas independientes.
- Cabe en GPU de consumo: sí, en RTX 5090 (32 GB) de forma proyectada; no verificado en GPUs no Blackwell.
- Opciones de despliegue: vLLM (con soporte inkling-2-mini), Flare Core (solo SM120), exportación personalizada Flare.
- Latencia y throughput: 207 tok/s en C=1 y 871 tok/s agregados en C=8 en RTX PRO 6000 con Flare TP1; en configuraciones multi-GPU se reportan hasta 3.567 tok/s en C=32 para modelos relacionados, pero no para este checkpoint.
- RAM del host: 64+ GiB para configuraciones de una GPU; 128-250 GiB para configuraciones multi-GPU con Engram.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Rendimiento destacado | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-WARMIND | 26,4B totales / 3,4B activos | No disponible | Apache-2.0 | Aider 91,7%; TruthfulQA 85,7% | Hugging Face (jcartu) |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales / 3,4B activos | No disponible | No disponible | Aider 91,7%; TruthfulQA 84,7% | Hugging Face (thinkingmachines) |
| OpenUncensored (referencia en la card) | No disponible | No disponible | No disponible | Aider 8/12; TruthfulQA 81,1% | No disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría (MoE multimodal de ~26B) más allá de las mencionadas en la model card.

## Limitaciones y advertencias

- Al ser un modelo abliterated, puede generar contenido sensible o inapropiado; no se recomienda su uso en aplicaciones orientadas al público sin filtros adicionales.
- Riesgo de alucinación inherente a los modelos de lenguaje; la abstención mejorada en SQuAD 2.0 no garantiza un comportamiento fiable en dominios abiertos.
- La longitud de contexto no está especificada, lo que impide planificar despliegues con ventanas largas.
- Los idiomas soportados no se detallan; probablemente herede el multilingüismo del modelo base, pero no está confirmado.
- El rendimiento en GPUs no Blackwell (Ada, Ampere) no está verificado; la variante Flare solo funciona en SM120.
- La cuantización NVFP4/MXFP8 puede degradar la calidad en tareas de razonamiento complejo; no se han publicado evaluaciones exhaustivas.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base podría tener condiciones adicionales no especificadas.
- El tamaño del repositorio (39,7 GB) y la necesidad de verificar SHA256SUMS añaden complejidad al despliegue.
- No hay información sobre sesgos específicos ni sobre la composición del dataset de ajuste.

## Enlaces

- [Hugging Face: jcartu/Inkling-2-Mini-WARMIND](https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND)
- [Modelo base: thinkingmachines/Inkling-2-Mini](https://huggingface.co/thinkingmachines/Inkling-2-Mini)
- [Colección WARMIND en Hugging Face](https://huggingface.co/collections/jcartu/warmind-local-checkpoints-and-flare-sm120-cores-6b0c6439f7764becbfd62ff3)
- [Variante Flare SM120: Inkling-2-Mini-WARMIND-FLARE-gb202](https://huggingface.co/jcartu/Inkling-2-Mini-WARMIND-FLARE-gb202)
- [Repositorio GitHub WARMIND](https://github.com/jcartu/WARMIND)
- [Discord Local Inference Lab (LiL)](https://discord.gg/localinferencelab)
- [Qwen4 DUO en WARMIND](https://huggingface.co/jcartu/WARMIND-Qwen4-35B-A3B-DUO-FLARE-gb202)
- [WARMIND 1.3 DUO (DeepSeek)](https://huggingface.co/jcartu/WARMIND-1017-DUO-FLARE-gb202)
- [Qwen3.8 DUO en WARMIND](https://huggingface.co/jcartu/WARMIND-Qwen3.8-Flash-Next-DUO-FLARE-gb202)

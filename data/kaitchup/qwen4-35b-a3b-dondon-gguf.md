# kaitchup/Qwen4-35B-A3B-dondon-GGUF

## Resumen

Qwen4-35B-A3B-dondon-GGUF es una colección de cuantizaciones GGUF de baja precisión del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario kaitchup. Se trata de un modelo de tipo Mixture of Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, según la nomenclatura del modelo base. El objetivo de esta publicación es ofrecer versiones comprimidas que permitan ejecutar el modelo en GPU de consumo y en configuraciones con VRAM limitada mediante llama.cpp y kaiLLM.

La propuesta técnica se basa en cuantización de precisión mixta por capa: cada capa utiliza un formato GGML seleccionado según su presupuesto de tamaño, con escalas y capas densas ajustadas de extremo a extremo frente a la referencia BF16. El embedding de tokens (`token_embd.weight`, 1,02 GB) se mantiene sin cuantizar en BF16 y puede descargarse a CPU. Se ofrecen cinco checkpoints de 7,99 GB a 23,98 GB en GPU, empaquetados en el formato GGUF dividido en dos shards de Unsloth, con una tabla de n-gramas Engram de 11,52 GB en IQ4_NL y un encoder de visión separado.

La relevancia actual radica en que permite desplegar un modelo MoE de 35B en hardware de consumo (por ejemplo, GPUs de 12-24 GB de VRAM) con pérdidas de calidad acotadas y medibles, algo crítico para desarrolladores que necesitan evaluar modelos grandes sin acceso a infraestructura de centro de datos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; arquitectura exacta no disponible |
| Parámetros totales | 56.376.690.560 (según metadatos del Hub) |
| Parámetros activos | Aproximadamente 3.000 millones (según nomenclatura A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | IQ2_XXS, IQ2_XS, Q2_K_S, Q3_K_S, Q5_K_S (precisión mixta por capa); embedding en BF16; Engram en IQ4_NL; MTP en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dividido en 2 shards, layout de Unsloth) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts con 56.376 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La model card de esta cuantización no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base y no están disponibles en la información proporcionada.

La innovación técnica de esta publicación reside en la cuantización de precisión mixta por capa: cada capa usa un formato GGML distinto elegido para ajustarse a un presupuesto de tamaño, con escalas y capas densas optimizadas de extremo a extremo contra la referencia BF16. Además, el checkpoint incluye un borrador MTP (Multi-Token Prediction) integrado en Q8_0 de 0,92 GB para decodificación especulativa, una tabla Engram de n-gramas de 11,52 GB en IQ4_NL (intercambiable por Q5_1, Q8_0 o BF16) y un encoder de visión separado en BF16 de 0,90 GB. El embedding de tokens se mantiene en BF16 (1,02 GB) y puede descargarse a CPU con `-ot token_embd.weight=CPU` en llama.cpp.

## Capacidades

- Generación de texto en inglés y multilingüe (según la evaluación de la model card, que incluye texto web en inglés y multilingüe).
- Razonamiento avanzado, con evaluación específica en GPQA Diamond.
- Generación de código, incluyendo código de generación de vóxeles 3D (conjunto `voxel-dev`).
- Razonamiento matemático y seguimiento de instrucciones.
- Conversación multi-turno (pipeline `conversational`).
- Capacidades de agente y razonamiento multi-paso, con evaluación en el conjunto `hc2-L` de razonamiento difícil y código agéntico.
- Capacidades de visión mediante el encoder `mmproj-BF16.gguf` separado (0,90 GB).
- Decodificación especulativa mediante el borrador MTP integrado (Q8_0) o el borrador independiente `mtp-Qwen4-35B-A3B-Q8_0.gguf` (2,01 GB).

## Casos de uso

- Evaluación de modelos grandes en GPU de consumo: con el checkpoint IQ2_XXS (7,99 GB en GPU) o Q2_K_S (12,00 GB en GPU), un desarrollador puede probar un MoE de 35B en una RTX 4090 o en una GPU de 16 GB, algo inviable con pesos en BF16.
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno (pipeline `conversational`) y razonamiento multi-paso; la ventana de contexto no está especificada, por lo que debe verificarse antes de desplegar.
- Generación de código en producción: el modelo se evalúa en código agéntico (`hc2-L`) y generación de código de vóxeles 3D (`voxel-dev`), lo que permite integrarlo en pipelines de asistencia de código con llama.cpp.
- Razonamiento matemático y científico: la evaluación en GPQA Diamond (hasta 88,1% en Q2_K_S) indica capacidad para preguntas de nivel posgrado; útil en herramientas de apoyo a investigación.
- Despliegue en entornos con VRAM limitada: los checkpoints de 7,99-15,99 GB permiten servir el modelo en servidores con una sola GPU de 16-24 GB usando llama.cpp o kaiLLM.
- Procesamiento multimodal: con el encoder de visión `mmproj-BF16.gguf` (0,90 GB) se pueden añadir capacidades de visión a un pipeline de texto existente.
- Decodificación especulativa para reducir latencia: el borrador MTP integrado (Q8_0) o el independiente (2,01 GB) permiten acelerar la inferencia en llama.cpp.
- Ajuste fino o destilación sobre modelos cuantizados: la disponibilidad de cinco niveles de cuantización con métricas de fidelidad (KL@10, EAR@10) facilita elegir el punto de equilibrio entre tamaño y calidad.

## Benchmarks y rendimiento

La model card proporciona evaluación held-out frente a BF16 con KV cache en BF16 y Engram en BF16. KL@10 y EAR@10 miden la concordancia con BF16 en razonamiento, código, matemáticas, seguimiento de instrucciones, conversación, libros y texto web en inglés y multilingüe (`hc2`), razonamiento difícil y código agéntico extendido (`hc2-L`), y generación de código de vóxeles 3D (`voxel-dev`).

| Checkpoint | On-GPU GB | Shard 1 GB (sin Engram) | `hc2` KL@10 ↓ | `hc2` EAR@10 ↑ | `hc2-L` EAR@10 ↑ | `voxel-dev` EAR@10 ↑ | GPQA Diamond (%) ↑ |
|---|---:|---:|---:|---:|---:|---:|---:|
| dondon IQ2_XXS | 7,99 | 9,92* | 0,3170 | 81,15% | 80,73% | 85,18% | 73,2 |
| dondon IQ2_XS | 9,99 | 11,92* | 0,2160 | 84,83% | 84,36% | 88,95% | 81,8 |
| dondon Q2_K_S | 12,00 | 13,93* | 0,2176 | 86,37% | 85,71% | 90,63% | 88,1 |
| dondon Q3_K_S | 15,99 | 17,92* | 0,1046 | 90,57% | 89,97% | 93,83% | 87,4 |
| dondon Q5_K_S | 23,98 | 25,91* | 0,0513 | 93,65% | 93,10% | 95,99% | 87,9 |
| chimachima IQ2_XXS | 8,00 | 9,93* | 0,1957 | 85,81% | 85,21% | 87,80% | 80,6 |
| chimachima IQ2_XS | 9,92 | 11,85* | 0,2249 | 86,62% | 85,93% | 89,36% | 82,8 |
| chimachima Q2_K_S | 11,92 | 13,85* | 0,1530 | 89,21% | 88,49% | 91,85% | 85,4 |
| chimachima Q3_K_S | 15,92 | 17,85* | 0,0879 | 92,1... (dato truncado en la información disponible) | | | |

Nota: los datos de la fila `chimachima Q3_K_S` están incompletos en la información proporcionada. El asterisco indica archivos que incluyen pesos MTP (`blk.40`).

## Requisitos de hardware

- VRAM estimada para inferencia: de 7,99 GB (IQ2_XXS) a 23,98 GB (Q5_K_S) en GPU, excluyendo el embedding BF16 (1,02 GB, descargable a CPU), el Engram (11,52 GB) y el MTP (0,92 GB integrado o 2,01 GB separado).
- GPU recomendadas: RTX 4090 (24 GB) para Q5_K_S; RTX 4080/4070 Ti (16 GB) para Q3_K_S; RTX 4060 Ti (16 GB) o RTX 4070 (12 GB) para Q2_K_S; GPUs de 8-10 GB para IQ2_XXS/IQ2_XS.
- Cabe en GPU de consumo: sí, desde el checkpoint IQ2_XXS (7,99 GB) hasta Q5_K_S (23,98 GB), según el modelo de GPU.
- Opciones de despliegue: llama.cpp y kaiLLM. La model card recomienda kaiLLM con el checkpoint `chimachima` para mayor precisión y velocidad en inferencia por lotes.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La decodificación especulativa mediante MTP integrado o separado está orientada a reducir latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-dondon-GGUF (este) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face, llama.cpp, kaiLLM | Cuantización mixta por capa, 5 checkpoints (7,99-23,98 GB) |
| Qwen4-35B-A3B-chimachima-kaiPTQ | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Misma base, más preciso y rápido en inferencia por lotes con kaiLLM |
| Unsloth Qwen4-35B-A3B-GGUF (UD-*) | 56,4B totales / ~3B activos | No disponible | Apache 2.0 | Hugging Face | Formato GGUF estándar de Unsloth; embedding en IQ4_NL (0,29 GB) |
| ISTA-DASLab GSQ-RCO | 56,4B totales / ~3B activos | No disponible | No disponible | Hugging Face | Cuantización alternativa de la misma base |

## Limitaciones y advertencias

- Los checkpoints IQ2_XXS (8 GB) e IQ2_XS (10 GB) no están actualizados y no se recomiendan para tareas agénticas, según la model card.
- La cuantización de baja precisión introduce degradación medible: el KL@10 frente a BF16 es de 0,3170 en IQ2_XXS frente a 0,0513 en Q5_K_S.
- La tabla Engram (11,52 GB) es un componente adicional que debe descargarse y gestionarse aparte; su omisión o sustitución afecta al rendimiento.
- El embedding de tokens se mantiene en BF16 (1,02 GB); si no se descarga a CPU, consume VRAM adicional.
- La evaluación de la model card es del propio autor; se recomienda validar los números antes de confiar en ellos, tal como indica el propio autor.
- No hay información sobre sesgos, idiomas soportados ni longitud de contexto en la información proporcionada.
- La licencia Apache 2.0 permite uso comercial, pero debe verificarse la licencia del modelo base Qwen/Qwen4-35B-A3B.
- El tamaño total del repositorio es de 248,8 GB, lo que implica un coste de almacenamiento y descarga considerable si se quieren todos los checkpoints.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kaitchup/Qwen4-35B-A3B-dondon-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint chimachima (recomendado con kaiLLM): https://huggingface.co/kaitchup/Qwen4-35B-A3B-chimachima-kaiPTQ
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio kaiLLM: https://github.com/the-kaitchup/kaiLLM
- GGUF de Unsloth (tabla Engram): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/main/engram
- Newsletter del autor: https://kaitchup.substack.com/subscribe
- Apoyo al autor: https://buymeacoffee.com/kaitchup
- Paper arXiv 2505.22988: https://arxiv.org/abs/2505.22988
- Paper arXiv 2406.11235: https://arxiv.org/abs/2406.11235

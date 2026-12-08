# FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp

## Resumen

Qwen4-35B-A3B-Unbound-oQ4e-mtp es una conversión cuantizada del modelo nokeepai/Qwen4-35B-A3B-Unbound, un finetune sin censura del Qwen/Qwen4-35B-A3B de Alibaba. La publica FoxSleeper mediante la herramienta oQ de oMLX, aplicando una cuantización mixta de precisión (oQ4e) junto con una cabeza de decodificación especulativa MTP (multi-token prediction) actualizada. El resultado es un checkpoint de 56.823 millones de parámetros lógicos que ocupa 35,2 GB en disco y está pensado para ejecutarse en el stack MLX (Apple Silicon) y, mediante parches, en CUDA.

El modelo base es un transformer MoE con 35B de parámetros totales y 3B activos por token, e incorpora un codificador de visión que lo habilita para tareas image-text-to-text. Esta versión cuantizada conserva el codificador visual completo en BF16, la cabeza MTP para decodificación especulativa y una tabla de embeddings n-gram PLE de 20.480 millones de parámetros en 4 bits afín. La cuantización emplea asignación de precisión por sensibilidad capa a capa, matriz de importancia calibrada sobre 1.024 muestras de 512 tokens y refinamiento MACaQ con reducción del 8,78% del error de Hessian.

Es relevante para quienes necesitan desplegar un modelo MoE multimodal de gran tamaño en hardware con memoria limitada: el modo de offload de la tabla n-gram a SSD reduce el uso de RAM residente de 32,8 GiB a 20,9 GiB, y la licencia Apache 2.0 permite uso comercial. La contrapartida es que requiere ejecución de código remoto para el tokenizador y que, al ser uncensored, no incorpora capa de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con cabeza MTP y embeddings n-gram PLE |
| Parametros totales | 56.823.261.843 (lógicos, incluye tabla n-gram de 20.480B) |
| Parametros activos | 3B (denominación A3B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ4e mixta: affine 4-bit grupo 64, affine 6-bit grupo 64, affine 8-bit grupo 64 y 128, BF16; media efectiva 4,797 bits/peso en backbone y 4,958 bits/peso en checkpoint completo |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), bfloat16 en escalas/sesgos y pesos sin cuantizar |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con 35B de parámetros totales y 3B activos por token, al que se añade un codificador de visión (0,447B de parámetros, conservado en BF16 en esta conversión) y una cabeza MTP de 0,859B para decodificación especulativa. La innovación principal de esta versión es la cuantización oQ4e: se midió la sensibilidad capa a capa sobre los pesos BF16 originales (40 capas), se calibró una matriz de importancia con 1.024 muestras × 512 tokens del dataset oqe_code_multilingual con barrido adaptativo sobre los 256 expertos (99,962% de cobertura de expertos activos) y se aplicó un refit de mínimos cuadrados ponderado con búsqueda de clipping y refinamiento MACaQ sobre 722 tensores contra Hessianos de salida de capa (240 × 512 tokens), logrando una reducción del 8,78% del error de Hessian. La tabla de embeddings n-gram PLE de 20.480B se cuantiza a 4 bits afín con grupo 32.

El finetune Unbound procede de nokeepai y se describe como uncensored, sin capa de rechazo. No se detalla en la información disponible la composición del dataset de entrenamiento del finetune ni si hubo RLHF/DPO. La conversión se realizó con omlx 0.8.6rc1 (commit 3cd3ec7c) parcheado para mlx-cuda sobre mlx 0.32.5, y el repositorio incluye el parche, el script de ejecución y los artefactos de calibración para reproducir la conversión en GPUs NVIDIA CUDA.

## Capacidades

- Generación de texto y razonamiento con modo de esfuerzo configurable (`reasoning_effort` en `low`, `high` u `off`).
- Comprensión de imágenes y texto (pipeline image-text-to-text) gracias al codificador visual conservado en BF16.
- Generación de código y matemáticas, orientado a agentes de coding según los ajustes de muestreo recomendados.
- Decodificación especulativa mediante cabeza MTP (Lightning MTP en oMLX), que acelera la generación.
- Capacidades multilingües en inglés, chino y otros idiomas (etiqueta multilingual).
- Escritura creativa, roleplay y conversación diaria con temperatura recomendada de 0,6–0,8.
- Sin capa de rechazo (uncensored), lo que permite respuestas sin filtrado de seguridad.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Asistentes conversacionales multirrotno en inglés y chino: el modelo mantiene diálogos con contexto amplio y modo de razonamiento ajustable, adecuado para atención al cliente donde se prioriza latencia baja (`reasoning_effort` en `off`).
- Generación de código en local sobre Apple Silicon: con 3B de parámetros activos y cuantización de ~4,8 bits/peso, cabe en equipos con 32 GB de memoria unificada y permite autocompletado y refactorización sin conexión.
- Análisis de documentos con imágenes: al conservar el codificador visual, puede procesar capturas, diagramas o formularios escaneados junto con texto en pipelines de extracción de datos.
- Roleplay y escritura creativa: los ajustes recomendados (temperatura 0,6–0,8, top_p 0,95, top_k 20) y la ausencia de capa de rechazo lo hacen apto para narrativa sin restricciones editoriales.
- Despliegue en estaciones de trabajo con GPU NVIDIA: el repositorio incluye parche mlx-cuda para ejecutar la conversión en CUDA, útil para prototipado en entornos Linux con VRAM limitada.
- Investigación sobre cuantización y decodificación especulativa: los artefactos de reproducibilidad (parche, script, matriz de importancia) permiten generar otras precisiones (oQ3e, oQ5e, oQ6e, oQ8e) sin recalibrar.
- Procesamiento por lotes con offload a SSD: activando SSD N-gram Offload en oMLX, la RAM residente baja a 20,9 GiB, lo que permite ejecutar el modelo en máquinas de 24 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 35,2 GB (32,8 GiB) con la tabla n-gram en memoria; 22,4 GB (20,9 GiB) con SSD N-gram Offload activado en oMLX. El KV cache y los buffers de ejecución se suman a estas cifras.
- GPU recomendadas: no se especifican modelos concretos; el stack principal es MLX (Apple Silicon) y, mediante parche, CUDA en GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en equipos con 32 GB de memoria unificada (Apple Silicon) o GPUs con 24 GB de VRAM si se usa offload a SSD; sin offload requiere ~33 GiB.
- Opciones de despliegue: oMLX (recomendado, soporta Lightning MTP y SSD N-gram Offload), mlx-vlm, mlx-lm, LM Studio.
- Latencia y throughput: no disponible; la cabeza MTP está diseñada para acelerar la decodificación especulativa, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp | 56,8B lógicos (35B backbone) | 3B | no disponible | apache-2.0 | MLX safetensors 4-bit |
| nokeepai/Qwen4-35B-A3B-Unbound (BF16) | 35B | 3B | no disponible | apache-2.0 | safetensors BF16 |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | apache-2.0 | safetensors |

La comparativa se limita al linaje directo del modelo, ya que no se dispone de datos de benchmarks ni de especificaciones de contexto para contrastar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo uncensored sin capa de rechazo: puede generar contenido inapropiado, ofensivo o peligroso; no es apto para aplicaciones orientadas al público sin filtrado externo.
- Requiere Trust Remote Code: el tokenizador y el renderizado de chat ejecutan Python incluido en el repositorio (`tokenization_qwen4.py`, `processing_qwen4.py`, `encoding_qwen4.py`), lo que supone un riesgo de seguridad si no se audita el código.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad factual; al ser un finetune sin capa de rechazo, la verificación de hechos debe hacerse externamente.
- Idiomas: el soporte declarado se centra en inglés y chino; el rendimiento en castellano no está documentado.
- Longitud de contexto: no disponible, lo que impide planificar despliegues con documentos largos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el finetune deben cumplir también sus respectivas condiciones; conviene revisar la model card de nokeepai/Qwen4-35B-A3B-Unbound.
- Dependencia del stack MLX: el uso nativo está ligado a oMLX/mlx; la ruta CUDA requiere aplicar el parche incluido y no está validada por el autor original.
- Sin métricas de rendimiento publicadas: no hay datos de latencia, throughput ni calidad en benchmarks, lo que dificulta comparar con alternativas en producción.

## Enlaces

- Hugging Face: https://huggingface.co/FoxSleeper/Qwen4-35B-A3B-Unbound-oQ4e-mtp
- Modelo base (finetune): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Herramienta oMLX: https://github.com/jundot/omlx
- Repositorio de reproducibilidad: incluido en el propio repo (`repro/omlx-cuda.patch`, `repro/run_oq4e.py`, `repro/Qwen4-35B-A3B-Unbound-oQe-s128-l512.npz`)

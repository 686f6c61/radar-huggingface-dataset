# InterpreticAI/GALA-6-NVFP4

## Resumen

GALA-6-NVFP4 es una edición de contexto largo del modelo multimodal Inkling 2 Mini, reimplementada y publicada por INTERPRETIC AI. El modelo base lo desarrolla Thinking Machines Lab y es un transformer de tipo Mixture of Experts (MoE) con capacidades de imagen-texto a texto. GALA-6 no reentrena los pesos: mantiene el formato original NVFP4 / MXFP8 de los expertos y sustituye el layout de atención completa por una variante propia de atención latente comprimida (`pure_mla_512` + INT4) que reduce la caché KV de atención completa de 18 KiB a 2,75 KiB por token, un factor de 6,55x.

La motivación principal es práctica: con el layout comprimido, una única RTX 3090 de 24 GB puede alojar 2,38 millones de tokens de pool KV frente a 0,40 millones del modelo original, lo que hace viable un contexto de hasta 1.048.576 tokens en hardware de consumo. El checkpoint incluye el modelo de lenguaje, el codificador de visión y los pesos de atención comprimida en un único safetensors de 19,68 GB, más un modelo borrador DSpark (`mtp.safetensors`) para decodificación especulativa.

Es relevante ahora porque demuestra que la compresión agresiva de la caché KV por latentes cuantizados a INT4 puede preservar buena parte de la precisión del modelo original (81,35% frente a 82,24% en la media de seis test sets completos), aunque con una advertencia importante: requiere un parche de runtime de vLLM de INTERPRETIC AI que aún no se ha publicado, por lo que no es cargable en vLLM estándar, HyperInkling, llama.cpp ni MLX.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) con atención latente comprimida `pure_mla_512` + INT4 |
| Parámetros totales | 26.466.241.064 (26,47 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantización | NVFP4 / MXFP8 en pesos de expertos (original, no recuantizado); caché KV INT4; variante alternativa W4A16-GPTQ |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (sujeta a la política de uso aceptable de Thinking Machines Lab) |
| Formato de pesos | safetensors (`model-00001-of-00001.safetensors` 19,68 GB + `mtp.safetensors` 0,64 GB) |

## Arquitectura y entrenamiento

GALA-6 parte de Inkling 2 Mini, un transformer MoE multimodal con codificador de visión. INTERPRETIC AI no reentrena ni recuantiza los pesos de los expertos: conserva el formato NVFP4 / MXFP8 original. La modificación se concentra en el layout de la caché KV de atención completa. Cada visita de atención completa almacena un latente de 512 dimensiones (1.024 para dos visitas) cuantizado a INT4, siguiendo la línea de trabajo del paper GALA (Global Amortized Latent Attention for KV Cache Compression, arXiv:2612.10105). El resultado es una caché de 2,75 KiB por token frente a los 18 KiB del modelo base con KV en FP8.

El checkpoint incluye además el modelo borrador DSpark (`mtp.safetensors`, 0,64 GB) para decodificación especulativa, que se activa en las evaluaciones publicadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base. La innovación técnica destacable es la compresión de la caché KV por latentes cuantizados, que multiplica por 6,55 la capacidad de tokens en GPU sin tocar los pesos del modelo.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline es image-text-to-text, por lo que acepta imágenes junto con texto.
- Razonamiento matemático: GSM8K al 96,29% en los test sets oficiales.
- Conocimiento general: MMLU al 78,20% (muestra de 500 ítems).
- Razonamiento visual: MMMU Pro al 65,49% en configuración estándar de 10 opciones.
- Razonamiento científico: GPQA Main al 56,92%.
- Contexto largo: soporta hasta 1.048.576 tokens; LongBench v2 al 54,67% y 50,93% en el subconjunto largo (media de 408K tokens).
- Razonamiento sobre grafos: GraphWalks BFS con F1 de 50,94%.
- Decodificación especulativa mediante el modelo borrador DSpark incluido en el repositorio.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos: con 1.048.576 tokens de contexto y una caché KV de 2,75 KiB por token, el modelo puede procesar libros completos, expedientes o bases de código en una sola pasada, algo inviable con el layout original en GPUs de 24 GB.
- Procesamiento de imágenes en flujos documentales: al ser image-text-to-text, permite extraer y razonar sobre información de capturas, diagramas o páginas escaneadas combinadas con texto largo.
- Investigación sobre compresión de caché KV: sirve como referencia reproducible para estudiar el impacto de la cuantización INT4 de latentes en la precisión, con métricas antes/después publicadas por benchmark.
- Evaluación de contexto largo en hardware de consumo: el pool KV de 2,38M tokens en una RTX 3090 permite montar entornos de pruebas de LongBench v2 sin clústeres multi-GPU.
- Razonamiento científico asistido: GPQA Main al 56,92% lo hace utilizable para tareas de preguntas de nivel posgrado en dominios STEM, con verificación humana.
- Razonamiento sobre grafos y estructuras: GraphWalks BFS sugiere utilidad en tareas de recorrido y consulta sobre grafos representados en texto largo.
- Generación especulativa de bajo coste: el modelo borrador DSpark incluido permite acelerar la decodificación en despliegues que integren el parche de runtime.

## Benchmarks y rendimiento

Evaluaciones sobre los test sets oficiales completos, comparando los mismos pesos antes de la compresión (KV en FP8) y con GALA-6. Configuración: `temperature=1.0`, `top_p=0.95`, DSpark activado y límite de salida de 8.192 tokens (16.384 para GPQA).

| Benchmark | N | Antes de compresión | GALA-6 |
|---|---:|---:|---:|
| GSM8K | 1.319 | 96,44% | 96,29% |
| MMLU (muestra de 500) | 500 | 78,40% | 78,20% |
| MMMU Pro (estándar, 10 opciones) | 1.730 | 65,72% | 65,49% |
| GPQA Main | 448 | 61,38% | 56,92% |
| PerceptionBench | 3.000 | 46,43% | 42,07% |
| GraphWalks BFS (F1) | 450 | 53,36% | 50,94% |
| LongBench v2 | 503 | 59,44% | 54,67% |
| LongBench v2, subconjunto largo (media 408K tokens) | 108 | 48,15% | 50,93% |

Parte de la diferencia se debe a respuestas que alcanzan el límite de salida: el 21,5% en el modelo sin comprimir y el 24,8% en GALA-6. En los 5.302 ítems en los que ambos modelos terminaron, la media sobre los seis test sets completos (todas las filas excepto MMLU y el subconjunto largo) fue de 82,24% antes de la compresión y 81,35% con GALA-6.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 20,3 GB en total (19,68 GB el modelo + 0,64 GB el borrador DSpark); con overhead de runtime y pool KV hay que prever por encima de 24 GB para contextos largos.
- GPU recomendadas: RTX 3090 de 24 GB como mínimo documentado para la variante W4A16-GPTQ; para el checkpoint NVFP4 se requiere hardware compatible con NVFP4 (generaciones recientes de NVIDIA). A100 y H100 son opciones para despliegues de mayor escala.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB con la variante W4A16-GPTQ, que permite un pool KV de 2,38M tokens.
- Opciones de despliegue: exclusivamente vLLM con el parche de runtime de INTERPRETIC AI, que aún no se ha publicado. vLLM estándar, HyperInkling, llama.cpp y MLX no pueden cargarlo.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | KV por token | Licencia | Disponibilidad |
|---|---|---:|---|---|---|
| GALA-6-NVFP4 | 26,47 B (MoE) | 1.048.576 | 2,75 KiB | Apache 2.0 | Requiere parche de vLLM no publicado |
| Inkling 2 Mini (base) | 26,47 B (MoE) | no disponible | 18 KiB (FP8) | Apache 2.0 | Disponible en Hugging Face |
| GALA-6-W4A16-GPTQ | 26,47 B (MoE) | 1.048.576 | 2,75 KiB | Apache 2.0 | Variante para 24 GB |

No se dispone en la información proporcionada de datos de benchmarks de modelos alternativos de la misma categoría para una comparación de rendimiento directa.

## Limitaciones y advertencias

- Dependencia crítica de runtime: necesita el parche de vLLM de INTERPRETIC AI, no publicado en el momento de la ficha. Sin él, el checkpoint no es cargable en ninguna de las herramientas estándar (vLLM, HyperInkling, llama.cpp, MLX).
- Pérdida de precisión medible: la compresión reduce la media en seis test sets de 82,24% a 81,35% en ítems completados; las caídas más acusadas son PerceptionBench (46,43% a 42,07%), LongBench v2 (59,44% a 54,67%) y GPQA Main (61,38% a 56,92%).
- Sesgo del límite de salida: el 24,8% de las respuestas de GALA-6 alcanzaron el tope de tokens, frente al 21,5% del modelo sin comprimir, lo que infla artificialmente la diferencia en algunos benchmarks.
- Idiomas soportados no documentados: no hay información sobre cobertura multilingüe, lo que desaconseja asumir comportamiento en idiomas distintos del inglés sin validación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información proporcionada; aplican las precauciones habituales en producción con verificación humana.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero está sujeta a la política de uso aceptable de Thinking Machines Lab, que hay que revisar antes de desplegar.
- Madurez: el repositorio tiene 0 descargas y 0 likes, y el runtime no está publicado; no es un artefacto listo para producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/InterpreticAI/GALA-6-NVFP4
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante W4A16-GPTQ para 24 GB: https://huggingface.co/InterpreticAI/GALA-6-W4A16-GPTQ
- Paper GALA: https://arxiv.org/abs/2612.10105
- Sitio de INTERPRETIC AI: https://interpretic.ai
- Política de uso aceptable de Thinking Machines Lab: https://thinkingmachines.ai/model-acceptable-use-policy/

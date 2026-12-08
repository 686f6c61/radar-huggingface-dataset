# kutup-project/Qwen4-35B-A3B-Quark-MXFP4

## Resumen

Qwen4-35B-A3B-Quark-MXFP4 es una cuantización del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario kutup-project. El modelo base es un transformer de tipo Mixture of Experts (MoE) con capacidades de imagen a texto (image-text-to-text), orientado a tareas de razonamiento, generación de código y comprensión visual. Esta versión concreta aplica cuantización OCP MXFP4 sobre los pesos de los expertos MoE mediante AMD Quark, siguiendo la receta oficial de AMD para Qwen4.

La relevancia de esta ficha radica en que permite ejecutar un modelo de aproximadamente 40.650 millones de parámetros totales con un backbone MoE comprimido a unos 20-22 GB, manteniendo en BF16 los componentes sensibles a la precisión: atención, router, embeddings n-gram por capa (PLE), cabeza de predicción multi-token (MTP) y torre de visión. El checkpoint completo ocupa unos 62 GiB, de los cuales cerca de 40 GB corresponden a la tabla de embeddings n-gram en BF16, pensada para offload a RAM del host mediante mmap.

El modelo está pensado para despliegue en GPUs AMD (la model card menciona explícitamente la R9700) y para su propio motor de inferencia kutup-inference. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (qwen4_moe) con atención dispersa Qwen Sparse Attention, atención lineal Gated DeltaNet, hyper-connections, embeddings n-gram por capa (PLE) y cabeza MTP |
| Parametros totales | 40.654.219.923 (~40,65 mil millones) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3 mil millones activos, pero no se confirma en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | OCP MXFP4 (fp4, per_group, group_size=32, escala e8m0, round half_even, estático para pesos, dinámico para activaciones); resto de componentes en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE multimodal que combina varias innovaciones arquitectónicas: atención dispersa (Qwen Sparse Attention, con un indexador `index_qk_proj`), capas de atención lineal basadas en Gated DeltaNet, mezcladores hyper-connection, embeddings n-gram por capa (Per-Layer N-gram Embeddings, PLE) distribuidos en 128 shards en la capa 1 con unos 20B parámetros, y una cabeza de predicción multi-token (MTP). Incorpora además una torre de visión para el procesamiento de imágenes.

Esta versión cuantizada no aporta entrenamiento nuevo: es una conversión de pesos BF16 a MXFP4 mediante AMD Quark. Solo se cuantizan los 256 expertos enrutados y el experto compartido de las 40 capas del modelo de lenguaje. Se mantienen en BF16 la autoatención, la atención lineal, el router MoE y las compuertas del experto compartido, los mezcladores hyper-connection, los embeddings PLE, la cabeza MTP, la torre de visión y la cabeza de salida (`lm_head`). No se dispone de información sobre el dataset de entrenamiento original ni sobre si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multimodal: el pipeline declarado es image-text-to-text, por lo que acepta imágenes y texto como entrada.
- Comprensión de imágenes mediante torre de visión mantenida en BF16.
- Razonamiento multi-paso y agentes: la presencia de cabeza MTP y arquitectura MoE sugiere capacidad de decodificación especulativa, aunque no se detalla en la información.
- Generación de código y matemáticas: capacidades propias del modelo base Qwen4, no verificadas en esta ficha.
- Soporte multilingüe: no disponible en la información.
- Tool calling / function calling: no disponible en la información.
- Modo thinking: no disponible en la información.

## Casos de uso

- Despliegue en GPUs AMD de gama profesional: el modelo está calibrado para la R9700 y el motor kutup-inference, con velocidades reportadas de 177,7 tok/s en una R9700 y 221,5 tok/s en dos, lo que lo hace adecuado para servir inferencia interactiva en hardware AMD.
- Procesamiento de documentos con imágenes: al ser image-text-to-text, puede extraer y razonar sobre contenido de capturas, diagramas o documentos escaneados en pipelines de automatización.
- Asistentes conversacionales con contexto largo: el backbone MoE comprimido a ~20-22 GB permite mantener sesiones multi-turno en una sola GPU, con el resto de pesos offloadeados a RAM.
- Investigación en cuantización: sirve como referencia reproducible (la model card incluye el script de AMD Quark) para estudiar el impacto de MXFP4 en modelos MoE multimodales.
- Prototipado de agentes multimodales: combinando visión y generación de texto en un único checkpoint, útil para tareas de automatización que requieren interpretar pantallas o imágenes y generar acciones.
- Evaluación comparativa de motores de inferencia: al existir una variante FP8 recomendada por el autor, permite comparar rendimiento y calidad entre MXFP4 y FP8 en el mismo hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos de rendimiento son de velocidad de decodificación reportados por el autor para la variante FP8 recomendada:

| Metrica | Valor |
|---|---|
| Throughput en 2x AMD R9700 (variante FP8 recomendada) | 221,5 tok/s |
| Throughput en 1x AMD R9700 (variante FP8 recomendada) | 177,7 tok/s |
| Tamano de descarga (variante FP8) | 44,4 GB |
| Tamano de descarga (esta variante MXFP4) | ~65 GB |

No se proporcionan cifras de throughput para esta variante MXFP4 concreta.

## Requisitos de hardware

- VRAM estimada: el backbone MoE cuantizado ocupa ~20-22 GB; el checkpoint completo ronda los 62 GiB, pero los ~40 GB de la tabla PLE en BF16 están pensados para offload a RAM del host mediante mmap.
- RAM del host: la model card indica ~40 GB de RAM fijada/trabajadora para esta variante, frente a ~19 GiB de la variante FP8.
- GPU recomendadas: AMD R9700 (1 o 2 unidades) según el autor; no se mencionan GPUs NVIDIA en la información.
- Cabe en GPU de consumo: no disponible de forma explícita; el requisito de ~20-22 GB de backbone más offload de PLE sugiere que no encaja en GPUs de 16 GB sin cuantización adicional.
- Opciones de despliegue: transformers (librería declarada) y kutup-inference (motor propio del autor); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: solo se reportan cifras para la variante FP8 recomendada (ver sección anterior); para esta variante MXFP4 no hay datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-Quark-MXFP4 (este) | ~40,65B totales | no disponible | Apache 2.0 | Cuantización MXFP4, ~65 GB de descarga, ~40 GB RAM host |
| Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE | mismo base | no disponible | Apache 2.0 | Variante FP8 recomendada por el autor, 44,4 GB, ~19 GiB RAM, 177,7-221,5 tok/s en R9700 |
| Qwen/Qwen4-35B-A3B (base) | ~40,65B totales | no disponible | Apache 2.0 | Pesos BF16 originales, mayor huella de memoria |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- La cuantización MXFP4 solo afecta a los expertos MoE; el resto de componentes en BF16 eleva el peso total del checkpoint a ~62 GiB, lo que exige gestión cuidadosa de RAM y mmap.
- No hay datos publicados de degradación de calidad respecto al modelo base BF16; el autor afirma calidad "casi idéntica" solo para la variante FP8, no para esta MXFP4.
- El modelo está optimizado para hardware AMD y el motor kutup-inference; el rendimiento en otras plataformas no está documentado.
- No se especifican idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que limita la evaluación para producción.
- Riesgo de alucinación y sesgos: propios del modelo base Qwen4, no documentados en esta ficha.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base Qwen4-35B-A3B antes de uso comercial.
- El número de descargas (77) y likes (3) es bajo, lo que sugiere poca validación comunitaria de esta cuantización concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 recomendada: https://huggingface.co/kutup-project/Qwen4-35B-A3B-Quark-MXFP4-FP8Attn-FP8PLE
- Motor de inferencia kutup-inference: https://github.com/kutup-project/kutup-inference
- AMD Quark: https://github.com/amd/Quark
- Receta AMD de referencia (Qwen3.8-Flash-Next-Quark-MXFP4): https://huggingface.co/amd/Qwen3.8-Flash-Next-Quark-MXFP4

# mondk/DeepSeek-V4.1-Flash-1214-NVFP4

## Resumen

DeepSeek-V4.1-Flash-1214-NVFP4 es un checkpoint cuantizado en NVFP4 del modelo multimodal deepseek-ai/DeepSeek-V4.1-Flash-1214, publicado por el usuario mondk. Se trata de un modelo MoE multimodal (image-text-to-text) con 40 capas, 384 expertos enrutados y una ventana de contexto de 1 millón de tokens, distribuido bajo licencia MIT. El checkpoint emplea el mismo esquema de configuración y disposición de tensores que nvidia/DeepSeek-V4.1-Flash-NVFP4.

La relevancia de esta versión radica en su reducción de tamaño: pasa de 475,24 GiB a 399,51 GiB repartidos en 48 shards, mediante la transcodificación sin pérdida de los expertos enrutados de MXFP4 a NVFP4 y la cuantización con pérdida de las tablas Engram (capas 1 y 14) de FP8 a MXFP4, con una similitud coseno aproximada de 0,9934. El resto de pesos (atención, expertos compartidos, expertos MTP/DSpark, embeddings, torre de visión y router) son idénticos byte a byte al modelo original.

Está diseñado para servirse en GPU NVIDIA Blackwell mediante vLLM, con requisitos específicos de versión y backend de ejecución que se detallan más abajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), 40 capas, 384 expertos enrutados |
| Parametros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | 1.000.000 tokens |
| Tipos de cuantizacion | NVFP4, MXFP4, FP8 (tablas Engram), W4A16 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (48 shards, 399,51 GiB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de 40 capas con 384 expertos enrutados y ventana de contexto de 1 millón de tokens. Incluye torre de visión, expertos compartidos y expertos MTP/DSpark. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La cuantización de este checkpoint presenta tres tratamientos diferenciados: los expertos enrutados se transcodifican sin pérdida de MXFP4 a NVFP4 (mismos códigos E2M1 de 4 bits con escalas de bloque y globales reexpresadas); las tablas Engram de las capas 1 y 14 se cuantizan con pérdida de FP8 a MXFP4, reduciendo su tamaño de 188,83 GiB a 97,28 GiB; y el resto de tensores se mantiene byte a byte respecto al upstream. La verificación reportada indica 0 discrepancias en 27,18 × 10⁹ elementos de los pesos de expertos reconstruidos y coincidencia byte a byte en los 3.921 tensores de paso directo.

## Capacidades

- Generación de texto y conversación multi-turno con contexto de hasta 1 millón de tokens.
- Procesamiento multimodal image-text-to-text (torre de visión incluida).
- Razonamiento y resolución de tareas complejas propias de un MoE de gran escala.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Análisis de documentos extensos con imágenes: el modelo puede ingerir contratos, informes o expedientes de hasta 1 millón de tokens junto con figuras y tablas escaneadas, aprovechando la torre de visión y la ventana de contexto para responder preguntas sobre el conjunto completo sin fragmentación.
- Asistentes de atención al cliente multi-turno: la ventana de 1 millón de tokens permite mantener historiales largos y adjuntar capturas o documentos del usuario en la misma conversación, reduciendo la pérdida de contexto en sesiones prolongadas.
- Procesamiento de documentación técnica con diagramas: ingenieros pueden consultar manuales, planos y esquemas en una sola pasada, combinando comprensión visual y textual en un único modelo.
- Extracción estructurada de información de formularios e imágenes: útil en pipelines de digitalización donde se necesita leer campos de documentos escaneados y devolver JSON o texto estructurado.
- Investigación sobre cuantización NVFP4: el checkpoint sirve como referencia reproducible para estudiar el impacto de la transcodificación MXFP4 a NVFP4 y de la cuantización de tablas Engram en modelos MoE multimodales.
- Evaluación de infraestructura Blackwell con vLLM: permite validar despliegues de modelos MoE de gran tamaño en GPU Blackwell con backend marlin y medir latencia y throughput en entornos de producción.
- Generación asistida de código y análisis de repositorios: aunque no se documenta tool calling, el modelo puede emplearse para revisar fragmentos de código y documentación técnica extensa dentro de su ventana de contexto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint ocupa 399,51 GiB en disco (48 shards); se requiere al menos esa cantidad de memoria agregada en GPU, más overhead de activaciones y KV cache, que no está cuantificado en la información disponible.
- GPU recomendadas: NVIDIA Blackwell, requisito explícito del autor para ejecutar NVFP4 mediante vLLM.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del checkpoint (399,51 GiB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: vLLM, requiriendo el PR vllm-project/vllm#61530 para soporte de Engram MXFP4. No es compatible con SGLang ni con el código de inferencia incluido por DeepSeek. Debe ejecutarse con backend MoE weight-only (`--moe-backend marlin`), no con kernels W4A4 (`flashinfer_cutlass` / `flashinfer_trtllm`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mondk/DeepSeek-V4.1-Flash-1214-NVFP4 | no disponible (MoE, 40 capas, 384 expertos) | 1.000.000 tokens | NVFP4, MXFP4, FP8 | MIT | Hugging Face, vLLM |
| deepseek-ai/DeepSeek-V4.1-Flash-1214 | no disponible | 1.000.000 tokens | no disponible | MIT | Hugging Face |
| nvidia/DeepSeek-V4.1-Flash-NVFP4 | no disponible | no disponible | NVFP4 | no disponible | Hugging Face |

## Limitaciones y advertencias

- Caveat W4A16 Sentinel: al no existir calibración de activaciones de NVIDIA ModelOpt para los pesos 1214, las 46.080 proyecciones de expertos enrutados usan `input_scale = 1.0`. El autor indica que una versión W4A4 calibrada está planificada.
- Cuantización con pérdida en las tablas Engram (capas 1 y 14): la similitud coseno reportada es ~0,9934, por lo que existe una degradación menor pero no nula respecto al modelo original en esas capas.
- Restricciones de despliegue: solo funciona en GPU NVIDIA Blackwell con vLLM y el PR #61530 aplicado; no es compatible con SGLang ni con el código de inferencia de DeepSeek, y requiere backend marlin en lugar de kernels W4A4.
- Riesgo de alucinación: no disponible en la información proporcionada.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible en la información proporcionada.
- Licencia MIT: permite uso comercial, pero conviene verificar las condiciones de los modelos base y de las herramientas de cuantización empleadas.
- El recuento de parámetros del repositorio no está verificado; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/mondk/DeepSeek-V4.1-Flash-1214-NVFP4
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Checkpoint NVFP4 de referencia: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-NVFP4
- PR de vLLM para soporte de Engram MXFP4: https://github.com/vllm-project/vllm/pull/61530

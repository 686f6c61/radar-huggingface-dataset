# cfkydev/GLM-5.4-DGX-Spark

## Resumen

GLM-5.4 es un modelo de lenguaje de gran escala desarrollado por Z.ai (zai-org/GLM) con una arquitectura novedosa de tipo "Loop Transformer": 754.000 millones de parámetros distribuidos en 78 capas físicas (3 capas densas y 75 MoE), donde las capas 26..53 se ejecutan dos veces por token mediante puertas escalares de amortiguación (`loop_region_gate_1_{0,1}`) y una segunda pasada con atención SWA-128 de doble banco.

El repositorio `cfkydev/GLM-5.4-DGX-Spark` no contiene pesos del modelo, sino un conjunto de herramientas, parches y recetas para desplegar GLM-5.4 en un clúster de 2× NVIDIA DGX Spark (GB10, sm_121, 256 GiB de memoria unificada y 200GbE RoCE v2). Ofrece dos vías de despliegue: SGLang con expertos paginados MXFP4 y decodificación especulativa DFlash2, y EXL3 con exllamav3 totalmente residente en memoria.

Su relevancia radica en que demuestra cómo servir un modelo MoE de 754.000 millones de parámetros en hardware de escritorio de gama alta (dos DGX Spark, 244 GiB utilizables) sin paginación a disco, mediante cuantización ponderada por bucle y precalentamiento de expertos calientes en RAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Loop Transformer híbrido denso/MoE (78 capas físicas: 3 densas + 75 MoE; capas 26..53 ejecutadas 2× por token) |
| Parametros totales | 754B (según model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la atención usa SWA-128 en la segunda pasada) |
| Tipos de cuantizacion | MXFP4 + FP8 (Track 1, RadixArk/GLM-5.4-MXFP4-FP8, 384 GiB); EXL3 trellis mul1 2.0/2.5/4.0/6.0 bpw (Track 2, ~206 GiB); sin cuantizar FP16/BF16 para embeddings, routers, normas, `kv_b_proj`, `idx_wk`, `idx_weights`, `loop_region_gate_1_{0,1}` y `model.visual` |
| Idiomas soportados | no disponible (el perfil de calentamiento cubre 5 dominios: código, agéntico, matemáticas, prosa y chino) |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repositorio referencia los checkpoints `RadixArk/GLM-5.4-MXFP4-FP8` e `Inferact/GLM-5.4-DFlash2`; el README no detalla el formato de archivo) |

## Arquitectura y entrenamiento

GLM-5.4 emplea un diseño Loop Transformer con 78 capas físicas compuestas por 3 capas densas y 75 capas MoE. Las capas 26..53 se ejecutan dos veces por token, controladas por puertas escalares de amortiguación (`loop_region_gate_1_{0,1}`), y la segunda pasada utiliza atención SWA-128 con dos bancos de clave/valor combinados mediante LSE (log-sum-exp) en `mla_attn.py` y `dsa_triton.py`. La arquitectura incluye proyecciones MLA/DSA, un índice disperso (`indexer.wq_b`, `idx_wk`, `idx_weights`) y un módulo visual (`model.visual`), lo que indica capacidades multimodales aunque no se detallan.

No se proporcionan datos sobre el corpus de entrenamiento, el número de tokens ni si se aplicó RLHF o DPO. El único dato de entrenamiento indirecto es que el perfil de calentamiento (`expert_hotness_glm54.json`) se generó perfilando 1.269.760 tokens y 1.046.282.240 activaciones de expertos en dos pasadas sobre cinco dominios. La innovación técnica documentada es de despliegue: presupuesto de RAM ponderado por bucle (+41% de RAM de host frente a SGLang estándar, sesgo de 2,5× hacia las capas 26..53), pre-sembrado de expertos calientes en dos pasadas y decodificación especulativa con DFlash2.

## Capacidades

- Generación de texto y razonamiento en cinco dominios perfilados: código, tareas agénticas, matemáticas, prosa y chino.
- Arquitectura MoE de 754B con capas en bucle, orientada a razonamiento de alta precisión y multi-step reasoning.
- Presencia de `model.visual`, lo que sugiere soporte multimodal, aunque la model card no describe tareas concretas.
- Decodificación especulativa mediante el modelo borrador `Inferact/GLM-5.4-DFlash2`.
- Despliegue tensorial paralelo en dos nodos (TP=2) con RoCE v2 y NCCL (`EXL3_TP_MULTI_NODE=1`).
- Precalentamiento de expertos en cache en dos pasadas para reducir accesos a disco.
- Soporte de tool calling y function calling: no disponible (no se menciona en la model card).

## Casos de uso

- Servicio de razonamiento en local para un equipo de investigación: el despliegue Track 1 (SGLang + MXFP4 + DFlash2) sirve el modelo en dos nodos con TP=2 y decodificación especulativa, permitiendo inferencias interactivas sobre un modelo de 754B sin salir del entorno local.
- Inferencia de código y tareas agénticas en pipelines internos: el perfil de calentamiento cubre los dominios `code` y `agentic`, por lo que el reparto de expertos calientes en RAM está optimizado para ese tipo de carga.
- Despliegue sin página a disco en memoria unificada: la receta EXL3 (~206 GiB, ~103 GiB por Spark) deja 38 GiB de margen para el sistema operativo, CUDA y la caché KV, adecuada para cargas en tiempo real y baja latencia.
- Evaluación de arquitecturas Loop Transformer: el repositorio incluye scripts de paridad GPU y tests de conversión en dos pasadas para comparar MXFP4-FP8 frente a EXL3 en el mismo hardware.
- Investigación sobre cuantización ponderada por capa: la receta asigna 2,5 bpw a capas con doble ejecución y 2,0 bpw a capas exteriores, útil para estudiar el compromiso entre tamaño y precisión en modelos MoE con capas recurrentes.
- Docencia o demostraciones en un clúster de dos estaciones: dos DGX Spark conectadas por 200GbE permiten reproducir un clúster de inferencia completo sin infraestructura de centro de datos.
- Servicio multilingüe centrado en chino y prosa: el perfil incluye el dominio `zh`, lo que indica un reparto de expertos calentado también para texto en chino.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los únicos datos cuantitativos son de rendimiento del sistema de caching:

| Metrica | Uniforme | Loop-optimal | Diferencia |
|---|---|---|---|
| Tasa de acierto en RAM al 45% | 64,09% | 68,68% | +4,59% |
| Tasa de acierto en RAM al 50% | 68,73% | 72,85% | +4,12% |
| Tasa de acierto en RAM al 60% | 77,31% | 80,38% | +3,07% |

El solapamiento Top-64 entre la pasada 1 y la pasada 2 en las capas 26..53 es de `min=0,506`, `avg=0,620` y `max=0,778`, lo que indica que aproximadamente el 38% de los 64 expertos principales cambia entre pasadas.

## Requisitos de hardware

- 2× NVIDIA DGX Spark (GB10, arquitectura `sm_121`, aarch64), 256 GiB de memoria unificada por nodo (244 GiB utilizables).
- Interconexión: 200GbE RoCE v2 entre nodos para TP=2.
- Track 1: `RadixArk/GLM-5.4-MXFP4-FP8` (384 GiB) más `Inferact/GLM-5.4-DFlash2`; requiere paginación de expertos a disco (tier de disco aarch64) y presupuesto de RAM de host para las 75 capas MoE.
- Track 2: receta EXL3 de ~206 GiB (~103 GiB por Spark), completamente residente en memoria, sin paginación a disco; margen libre de ~38 GiB por el sistema operativo, CUDA y la caché KV cuantizada MLA/DSA.
- No cabe en GPU de consumo convencional (RTX 4090, etc.): el tamaño mínimo de pesos cuantizados es ~206 GiB, muy por encima de los 24 GiB de una RTX 4090 o los 80 GiB de una H100.
- Opciones de despliegue documentadas: `lmsysorg/sglang:glm-5.4` con parche de runtime (`patches/glm54_spark_sitecustomize.py`) y un fork de `turboderp-org/exllamav3` con soporte `GlmLoopModel` y `EXL3_TP_MULTI_NODE=1`.
- Latencia y throughput: no disponible. El repositorio menciona "two fast, high-accuracy CUDA deployment tracks" sin cifras concretas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de fichas de modelos comparables en la información proporcionada. Los modelos cercanos en tamaño a 754B (por ejemplo, modelos MoE de la familia DeepSeek o Qwen) no aparecen referenciados en el repositorio; la comparación no estaría respaldada por datos. Se indica "no disponible".

## Limitaciones y advertencias

- Licencia: no disponible. No se puede confirmar el uso comercial de los pesos ni de las herramientas del repositorio; verificar la licencia de `zai-org/GLM-5.4`, `RadixArk/GLM-5.4-MXFP4-FP8`, `Inferact/GLM-5.4-DFlash2` y del fork de exllamav3 antes de producción.
- Licencia de SGLang: el comando de arranque fija la imagen `lmsysorg/sglang:glm-5.4`; conviene revisar sus términos y la compatibilidad del parche de runtime.
- El repositorio no es un modelo: no incluye pesos y no tiene pipeline ni idiomas declarados en Hugging Face (descargas 0, likes 0).
- Discrepancia de memoria: Track 1 declara 384 GiB de pesos cuantizados, lo que excede los 244 GiB utilizables por nodo; el despliegue depende de la paginación a disco y de la precisión del presupuesto de RAM de host parcheado.
- Presupuesto de RAM sensible: el sesgo de 2,5× hacia las capas 26..53 y las tasas de acierto del 68-80% implican accesos a disco frecuentes para expertos fríos; la latencia en producción no está medida.
- Arquitectura experimental: las capas en bucle con puertas escalares y la atención SWA-128 de doble banco no son estándar; el soporte en SGLang y exllamav3 requiere parches propios.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones de seguridad, sesgo o alucinación.
- Idiomas: no se declara la lista completa; solo se confirma perfilado en código, tareas agénticas, matemáticas, prosa y chino.
- Requiere hardware específico aarch64 (`sm_121`) y interconexión RoCE v2; no se documenta funcionamiento en GPUs x86.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/cfkydev/GLM-5.4-DGX-Spark
- Modelo base referenciado: `zai-org/GLM-5.4` (sin URL directa en la model card)
- Checkpoint MXFP4-FP8 referenciado: `RadixArk/GLM-5.4-MXFP4-FP8` (sin URL directa)
- Modelo borrador referenciado: `Inferact/GLM-5.4-DFlash2` (sin URL directa)
- Imagen de contenedor: `lmsysorg/sglang:glm-5.4` (sin URL directa)
- Fork de exllamav3: `turboderp-org/exllamav3` (sin URL directa)

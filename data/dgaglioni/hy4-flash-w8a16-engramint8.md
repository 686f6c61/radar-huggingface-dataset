# dgaglioni/Hy4-Flash-W8A16-EngramINT8

## Resumen

Hy4-Flash-W8A16-EngramINT8 es un checkpoint cuantizado del modelo Tencent Hy4-flash, publicado por el usuario dgaglioni en Hugging Face. Se trata de un modelo multimodal MoE (Mixture of Experts) de 220B parámetros totales, con 11,3B parámetros activos en texto y 0,43B en visión, ventana de contexto nativa de 1M tokens y un drafter especulativo DFly2 integrado.

La cuantización combina expertos MoE enrutados en W8A16 (INT8 simétrico con grupos de 128 y escalas BF16) con tablas Engram en INT8 por fila simétrico, manteniendo en BF16 sin cuantizar la atención, los expertos compartidos, el MLP denso de la capa L0, el drafter DFly2 y los pesos de visión. Esto reduce el tamaño en disco de 294,32 GB (BF16 Engram) a 232,28 GB (216,32 GiB), un ahorro de 62,04 GB.

Es relevante porque permite ejecutar un modelo de 220B parámetros con contexto de 1M tokens en configuraciones de 4 o más GPUs de 24 GB (≥96 GB VRAM), aunque requiere un motor específico (QEngine) para cargar las tablas Engram en formato I8 + escala BF16, ya que vLLM, SGLang y Transformers estándar no lo soportan sin parches.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer con atención DSA/SWA MLA, expertos enrutados y compartidos, tablas Engram, drafter DFly2) |
| Parametros totales | 220B (11,3B activos en texto + 0,43B en visión) |
| Parametros activos | 11,3B texto + 0,43B visión |
| Longitud de contexto | 1M tokens nativa |
| Tipos de cuantizacion | W8A16 (INT8 simétrico group-128, pack-quantized) en expertos MoE; INT8 por fila simétrico en tablas Engram; BF16 sin cuantizar en backbone, visión y drafter |
| Idiomas soportados | no disponible |
| Licencia | tencent-hy-license (other) |
| Formato de pesos | safetensors (148 shards, compressed-tensors pack-quantized) |

## Arquitectura y entrenamiento

El modelo base Tencent Hy4-flash es un MoE multimodal con 41 capas MoE, cada una con 512 expertos enrutados (proyecciones gate/up/down). La arquitectura incluye 12 capas de atención DSA, 30 capas SWA MLA más un Indexer, expertos compartidos, un MLP denso en la capa L0, parámetros iHC y normalizaciones. Incorpora tablas Engram multi-cabeza en las capas 1, 11, 21 y 31 (63,5B parámetros en total), un codificador de visión SigLIP2-So400m de 27 capas (0,43B) y un drafter especulativo DFly2 de 5 capas (0,85B) para decodificación especulativa sin pérdida.

La cuantización aplicada en este checkpoint usa W8A16 con grupos de 128 columnas por factor de escala, optimización de escalas mediante búsqueda en rejilla MSE con norma L2.4 (GRID=100, MAXSHRINK=0.20, PATIENCE=5) evaluada directamente sobre la rejilla BF16 representable. Los enteros con signo [-127, 127] se desplazan +128 a uint8 [1, 255] y se empaquetan 4 valores por int32 little-endian. Las tablas Engram se almacenan como I8 con weight_scale BF16 por fila. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento en modo thinking y no-thinking.
- Capacidades de visión: pipeline image-text-to-text con codificador SigLIP2-So400m.
- Generación de código: 29/30 en LiveCodeBench v6 (30/30 pass@3) según la model card.
- Razonamiento multi-paso y tareas agénticas (8/8 en Deep DevOps Engineering, 18/18 en Network Config).
- Decodificación especulativa integrada mediante DFly2 (5 capas, 0,85B) sin pérdida de calidad.
- Contexto largo de hasta 1M tokens nativos.
- Capacidades multilingües: no disponible (idiomas no especificados).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.

## Casos de uso

- Generación de código en producción: el modelo obtiene 29/30 en LiveCodeBench v6 y 30/30 pass@3, lo que lo hace adecuado para pipelines de generación y revisión de código con verificación automática.
- Tareas de DevOps e infraestructura: con 8/8 en Deep DevOps Engineering y 18/18 en Network Config, puede emplearse en automatización de configuración de red y despliegues.
- Análisis de documentos largos con visión: la ventana de 1M tokens combinada con el codificador SigLIP2 permite procesar documentos extensos con imágenes, tablas y diagramas en una sola pasada.
- Razonamiento agéntico multi-paso: el modo thinking y el drafter DFly2 lo hacen adecuado para agentes que requieren cadenas de razonamiento largas con latencia reducida.
- Asistencia técnica con contexto extenso: conversaciones multi-turno sobre bases de código o documentación de hasta 1M tokens.
- Evaluación e investigación de cuantización: sirve como referencia para estudiar el impacto de W8A16 en expertos MoE frente a BF16 (268/319 en suite Thinking-ON frente a 129/150 en la variante Full-W8A16).
- Despliegue en hardware limitado: la variante de 232 GB permite ejecutar el modelo en 4+ GPUs de 24 GB (≥96 GB VRAM), escenario inviable con el checkpoint BF16 de 294 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| club-3090 8-Pack (think-on) | 128/150 | 4+ × 24 GB GPUs, BF16 trunk |
| club-3090 8-Pack (think-off) | 124/150 | 4+ × 24 GB GPUs, BF16 trunk |
| Suite Thinking-ON combinada (319 tareas) | 268/319 (84,0%) | local-llm-quality-pack |
| LiveCodeBench v6 | 29/30 (30/30 pass@3) | — |
| Deep DevOps Engineering | 8/8 | — |
| Network Config | 18/18 | — |
| Comparativa con Full-W8A16 (4× RTX 3090) | 129/150 pass@1 (86%) / 134/150 pass@3 | Variante Full-W8A16, 96 GB VRAM |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 232,28 GB (216,32 GiB) en disco; la model card recomienda 4+ × 24 GB GPUs (≥96 GB VRAM) para esta variante con trunk BF16.
- GPU recomendadas: configuraciones de 4 o más RTX 3090/4090 (24 GB cada una); también viable en A100/H100 con memoria suficiente para tensor-parallel.
- Cabe en consumer GPU: sí, en configuraciones multi-GPU de 4+ tarjetas de 24 GB; no en una sola GPU consumer.
- Opciones de despliegue: QEngine (rama hy4-flash, refactorizado sobre QEngine v2.6.1) con tensor-parallel; vLLM, SGLang y Transformers estándar no cargan las tablas Engram I8 + escala BF16 sin parche de loader.
- Latencia y throughput: no disponible en la información proporcionada; la decodificación especulativa DFly2 está integrada sin pérdida.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Hy4-Flash-W8A16-EngramINT8 (este) | 220B totales / 11,3B activos | 1M | tencent-hy-license | safetensors, W8A16 experts + INT8 Engram + BF16 trunk | 232,28 GB; recomendado para ≥96 GB VRAM |
| Hy4-Flash-FullW8A16-EngramINT8 | 220B totales / 11,3B activos | 1M | tencent-hy-license | safetensors, W8A16 trunk completo | 226,60 GB; recomendado para 48–144 GB VRAM; libera ~5,9 GB VRAM en 4× RTX 3090 |
| tencent/Hy4-flash (base BF16) | 220B totales / 11,3B activos | 1M | tencent-hy-license | safetensors BF16 | 294,32 GB; referencia sin cuantizar |

## Limitaciones y advertencias

- Compatibilidad restringida: las tablas Engram en formato I8 + BF16 scale requieren QEngine (rama hy4-flash); vLLM, SGLang y Transformers no las cargan sin parche de loader.
- Licencia tencent-hy-license: revisar restricciones de uso comercial en el enlace de licencia antes de desplegar en producción.
- Idiomas soportados no especificados: no se dispone de información sobre cobertura multilingüe.
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible.
- Sesgos conocidos: no disponible.
- El recuento de parámetros no está verificado por la plataforma; no inferir tamaño de pesos ni VRAM a partir de él.
- La cuantización W8A16 de expertos MoE y INT8 de tablas Engram introduce pérdida de precisión frente al BF16 base, aunque la model card reporta resultados competitivos en las suites evaluadas.
- El tamaño del repo (232,3 GB) exige almacenamiento y ancho de banda considerables durante la carga y el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/dgaglioni/Hy4-Flash-W8A16-EngramINT8
- Modelo base: https://huggingface.co/tencent/Hy4-flash
- Licencia: https://huggingface.co/tencent/Hy4-flash/blob/main/LICENSE
- Variante Full-W8A16: https://huggingface.co/dgaglioni/Hy4-Flash-FullW8A16-EngramINT8
- QEngine (rama hy4-flash): https://github.com/dgaglioni/QEngine/tree/hy4-flash
- QEngine upstream (PR #187): https://github.com/bpx03/QEngine/pull/187
- club-3090: https://github.com/noonghunna/club-3090
- local-llm-quality-pack: https://github.com/dgaglioni/local-llm-quality-pack

# kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE

## Resumen

Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE es una cuantizacion hibrida de un modelo derivado de Qwen/Qwen4-35B-A3B, publicado por kutup-project. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 40.654 millones de parametros totales, del que solo se activan una fraccion por token (de ahi la denominacion A3B, en torno a 3.000 millones de parametros activos). La variante "abliterated" procede de orcarouter y elimina los mecanismos de rechazo del modelo original, de modo que no aplica filtros de seguridad en sus respuestas.

La contribucion principal de esta ficha es la cuantizacion: los expertos MoE se almacenan en OCP MXFP4 (grupos de 32 con escalas e8m0), las proyecciones de atencion en FP8 E4M3 por canal con activaciones dinamicas por token, y las capas de embeddings PLE (Per-Layer Embeddings) se mantienen en BF16 exacto con 128 fragmentos descargados a CPU. El resultado ocupa 64,9 GB en disco y unos 23,9 GB de VRAM en pesos, pensado para servir contexto largo en GPUs AMD RDNA4 (gfx1201, Radeon AI PRO R9700) mediante el runtime kutup-inference.

Es relevante porque demuestra una estrategia de cuantizacion selectiva que preserva en BF16 las componentes sensibles a la precision (gates GDN, indexador QSA, router MoE, torre de vision, lm_head) mientras comprime agresivamente los expertos MoE, un patron cada vez mas habitual para desplegar modelos MoE grandes en hardware de consumo o en nodos AMD de gama profesional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido (30 capas GatedDeltaNet + 10 capas Qwen Sparse Attention, 40 capas de expertos) |
| Parametros totales | 40.654.219.923 (~40,65 B) |
| Parametros activos | ~3 B (denominacion A3B; no se detalla el desglose exacto) |
| Longitud de contexto | No disponible (el runtime menciona KV_MEM configurable y CHUNK=4096) |
| Tipos de cuantizacion | MXFP4 (expertos MoE, grupo 32, escala e8m0), FP8 E4M3 per-channel (atencion), BF16 exacto (PLE, gates, router, vision, lm_head) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE hibrida: 30 capas de GatedDeltaNet (mecanismo de atencion lineal/SSM) combinadas con 10 capas de Qwen Sparse Attention, mas 40 capas de expertos con 256 expertos enrutados y 1 experto compartido por capa. Incluye tambien Per-Layer N-gram Embeddings (PLE) repartidos en 128 fragmentos, un indexador QSA, mezcladores HyperConnection y una torre de vision (pipeline image-text-to-text), lo que confirma capacidades multimodales de entrada de imagen y texto. Dispone ademas de componentes `mtp.*` (multi-token prediction), habituales en la familia Qwen.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. La variante "abliterated" de orcarouter modifica los pesos para eliminar el comportamiento de rechazo, pero no se documenta el procedimiento exacto ni los datos empleados en esa transformacion. La cuantizacion de kutup-project no reentrena el modelo: aplica Quark (AMD) para pesos MXFP4/FP8, calibra escalas FP8 de KV para las capas QSA y mantiene en BF16 exacto las componentes criticas para la fidelidad factual y de codigo.

## Capacidades

- Generacion de texto y razonamiento multi-turno.
- Procesamiento de imagen y texto (pipeline image-text-to-text) gracias a la torre de vision incluida en BF16.
- Generacion de codigo y matematicas, con fidelidad reforzada al mantener atencion en FP8 y PLE en BF16.
- Soporte de contexto largo, favorecido por la mezcla de GatedDeltaNet (coste lineal) y Qwen Sparse Attention.
- Modo de prediccion multi-token (componentes `mtp.*`) para decodificacion especulativa en el runtime kutup-inference.
- Comportamiento sin rechazo (abliterated): el modelo no aplica filtros de seguridad propios.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Servicio de contexto largo en AMD RDNA4: con 23,9 GB de pesos y KV configurable (KV_MEM en el runtime), el modelo puede atender conversaciones o documentos extensos en una o dos Radeon AI PRO R9700, aprovechando las capas GatedDeltaNet para reducir el coste de atencion.
- Asistente de codigo en produccion: la atencion en FP8 y el lm_head en BF16 preservan la fidelidad en generacion de codigo; puede integrarse en pipelines de CI/CD o editores mediante el runtime kutup-inference.
- Analisis de imagenes y documentos: al ser image-text-to-text, permite extraer informacion de capturas, diagramas o documentos escaneados y responder preguntas sobre ellos.
- Investigacion sobre alineacion y seguridad: la variante abliterated es util para estudiar comportamiento sin rechazo, evaluar sesgos y comparar con el modelo original; requiere capas de moderacion externas en cualquier despliegue real.
- Generacion aumentada por recuperacion (RAG) en hardware de gama profesional: el bajo consumo de VRAM (23,9 GB) permite coexistir con indices vectoriales y bases de datos en el mismo nodo.
- Despliegue en entornos con RAM de host amplia (>=128 GB): los 128 fragmentos PLE descargados a CPU (~41 GB de RAM) liberan VRAM para KV cache y permiten lotes mayores.
- Evaluacion comparativa de cuantizaciones: la serie incluye variantes con PLE en FP8 y con atencion en BF16, lo que permite medir el impacto de cada decision de cuantizacion en tareas factuales y de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para pesos: ~23,9 GB (segun la tabla de variantes de la model card).
- RAM de host: ~41,0 GB para los 128 fragmentos PLE descargados a CPU; se recomienda un host con >=128 GB de RAM para la variante BF16PLE.
- Disco: 64,9 GB para el repositorio completo.
- GPU recomendadas: 1x o 2x AMD Radeon AI PRO R9700 (RDNA4, gfx1201), con tensor parallelism (TP=2) documentado en el script `serve.sh`.
- Compatibilidad con GPU consumer: no se documenta soporte para NVIDIA ni para GPUs consumer; el runtime kutup-inference esta orientado a gfx1201.
- Opciones de despliegue: kutup-project/kutup-inference (repositorio oficial con `serve.sh`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el runtime permite ajustar KV_MEM (por ejemplo 15.500.000.000) y CHUNK (4096) para equilibrar memoria y velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE | ~40,65 B totales / ~3 B activos | No disponible | MXFP4 + FP8 + BF16 PLE | Apache 2.0 | Hugging Face (kutup-project) |
| Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE | ~40,65 B totales / ~3 B activos | No disponible | MXFP4 + FP8 + FP8 PLE | Apache 2.0 | Hugging Face (kutup-project) |
| Qwen4-35B-A3B-abliterated-Quark-MXFP4 | ~40,65 B totales / ~3 B activos | No disponible | MXFP4 (atencion y PLE en BF16) | Apache 2.0 | Hugging Face (kutup-project) |
| orcarouter/Qwen4-35B-A3B-abliterated | ~40,65 B totales / ~3 B activos | No disponible | Sin cuantizar | Apache 2.0 | Hugging Face (orcarouter) |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: no aplica rechazo ni filtros de seguridad; es imprescindible anadir capas de moderacion en cualquier despliegue en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual; la cuantizacion MXFP4 en expertos puede introducir degradacion adicional no medida.
- Dependencia de hardware: el runtime y las optimizaciones estan orientados a AMD RDNA4 (gfx1201); no se documenta funcionamiento en NVIDIA u otras arquitecturas.
- Requisitos de memoria: la variante BF16PLE necesita ~41 GB de RAM de host y ~23,9 GB de VRAM; en hosts de 64 GB conviene usar la variante FP8PLE.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue.
- Longitud de contexto no especificada en la model card; debe consultarse la del modelo base Qwen/Qwen4-35B-A3B.
- Licencia Apache 2.0 heredada del modelo base y de la variante abliterated; se deben respetar los terminos de seguridad y descargo de responsabilidad del autor original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publicada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-BF16PLE
- Variante FP8PLE: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4-FP8Attn-FP8PLE
- Variante MXFP4: https://huggingface.co/kutup-project/Qwen4-35B-A3B-abliterated-Quark-MXFP4
- Modelo base abliterated: https://huggingface.co/orcarouter/Qwen4-35B-A3B-abliterated
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Runtime de inferencia: https://github.com/kutup-project/kutup-inference

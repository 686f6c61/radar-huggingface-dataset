# AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP8

## Resumen

AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP8 es una cuantizacion mixta de precision del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por AutomatosX dentro de su familia de packs AXQuant (AXQ) para Apple Silicon. El modelo base, desarrollado por Alibaba Qwen, es un transformer denso orientado a extraccion de caracteristicas y similitud semantica de frases, con 595,78 millones de parametros logicos y una ventana de contexto configurada de 32.768 tokens.

La relevancia de este checkpoint es operativa: reduce el peso del modelo a unos 0,61 GB en safetensors MLX (8,2516 bits por peso medidos) manteniendo embeddings, normalizaciones y tensores protegidos en mayor precision, de modo que puede ejecutarse en Macs con memoria unificada modesta. No incluye cabezales de vision, audio ni decodificacion especulativa (MTP), y el autor lo etiqueta explicitamente como evidencia de desarrollo, no como una release certificada.

Conviene subrayar que el repositorio no publica mediciones de calidad, latencia ni evaluaciones de contexto largo. La model card advierte de una reconstruccion pendiente con una version mejorada del toolkit AXQuant, por lo que para produccion debe fijarse un commit concreto y validarse el comportamiento del embedding en el dominio de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, ruta de texto), adaptado a embeddings |
| Parametros totales | 595.776.512 (595,78 M logicos) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | AXQ mixta: 8 bits (99,99 % de pesos) y bf16 (0,01 %); grupo 32; metodos affine y bf16; clase de presupuesto MXFP8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (no incluye PyTorch ni GGUF) |
| Bits por peso medidos | 8,2516 (modelo principal y total) |
| Tamano de pesos | 0,61 GB; descarga completa aproximada 0,63 GB |
| Runtime primario | MLX-LM (registrado MLX 0.32.1, MLX-LM 0.31.3) |
| MTP / vision / audio | No / No / No |
| Cuantizador | AXQuant 1.9.0 |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del Qwen3-Embedding-0.6B original: un transformer denso de la familia Qwen3 con la ruta de texto optimizada para producir representaciones vectoriales (pipeline feature-extraction). No es un modelo MoE ni hibrido con SSM; no hay tensores n-gram ni sidecars de vision o MTP en el paquete. La revision de origen del modelo base esta fijada en el commit 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3.

El proceso de entrenamiento del modelo base no se detalla en la informacion disponible. Lo que si documenta el autor es el proceso de cuantizacion: conversion directa desde BF16 con AXQuant 1.9.0 aplicando suelos de proteccion que mantienen embeddings, normas y otros tensores sensibles en mayor precision (bf16), mientras el resto de modulos se cuantiza a 8 bits con grupo 32. Una auditoria de formato de runtime del 6 de octubre de 2026 corrigio el modo del contenedor de cuantizacion de `affine` a `mxfp8` en ambos bloques de configuracion, sin alterar los bytes de pesos ni las asignaciones de precision por modulo.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y extraccion de caracteristicas (pipeline feature-extraction).
- Representacion de frases y documentos para busqueda semantica y recuperacion densa.
- Soporte de contexto hasta 32.768 tokens configurados, adecuado para fragmentos largos.
- Compatibilidad con MLX-LM para inferencia de texto/backbone en Apple Silicon.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling, agentes, vision, audio y modo de razonamiento: no disponibles; el paquete no incluye sidecars de vision ni MTP.
- No se documenta soporte nativo en AX Engine: no hay model-manifest.json validado.

## Casos de uso

- Busqueda semantica en aplicaciones locales para macOS: indexar un corpus de documentos y generar embeddings en el propio Mac con MLX, sin enviar datos a la nube, aprovechando el tamano reducido de 0,61 GB.
- Clasificacion y clustering de textos: calcular representaciones de tickets, correos o resenas y agrupar por similitud coseno para enrutamiento automatico o analisis de temas.
- Sistemas RAG en escritorio: usar el modelo como codificador de consultas y pasajes en un pipeline de recuperacion local, con contexto de hasta 32.768 tokens para fragmentos extensos.
- Deduplicacion de contenido: detectar documentos o registros casi duplicados comparando embeddings, util en limpieza de datasets y catalogos.
- Prototipado rapido en equipos con Apple Silicon: validar una arquitectura de recuperacion o recomendacion antes de escalar a un modelo mayor o a infraestructura GPU.
- Filtrado de relevancia en pipelines de datos: puntuar pares consulta-documento para descartar candidatos poco relevantes antes de un reranker mas costoso.
- Evaluacion de similitud en investigacion: experimentar con cuantizacion mixta y medir el impacto en la calidad del embedding frente al modelo BF16 original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernels ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria: al tratarse de MLX sobre memoria unificada, el peso de 0,61 GB mas overhead de runtime cabe holgadamente en cualquier Mac con 8 GB o mas de memoria unificada; el contexto de 32.768 tokens incrementa el consumo de KV cache.
- GPU: disenado para Apple Silicon (series M1, M2, M3, M4 y posteriores). No esta pensado para CUDA; en GPUs NVIDIA no es el formato adecuado.
- GPU de consumo: si, en cualquier Mac con Apple Silicon; no requiere A100 ni H100.
- Despliegue: MLX-LM como runtime primario. No hay soporte GGUF, por lo que llama.cpp u Ollama no aplican directamente; tampoco se documenta vLLM ni TGI para este formato.
- AX Engine: no establecido; el paquete carece de un model-manifest.json nativo validado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP8 | 595,78 M | 32.768 | MLX safetensors, 8,25 BPW | Apache 2.0 | Cuantizacion mixta AXQ; evidencia de desarrollo |
| AX-Qwen3-Embedding-0.6B-MLX-AXQ-8bit (hermano) | 595,78 M | 32.768 | MLX safetensors | Apache 2.0 | Mayor precision media cerca del presupuesto de 8 BPW |
| AX-Qwen3-Embedding-0.6B-MLX-AXQ-4bit (hermano) | 595,78 M | 32.768 | MLX safetensors | Apache 2.0 | Menor almacenamiento; consultar BPW exacto |
| Qwen/Qwen3-Embedding-0.6B (base) | 595,78 M | 32.768 | safetensors BF16 | Apache 2.0 | Referencia de calidad sin cuantizar |

## Limitaciones y advertencias

- Paquete etiquetado como evidencia de desarrollo, no como release certificada de AXQuant; no hay mediciones de calidad publicadas.
- Rebuild anunciado para el 25 de noviembre de 2026 con un toolkit AXQuant mejorado; los archivos actuales pueden sustituirse por una nueva revision. Fijar un commit para despliegues reproducibles.
- La auditoria de formato no otorga perfil de runtime oMLX/MTPLX ni garantiza una carga o generacion exitosa.
- AX Engine no esta validado: los campos de axquant_runtime.json describen un contrato de compatibilidad, no evidencia observada.
- Solo formato MLX; no hay pesos PyTorch ni GGUF, lo que limita el despliegue fuera del ecosistema Apple.
- Idiomas soportados no documentados; el comportamiento multilingue debe validarse empiricamente.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; al ser un modelo de embeddings, el riesgo se traslada a representaciones sesgadas y falsos positivos en similitud.
- El limite practico de contexto depende de la memoria unificada del equipo, no solo de los 32.768 tokens configurados.
- Licencia Apache 2.0 permite uso comercial, pero la falta de benchmarks de calidad obliga a una evaluacion propia antes de produccion.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP8)
- [Modelo base Qwen/Qwen3-Embedding-0.6B](https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3)
- [Hermano 4bit](https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-4bit)
- [Hermano 8bit](https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-8bit)
- [Colecciones de AutomatosX](https://huggingface.co/AutomatosX/collections)
- [Indice completo del catalogo MLX](https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog)

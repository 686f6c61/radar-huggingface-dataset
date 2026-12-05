# AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP8

## Resumen

AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP8 es un checkpoint de embeddings derivado de Qwen/Qwen3-Embedding-8B, convertido a formato MLX para Apple Silicon por AutomatosX mediante su toolkit propietario AXQuant. El modelo conserva la arquitectura densa del original (Qwen3ForCausalLM adaptado a extraccion de caracteristicas) con 7.567.295.488 parametros logicos y una ventana de contexto configurada de 40.960 tokens. Su proposito es ofrecer busqueda semantica, similitud de frases y generacion de embeddings de alta dimensionalidad en hardware Apple (M1/M2/M3/M4) sin necesidad de GPUs dedicadas.

La relevancia de esta publicacion es doble. Por un lado, demuestra la viabilidad de aplicar cuantizacion de precision mixta (MXFP8, 8,25 bits por peso medidos) a un modelo de embeddings de 8B manteniendo tensores protegidos en BF16. Por otro, el autor etiqueta explicitamente el paquete como "evidencia de desarrollo" y no como certificado de calidad: no se publican mediciones de rendimiento, calidad de recuperacion ni velocidad de kernel. Es, por tanto, un artefacto util para experimentacion en entornos MLX, no para despliegues de produccion sin validacion previa.

El modelo se distribuye unicamente en safetensors para MLX (7,80 GB de pesos, ~7,82 GB de descarga completa), bajo licencia Apache 2.0 heredada del modelo base, y esta pensado para ejecutarse con MLX-LM en macOS sobre chips de la serie M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM, ruta de texto optimizada para embeddings) |
| Parametros totales | 7.567.295.488 (7,57B logicos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | MXFP8 con precision mixta: 8bit en el 100% de los pesos principales, BF16 en 308.224 parametros protegidos; group size 32; BPW medido 8,2504 |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (no incluye PyTorch ni GGUF) |

## Arquitectura y entrenamiento

El checkpoint parte del modelo base Qwen/Qwen3-Embedding-8B en su revision `1d8ad4ca9b3dd8059ad90a75d4983776a23d44af`, con arquitectura transformer densa de tipo Qwen3ForCausalLM orientada a extraccion de caracteristicas (feature-extraction) y similitud de frases. No se trata de un modelo reentrenado: AutomatosX realiza una conversion de pesos BF16 a MLX con cuantizacion AXQuant 1.9.0, aplicando pisos de proteccion que mantienen embeddings, normalizaciones y otros tensores sensibles en BF16 (308.224 parametros) mientras el resto se cuantiza a 8 bits con group size 32.

El proceso de conversion registra MLX 0.32.1 y MLX-LM 0.31.3, y el paquete incluye un `runtime_audit.json` con los enlaces de configuracion, indices y cabeceras de modulo. No hay informacion sobre el dataset de entrenamiento original ni sobre fases de RLHF/DPO, ya que estos datos pertenecen al modelo base y no se reproducen en la model card. Tampoco se incluyen sidecars de vision (`vision.safetensors`) ni de decodificacion especulativa multi-token (`mtp.safetensors`): MTP presente es `False`. El autor advierte que el modo de contenedor de cuantizacion se corrigio de `affine` a `mxfp8` el 2026-10-06 tras inspeccionar las cabeceras, sin cambios en los bytes de pesos ni en la asignacion de precision por modulo.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion densa (pipeline feature-extraction).
- Extraccion de representaciones vectoriales de frases y documentos, adecuada para indexacion y busqueda.
- Soporte de contexto largo de hasta 40.960 tokens configurados, sujeto a la memoria unificada disponible en el equipo Apple Silicon.
- Inferencia en hardware Apple mediante MLX-LM (compatibilidad declarada con inferencia estandar de texto/backbone).
- Capacidades multilingues: no disponibles en la informacion proporcionada (dependen del modelo base Qwen3-Embedding-8B, no documentadas aqui).
- No incluye vision, audio ni MTP; el autor confirma explicitamente `Vision present: False`, `Audio present: False`, `MTP present: False`.
- No se documenta soporte de tool calling ni de razonamiento multi-paso; al ser un modelo de embeddings, su salida es vectorial, no generativa orientada a agentes.

## Casos de uso

- Busqueda semantica en corpus documentales: el modelo genera embeddings densos de fragmentos de hasta 40.960 tokens, lo que permite indexar documentos largos sin truncamiento agresivo y recuperar por similitud coseno en bases vectoriales.
- Sistemas RAG sobre macOS: integrable en pipelines de recuperacion aumentada ejecutados localmente en un Mac con chip M-series, evitando el envio de datos a la nube y aprovechando la ventana de contexto extendida.
- Deduplicacion y clustering de textos: los embeddings permiten agrupar articulos, tickets o registros similares mediante tecnicas de clustering sobre las representaciones generadas.
- Clasificacion zero-shot por similitud: comparar la representacion de un texto con descripciones de categoria precalculadas para asignar etiquetas sin entrenamiento adicional.
- Prototipado de motores de recomendacion: calcular similitud entre perfiles de usuario y catalogos de contenido representados como vectores.
- Evaluacion comparativa de cuantizacion: usar el checkpoint como referencia para medir el impacto de MXFP8 frente al modelo base BF16 en tareas de recuperacion, dado que el autor no publica esas metricas y deja la validacion al usuario.
- Desarrollo de agentes de busqueda locales: combinar el modelo con un runtime MLX-LM para construir asistentes de consulta documental en entornos de desarrollo sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark. Tampoco se proporcionan cifras de latencia o throughput.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 8 GB libres para cargar los 7,80 GB de pesos en memoria; con overhead de runtime MLX, se recomienda un minimo de 12-16 GB de memoria unificada.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). No esta pensado para GPUs NVIDIA ni ROCm.
- Cabe en equipos consumer Apple: si, en configuraciones con 16 GB o mas de memoria unificada; en modelos de 8 GB el margen es muy ajustado y puede provocar swapping.
- Opciones de despliegue: MLX-LM como runtime principal declarado (`mlx_lm.generate`). No se ha establecido ejecucion nativa en AX Engine (no hay `model-manifest.json` validado). No hay pesos GGUF, por lo que llama.cpp, Ollama o TGI no son aplicables directamente.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP8 | 7,57B | 40.960 | MLX safetensors (8,25 BPW) | Apache 2.0 | Paquete de desarrollo, sin benchmarks publicados |
| Qwen/Qwen3-Embedding-8B (base) | 7,57B | no disponible en esta ficha | safetensors BF16 | Apache 2.0 | Modelo original sin cuantizar; referencia de calidad |
| AX-Qwen3-Embedding-8B-MLX-AXQ-4bit (hermano) | 7,57B | 40.960 | MLX safetensors | Apache 2.0 | Menor presupuesto de almacenamiento; consultar BPW exacto |
| AX-Qwen3-Embedding-8B-MLX-AXQ-8bit (hermano) | 7,57B | 40.960 | MLX safetensors | Apache 2.0 | Mayor precision media cerca del presupuesto de 8 BPW |

## Limitaciones y advertencias

- El autor clasifica el paquete como "evidencia de desarrollo, no un certificado de calidad": no hay mediciones publicadas de calidad de recuperacion, contexto largo ni velocidad.
- El repositorio sera reconstruido con una version mejorada de AXQuant y reemplazado como nueva revision; se recomienda fijar un commit concreto en despliegues reproducibles.
- No se ha establecido ejecucion nativa en AX Engine: los campos de `axquant_runtime.json` describen un contrato de compatibilidad, no evidencia observada.
- MLX-LM puede ignorar metadatos de runtime AXQuant y sidecars opcionales, por lo que la compatibilidad declarada cubre solo inferencia de texto/backbone.
- No incluye pesos PyTorch ni GGUF, lo que limita el despliegue a entornos Apple Silicon con MLX.
- Riesgo de alucinacion y sesgos: no documentados en la informacion proporcionada; al ser un modelo de embeddings, el riesgo se traslada a la calidad de las representaciones y a posibles sesgos heredados del modelo base.
- Idiomas soportados no especificados; la cobertura linguistica depende del modelo base Qwen3-Embedding-8B y no se detalla aqui.
- Licencia Apache 2.0 permite uso comercial, pero la ausencia de validacion de calidad hace recomendable evaluar el checkpoint en el dominio concreto antes de produccion.
- El limite practico de contexto depende de la memoria unificada del equipo, no solo de los 40.960 tokens configurados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B/tree/1d8ad4ca9b3dd8059ad90a75d4983776a23d44af
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog

# AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP8

## Resumen

AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP8 es un checkpoint de embeddings cuantizado en formato MLX, desarrollado por AutomatosX a partir del modelo base nvidia/Nemotron-3-Embed-1B-BF16 de NVIDIA. Se trata de una conversión de precisión mixta (AXQuant, clase de presupuesto MXFP8) pensada para ejecución en Apple Silicon, con un tamaño de pesos de 1,18 GB y un BPW medido de 8,2507. El modelo resuelve tareas de representación densa de texto: sentence-similarity y feature-extraction, es decir, generación de embeddings para búsqueda semántica, clustering y sistemas de recuperación.

La arquitectura subyacente es Ministral3Model (familia mistral3) en variante densa con la ruta de texto optimizada, y 1.140.918.272 parámetros lógicos. La ventana de contexto configurada es de 262.144 tokens, aunque el límite práctico depende de la memoria unificada del equipo. No incluye torre de visión, audio ni módulos MTP (multi-token prediction).

Es relevante ahora porque permite ejecutar un modelo de embeddings de 1,1B parámetros con contexto muy largo en portátiles y equipos de sobremesa con chip de Apple, sin GPU dedicada. Conviene tener en cuenta que el autor lo etiqueta explícitamente como evidencia de desarrollo, no como release certificado: no publica mediciones de calidad, de rendimiento en contexto largo ni de velocidad de kernels.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Ministral3Model (familia mistral3), transformer denso, ruta de texto |
| Parámetros totales | 1.140.918.272 (1,14B lógicos) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 262.144 tokens configurados; límite práctico según memoria unificada |
| Tipos de cuantización | Precisión mixta AXQuant: 99,99% de pesos en 8 bits, 0,01% en bf16; grupo de 32; métodos affine y bf16 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors MLX (no incluye pesos PyTorch ni GGUF) |
| BPW medido (modelo principal) | 8,2507 |
| BPW medido (total) | 8,2507 |
| Clase de presupuesto | MXFP8 (base AXQuant 16p0bpw, BPW planificado ajustado a almacenamiento 9,0004) |
| Tamaño de pesos | 1,18 GB safetensors; descarga completa aproximada 1,19 GB |
| Runtime principal | MLX-LM |
| MTP presente | False |
| Visión presente | False |
| Audio presente | False |
| Cuantizador | AXQuant 1.9.0 |
| Versiones registradas | MLX 0.32.1, MLX-LM 0.31.3, AX Engine 7.5.7 |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El checkpoint hereda la arquitectura del modelo base NVIDIA Nemotron-3-Embed-1B-BF16, identificada en la model card como Ministral3Model en variante densa, con la ruta de texto optimizada para extracción de características. No se trata de un modelo entrenado desde cero por AutomatosX, sino de una conversión cuantizada del BF16 original (revisión de origen c0c9fea93ea424587517f2c59e20db9f1d6bf615). La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO en el modelo base.

La innovación técnica del paquete es el esquema de cuantización AXQuant: precisión mixta con suelos de protección que mantienen embeddings, normas y otros tensores sensibles en mayor precisión, mientras el resto se almacena en 8 bits con grupos de 32. El resultado medido es 8,2507 BPW, ligeramente por debajo del presupuesto planificado de 9,0004 BPW. Un audit de formato de octubre de 2026 corrigió el modo del contenedor de cuantización de `affine` a `mxfp8` en los bloques de configuración, sin alterar los bytes de pesos ni las asignaciones de precisión por módulo. El autor advierte que el audit remoto no constituye una validación de carga en runtime ni una certificación de calidad.

## Capacidades

- Generación de embeddings de texto para similitud semántica y extracción de características (pipeline feature-extraction).
- Representación densa de secuencias largas gracias a la ventana configurada de 262.144 tokens, sujeta a la memoria unificada disponible.
- Soporte de búsqueda semántica y recuperación de información mediante comparación de vectores.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling / function calling: no disponible; el pipeline declarado es de embeddings, no de generación conversacional.
- Soporte de agentes y razonamiento multi-paso: no disponible para este checkpoint.
- Modo thinking, visión, audio y MTP: no presentes en el artefacto (MTP False, Vision False, Audio False).

## Casos de uso

- Búsqueda semántica en documentación técnica: indexar manuales y artículos generando embeddings con el modelo y almacenarlos en una base vectorial; la ventana de 262.144 tokens permite representar secciones extensas sin trocear en exceso.
- Motor de recuperación para RAG en local: desplegado sobre un Mac con MLX-LM, sirve como codificador de consultas y pasajes en un pipeline de generación aumentada, sin enviar datos a la nube.
- Deduplicación y clustering de corpus: agrupar documentos o tickets por similitud de embeddings para detectar duplicados o clasificar incidencias de soporte.
- Moderación y filtrado de contenido por similitud: comparar entradas nuevas contra un conjunto de referencia de casos conocidos usando distancias vectoriales.
- Recomendación de contenido: calcular embeddings de artículos o productos y recomendar por vecindad semántica en catálogos medianos.
- Evaluación de calidad de traducciones o paráfrasis: medir similitud entre original y variante mediante coseno de embeddings, útil en pipelines de control de calidad lingüística.
- Prototipado en investigación sobre Apple Silicon: validar hipótesis de recuperación de información en un portátil antes de escalar a infraestructura con GPU, gracias al reducido tamaño de 1,19 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que el paquete no publica evidencia medida de calidad, de contexto largo, de velocidad de kernels ni de velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmación de benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: al menos 1,19 GB de disco para la descarga; en ejecución, el peso en memoria ronda los 1,18 GB de pesos más overhead de activaciones y contexto, por lo que se recomienda un mínimo práctico de 4-8 GB de memoria unificada para contextos moderados.
- GPU recomendadas: no aplica GPU dedicada; el runtime es MLX sobre Apple Silicon (memoria unificada de los chips M-series).
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente; no está pensado para GPUs NVIDIA o AMD por el formato MLX.
- Opciones de despliegue: MLX-LM (runtime principal documentado). No se incluye manifiesto nativo validado para AX Engine, por lo que la ejecución en AX Engine no está establecida. No hay pesos GGUF, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP8 (este) | 1,14B | 262.144 | safetensors MLX, 8,25 BPW | apache-2.0 | Cuantización mixta AXQuant para Apple Silicon; evidencia de desarrollo |
| AX-Nemotron-3-Embed-1B-MLX-AXQ-8bit (hermano) | 1,14B | 262.144 | safetensors MLX | apache-2.0 | Mayor precisión media cerca del presupuesto de 8 BPW; consultar BPW exacto |
| AX-Nemotron-3-Embed-1B-MLX-AXQ-4bit (hermano) | 1,14B | 262.144 | safetensors MLX | apache-2.0 | Menor almacenamiento; los suelos de protección pueden elevar el BPW real |
| nvidia/Nemotron-3-Embed-1B-BF16 (base) | 1,14B | 262.144 | safetensors BF16 | apache-2.0 | Modelo original sin cuantizar; mayor huella de almacenamiento |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El autor clasifica el paquete como evidencia de desarrollo, no como certificado de calidad; no hay mediciones publicadas de calidad ni de contexto largo.
- El repositorio será reconstruido con una versión mejorada de AXQuant y reemplazado como nueva revisión; conviene fijar un commit concreto en despliegues reproducibles.
- La ejecución en AX Engine no está establecida: no se incluye model-manifest.json validado y los campos de AX Engine describen un contrato de compatibilidad, no evidencia observada.
- MLX-LM puede ignorar metadatos de runtime AXQuant y sidecars opcionales; la compatibilidad cubre inferencia de texto/backbone estándar.
- El modelo es de embeddings, no de generación conversacional; no debe esperarse tool calling ni razonamiento agéntico.
- Idiomas soportados no declarados: el comportamiento multilingüe no está verificado en esta ficha.
- Riesgo de sesgos y alucinación: no documentado en la información disponible; al tratarse de un modelo de representación, el riesgo se traslada a sesgos en los vectores de similitud.
- Licencia apache-2.0, que permite uso comercial, pero sujeta a las condiciones del modelo base de NVIDIA y a la ausencia de garantías de calidad del paquete cuantizado.
- El límite práctico de contexto depende de la memoria unificada del equipo, no solo del valor configurado de 262.144 tokens.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP8
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16/tree/c0c9fea93ea424587517f2c59e20db9f1d6bf615
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Índice completo del catálogo: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog

# AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP4

## Resumen

AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP4 es un checkpoint de embeddings cuantizado en formato MLX, desarrollado por AutomatosX a partir del modelo base nvidia/Nemotron-3-Embed-1B-BF16 de NVIDIA. Su proposito es ofrecer un modelo de representacion de frases (sentence-similarity y feature-extraction) ejecutable de forma nativa en Apple Silicon, con un peso aproximado de 0,77 GB y un regimen de precision mixta de 5,25 bits por peso (BPW) medidos. La arquitectura subyacente es Ministral3Model (transformer denso de la familia mistral3), con 1.140.918.272 parametros logicos y una ruta de texto optimizada.

El modelo resuelve el problema de desplegar embeddings de calidad en hardware de consumo Mac, donde las alternativas en BF16 o FP16 resultan pesadas y lentas. La cuantizacion AXQuant aplica suelos de proteccion a embeddings, normalizaciones y otros tensores sensibles, manteniendolos en 8 bits o BF16 mientras el grueso de la red se almacena en 4 bits. El resultado es un artefacto pequeno que conserva la semantica del modelo original para tareas de similitud y extraccion de caracteristicas.

Es relevante ahora porque el ecosistema MLX para Apple Silicon esta madurando y escasean los embeddings cuantizados con trazabilidad de conversion. No obstante, el propio autor advierte que el paquete es evidencia de desarrollo, no una release certificada: no publica mediciones de calidad, contexto largo ni velocidad de kernel.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ministral3Model (transformer denso, familia mistral3) |
| Parametros totales | 1.140.918.272 (1,14B logicos) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | AXQuant precision mixta: 4bit (76,47%), 8bit (23,53%), bf16 (0,01%); metodos affine, bf16, mxfp4; group sizes 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medidos | 5,2508 (modelo principal y total) |
| Tamano de pesos safetensors | 0,75 GB |
| Descarga completa aproximada | 0,77 GB |
| Runtime principal | MLX-LM (registrado con MLX 0.32.1 y MLX-LM 0.31.3) |
| Cuantizador | AXQuant 1.9.0 |
| MTP / vision / audio | False / False / False |
| Revision del modelo base | c0c9fea93ea424587517f2c59e20db9f1d6bf615 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de la familia mistral3 (Ministral3Model) orientado a embeddings, con 1,14B parametros. La ruta de texto ha sido el unico ambito de optimizacion; no se incluyen sidecars de vision, audio ni MTP. La conversion a MLX se realizo directamente desde los pesos BF16 del modelo NVIDIA, sin correcciones de contenedor de cuantizacion segun la auditoria de formato de 2026-10-06, que tampoco anadio tensores n-gram.

El esquema AXQuant no aplica una precision uniforme: los tensores protegidos (embeddings, normalizaciones y otros) se mantienen en 8 bits o BF16, mientras que el 76,47% de los parametros (872,42M) se almacena en 4 bits. El presupuesto de almacenamiento planificado era de 5,8241 BPW y el medido final de 5,2508 BPW. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni sobre si hubo RLHF, DPO u otras fases de alineamiento en el modelo original dentro de la informacion proporcionada.

## Capacidades

- Generacion de representaciones vectoriales para similitud semantica y feature-extraction (pipeline feature-extraction).
- Busqueda semantica y recuperacion densa (dense retrieval) sobre corpus documentales.
- Agrupamiento y deduplicacion de textos por similitud de embeddings.
- Clasificacion zero-shot mediante comparacion de embeddings con etiquetas descriptivas.
- Soporte de contexto largo configurado hasta 262.144 tokens, sujeto a la memoria unificada disponible en el equipo.
- Ejecucion nativa en Apple Silicon a traves de MLX-LM para inferencia de texto/backbone.
- No soporta tool calling, function calling, agentes multi-paso, vision, audio ni modo thinking segun la informacion disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en aplicaciones macOS: indexar documentos locales y recuperar fragmentos por similitud vectorial usando MLX-LM sobre Apple Silicon, aprovechando el reducido tamano de 0,77 GB para mantener el indice y el modelo en memoria unificada.
- RAG en el borde (edge RAG): generar embeddings de chunks de documentacion en un portatil Mac sin conexion a servicios externos, con contexto de hasta 262.144 tokens que permite procesar documentos largos en una sola pasada.
- Deduplicacion de datasets: calcular embeddings de registros y agrupar por distancia coseno para eliminar duplicados en pipelines de limpieza de datos, con un coste de almacenamiento bajo gracias a los 5,25 BPW.
- Clasificacion de tickets de soporte: comparar el embedding de cada incidencia con prototipos de categoria para enrutamiento automatico, desplegable en estaciones de trabajo Mac sin GPU dedicada.
- Moderacion de contenido asistida: medir similitud contra un conjunto de ejemplos etiquetados para priorizar revisiones humanas, usando el modelo como extractor de caracteristicas en un pipeline por lotes.
- Prototipado de sistemas de recomendacion: construir un indice vectorial de articulos o productos y calcular recomendaciones por vecindad semantica durante fases de desarrollo en equipos con hardware Apple.
- Evaluacion de similitud entre pares de frases: integrar el modelo en suites de test para medir consistencia semantica de traducciones o resumenes generados, siempre que se validen antes las metricas de calidad del checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria: al tratarse de MLX sobre Apple Silicon, el modelo reside en memoria unificada; el peso en safetensors es de 0,75 GB y la descarga completa de 0,77 GB, por lo que se necesita al menos ese margen mas el overhead del runtime y del contexto.
- GPU recomendadas: Apple Silicon (familias M1, M2, M3, M4 y posteriores) con memoria unificada suficiente; no esta pensado para GPU NVIDIA o AMD en este formato.
- Cabe en GPU de consumo: si, en cualquier Mac con memoria unificada de 8 GB o superior para contextos moderados; contextos cercanos a 262.144 tokens requieren mucha mas memoria y no estan cuantificados.
- Opciones de despliegue: MLX-LM como runtime principal; el autor no ha validado un manifest nativo de AX Engine, por lo que esa via no esta establecida. No hay pesos GGUF, por lo que llama.cpp u Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles; no se han publicado mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / precision | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP4 | 1,14B | 262.144 | MLX safetensors, 5,25 BPW | Apache 2.0 | Cuantizado para Apple Silicon; sin benchmarks publicados |
| nvidia/Nemotron-3-Embed-1B-BF16 (base) | 1,14B | 262.144 | BF16 | Apache 2.0 | Modelo original; mayor peso y precision completa |
| AX-Nemotron-3-Embed-1B-MLX-AXQ-4bit (hermano) | 1,14B | 262.144 | MLX safetensors, presupuesto 4bit | Apache 2.0 | Menor almacenamiento; BPW exacto a consultar |
| AX-Nemotron-3-Embed-1B-MLX-AXQ-8bit (hermano) | 1,14B | 262.144 | MLX safetensors, presupuesto 8bit | Apache 2.0 | Mayor precision media cercana a 8 BPW |

No se dispone de datos de rendimiento comparado con otros modelos de embeddings en la informacion proporcionada.

## Limitaciones y advertencias

- Paquete de desarrollo, no certificado: el autor lo describe como evidencia de desarrollo y anuncia una reconstruccion futura con el toolkit AXQuant mejorado; conviene fijar un commit concreto en produccion.
- Sin evidencia de calidad: no hay mediciones publicadas de calidad de embeddings, recuperacion ni similitud, por lo que no puede asumirse equivalencia con el modelo BF16 original.
- Contexto largo no validado: los 262.144 tokens son el maximo configurado; el limite practico depende de la memoria unificada y no se ha medido el comportamiento en esa longitud.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de embeddings, el riesgo se traslada a representaciones sesgadas que afecten a recuperacion o clasificacion.
- Idiomas: no se especifica la cobertura linguistica; no debe asumirse soporte multilingue sin validacion.
- Runtime: MLX-LM puede ignorar metadatos de AXQuant y sidecars opcionales; la ejecucion nativa en AX Engine no esta establecida por falta de manifest validado.
- Sin soporte de vision, audio ni MTP: no incluye sidecars y el campo MTP es False.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de garantias y de benchmarks obliga a evaluar el modelo en el dominio propio antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/nvidia/Nemotron-3-Embed-1B-BF16/tree/c0c9fea93ea424587517f2c59e20db9f1d6bf615
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Nemotron-3-Embed-1B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog

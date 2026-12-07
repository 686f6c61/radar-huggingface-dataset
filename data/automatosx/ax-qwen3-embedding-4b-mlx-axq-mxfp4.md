# AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP4

## Resumen

AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP4 es un checkpoint de embeddings en formato MLX para Apple Silicon, publicado por AutomatosX como cuantizacion mixta del modelo base Qwen/Qwen3-Embedding-4B. El modelo conserva los 4.021.774.336 parametros logicos del original, pero los pesos se almacenan a una media medida de 4,6610 bits por peso (BPW), lo que reduce el peso en safetensors a 2,34 GB frente a los aproximadamente 8 GB del original en BF16. La arquitectura subyacente es un transformer denso de Qwen3 (Qwen3ForCausalLM adaptado a tareas de embedding) con una ventana de contexto configurada de 40.960 tokens.

El interes practico del paquete esta en que permite ejecutar un modelo de embeddings de 4B en Macs con memoria unificada moderada, usando MLX-LM como runtime principal. La cuantizacion no es uniforme: el 90,34% de los parametros (3,63B) se almacenan a 4 bits, el 9,65% (388,26M) a 8 bits y una fraccion residual (196.096 parametros) permanece en BF16, aplicando pisos de proteccion de AXQuant sobre embeddings, normas y tensores sensibles.

Conviene subrayar que el propio autor etiqueta el paquete como evidencia de desarrollo y no como release certificado: no publica mediciones de calidad, de contexto largo ni de velocidad de kernel, y anuncia una reconstruccion futura con una version mejorada del toolkit. Ademas, no incluye manifiesto nativo validado para AX Engine, por lo que la ejecucion queda limitada a la ruta MLX-LM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (Qwen3ForCausalLM, ruta de texto optimizada) |
| Parametros totales | 4.021.774.336 (4,02B logicos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 40.960 tokens configurados; limite practico sujeto a memoria unificada |
| Tipos de cuantizacion | Mixta AXQuant: 4bit (90,34% de parametros), 8bit (9,65%), bf16 (0,00%); metodos affine, bf16 y mxfp4; tamanos de grupo 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 4,6610 |
| BPW medido (total) | 4,6610 |
| BPW planificado ajustado a almacenamiento | 5,3384 |
| Tamano de pesos safetensors | 2,34 GB |
| Descarga completa aproximada | 2,36 GB |
| Cuantizador | AXQuant 1.9.0 |
| Clase de presupuesto en Hub | MXFP4 |
| Clase de precision base AXQuant | 8bit |
| Runtime principal | MLX-LM (registrado MLX 0.32.1, MLX-LM 0.31.3) |
| MTP | no incluido |
| Vision | no incluida |
| Audio | no incluido |
| AX Engine nativo | no establecido (sin model-manifest.json validado; version registrada 7.5.7) |
| Ambito de optimizacion | text-path |
| Nivel de soporte | convertible |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-4B es un transformer denso de la familia Qwen3 orientado a generacion de representaciones vectoriales (feature-extraction y similitud semantica). Este paquete no reentrena ni modifica la arquitectura: parte de la revision `5cf2132abc99cad020ac570b19d031efec650f2b` del modelo original en BF16 y aplica una conversion de cuantizacion con AXQuant 1.9.0. La ruta de texto es la unica optimizada; no se incluyen sidecars de vision ni de MTP, y el autor confirma ausencia de tensores n-gram en esta familia.

La innovacion tecnica del paquete es el esquema de cuantizacion mixta con pisos de proteccion: los tensores considerados sensibles (embeddings, normas y otros) se mantienen en 8 bits o BF16, mientras que el grueso de la matriz de pesos se comprime a 4 bits con metodos affine y mxfp4 y tamanos de grupo de 32 y 64. El resultado es un BPW medido de 4,6610, por debajo del planificado de 5,3384, lo que indica que la seleccion de precisiones fue mas agresiva de lo previsto en el diseno. No se documentan datos de entrenamiento adicionales, proceso de RLHF/DPO ni tecnicas de decodificacion especulativa; el autor no publica evidencia de calidad ni de exactitud de contexto largo.

## Capacidades

- Generacion de embeddings de texto y extraccion de caracteristicas (pipeline feature-extraction).
- Similitud semantica entre frases y documentos (sentence-similarity).
- Recuperacion densa y busqueda semantica sobre corpus de documentos.
- Clasificacion y agrupamiento por representaciones vectoriales.
- Inferencia de texto estandar mediante MLX-LM (comando `mlx_lm.generate`).
- Soporte de contexto hasta 40.960 tokens configurados, sujeto a memoria unificada disponible.
- No incluye tool calling ni function calling documentado.
- No incluye modo thinking ni etiquetas think.
- No incluye capacidades de vision, audio ni MTP.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos con embeddings de 4B y recuperar fragmentos por similitud coseno; el contexto de 40.960 tokens permite embeber secciones largas sin truncar.
- RAG sobre bases de conocimiento internas: generar representaciones de chunks y consultas en un pipeline de recuperacion aumentada, ejecutando el modelo en local sobre un Mac con memoria unificada.
- Deduplicacion y clustering de tickets de soporte: agrupar incidencias por similitud de embeddings para detectar patrones recurrentes y reducir carga manual.
- Moderacion y filtrado de contenido: comparar embeddings de textos entrantes contra un conjunto de referencia de contenido no deseado y aplicar umbrales de similitud.
- Recomendacion de articulos o productos: calcular similitud entre el perfil vectorial del usuario y el catalogo, con inferencia por lotes en Apple Silicon.
- Evaluacion de calidad de traducciones o parafrasis: medir la cercania semantica entre original y version generada mediante distancia entre embeddings.
- Prototipado rapido en portatiles Mac: validar pipelines de embeddings sin GPU dedicada, gracias a los 2,36 GB de descarga y al soporte de MLX-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria unificada estimada: al menos 3-4 GB libres para cargar los 2,36 GB de pesos mas overhead de MLX y cache de contexto; con contexto de 40.960 tokens la demanda de memoria aumenta de forma significativa.
- GPU recomendadas: Apple Silicon con memoria unificada; el paquete esta disenado para MLX y no para CUDA.
- Cabe en consumer GPU: si, en Macs con chip de la familia M (M1 en adelante) con 8 GB o mas de memoria unificada para contextos cortos; se recomienda 16 GB o mas para contexto largo.
- Opciones de despliegue: MLX-LM como runtime principal; AX Engine nativo no establecido por falta de manifiesto validado; no hay pesos GGUF, por lo que llama.cpp y Ollama no son aplicables directamente; tampoco se proporcionan pesos PyTorch para vLLM o TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP4 | 4,02B | 40.960 | Mixta 4/8 bit, 4,6610 BPW | Apache 2.0 | MLX Safetensors | Paquete de desarrollo, sin benchmarks publicados |
| Qwen/Qwen3-Embedding-4B (base) | 4,02B | 40.960 (segun modelo base) | BF16 | Apache 2.0 | Safetensors | Referencia de calidad; mayor peso (~8 GB) |
| AX-Qwen3-Embedding-4B-MLX-AXQ-4bit (hermano) | 4,02B | 40.960 | Presupuesto 4bit AXQ | Apache 2.0 | MLX Safetensors | Menor almacenamiento; consultar BPW exacto |
| AX-Qwen3-Embedding-4B-MLX-AXQ-8bit (hermano) | 4,02B | 40.960 | Presupuesto 8bit AXQ | Apache 2.0 | MLX Safetensors | Mayor precision media, cerca de 8 BPW |

## Limitaciones y advertencias

- Paquete etiquetado como evidencia de desarrollo, no como release certificado; el autor anuncia una reconstruccion futura que reemplazara los archivos actuales como nueva revision.
- Sin mediciones publicadas de calidad, contexto largo, velocidad de kernel ni exactitud MTP; no debe asumirse paridad con el modelo base en BF16.
- Sin manifiesto nativo validado para AX Engine: la ejecucion nativa no esta establecida y las afirmaciones de compatibilidad en `axquant_runtime.json` son contractuales, no observadas.
- MLX-LM puede ignorar metadatos de AXQuant y sidecars opcionales; la ruta de inferencia documentada no garantiza aceleracion MTP ni calidad vision-lenguaje (aunque este paquete no incluye vision).
- Solo pesos MLX: no hay GGUF ni PyTorch, lo que limita el despliegue a entornos Apple Silicon con MLX-LM.
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible; al ser un modelo de embeddings, el riesgo se traslada a representaciones sesgadas y recuperacion sesgada.
- Idiomas soportados no disponibles en la ficha; verificar en el modelo base antes de usos multilingues en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene fijar un commit concreto del Hub para reproducibilidad, dado que el autor advierte de reconstrucciones.
- El limite practico de contexto depende de la memoria unificada del equipo; 40.960 tokens es el maximo configurado, no una garantia operativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Revision del modelo base citada: https://huggingface.co/Qwen/Qwen3-Embedding-4B/tree/5cf2132abc99cad020ac570b19d031efec650f2b
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-4B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog

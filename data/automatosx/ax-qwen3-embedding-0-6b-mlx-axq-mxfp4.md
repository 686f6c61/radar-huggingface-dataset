# AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP4

## Resumen

AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP4 es un checkpoint de embeddings cuantizado en precision mixta para Apple Silicon, publicado por AutomatosX sobre el modelo base Qwen/Qwen3-Embedding-0.6B. El autor lo distribuye como parte de su familia AXQuant (AXQ), un conjunto de empaquetados que aplican presupuestos de almacenamiento por clase (4bit, 6bit, 8bit, MXFP4) en lugar de una precision uniforme por tensor. Este pack concreto se etiqueta como MXFP4 y mide 5,3599 bits por peso (BPW) en el modelo principal, con 595,78 millones de parametros logicos y 0,40 GB de safetensors.

El modelo resuelve el problema de ejecutar un encoder de frases de la familia Qwen3 en hardware Apple con un consumo de memoria reducido, manteniendo tensores protegidos (embeddings, normalizaciones) en mayor precision. La arquitectura de origen es Qwen3ForCausalLM densa, optimizada para la ruta de texto, con una longitud de contexto configurada de 32.768 tokens. No incluye sidecars de vision, audio ni MTP.

Es relevante ahora porque el ecosistema MLX carece de checkpoints de embeddings cuantizados con trazabilidad de conversion y auditoria de formato. Sin embargo, el propio autor advierte que se trata de evidencia de desarrollo y no de un release certificado: no publica mediciones de calidad, velocidad de kernel ni rendimiento en contexto largo, y el paquete sera reconstruido con una version mejorada del toolkit. La ficha debe leerse con esa cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3ForCausalLM), ruta de texto optimizada |
| Parametros totales | 595.776.512 (595,78 M logicos) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens configurados; limite practico segun memoria unificada |
| Tipos de cuantizacion | Precision mixta AXQuant: 4bit (440,40 M params, 73,92%), 8bit (155,31 M params, 26,07%), bf16 (65.536 params, 0,01%); metodos affine, bf16 y mxfp4; group sizes 32 y 64 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX Safetensors (no incluye PyTorch ni GGUF) |
| BPW medido (modelo principal) | 5,3599 |
| BPW medido (total) | 5,3599 |
| Tamano de safetensors | 0,40 GB |
| Descarga completa aproximada | 0,42 GB |
| Cuantizador | AXQuant 1.9.0 |
| Runtime primario | MLX-LM (registrado MLX 0.32.1, MLX-LM 0.31.3) |
| MTP / vision / audio | No / No / No |
| Revision del modelo base | 97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3 |

## Arquitectura y entrenamiento

El checkpoint deriva del modelo base Qwen3-Embedding-0.6B, un transformer denso de la familia Qwen3 orientado a extraccion de caracteristicas y similitud de frases. AutomatosX no entrena el modelo: convierte directamente los pesos BF16 de origen a un formato MLX con cuantizacion mixta. La ruta de texto es el unico ambito optimizado; no se han generado sidecars de vision ni de MTP, y el autor confirma que esta familia no contiene tensores n-gram.

La innovacion tecnica esta en el esquema AXQuant: no aplica una precision uniforme, sino que asigna 4bit a la mayoria de pesos (73,92%) y eleva a 8bit o bf16 los tensores protegidos (embeddings, normalizaciones) para preservar la calidad del embedding. El resultado medido es 5,3599 BPW, ligeramente por debajo del presupuesto planificado de 5,9136 BPW. No hay datos publicados sobre volumen de tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO, ya que corresponden al modelo base y no se detallan en esta model card.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (pipeline feature-extraction).
- Extraccion de caracteristicas a nivel de frase y de pasaje, heredada del modelo base Qwen3-Embedding.
- Soporte de contexto largo de hasta 32.768 tokens, condicionado a la memoria unificada disponible.
- Inferencia en Apple Silicon mediante MLX-LM para la ruta de texto y backbone.
- Compatibilidad con el ecosistema Hugging Face Hub para descarga y versionado por commit.
- No soporta tool calling, function calling ni razonamiento multi-paso de agentes: es un modelo de embeddings, no un modelo conversacional.
- No dispone de modo thinking, vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos y consultar por similitud vectorial con un modelo de 0,42 GB que cabe holgadamente en memoria unificada, sin depender de la nube.
- RAG en aplicaciones de escritorio: generar embeddings de fragmentos de documentacion para alimentar un recuperador en pipelines de generacion aumentada, aprovechando el contexto de 32.768 tokens para pasajes largos.
- Clasificacion y deduplicacion de textos: calcular similitudes entre pares de frases para agrupar tickets, correos o articulos duplicados en herramientas internas.
- Prototipado rapido en Apple Silicon: validar arquitecturas de recuperacion con MLX-LM antes de migrar a un despliegue en servidor con el modelo base sin cuantizar.
- Filtrado de candidatos en motores de recomendacion: usar los embeddings como caracteristica de entrada en un ranking de dos etapas sobre catalogos de tamano medio.
- Evaluacion comparativa de cuantizaciones: servir como referencia de 5,36 BPW frente a los hermanos 4bit y 8bit para medir el impacto de la precision en la calidad de recuperacion, siempre que se realicen las mediciones por cuenta propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que el paquete no publica evidencia medida de calidad, contexto largo, velocidad de kernel ni velocidad MTP, y que la etiqueta AXQ no debe interpretarse como una afirmacion de benchmark.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 0,42 GB de descarga completa y 0,40 GB de safetensors; el peso en memoria durante la inferencia es del orden de 0,6 a 1 GB incluyendo buffers, aunque no se han publicado mediciones.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4 y posteriores) con memoria unificada; el formato MLX no esta pensado para GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon; no aplica a GPU discretas convencionales por el formato MLX.
- Opciones de despliegue: MLX-LM como runtime primario; AX Engine no esta establecido porque no se incluye un model-manifest.json validado. No hay pesos GGUF, por lo que llama.cpp y Ollama no son aplicables directamente.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad de kernel.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP4 | 595,78 M | 32.768 | MLX Safetensors, 5,36 BPW | Apache 2.0 | Precision mixta, evidencia de desarrollo |
| AX-Qwen3-Embedding-0.6B-MLX-AXQ-4bit | no disponible | no disponible | MLX Safetensors | Apache 2.0 | Hermano de menor presupuesto; consultar BPW exacto |
| AX-Qwen3-Embedding-0.6B-MLX-AXQ-8bit | no disponible | no disponible | MLX Safetensors | Apache 2.0 | Hermano de mayor precision, cercano a 8 BPW |
| Qwen/Qwen3-Embedding-0.6B (base) | 595,78 M | 32.768 | Safetensors BF16 | Apache 2.0 | Referencia sin cuantizar; mayor huella de memoria |

## Limitaciones y advertencias

- Paquete marcado como evidencia de desarrollo, no como release certificado: el autor anuncia una reconstruccion con un toolkit AXQuant mejorado y sustituira los archivos en una nueva revision.
- Sin mediciones publicadas de calidad, contexto largo, velocidad ni exactitud MTP; no debe asumirse que la cuantizacion preserva el rendimiento del modelo base.
- Sesgos conocidos: no disponibles en la informacion proporcionada; al heredar el modelo base, puede reproducir sesgos de su dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado para este checkpoint; el modelo base es un encoder de embeddings, no un generador, por lo que el riesgo se traslada a los sistemas que consuman sus vectores.
- Limitaciones de contexto e idioma: el contexto maximo es de 32.768 tokens y el limite practico depende de la memoria unificada; no se detallan idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-Embedding-0.6B y citar la autoria correspondiente.
- AX Engine no esta validado para este paquete; MLX-LM puede ignorar metadatos de AXQuant y sidecars opcionales, de modo que el comando de ejemplo no establece aceleracion ni calidad.
- Para despliegues reproducibles, fijar un commit del Hub en lugar de depender de la rama main, dado el aviso de reconstruccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-MXFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Hermano 4bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-4bit
- Hermano 8bit: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-MLX-AXQ-8bit
- Colecciones de AutomatosX: https://huggingface.co/AutomatosX/collections
- Indice completo del catalogo MLX: https://huggingface.co/collections/AutomatosX/automatosx-mlx-model-catalog

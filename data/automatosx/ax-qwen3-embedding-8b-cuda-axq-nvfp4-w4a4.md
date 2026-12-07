# AutomatosX/AX-Qwen3-Embedding-8B-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Qwen3-Embedding-8B-CUDA-AXQ-NVFP4-W4A4 es una version cuantizada del modelo de embeddings Qwen/Qwen3-Embedding-8B, publicada por AutomatosX dentro de su linea de trabajo AXQuant. El modelo original, desarrollado por Alibaba Qwen, es un transformer de 7.567 millones de parametros (8B nominales) especializado en generar representaciones vectoriales de texto para tareas de recuperacion (retrieval) y similitud semantica, con una dimension de embedding de 4096. Esta version concreta aplica cuantizacion NVFP4 en formato W4A4 (pesos y activaciones a 4 bits) sobre las matrices MLP, manteniendo en BF16 las proyecciones de atencion y los dos primeros y ultimos bloques MLP.

La relevancia de esta publicacion es fundamentalmente tecnica: demuestra la viabilidad de ejecutar un modelo de embeddings de 8B con pesos FP4 nativos (E2M1) y escalas por grupo de 16 elementos en formato E4M3FN, con escalas globales FP32, sobre hardware Blackwell (RTX 5090 y Jetson Thor) mediante kernels CutlassNvFp4LinearKernel integrados en vLLM 0.25.1. No se trata de un modelo nuevo ni de una mejora de calidad, sino de un checkpoint de evidencia de desarrollo para validar el pipeline de conversion y el runtime de AXQuant.

El autor advierte explicitamente de que el paquete es un "development preview" y sera reconstruido con una version mejorada del toolkit AXQuant, por lo que los ficheros actuales deben fijarse por commit si se depende de ellos. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3), 36 capas de atencion, sin tablas MoE |
| Parametros totales | 7.567.295.488 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el smoke test usa maximo 512 tokens) |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1 con escalas E4M3FN por grupo de 16 y escalas globales FP32); 96 matrices cuantizadas, 302 tensores protegidos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), biblioteca vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen3-Embedding-8B es un transformer decoder de 36 capas con dimension de embedding de 4096, disenado para producir embeddings de texto mediante pooling del ultimo token, con instruccion de query guardada y normalizacion L2. Esta version cuantizada conserva esa arquitectura y solo modifica el almacenamiento numerico de un subconjunto de matrices: las 96 matrices MLP intermedias pasan a NVFP4 W4A4, mientras que todas las proyecciones de atencion y los dos primeros y ultimos bloques MLP permanecen en BF16 original. El resultado son 8.188.897.592 bytes de pesos, con un repositorio de 8,2 GB.

La conversion se realizo desde el fuente BF16 original (revision inmutable `1d8ad4ca9b3dd8059ad90a75d4983776a23d44af`) sin AWQ, usando el encoder de referencia RTN en NumPy de AXQuant, verificado de forma independiente contra los tensores BF16 preservados. Los payloads de calibracion, pooling y salida estan ligados por checksums. El autor indica que la sensibilidad de pesos queda explicitamente sin medir y que el manifiesto del conversor mantiene `runtime_verified=false` y `quality_certified=false`. No hay datos de entrenamiento adicional, RLHF ni DPO en la informacion proporcionada, ya que se trata de una conversion, no de un reentrenamiento.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion (pipeline `sentence-similarity`).
- Produccion de vectores de dimension completa 4096, con pooling de ultimo token y normalizacion L2.
- Soporte de instruccion de query guardada para tareas de retrieval asimetrico (query frente a documento).
- Uso de tokenizacion con exactamente un token `<|endoftext|>` (151643); no se anade `<|im_end|>` (151645).
- Inferencia nativa en FP4 mediante 64 modulos CutlassNvFp4LinearKernel en vLLM; se rechazan Marlin y la emulacion.
- No es un modelo generativo: no hay soporte de tool calling, agentes, razonamiento multi-paso ni modo thinking.
- No hay capacidades de vision ni audio.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Construccion de indices vectoriales de recuperacion: el modelo genera embeddings de documentos para bases vectoriales (FAISS, Qdrant, Milvus) con vectores de 4096 dimensiones; la cuantizacion FP4 reduce el coste de memoria de pesos y acelera la codificacion en GPUs Blackwell.
- Busqueda semantica en produccion sobre RTX 5090: el checkpoint esta probado en esa GPU con `--memory-fraction .45`, lo que permite desplegar un encoder de 8B en una GPU de consumo de gama alta.
- Despliegue en dispositivos edge con Jetson Thor: la receta probada usa `--memory-fraction .12`, adecuada para entornos con memoria unificada limitada.
- RAG (retrieval-augmented generation): como primer etapa de recuperacion, codificando queries con la instruccion guardada y documentos con el mismo checkpoint para mantener coherencia entre vectores.
- Deduplicacion y clustering semantico de corpus: la similitud coseno entre embeddings permite agrupar documentos o detectar near-duplicates en pipelines de limpieza de datos.
- Evaluacion de pipelines de cuantizacion: sirve como caso de referencia para validar que la conversion NVFP4 W4A4 preserva la geometria de embeddings (coseno medio 0.986 frente a BF16 en el corpus de desarrollo).
- Clasificacion zero-shot por similitud: comparar embeddings de textos contra embeddings de etiquetas para categorizacion sin entrenamiento adicional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MTEB, RTEB) en la informacion disponible. El autor proporciona unicamente una comprobacion de desarrollo sobre ocho vectores de cuatro pares query/documento de un corpus disjunto de calibracion:

| GPU | Coseno medio vs BF16 | Coseno minimo | Top-1 emparejado |
|---|---|---|---|
| RTX 5090 | 0.986226 | 0.982638 | 4/4 |
| Jetson Thor | 0.986426 | 0.983609 | 4/4 |

El propio autor advierte de que esta prueba no constituye una certificacion de calidad de retrieval, contexto largo, slicing Matryoshka, concurrencia ni velocidad, y que los umbrales del smoke test (coseno medio >= 0.95, minimo >= 0.90) son deliberadamente laxos sobre un corpus minimo.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 8,2 GB en pesos; con overhead de runtime y cache KV para secuencias de hasta 512 tokens, el autor sugiere `--memory-fraction .45` en RTX 5090 (aproximadamente 14-15 GB de los 32 GB disponibles) y `--memory-fraction .12` en Jetson Thor.
- GPU recomendadas: RTX 5090 (probada) y Jetson Thor (probada); se requiere hardware con soporte de FP4 nativo (arquitectura Blackwell) para los kernels CutlassNvFp4LinearKernel.
- Cabe en GPU de consumo: si, en RTX 5090; no hay evidencia de funcionamiento en GPUs consumer anteriores sin soporte FP4 nativo.
- Opciones de despliegue: vLLM 0.25.1 con Torch 2.11.0+cu130 y CUDA 13.0; se rechazan explicitamente Marlin y la emulacion FP4.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad y senala que las advertencias de eager/JIT y autotune no establecen rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-8B-CUDA-AXQ-NVFP4-W4A4 | 7.567 M | no disponible | NVFP4 W4A4 | Apache 2.0 | Hugging Face (preview) |
| Qwen/Qwen3-Embedding-8B (base) | 7.567 M | no disponible | BF16 original | Apache 2.0 | Hugging Face |
| Otros modelos de embeddings de 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa relevante es contra el modelo base BF16, del que este checkpoint es una conversion: misma arquitectura, mismos parametros y misma licencia, con la diferencia de que los vectores FP4 y BF16 no son intercambiables y requieren reconstruir los indices. No se dispone de informacion sobre alternativas cuantizadas equivalentes en la documentacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo: el autor lo describe como "development evidence, not a quality certificate"; el manifiesto mantiene `runtime_verified=false` y `quality_certified=false`.
- Rebuild anunciado: el paquete sera reconstruido con una version mejorada de AXQuant y reemplazado como nueva revision; fijar un commit concreto si se depende de los ficheros actuales.
- Vectores no intercambiables: los embeddings FP4 y BF16 no son compatibles; es obligatorio reconstruir los indices de recuperacion con este checkpoint exacto.
- Coherencia de pipeline: prompts, tokenizacion, pooling y normalizacion deben coincidir entre la codificacion de queries y la de documentos indexados.
- Sensibilidad de pesos sin medir: el autor no ha evaluado el impacto de la cuantizacion por matriz sobre la calidad de retrieval.
- Validacion limitada: la unica evidencia de calidad son ocho vectores de cuatro pares query/documento; no hay MTEB, RTEB, contexto largo, concurrencia ni pruebas de velocidad.
- Dependencia de hardware: requiere FP4 nativo (Blackwell); no funciona con Marlin ni emulacion.
- Riesgo de alucinacion: no aplica en sentido generativo, pero la recuperacion puede devolver documentos irrelevantes si la cuantizacion degrada la geometria del espacio de embeddings en dominios no evaluados.
- Sesgos: no documentados en la informacion proporcionada; hereda los del modelo base Qwen3-Embedding-8B.
- Licencia: Apache 2.0 permite uso comercial, pero el autor retiene avisos y provenance; verificar los terminos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-8B-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Revision inmutable del fuente: https://huggingface.co/Qwen/Qwen3-Embedding-8B/tree/1d8ad4ca9b3dd8059ad90a75d4983776a23d44af
- Evidencia de auditoria de runtime: `runtime_audit.json` en el repositorio del modelo
- Plan y manifiesto de conversion: `axquant_cuda_plan.json`, `axquant_cuda_manifest.json`
- Calibracion y provenance: `activation_calibration.json`, `provenance.json`, `SHA256SUMS.txt`
- Script de comprobacion: `examples/embedding_smoke.py` en el repositorio del modelo

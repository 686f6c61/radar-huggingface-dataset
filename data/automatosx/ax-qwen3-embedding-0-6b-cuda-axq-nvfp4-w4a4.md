# AutomatosX/AX-Qwen3-Embedding-0.6B-CUDA-AXQ-NVFP4-W4A4

## Resumen

AX-Qwen3-Embedding-0.6B-CUDA-AXQ-NVFP4-W4A4 es una cuantizacion experimental del modelo de embeddings Qwen/Qwen3-Embedding-0.6B, publicada por AutomatosX bajo el pipeline AXQuant. El checkpoint convierte las matrices MLP intermedias a precision NVFP4 (W4A4) con escalas por bloque de 16 elementos en E4M3FN y escalas globales FP32, manteniendo en BF16 todas las proyecciones de atencion y los dos primeros y dos ultimos bloques MLP. El objetivo es reducir el peso del modelo a unos 866 MB de pesos efectivos y habilitar inferencia nativa FP4 en GPUs Blackwell.

El modelo base es un encoder de retrieval de Qwen con 595.776.512 parametros, dimension de embedding de 1024 y pooling de ultimo token con normalizacion L2. Esta pensado para busqueda semantica, RAG y similitud de frases, no para generacion de texto. La publicacion se etiqueta explicitamente como "development preview": el propio autor advierte que el pack se reconstruira con una version mejorada del toolkit y que no constituye una certificacion de calidad.

La relevancia actual es doble: por un lado demuestra la viabilidad de NVFP4 nativo en vLLM 0.25.1 para cargas de embeddings; por otro, sirve como evidencia tecnica de un pipeline de cuantizacion (AXQuant) que aun no esta validado con benchmarks independientes. No hay resultados MTEB/RTEB publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Qwen3), 28 capas de atencion, sin tablas MoE |
| Parametros totales | 595.776.512 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (probado con secuencias de hasta 512 tokens) |
| Tipos de cuantizacion | NVFP4 W4A4 (E2M1 con escalas por bloque de 16 en E4M3FN y escala global FP32); atencion y MLP 1-2 y 27-28 en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors con compressed-tensors, libreria vllm |
| Dimension de embedding | 1024 |
| Matrices cuantizadas | 72 |
| Tensores protegidos | 238 |
| Bytes de pesos de salida | 866.026.328 |
| Tamano del repo | 0.9 GB |

## Arquitectura y entrenamiento

El checkpoint no entrena desde cero: parte de la revision inmutable `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3` de Qwen/Qwen3-Embedding-0.6B y aplica cuantizacion post-entrenamiento con el encoder RTN de referencia en NumPy de AXQuant, verificado contra los tensores BF16 originales. La estrategia es mixta: se preservan en BF16 las 28 capas de atencion y los bloques MLP primero, segundo, penultimo y ultimo; las 72 matrices MLP restantes pasan a NVFP4 con cuantizacion de pesos y activaciones (W4A4). No se usa AWQ.

La ejecucion nativa se valido en vLLM 0.25.1 con Torch 2.11.0+cu130 y CUDA 13.0 sobre RTX 5090 y Jetson Thor, con 48 modulos CutlassNvFp4LinearKernel y rechazo explicito de Marlin y emulacion. El guardado incluye instruccion de query, pooling de ultimo token, un unico token de fin de texto (151643) y normalizacion L2; no se anade el token de chat 151645. El manifest del conversor queda con `runtime_verified=false` y `quality_certified=false`.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y retrieval (pipeline sentence-similarity).
- Pooling de ultimo token con normalizacion L2, apto para indexacion y consulta en bases vectoriales.
- Instruccion de query guardada en el checkpoint, lo que facilita el uso asimetrico query/documento.
- Inferencia nativa FP4 en GPUs Blackwell mediante kernels Cutlass NVFP4 de vLLM.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder puro.
- Sin capacidades multimodales ni de audio.
- Capacidades multilingues: no documentadas en la informacion disponible.

## Casos de uso

- Busqueda semantica en produccion: indexar documentos con este checkpoint y consultar con la instruccion de query incluida, obteniendo vectores de 1024 dimensiones normalizados listos para similitud coseno.
- RAG sobre corpus propios: recuperar pasajes relevantes antes de pasarlos a un LLM generativo, con la ventaja de que el encoder ocupa menos de 1 GB de pesos.
- Deduplicacion y clustering de documentos: agrupar textos por cercania en el espacio de embeddings para limpieza de datasets o catalogos.
- Clasificacion zero-shot por prototipos: comparar embeddings de textos con embeddings de etiquetas descriptivas para enrutamiento de tickets o moderacion.
- Despliegue en edge con Jetson Thor: el autor valido ejecucion nativa en esta plataforma con `--memory-fraction .035`, lo que permite retrieval local en dispositivos embebidos.
- Servicio de embeddings de alta concurrencia en RTX 5090: al reducir el peso a formato FP4, se libera VRAM para lotes mayores, aunque el throughput no esta certificado.
- Filtrado previo en pipelines de recomendacion: calcular similitud entre descripciones de items y perfiles de usuario en tiempo casi real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MTEB, RTEB) en la informacion disponible. El autor solo reporta una comprobacion de desarrollo con ocho vectores de cuatro pares query/documento:

| GPU | Coseno medio vs BF16 | Coseno minimo | Top-1 emparejado |
|---|---|---|---|
| RTX 5090 | 0.969200 | 0.946783 | 4/4 |
| Jetson Thor | 0.968076 | 0.952783 | 4/4 |

Estos datos provienen de un corpus de desarrollo disjunto de la calibracion y no constituyen una certificacion de calidad, velocidad ni concurrencia.

## Requisitos de hardware

- VRAM estimada: menos de 1 GB para pesos en FP4; el autor sugiere `--memory-fraction .30` en RTX 5090 y `.035` en Jetson Thor, lo que implica margen para cache KV y lotes.
- GPUs recomendadas: RTX 5090 y Jetson Thor son las unicas validadas; se requiere soporte nativo NVFP4 (arquitectura Blackwell).
- No se garantiza funcionamiento en GPUs consumer anteriores (Ampere, Ada) porque el checkpoint rechaza Marlin y emulacion.
- Despliegue: vLLM 0.25.1 o superior con Torch 2.11.0+cu130 y CUDA 13.0; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor advierte que las advertencias de eager/JIT y autotune no establecen rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AX-Qwen3-Embedding-0.6B-CUDA-AXQ-NVFP4-W4A4 | 595,8 M | no disponible | NVFP4 W4A4 mixta | Apache 2.0 | Hugging Face, preview |
| Qwen/Qwen3-Embedding-0.6B (BF16) | 595,8 M | no disponible | BF16 | Apache 2.0 | Hugging Face, estable |
| Otros encoders de retrieval de ~0,6 B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa relevante es contra el modelo base BF16: misma arquitectura y dimension, pero el checkpoint cuantizado no es intercambiable a nivel de vectores, por lo que exige reconstruir los indices.

## Limitaciones y advertencias

- Checkpoint marcado como development preview: el autor anuncia una reconstruccion con el toolkit mejorado y recomienda fijar un commit si se depende de los archivos actuales.
- Los vectores BF16 y FP4 no son intercambiables; hay que reconstruir los indices de retrieval con este checkpoint exacto.
- El manifest declara `runtime_verified=false` y `quality_certified=false`; la sensibilidad de pesos a la cuantizacion no se ha medido.
- La validacion se limita a 8 vectores de 4 pares, secuencias de hasta 512 tokens, modo eager y una sola secuencia; no hay datos de long-context, Matryoshka, concurrencia ni velocidad.
- Riesgo de degradacion en dominios alejados de la calibracion; evaluar con documentos propios antes de desplegar.
- Sesgos y alucinaciones: al ser un encoder no genera texto, pero puede heredar sesgos del corpus de entrenamiento de Qwen3-Embedding; no documentados en la informacion disponible.
- Requiere hardware Blackwell y vLLM 0.25.1; no hay soporte documentado para otros runtimes.
- Licencia Apache 2.0 permite uso comercial, pero el estado de preview desaconseja produccion sin validacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/AutomatosX/AX-Qwen3-Embedding-0.6B-CUDA-AXQ-NVFP4-W4A4
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Revision del modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B/tree/97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3
- Documentacion de vLLM: https://docs.vllm.ai
- Repositorio de compressed-tensors: https://github.com/neuralmagic/compressed-tensors

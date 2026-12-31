# jacky2060/colqwen3.5-4.5B-v3-ONNX

## Resumen

ColQwen3.5-4.5B-v3-ONNX es una conversion cuantizada a ONNX Runtime del modelo de recuperacion visual de documentos `athrael-soju/colqwen3.5-4.5B-v3`, construido sobre `Qwen/Qwen3.5-4B`. Implementa el esquema de late interaction de ColBERT/ColPali: el modelo genera embeddings multi-vector por token (320 dimensiones, normalizados en L2) tanto para imagenes de documentos como para consultas textuales, y la relevancia se calcula con MaxSim. El pipeline declarado es `visual-document-retrieval`, con soporte para cinco idiomas (ingles, frances, aleman, espanol y chino).

La relevancia de esta ficha radica en que empaqueta un modelo hibrido de 4.500 millones de parametros en subgrafos separados para ejecucion en CPU y en WebGPU, con un footprint de aproximadamente 3,10 GB (frente a los 9,08 GB del origen en BF16). El autor ha verificado la paridad numerica frente a una referencia PyTorch BF16 y ha cuidado que el fichero `backbone_q4f16.onnx.data` (1,93 GiB) quede por debajo del limite de buffer de almacenamiento de 2 GiB de WebGPU. El repositorio ocupa 4,1 GB, se publico el 27 de diciembre de 2026 y acumula 55 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida: ViT de 24 capas + backbone de 32 capas (24 Gated DeltaNet de atencion linear causal y 8 de `full_attention` bidireccional) sobre Qwen3.5-4B, con cabeza de proyeccion `1_Dense` |
| Parametros totales | 4.500 millones en la variante de nombre (el repo no desglosa el conteo exacto por subgrafo) |
| Parametros activos | no disponible (no se describe una arquitectura MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Backbone `MatMulNBits` 4 bits asimetrico (`block_size=32`, activaciones `fp16`); vision encoder en `MatMulNBits` 8 bits simetrico (`block_size=64`) o `fp16`; embeddings en `int8` simetrico por fila (`248320 x 2560`, escala `fp16`) |
| Idiomas soportados | Ingles, frances, aleman, espanol y chino (segun metadatos del repo) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (subgrafos `.onnx` con ficheros `.data`), mas `embed_tokens_q8.bin` y `embed_tokens_scales_fp16.bin` |
| Dimension de salida proyectada | 320 dimensiones por token, normalizadas en L2 |
| Tamano del repositorio | 4,1 GB |

## Arquitectura y entrenamiento

El encoder visual es un ViT de 24 capas con `patch_size=16`, `spatial_merge_size=2` y proyeccion de 1024 a 2560 dimensiones. La conversion aplana la proyeccion de parches `Conv3d` en un `Linear` equivalente y pasa como entradas explicitas la interpolacion bilineal dinamica de `pos_embed` y las posiciones 2D del RoPE visual (`pixel_values`, `interp_indices`, `interp_weights`, `position_ids`). El backbone integra 32 capas hibridas: 24 de Gated DeltaNet con atencion linear causal de izquierda a derecha, implementadas con operaciones pure-ATen y sustitucion hacia adelante en bloques de 8x8 en lugar de inversion de Neumann, y 8 capas de `full_attention` bidireccional con `attn_output_gate` y M-RoPE intercalado.

El grafo fusiona la proyeccion `1_Dense` entrenada (2560 a 320, con sesgo) y una normalizacion L2 directamente en la salida. Las proyecciones sensibles (`1_Dense` y las 24 veces `in_proj_a`/`in_proj_b`) se mantienen sin cuantizar por estabilidad numerica. Existe una variante `backbone_q4f16_unrolled13.onnx` de 5,7 MB que comparte `.data` y elimina las sincronizaciones de host de los nodos `Scan` para `S=832` fijo. No hay informacion sobre el dataset de entrenamiento, el numero de tokens ni sobre fases de RLHF o DPO en la model card.

## Capacidades

- Recuperacion visual de documentos con late interaction (ColBERT/ColPali/ColQwen): embeddings multi-vector de 320 dimensiones por token y puntuacion MaxSim.
- Codificacion de imagenes de pagina completa (vision ViT con resolucion variable mediante interpolacion dinamica de `pos_embed`).
- Codificacion de consultas textuales y de imagenes en el mismo espacio vectorial.
- Atencion bidireccional en las 8 capas `full_attention`, adecuada para comprension global de la pagina.
- Multilingue en cinco idiomas: ingles, frances, aleman, espanol y chino.
- Ejecucion en navegador mediante WebGPU (`shader-f16` obligatorio) y en CPU mediante subgrafos dedicados.
- No se documentan capacidades de generacion de texto, tool calling, agentes, vision generalista ni modo de razonamiento: el modelo es exclusivamente un codificador para retrieval.

## Casos de uso

- Busqueda en archivos escaneados sin OCR: indexar imagenes de facturas, escrituras o expedientes y recuperar paginas relevantes mediante MaxSim, evitando errores de transcripcion en tablas y sellos.
- Busqueda documental en el navegador: el paquete WebGPU (aproximadamente 3,10 GB) permite codificar imagenes localmente con tiempos de 6,1 a 8,4 segundos por pagina en Intel Arc, sin enviar documentos a un servidor.
- Recuperacion dentro de aplicaciones de escritorio: consultas en CPU (0,33 a 0,42 segundos por consulta con `S=12-13`) y paginas en WebGPU, combinando ambos backends segun el tipo de entrada.
- Asistente de documentacion tecnica multilingue: una misma consulta en espanol, frances o chino recupera paginas en cualquiera de los cinco idiomas soportados.
- Indexacion de informes financieros y presentaciones: el encoder visual codifica la pagina completa, incluidos graficos, sin necesidad de extraer texto.
- Sistemas RAG sobre corpus visuales con requisito de privacidad: por la licencia Apache 2.0 y la ejecucion local, es apto para despliegues on-premise en entornos con datos sensibles.
- Evaluacion de colecciones de documentos a gran escala: los embeddings `int8` de tokens (`embed_tokens_q8`) con memmap facilitan la carga de la tabla de embeddings en memoria compartida.

## Benchmarks y rendimiento

La model card no incluye resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, ViDoRe u otros). Los datos publicados son de latencia y paridad numerica, medidos en Intel Arc Graphics (Meteor Lake-P, memoria compartida) con `onnxruntime 1.32.0` y `onnxruntime-ep-webgpu 0.6.0`, sobre 3 imagenes reales de Wikimedia y 3 consultas.

| Etapa | CPU | WebGPU (Intel Arc) | Mejor opcion |
|---|---:|---:|---|
| Vision `fp16` (2.040-2.760 parches) | 5,10-7,99 s | 2,00-3,27 s | WebGPU |
| Vision `q8` (2.040-2.760 parches) | 3,43-7,00 s | 8,52-12,28 s | CPU |
| Backbone `q4f16` (imagen, `S=521-701`) | 11,14-14,04 s | 4,12-5,08 s | WebGPU (2,75x) |
| Backbone `q4f16` (consulta, `S=12-13`) | 0,33-0,42 s | 0,57-0,69 s | CPU |
| Total por imagen | 14,6-21,0 s (ruta `q8`) | 6,1-8,4 s (`fp16` + `q4f16`) | WebGPU (2,4x) |

| Configuracion | Coseno medio consulta | Coseno medio imagen | MaxSim diff max | Top-1 | Ranking completo |
|---|---:|---:|---:|---:|---:|
| ONNX sin cuantizar (`fp16` backbone + `fp32` vision) | 0,9974-0,9998 | 0,9998-0,9999 | 0,0308 | 3/3 | 3/3 |
| `q8` vision + `q4f16` backbone (CPU) | 0,8737-0,9168 | 0,9197-0,9567 | 0,3520 | 3/3 | 3/3 |
| `fp16` vision + `q4f16` backbone (WebGPU) | 0,8630-0,9269 | 0,8294-0,9197 | 0,2465 | 3/3 | 3/3 |

Adicionalmente, con `vision_encoder_q8f16.onnx` en ORT `>= 1.33` (`ep-webgpu 0.7.0`, commit `eb6af0d`) se midio coseno 0,9874 en 2,74 s frente a 0,9851 en 4,09 s de `vision_encoder_fp16.onnx` en Intel Arc.

## Requisitos de hardware

- VRAM o memoria estimada: el paquete WebGPU principal ocupa aproximadamente 3,10 GB (`backbone_q4f16` + `vision_encoder_q8` + `embed_tokens_q8`) o 3,40 GB con `vision_encoder_fp16`. El fichero de datos del backbone es de 1,93 GiB, por debajo del limite de buffer de 2 GiB de WebGPU.
- GPU compatibles: WebGPU con `shader-f16`; las mediciones del autor son sobre Intel Arc Graphics (Meteor Lake-P) con memoria compartida. No se publican mediciones en A100, H100 ni RTX 4090.
- GPU de consumo: el footprint no cabe en GPUs de consumo con menos de 4 GB de memoria dedicada; puede ejecutarse en GPUs integradas mediante memoria compartida, aunque con latencias de segundos por pagina.
- CPU: la ruta CPU-only con `vision_encoder_q8` completa una pagina en 14,6-21,0 s en el equipo de pruebas del autor.
- Opciones de despliegue: `onnxruntime` (CPU y EP WebGPU), `onnxruntime-ep-webgpu >= 0.7.0` recomendado para `vision_encoder_q8f16`; no se documentan conversiones GGUF, Ollama, vLLM ni TGI.
- Latencia y throughput: 6,1-8,4 s por imagen en WebGPU; 0,33-0,42 s por consulta en CPU. No se publica throughput agregado.
- Requisito de version: con `onnxruntime-ep-webgpu <= 0.6.0`, `vision_encoder_q8f16.onnx` produce salidas corruptas (coseno aproximado de 0,55).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ColQwen3.5-4.5B-v3-ONNX (este) | 4.500 M | no disponible | Sin benchmarks academicos; paridad coseno 0,86-0,93 con `q4f16` | Apache 2.0 | ONNX, 4,1 GB, 55 descargas |
| `athrael-soju/colqwen3.5-4.5B-v3` | 4.500 M | no disponible | Modelo de origen; referencia BF16 de 9,08 GB | no disponible en la informacion | Repositorio enlazado, sin datos de descargas |
| `Qwen/Qwen3.5-4B` | 4.000 M | no disponible | Modelo base generativo, no especializado en retrieval | no disponible en la informacion | Hugging Face |

No se han encontrado en la informacion disponible otros comparables de la misma categoria con datos verificables.

## Limitaciones y advertencias

- Cuantizacion agresiva: con `q4f16` en el backbone el coseno medio cae a 0,8294-0,9269 y la diferencia maxima de MaxSim sube a 0,2465, por lo que el orden fino de resultados puede variar respecto a BF16.
- La ruta WebGPU requiere la extension `shader-f16`; en navegadores o drivers sin ella no es ejecutable.
- Con `onnxruntime-ep-webgpu <= 0.6.0`, `vision_encoder_q8f16.onnx` corrompe la salida; hay que usar `vision_encoder_fp16.onnx` o actualizar ORT.
- Los 24 nodos `Scan` del backbone se ejecutan con control en CPU en el EP WebGPU: las consultas muy cortas (`S=12`) son mas lentas en WebGPU (0,57-0,69 s) que en CPU (0,33-0,42 s).
- El modelo es exclusivamente un codificador de retrieval: no genera texto, no hace tool calling ni razonamiento multi-paso.
- Solo se han evaluado cinco idiomas (en, fr, de, es, zh) y el autor no documenta cobertura de otros.
- Las mediciones se limitan a 3 imagenes de Wikimedia y un equipo Intel Arc; no hay datos de sesgo, robustez ni rendimiento en corpus grandes.
- No se ofrece informacion sobre el dataset de entrenamiento ni sobre posibles sesgos heredados del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo de origen `athrael-soju/colqwen3.5-4.5B-v3` no declara licencia en la informacion disponible, por lo que conviene verificarla antes de un despliegue en produccion.

## Enlaces

- Repositorio ONNX: https://huggingface.co/jacky2060/colqwen3.5-4.5B-v3-ONNX
- Modelo de origen: https://huggingface.co/athrael-soju/colqwen3.5-4.5B-v3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- ONNX Runtime: https://github.com/microsoft/onnxruntime (commit `eb6af0d` y PRs `#34580` y `#34726` citados en la model card)

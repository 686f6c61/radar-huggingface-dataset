# IteraCompute/gemma-4-12B-NVFP4

## Resumen

IteraCompute/gemma-4-12B-NVFP4 es una version cuantizada en NVFP4 (W4A16) de google/gemma-4-12B, un modelo multimodal unificado de la familia Gemma 4 (arquitectura Gemma4UnifiedForConditionalGeneration, pipeline any-to-any). El autor, IteraCompute, publica esta variante con el objetivo de reducir el peso en disco de 22,28 GiB en BF16 a 7,68 GiB (una bajada del 65,5%), de modo que el modelo pueda ejecutarse en una unica GPU de 12-16 GB.

La cuantizacion emplea el formato estandar compressed-tensors nvfp4-pack-quantized con dos niveles de escala (E2M1 con grupo de 16, escala de bloque FP8 E4M3 y escala global FP32), aplicado a 328 matrices lineales del decodificador (5,71 GiB empaquetados). Las capas criticas para la multimodalidad —vision_embedder, embed_vision, embed_audio, embed_tokens y todas las normalizaciones— se mantienen en BF16 nativo (1,97 GiB) para preservar la calidad.

Es relevante porque permite servir un modelo de la familia Gemma 4 con entrada/salida multimodal en hardware consumer de gama media-alta mediante vLLM, y porque hereda la licencia Apache 2.0 del modelo base, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal unificado (Gemma4UnifiedForConditionalGeneration), decodificador cuantizado con compressed-tensors NVFP4 |
| Parametros totales | 12B (segun nombre del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con vLLM; no se especifica en la model card) |
| Tipos de cuantizacion | NVFP4 W4A16 (E2M1, grupo 16, escala de bloque FP8 E4M3, escala global FP32); se menciona ademas una edicion MXFP4 del mismo modelo |
| Idiomas soportados | Ingles (en), chino (zh) y multilingue |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (2 shards, 7,68 GiB / 8,25 GB), con configuracion compressed-tensors |

## Arquitectura y entrenamiento

La model card no detalla el entrenamiento del modelo base google/gemma-4-12B (tokens, composicion del dataset, uso de RLHF/DPO o innovaciones como decodificacion especulativa): esa informacion no esta disponible en los datos proporcionados. Se sabe que el modelo base tiene la clase Gemma4UnifiedForConditionalGeneration, arquitectura multimodal unificada con codificadores de vision y audio (identificables por los modulos vision_embedder, embed_vision y embed_audio), y que el pipeline de Hugging Face es any-to-any (entrada/salida multimodal).

La innovacion de esta variante es la cuantizacion: se aplica NVFP4 en formato compressed-tensors (nvfp4-pack-quantized, perfil W4A16) a 328 matrices lineales del decodificador, con cuantizacion dual es decir E2M1 de 4 bits por elemento, grupo de 16 con escala FP8 E4M3 y escala global FP32. El autor reporta una relacion senal-ruido de reconstruccion de pesos (SQNR) media de 20,491 dB (minimo 20,43 dB, RMSE equivalente 9,45%) medida sobre 1.333 tensores de salida frente a la revision fijada de google/gemma-4-12B (commit 1a2c7729). Ademas, se preservan en BF16 nativo los embeddings de vision, audio y texto y las normalizaciones, lo que reduce la degradacion en las entradas multimodales.

## Capacidades

- Generacion de texto con razonamiento y soporte multilingue (ingles, chino y otros idiomas).
- Capacidades multimodales: entrada de imagen y audio, con salida de texto (pipeline any-to-any).
- Comprension de imagenes mediante el codificador de vision protegido en BF16.
- Procesamiento de audio mediante el modulo embed_audio, tambien en BF16.
- Generacion de codigo y matematicas: capacidad habitual de la familia Gemma, aunque no se detalla en la model card.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Compatible con endpoints (etiqueta endpoints_compatible) y con despliegue en vLLM.

## Casos de uso

- Despliegue de un asistente multimodal local en una RTX 4060 Ti 16G, RTX 4070 Ti o RTX 4080: con 7,68 GiB de pesos en NVFP4 y el ejemplo de vLLM de la model card (dtype bfloat16, max-model-len 32768, gpu-memory-utilization 0.90), cabe en GPUs consumer de 12-16 GB sin sacrificar los codificadores de vision y audio en BF16.
- Analisis de documentos con imagenes: el modelo puede describir o extraer informacion de capturas, diagramas y paginas escaneadas gracias al codificador de vision y a la ventana de hasta 32.768 tokens.
- Transcripcion y analisis de audio: las capacidades de audio permiten transcribir y resumir reuniones o notas de voz, manteniendo el modulo de audio en precision BF16.
- Chat multilingue (ingles/chino): atencion al cliente o asistencia en entornos bilingues con contexto largo de hasta 32K tokens.
- Servicio de inferencia en produccion con vLLM: al usar el formato estandar compressed-tensors, se integra en despliegues existentes de vLLM sin formato propietario.
- Prototipado de pipelines any-to-any: mezcla de texto, imagen y audio en una sola llamada de API via transformers, util para investigacion en modelos multimodales unificados.
- Servidores de inferencia economica en cloud: el ahorro del 65,5% de peso permite usar GPUs de 12-16 GB en lugar de GPUs de 32 GB, reduciendo costes de hosting.
- Migracion a APIs remotas: el autor ofrece una API compatible OpenAI/Anthropic (api.iteracompute.com) como alternativa si no se dispone de GPU local.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks (el model-index tiene results: []). No se han publicado resultados de benchmarks en la informacion disponible.

La unica metrica cuantitativa es la fidelidad de la cuantizacion:

| Metrica | Valor |
|---|---|
| SQNR de reconstruccion de pesos (media) | 20,491 dB |
| SQNR minimo | 20,43 dB |
| RMSE equivalente | 9,45% |
| Tensores evaluados | 1.333 |
| Pesos BF16 preservados | 1,97 GiB (vision_embedder, embed_vision, embed_audio, embed_tokens y normalizaciones) |
| Matrices cuantizadas | 328 (5,71 GiB empaquetados) |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan 7,68 GiB en disco; con activaciones KV-cache y overhead de ejecucion, la model card apunta a GPUs de 12-16 GB como objetivo minimo (con --max-model-len 32768 y gpu-memory-utilization 0.90 el resto queda para el cache).
- GPUs recomendadas: RTX 4060 Ti 16G, RTX 4070 Ti, RTX 4080; compatible con Ampere, Ada, Hopper y Blackwell segun la model card. Se menciona soporte de kernels Marlin para W4A16.
- Cabe en consumer GPU: si, en GPUs de 12-16 GB (por encima de 16 GB hay margen adicional para contexto largo).
- Opciones de despliegue: vLLM >= 0.8.5 con transformers >= 4.51.0 y compressed-tensors (ejemplo oficial: vllm serve IteraCompute/gemma-4-12B-NVFP4 --dtype bfloat16 --max-model-len 32768 --gpu-memory-utilization 0.90). Otros motores (llama.cpp, Ollama, TGI) no se mencionan en la informacion disponible; el formato NVFP4 de compressed-tensors no es GGUF, por lo que la ruta natural es vLLM.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Peso en disco | Cuantizacion | Licencia | Notas |
|---|---|---|---|---|---|---|
| IteraCompute/gemma-4-12B-NVFP4 | 12B | 32.768 (en el ejemplo) | 7,68 GiB | NVFP4 W4A16 | Apache 2.0 | Version cuantizada, 1 GPU de 12-16 GB |
| google/gemma-4-12B | 12B | no disponible | 22,28 GiB (BF16) | BF16 | Apache 2.0 | Modelo base, requiere 1 GPU de 32 GB |
| IteraCompute/gemma-4-12B-MXFP4 | 12B | no disponible | no disponible | MXFP4 | Apache 2.0 (heredada) | Edicion OCP MXFP4 del mismo autor |
| Otras alternativas de 12B | no disponible | no disponible | no disponible | no disponible | no disponible | No hay datos en la informacion proporcionada |

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce error de reconstruccion medido (SQNR 20,49 dB, RMSE 9,45%); puede haber degradacion en tareas sensibles a precision respecto al modelo BF16.
- No hay benchmarks publicados que validen el rendimiento real (MMLU, HumanEval, GSM8K, etc.) frente al modelo base.
- El recuento de parametros (12B) proviene del nombre del modelo y esta sin verificar segun la metadata de Hugging Face.
- Sesgos conocidos: no disponibles; el modelo base hereda los sesgos de google/gemma-4-12B, que no se describen en la informacion proporcionada.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo general de los modelos generativos multimodales.
- Limitaciones de idioma: la model card lista ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar la licencia y condiciones del modelo base google/gemma-4-12B.
- La model card menciona solo vLLM como motor verificado; el soporte en otros motores (Ollama, llama.cpp, TGI) no esta documentado.
- Aviso: este repositorio tiene 0 descargas y 0 likes en la metadata; es muy reciente (creado el 2026-12-31) y no cuenta con validacion externa.

## Enlaces

- Modelo en Hugging Face (NVFP4): https://huggingface.co/IteraCompute/gemma-4-12B-NVFP4
- Modelo base: https://huggingface.co/google/gemma-4-12B
- Edicion MXFP4 del mismo autor: https://huggingface.co/IteraCompute/gemma-4-12B-MXFP4
- Repositorio de compressed-tensors: https://github.com/vllm-project/compressed-tensors
- Coleccion de cuantizaciones NVFP4/MXFP4/FP8 de IteraCompute: https://huggingface.co/collections/IteraCompute/nvfp4-mxfp4-and-fp8-open-weight-quantizations-174-models-6b17b7402d966c3919ccd775
- Cuenta de Hugging Face del autor: https://huggingface.co/IteraCompute
- Plataforma y API de IteraCompute: https://iteracompute.com/
- Catalogo de modelos: https://iteracompute.com/models/
- Documentacion de API: https://iteracompute.com/docs.html
- Prueba gratuita: https://iteracompute.com/free/
- IteraBot (asistente de escritorio): https://iteracompute.com/harness/
- IteraBot en Microsoft Store: https://apps.microsoft.com/detail/9MT45W3LQC6N
- Notebook de replicacion en Colab: https://colab.research.google.com/github/IteraCompute/qwen4-35b-a3b-quant/blob/main/notebooks/61_colab_gemma_4_12b_nvfp4_mxfp4.ipynb

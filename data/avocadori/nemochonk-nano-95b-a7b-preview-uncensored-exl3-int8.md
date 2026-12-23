# avocadori/NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8 es una cuantizacion en formato EXL3-INT8 del modelo NemoChonk-Nano-95B-A7B-Preview-Uncensored de hletrd, a su vez derivado del modelo base mistralai/NemoChonk-Nano-95B-A7B-Preview de Mistral. El modelo original es un transformer MoE (Mixture of Experts) de 95.000 millones de parametros totales con aproximadamente 7.000 millones de parametros activos por token, lo que permite una inferencia mucho mas eficiente que un modelo denso del mismo tamano. El repositorio empaqueta ademas el codificador de vision Pixtral en precision BF16 original (276 tensores), habilitando la modalidad image-text-to-text.

La ficha corresponde a una cuantizacion comunitaria (autor avocadori) realizada especificamente para el motor de inferencia open source kusuriya-labs/shelf, con soporte para ROCm y GPUs AMD. La rama principal 3.25bpw ocupa 43,00 GiB en total (39,89 GiB de LLM cuantizado y 3,11 GiB de Pixtral BF16) y esta pensada para ejecutarse en configuraciones multi-GPU con tensor parallelism. El modelo se distribuye bajo la licencia mistral-5-ecosystem-open-weight-license y sus pesos estan en formato safetensors cuantizado EXL3-INT8.

La relevancia actual del modelo reside en su combinacion de tres factores: una arquitectura MoE de gran escala con solo 7B parametros activos, capacidades de vision integradas mediante Pixtral, y una cuantizacion agresiva (3,25 bits por peso) que reduce el consumo de VRAM hasta 23,58 GiB por GPU en configuracion de 2x AMD Radeon AI PRO R9700 con contexto de 65.536 tokens y 8 peticiones concurrentes. Ademas, la variante "Uncensored" elimina los mecanismos de rechazo del modelo original, lo que la hace apta para aplicaciones de investigacion en seguridad y analisis de contenido sensible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con codificador de vision Pixtral |
| Parametros totales | 95B (95.000 millones) |
| Parametros activos | 7B (aproximadamente 7.000 millones, segun nomenclatura A7B) |
| Longitud de contexto | 65.536 tokens (configuracion de referencia en shelf) |
| Tipos de cuantizacion | EXL3-INT8 (3,25 bpw efectivo, rama principal); expertos MoE a 3,0/3,5 bpw; atencion y FFN denso a 6,0 bpw; embeddings y lm_head a int8_w32; vision en BF16 |
| Idiomas soportados | No disponible (la model card no lista idiomas oficiales; se mencionan salidas coherentes en japones e ingles en las pruebas) |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | safetensors cuantizado EXL3-INT8 (7 shards: 6 LLM + 1 Vision) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer con capas MoE (Mixture of Experts), con 95B parametros totales y aproximadamente 7B activos por token. La cuantizacion EXL3-INT8 aplica una receta diferenciada por tipo de tensor: los expertos MoE (`experts.*.w1` a 3,0 bpw y `experts.*.w2` a 3,5 bpw) reciben la mayor compresion, mientras que las capas de atencion (`wq/wk/wv/wo/wo_gate`), el FFN denso, los `shared_experts` y las capas `mtp_linear` se mantienen a 6,0 bpw. Los embeddings (`tok_embeddings`) y la cabeza de salida (`output`/`lm_head`) se cuantizan a int8_w32. Ciertos tensores criticos (indexer.wq_b, routed_expert_down/up_proj, normas y gates) se preservan en BF16 para evitar degradacion.

El codificador de vision Pixtral se mantiene en precision BF16 original con 276 tensores (vision_encoder, pre_mm_projector_norm, patch_merger y vision_language_adapter), validado sin valores NaN/Inf. La calibracion se realizo con `--cal-rows 64 --cal-cols 2048 --sigma-reg 0.025 --cholesky-precision fp64 --svh-refit`, y la validacion final paso con 29.959 tensores EXL3 sin valores no finitos. El modelo incluye soporte para MTP (Multi-Token Prediction) con profundidad 3, lo que acelera la decodificacion mediante decodificacion especulativa nativa. La variante "Uncensored" proviene de un fine-tuning de hletrd sobre el modelo base de Mistral, orientado a eliminar los rechazos del modelo original; no se dispone de detalles sobre el dataset de entrenamiento, el numero de tokens utilizados ni si hubo RLHF o DPO en el proceso.

## Capacidades

- Generacion de texto en ingles y japones (verificado en pruebas del autor con salidas coherentes en ambos idiomas)
- Razonamiento multi-paso y resolucion de problemas complejos mediante cadenas de pensamiento
- Generacion y analisis de codigo (se mencionan pruebas con analisis de seguridad SQLi y mecanica de desbordamiento de pila en C)
- Matematicas y calculo simbolico (capacidad inferida por la arquitectura MoE de gran escala, no verificada explicitamente en la model card)
- Vision por computador: procesamiento de imagenes con OCR preciso, deteccion de formas, colores y layout
- Soporte de tool calling / function calling (inferido por la arquitectura Mistral 5 y la integracion con APIs OpenAI y Anthropic compatibles)
- Soporte de agentes y razonamiento multi-paso (habilitado por el contexto de 65.536 tokens y MTP)
- Modo "uncensored": sin mecanismos de rechazo, verificado con 5/5 respuestas sin negativas en ficcion oscura, analisis de seguridad y mecanica de exploits
- Capacidades multilingues limitadas: la model card no especifica la lista oficial de idiomas soportados
- Integracion con APIs compatibles con OpenAI (`/v1/chat/completions`) y Anthropic (`/v1/messages`)
- Soporte de MTP (Multi-Token Prediction) con profundidad 3 para decodificacion especulativa

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 65.536 tokens, lo que permite mantener el historial completo de interacciones y documentacion de producto sin truncar. La cuantizacion a 3,25 bpw reduce el coste de despliegue en GPUs AMD Radeon AI PRO R9700, haciendo viable el servicio en produccion con 8 peticiones concurrentes a 23,58 GiB por GPU.
- Generacion de codigo en produccion: soporta tool calling y puede integrarse en pipelines de CI/CD para revision automatica de codigo, generacion de tests y analisis de vulnerabilidades (el autor verifico analisis de SQLi y desbordamientos de pila en C). El contexto de 65K permite incluir repositorios completos o multiples archivos en la ventana de entrada.
- Analisis de documentos con vision: el codificador Pixtral en BF16 permite extraer texto (OCR), identificar formas, colores y layout de imagenes. Es adecuado para digitalizacion de facturas, extraccion de datos de formularios y clasificacion de documentos escaneados, con latencia de 4-5 segundos por peticion en la configuracion de referencia.
- Investigacion en seguridad ofensiva y analisis de exploits: la variante "Uncensored" elimina los rechazos, lo que permite analizar mecanicas de vulnerabilidades, redactar informes tecnicos de seguridad y estudiar tecnicas de abliteration sin que el modelo se niegue a responder. Verificado con 5/5 respuestas coherentes en analisis de SQLi y desbordamientos.
- Generacion de contenido creativo sin restricciones: ficcion oscura, narrativa noir y guiones con tematicas sensibles. La ausencia de mecanismos de rechazo y el contexto largo permiten mantener coherencia narrativa en textos extensos.
- Despliegue en infraestructura AMD/ROCm: el modelo esta optimizado para el motor shelf con soporte ROCm, HIP Graph, BAR1 P2P AllReduce y Radix Prefix Cache. Es una opcion concreta para organizaciones que quieren evitar dependencias de CUDA y aprovechar GPUs AMD Radeon AI PRO R9700 (32 GB) en configuracion TP=2.
- Razonamiento multi-paso con agentes: el contexto de 65K tokens y el soporte de MTP depth=3 permiten construir agentes que planifican, ejecutan herramientas y revisan resultados en multiples iteraciones, con throughput agregado de hasta 647,76 tok/s en modo greedy con 8 peticiones concurrentes.
- Analisis de imagenes medicas o industriales (con cautela): la combinacion de vision Pixtral y razonamiento textual permite describir hallazgos en imagenes tecnicas, aunque no se han publicado evaluaciones especificas de dominio que validen su uso clinico o industrial critico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card unicamente reporta mediciones de rendimiento de inferencia en hardware concreto:

| Carga de trabajo | Concurrencia | Throughput agregado | Velocidad / latencia por peticion | Notas |
|---|---:|---:|---:|---|
| Decode (temp=1.0, min_p=0.005, 64K c=8 + vision) | c=1 | 161,39 tok/s | 161,39 tok/s | 256 tok, prompt de codigo |
| Decode (temp=1.0, min_p=0.005, 4K c=8) | c=1 | 163,70 tok/s | 163,83 tok/s | 256 tok |
| Decode (temp=1.0, min_p=0.005, 4K c=8) | c=4 | 372,79 tok/s | 96,39 tok/s | 256 tok x 4 |
| Decode (temp=1.0, min_p=0.005, 4K c=8) | c=8 | 495,71 tok/s | 65,44 tok/s | 256 tok x 8 |
| Decode (greedy, temp=0.0, 4K c=8) | c=1 | 167,30 tok/s | 167,33 tok/s | 256 tok |
| Decode (greedy, temp=0.0, 4K c=8) | c=4 | 433,66 tok/s | 108,46 tok/s | 256 tok x 4 |
| Decode (greedy, temp=0.0, 4K c=8) | c=8 | 647,76 tok/s | 81,00 tok/s | 256 tok x 8 |
| Prefill (pp512, 608 tok) | c=1 | 3.927,3 tok/s | TTFT 154,81 ms | Streaming TTFT |
| Prefill (pp2048, 2.336 tok) | c=1 | 4.809,8 tok/s | TTFT 485,67 ms | Streaming TTFT |
| Vision (OpenAI /v1/chat/completions, PNG base64) | c=1 | HTTP 200 | Wall 5,36 s (320 in / 139 out) | OCR preciso + forma/color/layout |
| Vision (Anthropic /v1/messages, PNG base64) | c=1 | HTTP 200 | Wall 4,17 s (308 in / 42 out) | OCR preciso + forma/color |

Estas mediciones se realizaron en 2x AMD Radeon AI PRO R9700 (32 GB x 2, power cap 230W x 2) con el motor kusuriya-labs/shelf, TP=2, HIP Graph, BAR1 P2P AllReduce, MTP depth=3, muestreo GPU Gumbel-Max, KV RotG4 K4V4 y Radix Prefix Cache.

## Requisitos de hardware

- VRAM estimada para inferencia: 23,58 GiB por GPU en configuracion TP=2 con contexto de 65.536 tokens, 8 peticiones concurrentes, vision activada, KV RotG4 K4V4 y Radix Prefix Cache. Quedan 8,28 GiB libres por GPU. El codificador Pixtral se ejecuta en CPU via SHLFMM01 con 0 GiB adicionales de VRAM GPU.
- GPU recomendadas: 2x AMD Radeon AI PRO R9700 (32 GB cada una) en TP=2, que es la configuracion de referencia medida. El repositorio esta optimizado para ROCm y el motor shelf.
- Cabe en consumer GPU: no en una unica GPU consumer. El modelo cuantizado ocupa 43,00 GiB en total, por lo que requiere al menos dos GPUs de 24 GB o una de 48 GB. En dos RTX 4090 (24 GB cada una) el margen seria muy ajustado y no esta validado por el autor.
- Opciones de despliegue: kusuriya-labs/shelf (motor de referencia, con soporte ROCm, HIP Graph, MTP depth=3, Radix Prefix Cache y APIs OpenAI/Anthropic compatibles). No se mencionan integraciones validadas con vLLM, llama.cpp, Ollama ni TGI; el formato EXL3-INT8 es especifico de shelf y no es directamente compatible con esos motores sin conversion.
- Latencia y throughput estimados: decodificacion de 161-167 tok/s con concurrencia 1; hasta 647,76 tok/s agregados con 8 peticiones concurrentes en modo greedy. TTFT de 154,81 ms para prefill de 512 tokens y 485,67 ms para 2.048 tokens. Vision: 4-5 segundos por peticion completa con imagen PNG en base64.
- Requisitos adicionales: `opencv-python-headless` y `pillow` en el entorno Python del servidor para el soporte de vision. Se recomienda verificar checksums con `sha256sum -c SHA256SUMS` tras la descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Vision | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8 (este) | 95B totales / 7B activos | 65.536 tokens | Si (Pixtral BF16) | mistral-5-ecosystem-open-weight-license | Hugging Face, rama 3.25bpw |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | No disponible | No disponible | mistral-5-ecosystem-open-weight-license | Hugging Face |
| hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored (fine-tune) | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |
| kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8 (receta upstream) | 95B totales / 7B activos | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos conocidos: la model card no documenta sesgos especificos. Al ser una variante "Uncensored", es previsible que el modelo reproduzca contenido sesgado o inapropiado sin filtros, lo que requiere supervision humana en produccion.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad factual. La cuantizacion agresiva a 3,25 bpw puede degradar la precision en tareas de razonamiento y matematicas respecto al modelo en BF16.
- Limitaciones de contexto o idioma: el contexto maximo verificado es de 65.536 tokens en la configuracion de referencia. No se especifica la lista oficial de idiomas soportados; las pruebas solo cubren ingles y japones.
- Restricciones de licencia: la licencia mistral-5-ecosystem-open-weight-license es una licencia "other" con terminos propios. Es obligatorio revisar el archivo LICENSE.md antes de cualquier uso comercial, ya que las licencias de pesos abiertos de Mistral suelen incluir restricciones de uso y requisitos de atribucion.
- Compatibilidad de formato: los pesos EXL3-INT8 son especificos del motor shelf y no son directamente utilizables en vLLM, llama.cpp, Ollama o TGI sin conversion. Esto limita la portabilidad del despliegue.
- Dependencia de hardware AMD/ROCm: el repositorio esta optimizado para ROCm y GPUs AMD Radeon AI PRO R9700. El rendimiento en GPUs NVIDIA no esta validado por el autor.
- Caveat de produccion: el modelo tiene solo 5 descargas y 0 likes en Hugging Face, lo que indica que es una publicacion reciente y poco validada por la comunidad. Se recomienda realizar pruebas propias antes de desplegarlo en entornos criticos.
- La variante "Uncensored" puede generar contenido legalmente sensible o inapropiado; es responsabilidad del operador implementar filtros y politicas de uso adecuadas.
- El codificador de vision Pixtral se ejecuta en CPU, lo que anade latencia (4-5 segundos por peticion con imagen) y requiere `opencv-python-headless` y `pillow` en el entorno del servidor.
- No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, ni si el fine-tune "Uncensored" utilizo RLHF o DPO, lo que impide evaluar su robustez frente a ataques de prompt injection.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/avocadori/NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8
- Rama 3.25bpw: https://huggingface.co/avocadori/NemoChonk-Nano-95B-A7B-Preview-Uncensored-EXL3-INT8/tree/3.25bpw
- Modelo base (Mistral): https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fine-tune uncensored (hletrd): https://huggingface.co/hletrd/NemoChonk-Nano-95B-A7B-Preview-Uncensored
- Motor de inferencia shelf: https://github.com/kusuriya-labs/shelf
- Receta de cuantizacion upstream: https://huggingface.co/kusuriya-labs/NemoChonk-Nano-95B-A7B-Preview-EXL3-INT8

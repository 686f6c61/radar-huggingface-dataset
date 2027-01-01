# Firworks/Agnes-3.1-Flash-fp8

## Resumen

Agnes-3.1-Flash-fp8 es una cuantizacion nativa en FP8 del modelo multimodal Agnes-3.1-Flash, desarrollado por Firworks sobre el modelo base Agnes-AI/Agnes-3.1-Flash. Se trata de un modelo de lenguaje de tipo mixture-of-experts (MoE) con capacidad de vision (pipeline image-text-to-text) y un total de 63.622.313.235 parametros de pesos, disenado para generacion de texto e imagen-texto a texto en ingles y chino bajo licencia Apache 2.0.

El modelo resuelve el problema de despliegue de un MoE multimodal de gran escala: la cuantizacion FP8 reduce el peso total de 127,25 GB (BF16) a 67,31 GB, y el payload en GPU de 86,28 GB a 46,83 GB, permitiendo ejecutar el modelo completo en una unica GPU de 80 GB (A100-SXM4-80GB) con vLLM. Es relevante ahora porque demuestra una cuantizacion verificada con perdida de perplexidad inferior al 0,35% respecto a BF16.

La arquitectura combina capas de atencion lineal Gated DeltaNet, atencion dispersa QSA, expertos MoE enrutados y una tabla de embeddings n-gram por capa (PLE) residente en RAM de host, ademas de un codificador visual de 27 capas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida: 48 capas de lenguaje con Gated DeltaNet (linear_attn) + QSA sparse attention, 256 expertos enrutados por capa, hyper-connections de 4 flujos, encoder visual de 27 capas |
| Parametros totales | 63.622.313.235 (pesos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 nativo (float8_e4m3fn) W8A8 con escalas de bloque 128x128, W8A16 en Ampere; escalas globales F32 para PLE |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (15 shards, 76.825 tensores) |

## Arquitectura y entrenamiento

El modelo es un MoE multimodal con 48 capas de lenguaje. Cada capa contiene 256 expertos enrutados (36.864 matrices gate_proj/up_proj/down_proj en total) y 12 de las 48 capas usan QSA sparse attention con indexadores, mientras que 36 capas emplean Gated DeltaNet de atencion lineal. Incluye hyper-connections de 4 flujos, expertos compartidos siempre activos, un router MoE por capa, un encoder visual de 27 capas, una tabla de embeddings n-gram por capa (PLE) de 10M entradas x 2048 dimensiones (20,48 GB en host RAM) y una capa MTP de decodificacion especulativa.

El proceso de cuantizacion se calibro en una A100-SXM4-80GB recogiendo la importancia de activacion por experto y por canal (E[x^2]) sobre 262.144 tokens de una mezcla bilingue EN+ZH disjunta: 35% codigo (Magicoder-OSS-Instruct-75K), 25% matematicas y razonamiento (NuminaMath-CoT, excluyendo GSM8K), 25% chat multi-turno EN+ZH y 15% prosa (fineweb-edu). Las escalas de bloque 128x128 se optimizaron con MSE ponderado por importancia de activacion (imatrix_mse), reduciendo el MSE de los expertos enrutados un 65,69% frente a RTN minmax sin datos. Todos los subsistemas sensibles (linear_attn, self_attn, hyper-connections, expertos compartidos, routers, encoder visual, embed_tokens, lm_head, PLE no experta y capas MTP no expertas) se mantienen en BF16 (943 entradas en modules_to_not_convert, 7,36 GB). No se indica en la informacion disponible si hubo RLHF o DPO.

## Capacidades

- Generacion de texto multilingue en ingles y chino.
- Razonamiento y matematicas (la mezcla de calibracion incluye datos de matematicas y razonamiento, y se valida en Code+Math).
- Generacion de codigo Python (validado en evaluaciones de codigo).
- Vision multimodal (image-text-to-text): el modelo incluye un encoder visual de 27 capas.
- Modo thinking: la model card reporta verificacion en thinking mode.
- QA factual y QA en chino, segun las pruebas de verificacion del autor.
- Decodificacion especulativa mediante una capa MTP preservada en el export.
- Compatibilidad declarada con vLLM (plugin vllm_plugin y agnes_moe_detector incluidos del repositorio base).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.

## Casos de uso

- Servicio de chat multimodal en produccion: el modelo acepta imagen y texto y responde en ingles o chino; su payload de 43,51 GiB en una A100-80GB permite servirlo con vLLM, con el encoder visual y los modulos sensibles en BF16.
- Asistente de codigo con modo thinking: la calibracion incluye 35% de datos de codigo y el autor valida Python code en vLLM; puede integrarse en pipelines de generacion de codigo y revision asistida.
- Resolucion de problemas matematicos con razonamiento en cadena: la mezcla de calibracion (NuminaMath-CoT) y la evaluacion Code+Math sugiere uso en tareas de matematicas y razonamiento estructurado en un servidor de inferencia GPUs.
- Atencion al cliente bilingue EN/ZH: la mezcla de calibracion incluye 25% de chat multi-turno bilingue; el modelo es adecuado para conversaciones multi-turno en esos dos idiomas.
- Analisis de documentos e imagenes: al ser un modelo image-text-to-text puede recibir capturas, diagramas o paginas escaneadas y producir texto descriptivo en ingles o chino.
- Despliegue en hardware dual-48GB: la model card indica que puede repartirse con TP=2 en dos GPUs de 48 GB y requiere al menos 24 GB de RAM de host para la tabla PLE fijada en CPU.
- Evaluacion e investigacion de cuantizacion FP8 en MoE: el modelo sirve como referencia reproducible de W8A8 con escalas imatrix_mse y datos de perplexidad y KL verificados frente a BF16.

## Benchmarks y rendimiento

| Benchmark | FP8 W8A8 | FP8 W8A16 | BF16 | Variacion |
|---|---:|---:|---:|---:|
| WikiText-2 perplexity (15.345 tokens) | 8.2039 | 8.2127 | 8.1854 | +0,23% / +0,33% |
| KL divergencia (WikiText-2) | 0,01746 | 0,01485 | - | - |
| Acuerdo top-1 (WikiText-2) | 94,38% | 94,69% | - | - |
| Code+Math perplexity (held-out, 8.184 tokens) | 1,5352 | no disponible | 1,5338 | +0,09% |
| KL divergencia (Code+Math) | 0,01349 | no disponible | - | - |
| Acuerdo top-1 (Code+Math) | 97,73% | no disponible | - | - |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Peso total en disco: 67,31 GB (15 shards de safetensors, 62,69 GiB).
- Payload en GPU: 46,83 GB (43,62 GiB en disco, 43,51 GiB cargados en vLLM 0.36.0).
- Payload de PLE en RAM de host: 20,48 GB (19,07 GiB fijados en CPU por Qwen4ExpPLEFp8EmbeddingMethod); requiere al menos 24 GB de RAM de host libre.
- Cabida en GPU de 80 GB: si, cabe completo en una A100-SXM4-80GB con 25,57 GiB de KV cache libres.
- Cabida en consumer GPU: no cabe completo en una GPU de 24 GB; la model card indica TP=2 sobre dos GPU de 48 GB como alternativa.
- GPU compatibles con FP8 nativo: Blackwell (GB10/B100/B200/RTX 50xx), Hopper (H100/H200) y Ada (RTX 4090/L40S).
- GPU Ampere (RTX 3090/A100): ejecutan W8A16 solo-peso mediante MarlinExperts en vLLM.
- Opciones de despliegue: vLLM (verificado en vLLM 0.36.0, con vllm_plugin incluido); llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Agnes-3.1-Flash-fp8 | 63,6B (total) | no disponible | FP8 W8A8/W8A16 | Apache 2.0 | Hugging Face |
| Agnes-3.1-Flash (BF16) | no disponible | no disponible | BF16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | no disponible | no disponible | FP8 (esquema de referencia) | no disponible | Hugging Face |

La model card cita Agnes-3.1-Flash (BF16) como modelo base, con peso de 127,25 GB y payload GPU de 86,28 GB, frente a los 67,31 GB y 46,83 GB de esta version FP8. Qwen/Qwen4-35B-A3B-FP8 se menciona como referencia de esquema de nombres y formato FP8, no como comparativa de rendimiento. No se dispone de otras comparativas de parametros, contexto o rendimiento en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay datos sobre otros idiomas.
- No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K), por lo que el rendimiento en capacidades concretas no puede evaluarse directamente.
- La cuantizacion introduce una perdida pequena pero medible: +0,23% de perplexidad W8A8 y 94,38% de acuerdo top-1 en WikiText-2, con +0,09% y 97,73% en Code+Math.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; el autor remite a la model card original para detalles de seguridad.
- En Ampere (A100, RTX 3090) no hay ejecucion FP8 nativa de activaciones; se usa W8A16 con MarlinExperts.
- Requiere al menos 24 GB de RAM de host para el despliegue con la tabla PLE en CPU; ignorar esto puede provocar fallos de carga.
- El repositorio incluye codigo personalizado (custom_code, agnes_moe_detector.py, vllm_plugin) que debe revisarse antes de usarse en produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene conservar avisos de licencia y revisar los ficheros upstream conservados (LICENSE).

## Enlaces

- Hugging Face (modelo): https://huggingface.co/Firworks/Agnes-3.1-Flash-fp8
- Modelo base: https://huggingface.co/Agnes-AI/Agnes-3.1-Flash
- Esquema de referencia FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8

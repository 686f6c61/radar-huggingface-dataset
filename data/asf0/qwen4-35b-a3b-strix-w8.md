# asf0/Qwen4-35B-A3B-Strix-W8

## Resumen

Qwen4-35B-A3B-Strix-W8 es una cuantización completa a 8 bits del modelo Qwen/Qwen4-35B-A3B, un transformer de tipo Mixture of Experts (MoE) de la familia Qwen4 desarrollada por Alibaba. La variante la publica el usuario asf0 y está específicamente optimizada para ejecutarse en hardware AMD Strix Halo (arquitectura gfx1151) con ROCm, mediante la librería libstrix (strix-vllm) en lugar del vLLM upstream.

El checkpoint aplica SmoothQuant, escalado calibrado por experto y rotaciones Walsh-Hadamard online de 128 puntos sobre los expertos MoE enrutados, cuantizando a int8 por canal la atención, las capas GDN, los expertos compartidos y las 40 capas MoE enrutadas, además de conservar los shards PLE de tipo float8_e4m3fn del modelo oficial FP8. El objetivo es reducir el peso del modelo para que quepa en la memoria unificada de un sistema Strix Halo manteniendo una calidad cercana al BF16 original.

La relevancia de esta ficha es doble: por un lado documenta una técnica de cuantización W8A16/W8A8 específica para aceleradores AMD integrados; por otro, advierte de que el modelo no funciona en CUDA estándar ni en ROCm vLLM upstream, lo que condiciona por completo su despliegue. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que indica capacidades multimodales heredadas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE) con atención, capas GDN y expertos compartidos; base Qwen4 |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | A3B (aproximadamente 3B activos, según nombre del modelo) |
| Longitud de contexto | No disponible explícitamente; se reportan pruebas NIAH hasta 120k tokens |
| Tipos de cuantizacion | int8 por canal (W8A8 y W8A16), float8_e4m3fn en shards PLE |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors), librería vllm |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con aproximadamente 35B parámetros totales y unos 3B activos por token, e incorpora capas GDN (probablemente variantes de atención lineal o híbrida) junto con expertos compartidos y 40 capas MoE enrutadas. Esta variante no reentrena el modelo: parte de los pesos de Qwen/Qwen4-35B-A3B y de los shards PLE float8_e4m3fn del checkpoint FP8 oficial, y aplica una cuantización post-entrenamiento.

La innovación técnica reside en la combinación de SmoothQuant con escalado calibrado por experto y rotaciones Walsh-Hadamard online de 128 puntos (H128) sobre los expertos enrutados, lo que reduce los valores atípicos antes de cuantizar. Se ofrecen dos modos de ejecución: W8A8 (activaciones también en int8, menor KLD en WikiText-2 a 8k) y W8A16 (activaciones MoE en bf16 mediante kernels nativos i8_w8a16 de decode y moe_gemm_i8_w8a16 de prefill, recomendado por el autor). No se dispone de información sobre el dataset de entrenamiento del modelo base ni sobre procesos de RLHF/DPO en esta ficha.

## Capacidades

- Generación de texto y razonamiento, con modo thinking activable (los benchmarks de MATH-500 se reportan con thinking ON).
- Capacidades multimodales imagen-texto (pipeline image-text-to-text).
- Generación de código: HumanEval evaluado con 150/164 en esta variante.
- Matemáticas: GSM8K y MATH-500 evaluados con resultados cercanos al BF16.
- Seguimiento de instrucciones: IFEval reportado (80.0% prompt / 85.9% instrucción).
- Contexto largo: NIAH superado al 100% en 32k, 64k y 120k tokens.
- Decodificación especulativa MTP=2 soportada en el runtime strix-vllm.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Despliegue en estaciones de trabajo con AMD Strix Halo: el modelo está diseñado para ejecutarse en la memoria unificada de un APU Strix Halo (gfx1151) con ROCm y libstrix, aprovechando los kernels int8 para servir un MoE de 35B en un equipo integrado.
- Asistente multimodal local: al heredar el pipeline image-text-to-text, puede emplearse para describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados en un entorno sin GPU dedicada.
- Razonamiento matemático asistido: con thinking mode y los resultados de GSM8K (98.0%) y MATH-500 (67.6%), es adecuado para tutores o validadores de problemas en producción.
- Generación de código en pipelines internos: HumanEval de 91.5% permite integrarlo en asistentes de autocompletado o revisión de parches, siempre que el backend sea strix-vllm.
- Análisis de documentos largos: la ventana de contexto validada hasta 120k tokens en NIAH permite resumir contratos, informes o expedientes extensos en una sola pasada.
- Evaluación de técnicas de cuantización: sirve como referencia para investigadores que comparan W8A8 frente a W8A16, SmoothQuant y rotaciones Hadamard en aceleradores AMD.
- Servicio de chat multi-turno en local: con 28.4 GiB de caché KV libre a GPU_UTIL=0.80 y decodificación MTP=2 (hasta 177 tok/s con n=8), puede atender conversaciones concurrentes en un solo nodo Strix Halo.

## Benchmarks y rendimiento

| Metrica | BF16 oficial | FP8 oficial | W8A8 | W8A16 (recomendado) |
|---|---|---|---|---|
| Caché KV libre (GPU_UTIL=0.80) | — | — | 28.41 GiB (1.92M tok) | 28.39 GiB (1.92M tok) |
| Decode MTP=2 (n=1/4/8) | — | — | 73.7 / 135.8 / 177.7 tok/s | 71.2 / 124.4 / 176.1 tok/s |
| WikiText-2 8k KLD / PPL (Δ) | Ref / 3.166 | 0.01939 / +0.70% | 0.01496 / +1.14% | 0.01583 / +0.58% (3.184) |
| WikiText-2 32k KLD / PPL (Δ) | Ref / 3.334 | 0.01555 / +0.29% | 0.01398 / -0.60% | 0.01283 / -0.93% |
| Multi-Domain 8k KLD / PPL | Ref / 1.460 | 0.01088 / -0.23% | — | 0.01055 / +0.01% (97.83% Top-1) |
| GSM8K (n=250, greedy) | 240/250 (96.0%) | 239/250 (95.6%) | 241/250 (96.4%) | 245/250 (98.0%) |
| HumanEval (n=164) | 151/164 (92.1%) | 152/164 (92.7%) | — | 150/164 (91.5%) |
| IFEval (541 prompt / 834 inst) | 78.7% / 85.5% | 80.4% / 86.6% | — | 80.0% / 85.9% |
| MATH-500 (thinking ON, 4096 tok) | 343/500 (68.6%) | 344/500 (68.8%) | — | 338/500 (67.6%) |
| NIAH (32k/64k/120k × 5) | 15/15 (100%) | 15/15 (100%) | — | 15/15 (100%) |

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (gfx1151) con ROCm; el autor indica explícitamente que no funciona en CUDA estándar ni en ROCm vLLM upstream.
- Runtime obligatorio: libstrix (strix-vllm), con variables STRIX_MOE_INT8_W8A16=1 para W8A16 o 0 para W8A8, MTP=2 y --kv-cache-dtype=fp8.
- Memoria: el repositorio ocupa 61.0 GB; con GPU_UTIL=0.80 se reportan 28.4 GiB de caché KV libre, lo que sugiere que el sistema necesita memoria unificada de gran capacidad (típicamente 96-128 GB en configuraciones Strix Halo).
- VRAM estimada para inferencia: no disponible de forma desagregada; depende del modo W8A8/W8A16 y de la configuración de offload.
- GPU consumer: no se indica compatibilidad con RTX 4090 u otras GPU NVIDIA; el modelo está atado a Strix Halo.
- Opciones de despliegue: exclusivamente strix-vllm/libstrix; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: 71-73 tok/s con n=1, 124-136 tok/s con n=4 y 176-178 tok/s con n=8 en decodificación MTP=2 sobre Strix Halo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Strix-W8 | 35B totales / ~3B activos | Validado hasta 120k en NIAH | int8 W8A8/W8A16 | Apache 2.0 | Solo AMD Strix Halo con libstrix |
| Qwen/Qwen4-35B-A3B (BF16) | 35B totales / ~3B activos | No disponible | BF16 | Apache 2.0 | vLLM/SGLang estándar |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / ~3B activos | No disponible | FP8 | Apache 2.0 | vLLM estándar con soporte FP8 |

## Limitaciones y advertencias

- El checkpoint no se ejecuta en CUDA ni en ROCm vLLM upstream; requiere libstrix y hardware AMD Strix Halo (gfx1151), lo que limita drásticamente su portabilidad.
- El recuento de parámetros (35B/A3B) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- La cuantización introduce una degradación medible: +0.58% de perplejidad en WikiText-2 8k en W8A16 y +1.14% en W8A8, con caídas puntuales en HumanEval (91.5% frente a 92.1% BF16) y MATH-500 (67.6% frente a 68.6%).
- Riesgo de alucinación inherente al modelo base; no se documentan mitigaciones específicas en esta variante.
- Sesgos conocidos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; conviene validar el comportamiento multilingüe antes de usarlo en producción.
- Licencia Apache 2.0 permite uso comercial, pero la dependencia de libstrix y de hardware AMD condiciona el despliegue real.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha; no hay validación comunitaria independiente de los resultados reportados por el autor.
- Los benchmarks los publica el propio autor; no se han replicado de forma externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asf0/Qwen4-35B-A3B-Strix-W8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 de referencia: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Librería libstrix (strix-vllm): no disponible en la información proporcionada
- Paper o blog técnico: no disponible en la información proporcionada
- Demo o repositorio adicional: no disponible en la información proporcionada

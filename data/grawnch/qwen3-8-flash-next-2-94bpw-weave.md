# Grawnch/Qwen3.8-Flash-Next-2.94bpw-Weave

## Resumen

Qwen3.8-Flash-Next-2.94bpw-Weave es una cuantizacion extrema del modelo Qwen3.8-Flash-Next de Alibaba Qwen, publicada por el usuario Grawnch bajo el esquema propietario Wave-Quant v6.3. El modelo base es un transformer hibrido de tipo MoE con 180 000 millones de parametros totales, 48 capas que combinan Gated DeltaNet (GDN) y Qwen Sparse Attention (QSA), 512 expertos enrutados mas uno compartido y un mecanismo de atencion multi-cabecera en cuatro flujos (mHC). La cuantizacion reduce los pesos en GPU a 50,17 GB con una media de 2,94 bits por peso, y anade 28,80 GB adicionales de embeddings N-Gram PLE en Q4_0, para un total de 78,97 GB en disco.

El interes de esta publicacion reside en que demuestra que es posible comprimir un modelo de 180B a menos de 3 bits por peso manteniendo una perplejidad cercana al BF16 original (2,8633 frente a 2,8962) gracias a una etapa de co-destilacion global end-to-end sobre 524 000 tokens. Ademas, incorpora un drafter especulativo DFlash2 autocontenido que eleva el throughput en decodificacion de 119 a 317 tokens por segundo en una RTX PRO 6000 de 96 GB.

La relevancia practica es doble: por un lado, permite ejecutar un modelo de escala 180B en una unica GPU profesional Blackwell (sm_120a); por otro, el runtime wv_runtime v1.5.3 soporta tambien sm_86 y sm_89, con lo que el modelo puede desplegarse en GPUs consumer de gama alta mediante DMA hibrido. La licencia Apache 2.0 del modelo base se mantiene.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido MoE con 48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, atencion mHC de 4 flujos |
| Parametros totales | 180 000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 32K verificados en prefill; max-seq configurable en runtime (ejemplo: 8192) |
| Tipos de cuantizacion | Wave-Quant v6.3 a 2,94 bpw (VQ-4096 4D en expertos calientes, VQ8 4-Coset en expertos frios, Top-24 SVD, lm_head en BF16 puro, PLE en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (runtime propietario wv_runtime) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next emplea una arquitectura hibrida que alterna capas de Gated DeltaNet, un mecanismo de atencion lineal con estado recurrente, y capas de Qwen Sparse Attention. La capa MoE contiene 512 expertos enrutados mas un experto compartido, y la atencion se organiza en cuatro flujos paralelos (mHC). El checkpoint cuantizado conserva esta topologia y sustituye los pesos BF16 por representaciones vectoriales: los expertos mas activos se codifican con cuantizacion vectorial 4D de 4096 entradas, los menos activos con VQ8 de 4 cosets, las primeras ocho capas mantienen al menos 3,00 bpw como preludio de alta fidelidad y la cabeza de salida lm_head permanece en BF16 puro.

El proceso de cuantizacion no es un simple PTQ: tras la compresion se aplica una etapa de co-destilacion global end-to-end de una epoca sobre 524 000 tokens contra el profesor BF16 original, sin anadir overhead de almacenamiento. Esta etapa reduce la divergencia KL en el conjunto ciego All_Val_16384 un 4,21 % (de 0,121953 a 0,116815) y lleva la perplejidad por debajo de la del propio BF16 (2,8633 frente a 2,8962). El paquete incluye ademas un drafter especulativo DFlash2 autocontenido que permite decodificacion especulativa sin modelo auxiliar externo.

## Capacidades

- Generacion de texto conversacional y continuacion de contexto largo (hasta 32K tokens verificados en prefill).
- Razonamiento matematico: el benchmark interno SelfGen_MathCode reporta 94,94 % de acuerdo Top-1 con el BF16 y una KLD de 0,018350.
- Generacion de codigo: incluido en el mismo conjunto SelfGen_MathCode y medido en decodificacion especulativa (260,4 tok/s en tareas de codigo).
- Salida estructurada JSON: medido a 352,2 tok/s con decodificacion especulativa.
- Recuperacion en contexto largo: needle recall 3/3 PASS a 16,7K tokens.
- Decodificacion especulativa integrada mediante DFlash2, sin necesidad de drafter externo.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue de un modelo de 180B en una unica GPU profesional: con 53,78 GiB de VRAM residente en una RTX PRO 6000 de 96 GB, el modelo cabe holgadamente y deja espacio para cache KV y batching, algo inviable con el checkpoint BF16 original.
- Generacion de codigo en produccion con salida estructurada: la decodificacion especulativa DFlash2 alcanza 260,4 tok/s en tareas de codigo y 352,2 tok/s en JSON, adecuado para pipelines que generan parches o respuestas JSON validables.
- Razonamiento matematico interactivo: los 429,6 tok/s en tareas de matemáticas y el 94,94 % de acuerdo Top-1 con BF16 permiten usar el modelo como asistente de resolucion paso a paso sin degradacion perceptible.
- Analisis de documentos largos: con 32K tokens de contexto verificados en prefill (6 930 tok/s) y needle recall 3/3 a 16,7K, sirve para resumir contratos, informes o expedientes que no caben en modelos de 7B-13B.
- Servicio de chat multi-turno de alta concurrencia: el bucle especulativo C++ en batch alcanza 967,45 tok/s agregados con B=16, lo que permite atender varias sesiones simultaneas en una sola GPU.
- Prototipado en GPUs consumer: la ruta de DMA hibrido simulada en RTX 5090 de 32 GiB con 86,2 % de acierto ofrece 149,7 tok/s en matematicas y 120,8 tok/s en prosa, suficiente para desarrollo local sin clúster.
- Evaluacion comparativa de tecnicas de cuantizacion: al publicar metricas KLD, PPL y Top-1 frente a BF16 en varios conjuntos, sirve como referencia para investigadores que estudian compresion extrema de MoE.

## Benchmarks y rendimiento

Calidad frente a BF16 puro (16 376 tokens ciegos, All_Val_16384):

| Metrica | WV-v6.3 2,94 bpw + E2E | WV-v6.3 2,94 bpw PTQ | BF16 |
|---|---:|---:|---:|
| KLD | 0,116815 | 0,121953 | 0 (referencia) |
| PPL | 2,8633 | 2,9470 | 2,8962 |
| Top-1 agreement | 91,00 % | 90,70 % | 100 % |

Otras metricas de calidad:

| Conjunto | KLD | PPL / dPPL | Top-1 |
|---|---:|---:|---:|
| WT2_2048 | 0,188910 | 2,1396 (dPPL +0,0087) | no disponible |
| External_HeldOut | 0,071088 | dPPL -0,3154 | no disponible |
| SelfGen_MathCode | 0,018350 | no disponible | 94,94 % |

Rendimiento en RTX PRO 6000 96 GB (sm_120a, v22.9.0):

| Benchmark | Resultado |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decodificacion CUDA Graph B=1 | 119,23 tok/s (53,78 GiB VRAM) |
| Decodificacion especulativa DFlash2 B=1 | 317,19 tok/s media (Math 429,6; 512-tok 416,6; JSON 352,2; Code 260,4; Prose 226,6) |
| Bucle especulativo C++ B=16 | 967,45 tok/s agregados (B=8 598,7; B=4 588,1; B=2 477,4) |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5 706 / 6 991 / 6 601 / 6 930 tok/s |
| Needle recall 16,7K | 3/3 PASS |
| DMA hibrido simulado RTX 5090 32 GiB (86,2 % hit) | Math 149,7; Code 122,1; Prose 120,8 tok/s |

## Requisitos de hardware

- VRAM para inferencia completa: 53,78 GiB residentes en GPU segun la medicion del autor; el repo ocupa 78,97 GB en disco incluyendo PLE y drafter.
- GPU profesional recomendada: NVIDIA RTX PRO 6000 de 96 GB (sm_120a), unica configuracion con mediciones publicadas de throughput completo.
- GPUs consumer: la ruta de DMA hibrido simulada en RTX 5090 de 32 GiB con 86,2 % de acierto de cache ofrece entre 120 y 150 tok/s segun dominio; no hay mediciones publicadas para otras consumer.
- Arquitecturas soportadas por el runtime: sm_86, sm_89 y sm_120a en Linux y Windows.
- Despliegue: exclusivamente mediante wv_runtime v1.5.3 (instalador pip y CLI `serve`); no se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de benchmarks; el prefill se mantiene entre 5 700 y 7 000 tok/s desde 2K hasta 32K tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / runtime | Notas |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-2.94bpw-Weave | 180B (MoE) | hasta 32K verificados | Apache 2.0 | safetensors + wv_runtime | Cuantizacion extrema 2,94 bpw con co-destilacion E2E |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B (MoE) | no disponible | Apache 2.0 | safetensors | Referencia de calidad; requiere mucha mas VRAM |
| Otras cuantizaciones del mismo base | 180B (MoE) | no disponible | Apache 2.0 | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo es ejecutable con el runtime propietario wv_runtime; no hay soporte declarado para vLLM, llama.cpp, Ollama ni TGI, lo que limita la portabilidad y la integracion en stacks estandar.
- La cuantizacion a 2,94 bpw, aunque con co-destilacion, introduce divergencia respecto a BF16 (KLD 0,116815 en All_Val_16384); en tareas sensibles a tokens exactos puede haber degradacion no medida.
- El rendimiento publicado se limita a una RTX PRO 6000 de 96 GB y a una simulacion de RTX 5090; no hay mediciones en A100, H100 ni otras GPUs.
- No se especifican los idiomas soportados ni se han publicado evaluaciones multilingues.
- No hay informacion sobre tool calling, modo thinking, vision o capacidades de agente; no deben asumirse.
- Riesgo de alucinacion y sesgos: no evaluados en la model card; al ser una cuantizacion de un modelo base, hereda los del original sin analisis adicional.
- La licencia Apache 2.0 se hereda del modelo base, pero el runtime wv_runtime se distribuye por un canal separado (wv-runtime-binaries) cuya licencia no se detalla en la informacion proporcionada.
- El modelo tiene 186 descargas y 0 likes en el momento de la ficha; es una publicacion reciente (diciembre de 2026) sin validacion independiente de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-2.94bpw-Weave
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Binarios del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries
- Instalador del runtime: https://huggingface.co/Grawnch/wv-runtime-binaries/resolve/main/wheels/wv_runtime_installer-1.5.3-py3-none-any.whl

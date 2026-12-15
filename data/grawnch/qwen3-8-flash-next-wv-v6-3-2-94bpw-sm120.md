# Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120

## Resumen

Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120 es una cuantización extrema de 2,94 bits por peso (bpw) del modelo Qwen/Qwen3.8-Flash-Next, publicada por el usuario Grawnch. El modelo base es un transformer híbrido de tipo MoE con 180.000 millones de parámetros totales, 48 capas híbridas GDN/QSA, 512 expertos enrutados más 1 compartido y un mecanismo de 4 flujos mHC. La cuantización reduce el modelo a 50,17 GB de pesos en GPU (78,97 GB totales, incluyendo 28,80 GB de PLE N-Gram en Q4_0 y un borrador especulativo DFlash2 autocontenido).

La relevancia de esta ficha radica en que demuestra que es posible comprimir un MoE de 180B a menos de 3 bpw manteniendo una fidelidad alta frente al modelo BF16 original: la model card reporta una perplejidad de 2,8633 frente a 2,8962 del BF16 en el conjunto All_Val_16384, con una tasa de acuerdo top-1 del 91,00%. El autor emplea una técnica propia denominada WV-v6.3 (wave-quant) con co-destilación global E2E de etapa 3, orientada específicamente a GPUs Blackwell (sm_120a).

El modelo está pensado para inferencia en GPUs de gama alta con 96 GB de VRAM (RTX PRO 6000) y ofrece decodificación especulativa con DFlash2, alcanzando 317,19 tok/s en modo greedy especulativo a B=1 y 967,45 tok/s agregados con B=16 en un bucle C++.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE (48 capas híbridas GDN/QSA, 4 flujos mHC) |
| Parámetros totales | 180B (modelo base); cuantizado a 2,94 bpw |
| Parámetros activos | 512 expertos enrutados + 1 compartido (número de activos por token no disponible) |
| Longitud de contexto | 32.768 tokens (configurado en `--max-seq 32768`; contexto nativo del base no disponible) |
| Tipos de cuantización | WV-v6.3 2,94 bpw (4D VQ-4096 para expertos calientes, 4-Coset VQ8 para expertos fríos, Top-24 SVD, PQ-1 lm_head en BF16); PLE N-Gram en Q4_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 79,0 GB) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer híbrido que combina capas GDN (Gated Delta Network) y QSA (atención con estado cuantizado) en 48 capas, con un diseño MoE de 512 expertos enrutados y 1 compartido, y un mecanismo de 4 flujos mHC (multi-head con estado). La cuantización WV-v6.3 se construye desde pesos BF16 puros aplicando: VQ-4096 en 4 dimensiones para expertos calientes, VQ8 con 4 cosets para expertos fríos, un preludio L00..L07 con al menos 3,00 bpw, Top-24 SVD y un lm_head PQ-1 en BF16 puro.

El entrenamiento de la cuantización incluye una fase de co-destilación global E2E de etapa 3 de 1,00 época sobre 524.000 tokens contra el profesor BF16, con 0 bytes de sobrecoste adicional. La model card no detalla el dataset de entrenamiento original del modelo base ni si hubo RLHF o DPO. La innovación técnica destacable es la decodificación especulativa DFlash2 autocontenida, que acelera la generación greedy de 119,23 tok/s (decode plano con CUDA Graph) a 317,19 tok/s de media.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline text-generation).
- Razonamiento y matemáticas: la model card reporta 429,6 tok/s en tareas de matemáticas con decodificación especulativa y un KLD de 0,018350 en SelfGen_MathCode.
- Generación de código: 260,4 tok/s en tareas de código con DFlash2 y 94,94% de acuerdo top-1 en SelfGen_MathCode.
- Generación de JSON estructurado: 352,2 tok/s en modo especulativo.
- Razonamiento multi-paso y agentes: el modelo base es de tipo MoE con 512 expertos, orientado a tareas de razonamiento; la model card no detalla soporte explícito de tool calling o function calling.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de pensamiento: la model card menciona un "Type-A think collapse guard" activado por defecto en el runtime wv-serve, lo que indica soporte de etiquetas think.
- Contexto largo: recall de aguja en 16,7K tokens con 3/3 PASS.
- Decodificación especulativa: DFlash2 integrado, con paridad greedy 96/96 PASS.

## Casos de uso

- Inferencia de un MoE de 180B en una sola GPU de 96 GB: el modelo ocupa 50,17 GB de pesos en GPU (53,78 GiB residentes), por lo que cabe en una RTX PRO 6000 96GB y permite servir el modelo completo sin paralelismo de tensor, simplificando el despliegue en producción.
- Generación de código en producción: con 260,4 tok/s en tareas de código y 94,94% de acuerdo top-1 frente al BF16, es adecuado para asistentes de código que requieren baja latencia y fidelidad alta respecto al modelo original.
- Razonamiento matemático de alto rendimiento: 429,6 tok/s en matemáticas con decodificación especulativa DFlash2, útil en pipelines de resolución de problemas y verificación simbólica donde el throughput importa.
- Servicio conversacional con contexto largo: ventana de 32.768 tokens y recall 3/3 PASS en 16,7K tokens, adecuado para atención al cliente multi-turno o análisis de documentos extensos.
- Generación de JSON estructurado a alta velocidad: 352,2 tok/s en modo JSON, útil para extracción de datos estructurados y pipelines de agentes que requieren salidas parseables.
- Despliegue en GPUs consumer de gama alta: la model card reporta un escenario simulado en RTX 5090 de 32 GiB con DMA híbrido (86,2% de aciertos) que alcanza 149,7 tok/s en matemáticas, 122,1 en código y 120,8 en prosa, lo que permite usar el modelo en estaciones de trabajo con 32 GB.
- Procesamiento por lotes de alto rendimiento: con B=16 en bucle C++ se alcanzan 967,45 tok/s agregados, adecuado para tareas offline de generación masiva (resúmenes, clasificación, aumento de datos).
- Prellenado de contextos largos: 5.706 tok/s a 2K, 6.991 a 8K, 6.601 a 16,7K y 6.930 a 32K, lo que permite procesar documentos largos con latencia de prellenado contenida.

## Benchmarks y rendimiento

La model card reporta métricas de fidelidad frente al modelo BF16 puro (16.376 tokens no vistos) y métricas de throughput en RTX PRO 6000 96GB (sm_120a):

| Métrica | WV-v6.3 2,94 bpw + E2E | WV-v6.3 2,94 bpw PTQ |
|---|---:|---:|
| Tamaño (GPU / total con PLE) | 50,17 GB / 78,97 GB | 50,17 GB / 78,97 GB |
| KLD en All_Val_16384 | 0,116815 (-4,21%) | 0,121953 |
| PPL en All_Val_16384 (BF16 = 2,8962) | 2,8633 (dPPL = -0,0329) | 2,9470 (+0,0509) |
| Acuerdo top-1 | 91,00% | 90,70% |
| KLD / PPL en WT2_2048 (BF16 = 2,1310) | 0,188910 / 2,1396 (+0,0087) | — |
| KLD / dPPL en External_HeldOut | 0,071088 / -0,3154 | — |
| KLD / top-1 en SelfGen_MathCode | 0,018350 / 94,94% | — |

| Benchmark de rendimiento (v22.9.0) | Medido |
|---|---:|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decode plano B=1 con CUDA Graph | 119,23 tok/s (53,78 GiB VRAM) |
| Decode especulativo greedy B=1 con DFlash2 | 317,19 tok/s media (Math 429,6; 512-tok 416,6; JSON 352,2; Code 260,4; Prose 226,6) |
| Bucle especulativo C++ por lotes (B=16) | 967,45 tok/s agregados (B=8 598,7; B=4 588,1; B=2 477,4) |
| Prefill TC (2K / 8K / 16,7K / 32K) | 5.706 / 6.991 / 6.601 / 6.930 tok/s |
| Recall de aguja en 16,7K | 3/3 PASS |
| Simulación RTX 5090 32 GiB con DMA híbrido (86,2% hit) | Math 149,7 / Code 122,1 / Prose 120,8 tok/s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; las métricas anteriores miden fidelidad frente al BF16 y rendimiento de inferencia, no capacidad absoluta.

## Requisitos de hardware

- VRAM estimada para inferencia: 50,17 GB de pesos en GPU; 53,78 GiB residentes medidos en RTX PRO 6000 96GB. El total del repo es 78,97 GB incluyendo 28,80 GB de PLE N-Gram en Q4_0 y el borrador DFlash2.
- GPU recomendadas: RTX PRO 6000 96GB (sm_120a) para el despliegue de referencia; RTX 5090 32 GiB en modo simulado con DMA híbrido (86,2% de aciertos) con rendimiento de 120-150 tok/s.
- Compatibilidad de arquitectura: el runtime wv_runtime v1.5.24 soporta NVIDIA sm_70 y sm_75..sm_120a en Linux y Windows; los kernels de la cuantización están optimizados para Blackwell sm_120a.
- Cabe en GPU consumer: sí, en RTX 5090 32 GiB mediante DMA híbrido simulado; no cabe en GPUs de 24 GB o menos sin descarga adicional.
- Opciones de despliegue: runtime propio `wv_runtime` (wv-serve, sin Python, con DFlash2, prefix caching y guard de colapso de etiquetas think activado por defecto), instalable desde Grawnch/wv-runtime-binaries. No se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 119,23 tok/s en decode plano B=1; 317,19 tok/s con DFlash2; 967,45 tok/s agregados con B=16; prefill de 5.706 a 6.991 tok/s según longitud de contexto.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card solo compara la versión cuantizada WV-v6.3 2,94 bpw + E2E con la versión PTQ sin co-destilación y con el modelo BF16 puro de referencia (Qwen/Qwen3.8-Flash-Next), no con otros modelos de la misma categoría.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120 | 180B (2,94 bpw) | 32.768 | Apache 2.0 | Hugging Face (327 descargas) |
| Qwen/Qwen3.8-Flash-Next (BF16) | 180B | No disponible | No disponible | Hugging Face |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Cuantización agresiva a 2,94 bpw: aunque la fidelidad frente al BF16 es alta (KLD 0,116815, top-1 91,00%), existe una degradación medible respecto al modelo original, especialmente en tareas fuera de la distribución de validación.
- Dependencia de hardware específico: los kernels están optimizados para Blackwell sm_120a; el rendimiento en arquitecturas anteriores (sm_70, sm_75) no está cuantificado en la model card.
- Runtime propietario: el despliegue requiere el runtime wv_runtime v1.5.24 del mismo autor, no compatible con ecosistemas estándar como vLLM, llama.cpp u Ollama; esto limita la portabilidad y la integración en infraestructuras existentes.
- Idiomas no especificados: la model card no declara los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingüe homogéneo.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasas de alucinación; el modelo base es de tipo MoE de 180B y la cuantización puede amplificar errores en dominios sensibles.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen/Qwen3.8-Flash-Next no tiene licencia declarada en la información disponible; conviene verificar los términos del modelo base antes de uso comercial.
- Contexto limitado a 32.768 tokens en la configuración de ejemplo; el contexto nativo del modelo base no está documentado.
- Tamaño del repo (79,0 GB) y de los pesos en GPU (50,17 GB) implican requisitos de almacenamiento y VRAM elevados, no aptos para entornos con recursos limitados.
- La model card no detalla el dataset de entrenamiento del modelo base ni si hubo RLHF o DPO, lo que dificulta evaluar sesgos y comportamientos en producción.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.94bpw-SM120
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Runtime y binarios: https://huggingface.co/Grawnch/wv-runtime-binaries

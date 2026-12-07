# Grawnch/Qwen3.8-Flash-Next-2.45bpw-Weave

## Resumen

Qwen3.8-Flash-Next-2.45bpw-Weave es una cuantización extrema del modelo Qwen3.8-Flash-Next de Alibaba (QwenLM), publicada por el usuario independiente Grawnch bajo licencia Apache 2.0. El modelo base es un transformer híbrido de tipo mixture of experts (MoE) con 180 000 millones de parámetros totales, 48 capas híbridas GDN/QSA, 512 expertos enrutados más 1 compartido y una arquitectura de 4 flujos mHC. Esta versión comprime los pesos BF16 originales a 2,45 bits por peso (bpw) mediante el esquema propietario WV-v6.3, que combina cuantización vectorial 4D VQ-4096 para expertos calientes, VQ8 de 4 cosets para expertos fríos, preludio L00..L07 en al menos 3,00 bpw, SVD Top-24 y un lm_head PQ-1 en BF16 puro.

El resultado son 42,97 GB de pesos en GPU y 71,77 GB totales, incluyendo 28,80 GB de N-Gram PLE en Q4_0 y un drafter especulativo DFlash2 autocontenido. La relevancia de esta ficha es doble: por un lado documenta un modelo multimodal experimental de Alibaba que sirve de avance arquitectónico de Qwen4; por otro, muestra hasta dónde llega la compresión agresiva con co-destilación E2E de etapa 3 (524K tokens, 1 época) contra el profesor BF16, manteniendo una perplejidad de 2,9672 frente a 2,8962 del original.

El modelo requiere un runtime específico (wv_runtime v1.5.3) y está optimizado para GPUs Blackwell sm_120a, aunque el autor declara compatibilidad con sm_86 y sm_89. No es un modelo desplegable en vLLM, llama.cpp u Ollama estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con 48 capas GDN/QSA, 512 expertos enrutados + 1 compartido, 4 flujos mHC |
| Parametros totales | 180 000 millones (modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K verificado en prefill (16,7K probado con needle recall 3/3); max-seq configurable en runtime |
| Tipos de cuantizacion | WV-v6.3 a 2,45 bpw (VQ-4096 4D, VQ8 4 cosets, SVD Top-24, PQ-1 BF16); PLE en Q4_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizado, requiere wv_runtime) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-Flash-Next es un transformer multimodal experimental de Alibaba con arquitectura MoE híbrida: 48 capas que alternan mecanismos GDN (probablemente gated delta network o similar) y QSA (atención con algún esquema de sparsity), 512 expertos enrutados más uno compartido y una disposición de 4 flujos mHC (multi-head con alguna variante de compartición). Los 180 000 millones de parámetros totales se activan de forma dispersa por token, aunque el número exacto de parámetros activos no se detalla en la información disponible.

Esta versión cuantizada se construye íntegramente desde pesos BF16 aplicando el esquema WV-v6.3: expertos calientes con cuantización vectorial 4D de 4096 entradas, expertos fríos con VQ8 de 4 cosets, capas iniciales L00..L07 preservadas a 3,00 bpw o más, descomposición SVD Top-24 y lm_head en PQ-1 BF16 puro. Sobre esa base se aplica una co-destilación global E2E de etapa 3 con 524K tokens y 1 época contra el profesor BF16 original, sin overhead adicional de memoria. El paquete incluye además un drafter especulativo DFlash2 autocontenido que permite decodificación especulativa greedy.

## Capacidades

- Generación de texto conversacional y continuaciones multi-turno.
- Razonamiento matemático: el benchmark SelfGen_MathCode reporta 92,62% de acuerdo Top-1 con el BF16 original.
- Generación de código: incluido en SelfGen_MathCode y en el benchmark de throughput (280,2 tok/s en modo Code).
- Salida estructurada JSON: throughput medido de 341,8 tok/s en modo JSON.
- Decodificación especulativa DFlash2 integrada, con paridad greedy 96/96 pasos.
- Capacidades multimodales heredadas del modelo base (Qwen3.8-Flash-Next se describe como multimodal), aunque no se detallan en la model card de esta cuantización.
- Recuperación en contexto largo: needle recall 3/3 a 16,7K tokens.
- No se documenta soporte explícito de tool calling ni de agentes multi-paso en la información disponible.

## Casos de uso

- Despliegue de un MoE de 180B en una única GPU de 96 GB: con 46,84 GiB de VRAM residente, cabe en una RTX PRO 6000 Blackwell y permite servir el modelo sin sharding, algo imposible con los pesos BF16 originales.
- Inferencia de baja latencia en producción: los 311,50 tok/s medios en decodificación especulativa B=1 y los 1.003 tok/s agregados con B=16 en bucle C++ permiten atender cargas interactivas con un solo nodo.
- Generación de código en pipelines CI/CD: el modo Code sostiene 280,2 tok/s en B=1 y el modelo conserva el 92,62% de acuerdo Top-1 en MathCode, suficiente para autocompletado y revisión de parches.
- Extracción de datos estructurados: el modo JSON a 341,8 tok/s y la ventana de 32K permiten procesar documentos largos y emitir objetos JSON validados en lote.
- Análisis de documentos extensos: el needle recall 3/3 a 16,7K tokens y el prefill de 7.058 tok/s a 32K habilitan resumen y QA sobre contratos, informes o expedientes.
- Prototipado e investigación de arquitecturas Qwen4: al ser un preview arquitectónico del modelo base, sirve para experimentar con MoE híbridos GDN/QSA sin adquirir el clúster necesario para BF16.
- Evaluación de técnicas de cuantización extrema: el repo documenta KLD, PPL y acuerdo Top-1 frente al profesor, lo que lo convierte en referencia para comparar esquemas de compresión.
- Despliegue en estaciones con RTX 5090: el autor reporta 284,9 tok/s en Math y 221,0 en Code con DMA híbrido y 96,5% de hit, para entornos de desarrollo sin GPU de datacenter.

## Benchmarks y rendimiento

Calidad frente al profesor BF16 (16.376 tokens no vistos, runtime v22.9.0 en sm_120a):

| Metrica | WV-v6.3 2,45 bpw + E2E | WV-v6 2,45 bpw previo | Unsloth UD-Q2_0 |
|---|---:|---:|---:|
| Tamano GPU / total con PLE | 42,97 GB / 71,77 GB | 50,74 GB / 79,54 GB | ~70+ GB |
| KLD All_Val_16384 | 0,176124 | 0,312510 | 0,194990 |
| PPL All_Val_16384 (BF16 = 2,8962) | 2,9672 | no disponible | no disponible |
| Acuerdo Top-1 | 88,01% | no disponible | no disponible |
| KLD / Top-1 WT2_2048 | 0,274454 / 86,33% | no disponible | no disponible |
| KLD / dPPL External_HeldOut | 0,119304 / -0,2406 | no disponible | no disponible |
| KLD / Top-1 SelfGen_MathCode | 0,036284 / 92,62% | no disponible | no disponible |

Rendimiento medido en RTX PRO 6000 96GB (sm_120a):

| Benchmark | Resultado |
|---|---|
| Paridad greedy (96 pasos) | 96/96 PASS |
| Decodificacion CUDA Graph B=1 | 119,26 tok/s (46,84 GiB VRAM) |
| Decodificacion especulativa DFlash2 B=1 | 311,50 tok/s medio (Math 389,4; 512-tok 408,7; JSON 341,8; Code 280,2; Prose 234,6) |
| Bucle especulativo C++ B=16 | 1.003,19 tok/s agregados |
| Prefill TC a 2K / 8K / 16,7K / 32K | 5.826 / 7.209 / 6.969 / 7.058 tok/s |
| Needle recall 16,7K | 3/3 PASS |
| RTX 5090 32 GiB con DMA hibrido (96,5% hit) | Math 284,9; Code 221,0; Prose 162,3 tok/s |

## Requisitos de hardware

- VRAM estimada: 46,84 GiB residentes en decodificación B=1 (pesos GPU 42,97 GB más overhead). El repo completo ocupa 71,77 GB incluyendo PLE y drafter.
- GPU recomendadas: RTX PRO 6000 Blackwell 96 GB (sm_120a) como plataforma de referencia; el autor declara soporte para sm_86 y sm_89 (Ampere y Ada).
- Consumer GPU: cabe en RTX 5090 de 32 GiB solo mediante el modo DMA híbrido documentado, con throughput reducido (162-285 tok/s según tarea). No cabe en GPUs de 24 GB.
- Despliegue: exclusivamente mediante wv_runtime v1.5.3 (wheels en Grawnch/wv-runtime-binaries), con CLI `python -m wv_runtime.serve`. No compatible con vLLM, llama.cpp, Ollama ni TGI estándar.
- Throughput: 119,26 tok/s en decodificación plana B=1 y 311,50 tok/s con especulación; 1.003 tok/s agregados en B=16. Prefill de 5.826 a 7.209 tok/s entre 2K y 32K.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | KLD All_Val_16384 | Tamano GPU | Licencia | Runtime |
|---|---|---:|---:|---:|---|---|
| Qwen3.8-Flash-Next-2.45bpw-Weave | 180B (MoE) | 32K | 0,176124 | 42,97 GB | Apache 2.0 | wv_runtime |
| Qwen3.8-Flash-Next WV-v6 2,45 bpw | 180B (MoE) | 32K | 0,312510 | 50,74 GB | Apache 2.0 | wv_runtime |
| Qwen3.8-Flash-Next UD-Q2_0 (Unsloth) | 180B (MoE) | no disponible | 0,194990 | ~70+ GB | Apache 2.0 | llama.cpp |
| Qwen3.8-Flash-Next BF16 (original) | 180B (MoE) | no disponible | 0 (referencia) | ~360 GB | Apache 2.0 | vLLM/TGI |

## Limitaciones y advertencias

- Dependencia de runtime propietario: sin wv_runtime v1.5.3 no se puede cargar el modelo; no hay conversión a GGUF ni soporte en frameworks estándar.
- Degradación medible frente a BF16: PPL 2,9672 frente a 2,8962 (+0,0710) y 88,01% de acuerdo Top-1, con un 12% de tokens donde la predicción difiere del original.
- La cuantización a 2,45 bpw está en el límite práctico; tareas de razonamiento profundo o código de alta precisión pueden degradarse más que las métricas agregadas.
- Idiomas soportados no documentados en esta ficha; el modelo base es de Alibaba y probablemente tiene buen rendimiento en chino e inglés, pero no hay confirmación.
- Riesgo de alucinación inherente a un modelo de 180B con decodificación especulativa; la paridad greedy 96/96 solo garantiza coincidencia con la propia versión cuantizada, no con el BF16.
- El drafter DFlash2 y el PLE N-Gram añaden 28,80 GB al repo; los 42,97 GB de pesos GPU no incluyen esos artefactos.
- Soporte multimodales del modelo base no verificados en esta cuantización; la model card no documenta procesamiento de imagen o audio.
- Licencia Apache 2.0 permite uso comercial, pero el runtime wv_runtime se distribuye por separado y conviene revisar sus términos.
- Modelo marcado como experimental (tag qwen4_exp) y preview arquitectónico; no recomendado como base de producción sin validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-2.45bpw-Weave
- Variante WV-v6.3 SM120: https://huggingface.co/Grawnch/Qwen3.8-Flash-Next-WV-v6.3-2.45bpw-SM120
- Runtime wv_runtime (binarios): https://huggingface.co/Grawnch/wv-runtime-binaries
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Repositorio GitHub de Qwen3.8-Flash-Next: https://github.com/QwenLM/Qwen3.8-Flash-Next/
- AI Wiki del modelo base: https://aiwiki.ai/wiki/qwen3_8_flash_next
- AI Model Radar: https://aimodelradar.app/models/qwen3-8-flash-next
- Artículo sobre adaptador Looped Qwen3.8: https://explainx.ai/blog/looped-qwen38-flash-next-adapter-strata-vllm-december-2026

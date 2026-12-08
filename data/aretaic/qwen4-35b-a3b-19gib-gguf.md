# aretaic/Qwen4-35B-A3B-19GiB-GGUF

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje de arquitectura Mixture of Experts (MoE) desarrollado por Alibaba Qwen, con 56.376 millones de parámetros totales (incluyendo una tabla de embeddings por capa Engram de 20.48B) y aproximadamente 3B de parámetros activos por token. Esta ficha describe la cuantización GGUF publicada por el usuario aretaic, que comprime el modelo a 18.99 GiB mediante una estrategia de precisión mixta por tensor con cero tensores MoE activos en 2 bits.

La relevancia de esta publicación radica en su enfoque de cuantización extrema: consigue un archivo de 18.99 GiB (2.892 bits por peso) que, según el autor, supera al Q4_K_M estándar de 33.535 GiB en MMLU (71.20% frente a 64.30%) y mantiene HumanEval en 89.63%. Además, ofrece variantes con streaming PLE (per-layer embedding) que reducen la RAM residente a 16.54-16.56 GiB usando NVMe, pensadas para hardware de consumo como el AMD Ryzen AI MAX+ 395 (Strix Halo).

El modelo está compilado para llama.cpp estándar (build b12974) sin runtime personalizado, lo que permite ejecutarlo en Vulkan (AMD), CPU AVX-512, Ollama y LM Studio. La licencia y los idiomas soportados no están disponibles en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) con tabla de embeddings por capa Engram; transformer con tensores MoE enrutados |
| Parametros totales | 56.376.690.560 (56.38B), incluyendo 20.48B de embeddings Engram por capa |
| Parametros activos | Aproximadamente 3B por token (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con precisión mixta por tensor: IQ2 balanceado para MoE, Q8_0/F32 para spine, Q5_K para output.weight, PLE en Q1_0, IQ4_NL o Q8_0 según variante |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | GGUF (llama.cpp) |
| Tamano del repo | 88.7 GB |
| Variantes incluidas | 18.991 GiB (Q1_0 PLE), 27.037 GiB (IQ4_NL PLE), 36.574 GiB (Q8_0 PLE) |
| Modelo base | unsloth/Qwen4-35B-A3B-GGUF (Q8_0, 55.873 GiB, 912 tensores) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura Mixture of Experts con 56.38B parámetros totales y aproximadamente 3B activos por token. Una característica destacable es la inclusión de una tabla de embeddings Engram por capa de 20.48B parámetros, que el autor de la cuantización separa como PLE (per-layer embedding) para permitir streaming desde NVMe. La cuantización de aretaic utiliza un plan de precisión mixta por tensor: los 120 tensores MoE activos se mantienen en IQ3_XXS o superior (cero en 2 bits), el spine en Q8_0/F32, la capa de salida en Q5_K y la tabla PLE en Q1_0, IQ4_NL o Q8_0 según la variante.

El proceso de cuantización parte del teacher Q8_0 de unsloth (55.873 GiB, 912 tensores) y aplica un archivo de tipos por tensor (`--tensor-type-file`) con 550 tensores asignados explícitamente y cero fallbacks automáticos a 4 bits. Se usó una imatrix para calibrar la sensibilidad por tensor. No se dispone de información sobre los datos de entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información proporcionada.

## Capacidades

- Generación de texto conversacional y razonamiento general, con resultados medidos en MMLU (71.20% en N=1,000) y TriviaQA (hasta 81.5%).
- Generación de código: HumanEval de 89.63% en la variante base y hasta 92.07% con PLE en IQ4_NL.
- Razonamiento multi-paso y modo conversacional (etiqueta `conversational` en los tags del repo).
- Compatible con endpoints (tag `endpoints_compatible`), lo que sugiere soporte para despliegue como servicio.
- Soporte de plantillas Jinja (`--jinja` en los comandos de ejemplo), lo que habilita tool calling y function calling si la plantilla del modelo base lo define.
- Capacidades multilingües: no disponible en la información proporcionada.
- No se mencionan capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Despliegue en hardware de consumo con VRAM limitada: la variante de 18.99 GiB permite ejecutar un modelo de 56B parámetros totales en equipos con 24 GB de RAM/VRAM o en configuraciones con GTT compartida, usando llama.cpp con `--lazy-mode auto`.
- Inferencia con streaming desde NVMe: las variantes PLE de 27.04 GiB y 36.57 GiB reducen la RAM residente a 16.54-16.56 GiB, adecuadas para portátiles y mini-PC con SSD rápido y memoria unificada (por ejemplo, Strix Halo con 62 GiB).
- Generación de código en local: con HumanEval de 89.63-92.07%, es viable para autocompletado, revisión de código y generación de tests en entornos sin acceso a API en la nube.
- Asistente conversacional autoalojado: el tag `conversational` y la compatibilidad con plantillas Jinja permiten integrarlo en interfaces de chat con Ollama o LM Studio.
- Evaluación e investigación de cuantización: el repositorio incluye el plan de tipos por tensor (`w3c_t2_1900_zero_iq2_bal.ttf.txt`) y checksums, lo que facilita reproducir el proceso y estudiar curvas de sensibilidad por tensor.
- Procesamiento por lotes en CPU con AVX-512: el autor reporta 1,268.33 tok/s en prefill (pp512) y 54.16 tok/s en decode (tg128) en Vulkan sobre Strix Halo, lo que permite tareas de procesamiento de texto a gran escala en hardware integrado.
- Prototipado de agentes con tool calling: la compatibilidad con `--jinja` y endpoints permite construir flujos de agente multi-paso sin infraestructura GPU dedicada.

## Benchmarks y rendimiento

| Benchmark | Variante 18.99 GiB (Q1_0 PLE) | Variante 27.04 GiB (IQ4_NL PLE) | Variante 36.57 GiB (Q8_0 PLE) | Referencia Q4_K_M (33.535 GiB) |
|---|---:|---:|---:|---:|
| MMLU (N=200) | 70.0% | 69.5% | 72.5% | no disponible |
| MMLU (N=1,000) | 71.20% | no disponible | no disponible | 64.30% |
| TriviaQA (N=200) | 76.5% | 81.5% | 81.0% | no disponible |
| HumanEval (N=164) | 89.63% | 92.07% | 90.85% | 90.24% |
| Confirm Avg KL | 0.2286 | 0.1196 | 0.1178 | no disponible |
| Decode (tg128) | 54.16 tok/s | 53.52 tok/s | 53.73 tok/s | no disponible |
| Prefill (pp512) | 1,268.33 tok/s | no disponible | no disponible | no disponible |
| JevBench v1.2 (off->low, τ=0.75) | 94.81% (ECE 0.0199) | no disponible | no disponible | 93.94% |

El autor reporta que la variante de 18.99 GiB supera al Q4_K_M en MMLU en +6.90 pp (intervalo [+4.20, +9.60], p = 1e-6) y reduce el KL un 33.6% en WT2 y un 17.6% en promedio frente a Unsloth UD-IQ1_S (19.811 GiB). El throughput se midió en un AMD Ryzen AI MAX+ 395 con Radeon 8060S (32 GiB GTT Vulkan) y llama.cpp b12974.

## Requisitos de hardware

- VRAM/RAM estimada: 19.21 GiB residentes para la variante de 18.99 GiB (16.54 GiB con `--lazy-mode auto`); 16.54 GiB residentes para la variante IQ4_NL PLE con `--lazy-mode on`; 16.56 GiB para la variante Q8_0 PLE.
- GPU recomendadas: el autor valida en Radeon 8060S (Strix Halo, 32 GiB GTT) con Vulkan. Para GPU dedicadas, se requiere al menos 20 GB de VRAM para la variante de 18.99 GiB (por ejemplo, RTX 4090 de 24 GB, A100 40 GB, H100). No se han publicado pruebas en estas GPU en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) para la variante de 18.99 GiB; en GPUs de 16 GB no cabe sin streaming desde NVMe.
- Opciones de despliegue: llama.cpp (build b12974 o superior, con `--lazy-mode`, `--jinja`, `-fa on`), Ollama, LM Studio, llama-server. No se menciona soporte de vLLM ni TGI.
- Latencia y throughput: 54.16 tok/s en decode (tg128) y 1,268.33 tok/s en prefill (pp512) en Strix Halo Vulkan. Las variantes PLE alcanzan el 99.2% de la velocidad de decode de la variante totalmente residente.

## Comparativa con modelos similares

| Modelo | Parametros totales | Contexto | MMLU | HumanEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta cuantizacion, 18.99 GiB) | 56.38B (3B activos) | no disponible | 71.20% (N=1k) | 89.63% | no disponible | GGUF en HF |
| Qwen4-35B-A3B Q4_K_M (33.535 GiB) | 56.38B (3B activos) | no disponible | 64.30% (N=1k) | 90.24% | no disponible | GGUF en HF |
| Unsloth UD-IQ1_S (19.811 GiB) | 56.38B (3B activos) | no disponible | no disponible | no disponible | no disponible | GGUF en HF |
| LAMQ2-B (19.010 GiB) | 56.38B (3B activos) | no disponible | no disponible | 85.98% | no disponible | no disponible en la informacion |

No se dispone de datos de contexto ni licencia para ninguno de los modelos comparados en la información proporcionada. La comparativa se limita a las variantes de cuantización del mismo modelo base.

## Limitaciones y advertencias

- La licencia no está disponible en la información proporcionada; es imprescindible verificar la licencia del modelo base Qwen4-35B-A3B antes de cualquier uso comercial.
- Los benchmarks reportados por el autor usan muestras pequeñas en algunos casos (N=200 para MMLU y TriviaQA), lo que limita la significancia estadística; solo MMLU N=1,000 tiene mayor robustez.
- La cuantización a 2.892 bits por peso implica pérdida de calidad frente al modelo original; el KL de confirmación es 0.2286 en la variante base, lo que indica divergencia respecto al teacher.
- El rendimiento medido se limita a un único hardware (Strix Halo con Vulkan); no hay datos de latencia en GPU dedicadas ni en CPU sin AVX-512.
- La tabla PLE en Q1_0 puede degradar tareas que dependan de representaciones de embedding finas; el autor recomienda IQ4_NL o Q8_0 para mayor calidad.
- No se dispone de información sobre sesgos, riesgo de alucinación ni limitaciones idiomáticas del modelo base.
- El uso de `--lazy-mode` requiere llama.cpp b12974 o superior y almacenamiento NVMe rápido; en SSD SATA el streaming puede degradar gravemente el throughput.
- El repositorio tiene 88.7 GB, pero solo se detallan tres archivos GGUF y un archivo de plan de tipos; verificar checksums antes de usar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/aretaic/Qwen4-35B-A3B-19GiB-GGUF
- Modelo base (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión específica del teacher: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937
- Writeup técnico del autor: https://makoserve.com/research/qwen4-19gib

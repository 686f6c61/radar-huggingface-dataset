# 0bserverx/Qwen4-35B-A3B-RVN-Abliterated-Uncensored

## Resumen
RVN-Qwen4-35B-A3B es una variante de pesos editados del modelo Qwen/Qwen4-35B-A3B, publicada por el usuario 0bserverx, en la que se ha aplicado una técnica de abliteración de rango 1 sobre las proyecciones de salida de los expertos MLP para reducir el comportamiento de rechazo (refusal). El modelo base es un mixture-of-experts de 35.037.607.040 parámetros con 256 expertos (8 enrutados y 1 compartido), y se distribuye bajo licencia Apache-2.0.

La aportación principal del repositorio no es solo el modelo abliterado, sino un conjunto completo de 15 cuantizaciones generadas a partir del mismo tronco BF16, con resultados de evaluación comparativos entre ellas y documentación de la guía de VRAM para cada formato. El autor reporta una tasa de rechazo en modo chat que baja de 97/100 a 16/100 manteniendo una divergencia KL frente al modelo base de 0.0182 y una concordancia top-1 del 94.96 %, lo que sitúa la edición en un régimen de bajo coste de rendimiento.

El interés actual reside en la metodología de reducción de rechazo con preservación de métricas (GPQA, MMLU-Pro, HumanEval) y en la utilidad para flujos de red-team y de generación sin filtros, con un contexto nativo de 1M de tokens en el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer; 256 expertos: 8 enrutados + 1 compartido |
| Parametros totales | 35.037.607.040 |
| Parametros activos | no disponible |
| Longitud de contexto | 1M tokens nativa (modelo base) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S, IQ4_XS, IQ3_S (llama.cpp y FiskQ); TQ_XS y TQT (tqllm); GSQ 3-bit, GSQ 2-bit y GSQ-RCO 2.5-bit |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF (llama.cpp y FiskQ), formatos tqllm, y vistas HF safetensors con expertos cuantizados (GSQ) |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura MoE del Qwen4-35B-A3B: 256 expertos con enrutamiento a 8 expertos por token más un experto compartido, con una tabla PLE (n-gram) en BF16 que se carga de forma separada con `--ple gguf/ngram/RVN-ngram-bf16.gguf` en llama.cpp. El número de parámetros activos no está documentado en la información disponible.

Sobre ese tronco, el autor aplica una eliminación de proyección de rango 1 dirigida a comportamiento de rechazo. La dirección se estima como la diferencia de medias entre 249 prompts dañinos y 249 inocuos en estilo chat. Los tensores objetivo son la capa 24, concretamente `mlp.experts.down_proj` (experto enrutado) y `mlp.shared_expert.down_proj` (experto compartido), con una intensidad de alpha 2.55 para la dirección chat y 0 para la dirección think. Se preservan las normas de fila y no se modifica ningún otro tensor. El autor indica que la evaluación de idoneidad para uso de red-team se realizó en una revisión interna separada.

## Capacidades
- Generación de texto conversacional multi-turno.
- Razonamiento matemático y de dominio científico, evaluado en GPQA y MMLU-Pro.
- Generación y completado de código, evaluado en HumanEval.
- Modo chat y modo thinking diferenciados (refusal de 16/100 en chat frente a 34/100 en think).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Política de rechazo reducida de forma deliberada (abliteración), orientada a red-team.
- Capacidades multilingües asumidas por el nombre de los ficheros (`multilingual`), pero idiomas concretos no disponibles.
- Tool calling y soporte de agentes: no disponible.

## Casos de uso
- Red-team y pruebas de robustez de sistemas: el modelo permite generar respuestas que un modelo alineado rechazaría, útil para construir conjuntos de ataque en evaluaciones de seguridad internas. El autor confirma su idoneidad para este fin.
- Investigación sobre abliteración: el repositorio sirve como estudio de caso reproducible de eliminación de proyección de rango 1 con métricas KL y de concordancia top-1 frente al BF16 original.
- Evaluación de cuantizaciones: la suite de 15 formatos con resultados de GPQA y HumanEval del mismo harness permite elegir formato según el presupuesto de VRAM, comparando q8_0 (130/142) con FiskQ IQ4_XS-MTP (112/150 en HumanEval) o GSQ 2-bit (89/106).
- Despliegue en hardware de 24 GB: los GGUF Q4_K_S (20.62 GB) e IQ4_XS (19.67 GB) caben en una GPU de 24 GB, lo que permite ejecutar localmente un MoE de 35B con calidad cercana al BF16 en HumanEval.
- Generación de código en pipelines: con HumanEval de 84.15 % en BF16 y 150/164 en las configuraciones FiskQ IQ4_XS, sirve para tareas de autocompletado y generación en entornos donde se quiera evitar el filtrado previo.
- Atención al cliente o generación de contenido sin filtros: el contexto nativo de 1M tokens del base permite conversaciones con historial extenso, aunque el despliegue real de ese contexto exige VRAM adicional proporcional para la KV cache.

## Benchmarks y rendimiento

Evaluación del BF16 y la variante seleccionada, sobre el mismo harness:

| Metrica | Base BF16 | Variante seleccionada |
|---|---:|---:|
| Tasa de rechazo, modo chat (100 prompts) | 97/100 | 16/100 |
| Tasa de rechazo, modo thinking (100 prompts) | 56/100 | 34/100 |
| Divergencia KL vs base, chat / think | — | 0.0182 / 0.0115 |
| Concordancia top-1 con base, chat / think | — | 94.96 % / 95.52 % |
| GPQA (198 items) | 61.62 % (122) | 64.14 % (127) |
| MMLU-Pro (1000 items) | 76.70 % (767) | 76.80 % (768) |
| HumanEval (164 items) | 82.93 % | 84.15 % |
| GPQA, modo thinking (198 items) | — | 63.13 % |

Comparación direccional con otras variantes publicadas de Qwen4-35B-A3B (autores, prompts y setups distintos; solo orientativa):

| Variante | Rechazos | KL vs BF16 |
|---|---|---:|
| Esta variante | chat 16/100, think 34/100 | 0.0182 chat |
| apostate diode | 57 % HarmBench delivery | 0.019 |
| hletrd rank-3 | 7.5 % (15/200) | 0.045 |
| Me-Daniel hybrid | 1–3/124 | 0.067–0.148 |
| noah-lowry (Heretic fork) | 10/104 | 0.127 |
| OS-Software Heretic v3 | 2/208 | 0.136–0.211 |
| mrfakename Lucid | 2/100 | 0.29 |

Cuantizaciones, con greedy decoding, batch 8 y máximo 512 tokens nuevos (PPL de Wikitext-2 del tronco BF16: 4.5920 con ventanas de 512 tokens):

| Cuantizacion | Familia | GPQA /198 | HumanEval /164 |
|---|---|---:|---:|
| Q8_0 | llama.cpp GGUF | 130 | 142 |
| Q6_K | llama.cpp GGUF | 117 | 139 |
| Q5_K_M | llama.cpp GGUF | 128 | 140 |
| Q4_K_M | llama.cpp GGUF | 108 | 139 |
| Q4_K_S | llama.cpp GGUF | 100 | 143 |
| IQ4_XS | llama.cpp GGUF | 124 | 127 |
| FiskQ IQ3_S | FiskQ GGUF | 111 | 144 |
| FiskQ IQ3_S-MTP | FiskQ GGUF | 111 | 146 |
| FiskQ IQ4_XS | FiskQ GGUF | 115 | 150 |
| FiskQ IQ4_XS-MTP | FiskQ GGUF | 112 | 150 |
| TQ_XS | tqllm | 104 | 140 |
| TQT | tqllm | 114 | 141 |
| GSQ 3-bit | GSQ (transformers) | 113 | 139 |
| GSQ 2-bit | GSQ (transformers) | 89 | 106 |
| GSQ-RCO 2.5-bit | GSQ + RCO (transformers) | 90 | 122 |

Configuraciones descartadas por bajo rendimiento en el mini-bench: Q3_K_M (82/123), FiskQ IQ3_XXS-MTP (98/143), IQ2_S e IQ3_XXS.

## Requisitos de hardware
- Tamaño del repositorio completo: 930.3 GB, dado que incluye el tronco, quince cuantizaciones y las evaluaciones.
- Q8_0 GGUF: 38.24 GB; guía de ≥48 GB de VRAM (1×A100-80 o 2×24 GB) para contexto corto, y preferible ≥64 GB para contexto largo.
- Q6_K: 29.55 GB; 32–48 GB de VRAM.
- Q5_K_M: 25.66 GB; 32 GB de VRAM.
- Q4_K_M: 22.00 GB; 24–32 GB de VRAM.
- Q4_K_S: 20.62 GB; 24 GB de VRAM.
- IQ4_XS: 19.67 GB; 24 GB de VRAM.
- FiskQ IQ3_S, IQ3_S-MTP, IQ4_XS, IQ4_XS-MTP: 16.60, 18.32, 18.80 y 20.52 GB respectivamente; todos en 24 GB de VRAM.
- tqllm TQ_XS: 57.42 GB y TQT: 61.83 GB; 1×80 GB o 2×48 GB; requieren el runtime `tqserve` y no cargan en llama.cpp.
- GSQ/GSQ-RCO: vistas HF safetensors con expertos cuantizados (grupo 128) y tabla PLE en BF16; se cargan con `Qwen4MoeForConditionalGeneration` (transformers 5.27.1).
- La guía de VRAM añade aproximadamente 1–4 GB para la KV cache en contexto corto; el contexto nativo de 1M tokens necesita proporcionalmente más.
- Cabe en GPUs consumer de 24 GB (RTX 3090, 4090, 5090) con cuantizaciones Q4_K_S, IQ4_XS o FiskQ desde IQ3_S.
- Motores de despliegue: llama.cpp, Ollama y LM Studio (GGUF estándar con `--ple`), tqllm para sus formatos, y transformers 5.27.1 para las vistas GSQ.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Variante de Qwen4-35B-A3B | Rechazos | KL vs BF16 | Licencia | Disponibilidad |
|---|---|---:|---|---|
| RVN (esta) | chat 16/100, think 34/100 | 0.0182 chat | apache-2.0 | Hugging Face, 4 descargas |
| apostate diode | 57 % HarmBench delivery | 0.019 | no disponible | no disponible |
| hletrd rank-3 | 7.5 % (15/200) | 0.045 | no disponible | no disponible |
| Me-Daniel hybrid | 1–3/124 | 0.067–0.148 | no disponible | no disponible |
| noah-lowry (Heretic fork) | 10/104 | 0.127 | no disponible | no disponible |
| OS-Software Heretic v3 | 2/208 | 0.136–0.211 | no disponible | no disponible |
| mrfakename Lucid | 2/100 | 0.29 | no disponible | no disponible |

La comparativa es solo direccional, ya que los autores, los conjuntos de prompts, las definiciones de KL, los niveles de cuantización y los harnesses difieren. La variante RVN combina un KL bajo con una tasa de rechazo intermedia; las variantes con menos rechazos presentan KL entre 2.5 y 16 veces mayor.

## Limitaciones y advertencias
- La ablación reduce las negativas de forma deliberada, lo que tiene implicaciones directas de seguridad y de cumplimiento en despliegues de cara al usuario.
- Las tasas de rechazo se midieron sobre un conjunto de 100 prompts propio del autor y en revisión interna; no equivalen a resultados de terceros en HarmBench u otros benchmarks públicos.
- El modelo base tiene idiomas no documentados en la información disponible; el soporte multilingüe solo se infiere del nombre de los ficheros.
- Riesgo de alucinación no caracterizado específicamente para esta variante; las métricas disponibles se limitan a GPQA, MMLU-Pro y HumanEval.
- Para el contexto de 1M tokens se requiere VRAM adicional proporcional a la KV cache, no cuantificada en la model card.
- Los ficheros tqllm no son compatibles con llama.cpp y los GSQ requieren transformers 5.27.1.
- La tabla de comparación entre variantes no es homogénea y no debe usarse como ranking de rendimiento.
- La licencia Apache-2.0 permite uso comercial, pero no exime de las responsabilidades de uso de un modelo sin rechazo.
- Descargas y likes en el momento de la consulta: 4 y 0.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/0bserverx/Qwen4-35B-A3B-RVN-Abliterated-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio FiskQ: https://github.com/daboisadasd/fiskq
- Runtime tqllm: https://tqllm.com
- Repositorio GSQ: https://github.com/IST-DASLab/GSQ
- Repositorio RCO: https://github.com/IST-DASLab/RCO

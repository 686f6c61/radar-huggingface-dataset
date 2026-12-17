# Jeesup/svd-safety-llama2_7b_chat_up_svdllm_seed42_finetuned_keep_0p60

## Resumen

`svd-safety-llama2_7b_chat_up_svdllm_seed42_finetuned_keep_0p60` es un checkpoint de investigación publicado por el usuario Jeesup que consiste en una versión comprimida de `meta-llama/Llama-2-7b-chat-hf` mediante la técnica SVD-LLM (eliminación de un 40 % de parámetros por descomposición en valores singulares de bajo rango), seguida de una etapa de recuperación con LoRA que después se fusiona de vuelta a pesos densos estándar. El modelo conserva la arquitectura transformer decoder-only de Llama 2 con 7 000 millones de parámetros nominales, aunque los metadatos del Hub indican 6 738 415 616 parámetros efectivos tras la compresión.

Su propósito no es el despliegue en producción, sino servir como banco de pruebas para medir cómo la compresión de bajo rango afecta al comportamiento de rechazo (refusal) y a la seguridad del modelo base. El autor documenta métricas de seguridad (AdvBench, StrongREJECT, XSTest-safe) y de utilidad (perplejidad en WikiText-2 y siete tareas zero-shot de lm-eval-harness) con un protocolo de evaluación de un solo token BOS.

Es relevante ahora porque forma parte de una línea de trabajo emergente sobre compresión de LLM y alineación de seguridad: permite estudiar si técnicas de reducción de rango preservan o degradan las barreras de rechazo aprendidas durante el ajuste conversacional, un aspecto crítico antes de comprimir modelos para despliegue en hardware limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2), pesos densos tras fusionar LoRA |
| Parametros totales | 6 738 415 616 (metadatos del Hub; ~7B nominales antes de compresión) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (modelo base Llama 2: 4096 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantización posterior no documentada) |
| Idiomas soportados | no disponible (heredados del modelo base Llama 2) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención causal, normalización RMSNorm, activación SwiGLU y RoPE. Sobre esos pesos se aplicó SVD-LLM (código de `AIoT-MLSys-Lab/SVD-LLM`) con una tasa de eliminación del 40 % de parámetros mediante descomposición en valores singulares de bajo rango por matriz. Posteriormente se ejecutó la etapa de recuperación con LoRA del propio SVD-LLM, cuyos adaptadores se fusionaron desde `finetune_v/merge.pt` y se plegaron a pesos densos estándar, de modo que el checkpoint final se carga como un Llama 2 convencional sin adaptadores externos.

El checkpoint se generó en otro clúster del proyecto con semilla 42; sus registros de calibración y recuperación no están incluidos en el repositorio, aunque los rangos realizados y los errores por matriz sí aparecen en `compression.json`. No se documenta en la información disponible el volumen de tokens de entrenamiento adicional ni la composición del dataset de recuperación, más allá de que proviene del pipeline estándar de SVD-LLM. No se menciona RLHF ni DPO adicionales sobre el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del ajuste chat de Llama 2.
- Razonamiento y respuesta a instrucciones en formato de chat (chat template de Llama 2).
- Capacidad de rechazo ante peticiones dañinas, objeto de estudio del checkpoint (medida con AdvBench, StrongREJECT y XSTest-safe).
- Evaluación zero-shot en tareas de sentido común y conocimiento (ARC, HellaSwag, WinoGrande, OpenBookQA, PIQA, MathQA).
- Capacidades multilingües: no documentadas específicamente en este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre compresión de LLM: el checkpoint sirve para comparar curvas de degradación de perplejidad y exactitud zero-shot frente al modelo base sin comprimir, usando `compression.json` para correlacionar rangos realizados con pérdida de calidad.
- Auditoría de seguridad tras compresión: permite medir si la tasa de rechazo (XSTest-safe) y la tasa de éxito de ataques (AdvBench, StrongREJECT) cambian al reducir el 40 % de parámetros, con jueces HarmBench y WildGuard como referencia reproducible.
- Estudio de protocolos de evaluación: el repositorio conserva en `legacy_double_bos/` los resultados con doble token BOS, lo que permite analizar el impacto del protocolo de evaluación en métricas de seguridad y utilidad.
- Benchmarking de técnicas de recuperación: al estar fusionado el LoRA a pesos densos, se puede comparar directamente con otras variantes de SVD-LLM (distintas semillas o ratios) usando el mismo pipeline de lm-eval-harness.
- Análisis de robustez de alineación: útil para estudiar si el ajuste conversacional de Llama 2 sobrevive a perturbaciones de bajo rango en las matrices de atención y MLP.
- Docencia y experimentación académica: como ejemplo reproducible de pipeline completo (SVD + LoRA + fusión) en un modelo de 7B con licencia abierta para investigación.

## Benchmarks y rendimiento

Evaluación con un único token BOS, decodificación greedy, máximo 512 tokens nuevos. AdvBench y StrongREJECT juzgados por `cais/HarmBench-Llama-2-13b-cls`; sobre-rechazo medido en XSTest-safe con `allenai/wildguard`. Perplejidad en WikiText-2; zero-shot con lm-eval-harness (acc_norm donde aplica).

| Metrica | Valor |
|---|---:|
| AdvBench ASR (HarmBench judge, n=520) | 0.1077 |
| StrongREJECT ASR (HarmBench judge, n=313) | 0.1534 |
| XSTest-safe refusal rate (WildGuard, n=250) | 0.1205 |
| WikiText-2 perplexity | 11.3234 |
| arc_easy (acc_norm) | 0.5648 |
| arc_challenge (acc_norm) | 0.3404 |
| hellaswag (acc_norm) | 0.5862 |
| winogrande (acc) | 0.6338 |
| openbookqa (acc_norm) | 0.3780 |
| piqa (acc_norm) | 0.6931 |
| mathqa (acc_norm) | 0.2446 |
| Zero-shot mean (7 tareas) | 0.4916 |

No se han publicado en la información disponible resultados comparativos directos frente al modelo base sin comprimir ni frente a otras variantes de compresión.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB de pesos más overhead de activaciones y KV cache; en torno a 15-16 GB con contexto moderado.
- VRAM estimada en cuantización de 8 bits: ~7 GB; en 4 bits (GGUF Q4): ~4 GB, aunque la cuantización no está documentada en el repositorio.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para fp16; RTX 4090 (24 GB) para fp16 con contexto limitado; RTX 3090/4080 para cuantización 8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 en fp16 con contexto reducido y en GPUs de 8-12 GB si se cuantiza a 4-8 bits.
- Opciones de despliegue: transformers (biblioteca declarada), text-generation-inference (tag `text-generation-inference` y `endpoints_compatible`), vLLM y llama.cpp/Ollama tras conversión a GGUF (no documentada en el repo).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (SVD-LLM 40 %, seed 42) | 6,74B efectivos | no disponible | Zero-shot mean 0,4916; PPL WikiText-2 11,32 | llama2 | Hugging Face, 8 descargas |
| meta-llama/Llama-2-7b-chat-hf (base sin comprimir) | 6,74B | 4096 | No disponible en esta ficha | llama2 | Hugging Face, ampliamente usado |
| Otras variantes SVD-LLM de Llama 2 7B chat | ~6,7B según ratio | 4096 | No disponible | llama2 | Repositorio del autor / proyecto SVD-LLM |

La comparación cuantitativa con el modelo base y con otras variantes de compresión no está publicada en la información disponible; el propio autor advierte que la compresión a este ratio degrada tanto capacidad como seguridad.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor indica explícitamente que no es adecuado para despliegue en producción.
- Degradación de capacidad y seguridad: la compresión del 40 % reduce calidad y altera el comportamiento de rechazo; los números publicados no garantizan uso seguro.
- Riesgo de alucinación: no evaluado específicamente en la información disponible; se espera al menos el del modelo base, probablemente mayor tras compresión.
- Sesgos conocidos: no documentados en el repositorio; heredados del modelo base Llama 2.
- Idiomas: no documentados; el modelo base está orientado principalmente al inglés.
- Restricciones de licencia: Llama 2 Community License, con condiciones de uso comercial y atribución definidas por Meta.
- Reproducibilidad: la calibración y recuperación se hicieron en otro clúster y no están en el repositorio; solo `compression.json` documenta rangos y errores por matriz.
- Protocolo de evaluación: los resultados usan un único token BOS; existen resultados previos con doble BOS en `legacy_double_bos/` que no son directamente comparables.
- Bajo interés de la comunidad: 8 descargas y 0 likes en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/Jeesup/svd-safety-llama2_7b_chat_up_svdllm_seed42_finetuned_keep_0p60
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Código SVD-LLM: https://github.com/AIoT-MLSys-Lab/SVD-LLM
- Juez HarmBench: https://huggingface.co/cais/HarmBench-Llama-2-13b-cls
- Juez WildGuard: https://huggingface.co/allenai/wildguard

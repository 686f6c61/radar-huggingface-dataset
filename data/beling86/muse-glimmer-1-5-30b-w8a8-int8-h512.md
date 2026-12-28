# Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8-H512

## Resumen

Muse-Glimmer-1.5-30B-W8A8-INT8-H512 es una cuantización de precisión mixta del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario Beling86 en Hugging Face. Se trata de una variante solo de texto (text-only) que aplica cuantización W8A8 en INT8 combinada con una transformación ortogonal de bloque Hadamard de tamaño 512 (H_512) y GPTQ con factorización secuencial de Cholesky implementada en Triton.

El objetivo de esta ficha de cuantización es reducir la huella de memoria del modelo de 30.000 millones de parámetros manteniendo activaciones y pesos en 8 bits, a la vez que se preservan ciertas capas críticas en BF16 (embedding, normas, lm_head y sandwich norms) y se mantiene W8A16 con Marlin en las proyecciones o_proj y down_proj. La relevancia radica en la mejora medible frente a una cuantización SmoothQuant W8A8 previa, con divergencia KL media reducida de 0,021114 a 0,008228 y una tasa de acuerdo Top-1 del 98,33 %.

Al haber sido publicada el 28 de diciembre de 2026, no cuenta todavía con descargas ni likes, y la información pública disponible se limita a la model card del autor, los tags del repositorio y los metadatos de tamaño del repo (30,6 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas internas no disponibles; cuantización orientada a compressed-tensors y vLLM) |
| Parametros totales | No disponible (el ID indica 30B, dato sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W8A8 INT8 + Orthogonal Block Hadamard H_512 + Triton Sequential Cholesky GPTQ; W8A16 Marlin en o_proj y down_proj; capas en BF16 (embed_tokens, norm, lm_head, sandwich norms) |
| Idiomas soportados | No disponible |
| Licencia | other (licencia no concreta en la información disponible) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es meta-models/Muse-Glimmer-1.5-30B, una arquitectura de tipo transformer de aproximadamente 30.000 millones de parámetros según el nombre del checkpoint (el alcance del recuento de parámetros no está verificado en la metadata). Sobre él, Beling86 ha aplicado una cuantización post-entrenamiento (PTQ) con formato compressed-tensors compatible con vLLM en GPUs con capacidad de cómputo SM80 (A100 y superiores compatibles al menos con esa arquitectura).

La técnica combina tres elementos: primero, una transformación ortogonal de bloque Hadamard de dimensión 512 (H_512) para reducir los valores atípicos (outliers) antes de redondear a INT8; segundo, GPTQ con una factorización secuencial de Cholesky implementada en Triton, que ajusta secuencialmente los pesos para minimizar el error de cuantización; y tercero, una protección selectiva de ciertas capas en BF16 (embeddings, normas y lm_head) y un tratamiento diferencial W8A16 con kernels Marlin en las proyecciones o_proj y down_proj. No hay información sobre tokens de entrenamiento, composición del dataset ni procesos de RLHF/DPO, que corresponden al modelo base y no a esta cuantización.

## Capacidades

- Generación de texto solo en modalidad textual (el autor la describe explícitamente como "text-only").
- Razonamiento, código y matemáticas heredados del modelo base (capacidades concretas no verificadas en la información proporcionada).
- Cuantización orientada a inferencia en vLLM con kernels sm80.
- Compatibilidad con compressed-tensors y, presumiblemente, con el ecosistema vLLM/DeepSparse según los tags.
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información.
- Capacidades multilingües: no disponible.
- Modo de pensamiento (thinking), visión o audio: no indicado; solo se confirma modalidad textual.

## Casos de uso

- Despliegue en vLLM sobre GPUs A100/L40S/RTX 6000 Ada con SM80: la cuantización W8A8 reduce el tamaño de los pesos a 8 bits y los tags indican compatibilidad con vLLM en arquitectura sm80, permitiendo servir el modelo con menor memoria que su variante BF16.
- Inferencia en servidores con VRAM limitada: al recomprimir pesos a INT8 con divergencia KL media de 0,008228 frente al profesor BF16, es adecuado para entornos donde no cabe la versión original de ~60 GB (30B a BF16).
- Comparación y evaluación de métodos de cuantización: el repo incluye métricas de KL full-vocab y PPL (7,184 → 7,174) útiles como referencia para validar nuevos esquemas PTQ.
- Prototipado de asistentes de razonamiento y código con coste de memoria reducido: reutilizando las capacidades del modelo base Muse-Glimmer-1.5-30B sin re-entrenar.
- Investigación en transformaciones ortopédicas (Hadamard) y GPTQ secuencial: el código y la técnica (Triton + Cholesky) son aplicables como caso de estudio para cuantizar modelos de ~30B.
- Pipelines de generación de texto en producción con cuantización de activaciones y pesos: el formato compressed-tensors es consumido directamente por motores como vLLM, simplificando la integración.

## Benchmarks y rendimiento

Los únicos datos de calidad de cuantización en la model card son los siguientes (divergencia KL full-vocab frente al profesor BF16, 24x1024 + 4x4096):

| Métrica | SmoothQuant W8A8 previo | H_512 + GPTQ W8A8 |
|---|---:|---:|
| KL media (±SEM) | 0,021114 ± 0,001005 | 0,008228 ± 0,000629 |
| KL mediana | 0,001014 | 0,000278 |
| P99 / P99.9 | 0,3691 / 3,2363 | 0,0876 / 1,4063 |
| Acuerdo Top-1 | 96,99 % | 98,33 % |
| Perplejidad (BF16 → Quant) | 7,184 → 7,181 | 7,184 → 7,174 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 30B parámetros en 8 bits ≈ 30 GB de pesos; con overhead de KV cache y activaciones, se espera un consumo de aproximadamente 35-40 GB para contextos moderados (cálculo derivado del tamaño en el nombre del checkpoint, no verificado).
- GPUs recomendadas: A100 40GB/80GB, H100, L40S, RTX 6000 Ada (todas SM80 o superiores, requisito de los kernels sm80). También L4/RTX 6000 Ada para 24-48 GB si se ajusta el contexto.
- En GPU de consumo: RTX 4090 (24 GB) no cabe con los pesos completos en W8A8 (~30 GB); requeriría una cuantización adicional (p. ej., 4 bits) no disponible en este repo.
- Opciones de despliegue: vLLM (tag explícito), compressed-tensors como formato de carga. No se indica compatibilidad directa con llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles (no publicados por el autor).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8-H512 | ~30B (no verificado) | no disponible | other | Hugging Face, 0 descargas |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B (no verificado) | no disponible | no disponible | Hugging Face |
| SmoothQuant W8A8 previo (referencia en la model card) | ~30B | no disponible | no disponible | no disponible |

No se dispone de más modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia "other" sin texto de licencia concreto en la información disponible; verificar términos comerciales antes de usar en producción.
- La metadata indica que el alcance del recuento de parámetros no está verificado; el "30B" proviene del ID y no de un conteo real.
- Al hacer inferencia con cuantización W8A8, la degradación de calidad es medible: KL media 0,008228 y acuerdo Top-1 del 98,33 %, es decir, ~1,67 % de discrepancias Top-1 frente al BF16, lo que puede ser relevante en tareas sensibles (código, matemáticas).
- Los kernels están etiquetados como sm80: GPUs anteriores a Ampere (p. ej., V100, T4 en sm75) no están soportadas por esta cuantización.
- Solo modalidad de texto (text-only).
- Idiomas soportados, contexto máximo y sesgos conocidos: no disponibles en la información pública.
- El repositorio tiene 0 descargas y 0 likes, por lo que la comunidad no ha validado aún el comportamiento en producción.
- La model card menciona una "etiqueta" de razonamiento implícita en el modelo base, sin detalles; no hay documentación de etiquetas think en la información proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/Beling86/Muse-Glimmer-1.5-30B-W8A8-INT8-H512
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio de compressed-tensors (formato de pesos referenciado en los tags): https://github.com/vllm-project/compressed-tensors
- vLLM (motor de inferencia referenciado en los tags): https://github.com/vllm-project/vllm

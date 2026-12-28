# Akahsizrr/Eidos

## Resumen

Eidos es un modelo de lenguaje post-entrenado de 4.169.800.704 parámetros (4,17B) desarrollado por Akahsizrr, construido como un fine-tune sobre la base Nanbeige4.3-3B. Su arquitectura es un transformer con bucles recurrentes (looped transformer): 22 capas físicas recorridas dos veces, lo que da 44 capas lógicas efectivas. El modelo está especializado en la generación de kernels GPU autónomos en CUDA C++ (`sm_80`) y Triton puro (`@triton.jit`), con la restricción de no recurrir a `torch.compile`, `torch._inductor` ni operaciones de PyTorch en modo eager como respaldo.

La relevancia del modelo reside en su enfoque de evaluación: el autor publica `ichor_kernel_eval_v1`, un conjunto de 135 tareas con verificación estricta de AST, compilación aislada y validación numérica sobre cinco entradas aleatorias, además de mediciones de tiempo con eventos CUDA en una A100-SXM4-40GB. Según los datos de la model card, el modelo alcanza una tasa de compilación del 48,1% y una tasa de acierto del 23,7% en modo solo, frente al 9,6% y 1,5% respectivamente de su modelo base Nanbeige4.3-3B.

El modelo se distribuye en formato safetensors en BF16 (8,4 GB de repositorio) bajo licencia Apache 2.0, con una variante GGUF cuantizada (KLDQ-v4) publicada en un repositorio separado. No se declaran idiomas soportados en los metadatos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con bucles recurrentes (22 capas fisicas x 2 bucles = 44 capas logicas) |
| Parametros totales | 4.169.800.704 (4,17B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (pesos principales); GGUF KLDQ-v4 en repositorio separado |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en variante aparte |

## Arquitectura y entrenamiento

La arquitectura es un transformer con bucles recurrentes: 22 capas físicas se ejecutan dos veces, generando 44 capas lógicas efectivas, en precisión BF16. El modelo parte de Nanbeige4.3-3B como base y se post-entrena con técnicas de reinforcement learning, según las etiquetas de la model card. También se menciona un modo de inferencia en enjambre (swarm) con subagentes paralelos especializados (Swarm-4 y Swarm-8), que colaboran en la generación y comparten el mismo pipeline de verificación sin oráculo.

No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni el uso concreto de RLHF o DPO más allá de la etiqueta `reinforcement-learning`. La innovación técnica destacable es el esquema de bucles recurrentes combinado con un post-entrenamiento orientado a la generación de kernels GPU con restricciones anti-trampa: se rechazan por AST el uso de `torch.compile`, `torch._inductor`, definiciones CUDA o Triton fantasma y operaciones de respaldo de PyTorch dentro de `ModelNew.forward`.

## Capacidades

- Generación de kernels CUDA C++ para arquitectura `sm_80`, incluyendo operadores individuales (multiplicación de matrices, normalizaciones, activaciones, reducciones, convoluciones, pooling) y pipelines fusionados de múltiples operadores.
- Generación de kernels Triton puros con `@triton.jit` y verificación estricta de lanzamiento.
- Generación de primitivas modernas de entrenamiento e inferencia en BF16: RMSNorm forward/backward, SwiGLU/GeGLU forward/backward, RoPE split-half, FlashAttention decode/forward, GEMV INT4, AdamW INT8, pérdidas GRPO/PPO, entropía cruzada con softmax online y scan inclusivo.
- Depuración y optimización de kernels CUDA/Triton: corrección de condiciones de carrera en memoria compartida, cargas fuera de rango, desbordamientos NaN, strides y máscaras incorrectos y carreras atómicas.
- Razonamiento multi-paso y modo enjambre (Swarm-4, Swarm-8) con subagentes paralelos especializados.
- Generación de código en Python con la clase `ModelNew(nn.Module)` como interfaz de integración.
- Capacidades conversacionales y de generación de texto general, según las etiquetas del modelo.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Generación de kernels CUDA para entrenamiento de LLM: el modelo puede producir primitivas como RMSNorm forward/backward, SwiGLU/GeGLU y FlashAttention decode/forward para `sm_80`, lo que resulta adecuado para equipos que necesitan acelerar operaciones de entrenamiento sin depender de `torch.compile`.
- Sustitución de operaciones lentas en pipelines de PyTorch: dado que el modelo genera kernels que deben superar a PyTorch eager (criterio `Fast@1` con speedup > 1,0x), se puede emplear para reescribir operadores de referencia y reducir el tiempo de ejecución en producción.
- Depuración automatizada de kernels existentes: la suite de Kernel Debug & Opt incluye tareas reales de corrección de carreras en memoria compartida, cargas fuera de rango y desbordamientos NaN; el modelo puede aplicarse a la revisión de kernels propios con esos fallos.
- Generación de kernels Triton para portabilidad: con 6,7% de acierto en TritonBench-V en modo solo y 10,0% en Swarm-8, el modelo es adecuado para prototipar kernels `@triton.jit` que deban ejecutarse sin dependencias de CUDA C++.
- Optimización de kernels de referencia lentos: el modelo puede reescribir implementaciones correctas pero ineficientes, aprovechando su entrenamiento en tareas de optimización de kernels de referencia.
- Evaluación comparativa de modelos generadores de código GPU: el pipeline `ichor_kernel_eval_v1` descrito en la model card permite reproducir la evaluación de otros modelos bajo las mismas condiciones (135 tareas, verificación AST, cinco comprobaciones numéricas aleatorias y medición con eventos CUDA).
- Inferencia en modo enjambre para tareas complejas: con Swarm-8 se obtiene un 28,0% en Ichor A100 Suite y un 10,0% en TritonBench-V, lo que lo hace adecuado para escenarios donde se pueden lanzar varios subagentes en paralelo y filtrar resultados con un verificador estricto.

## Benchmarks y rendimiento

Resultados de `ichor_kernel_eval_v1` (135 tareas, misma configuración de decodificación, A100-SXM4-40GB, BF16):

| Modelo | Modo | Overall Score | Pass Rate | Fast@1 (>1,0x) | Compile Rate | Truncation | KernelBench L1 | KernelBench L2 | TritonBench-V | Ichor A100 | Kernel Debug & Opt |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Eidos Swarm-4 (mejor checkpoint) | Swarm-4 | 62,2 | 25,9% | 11,8% | 48,1% | 0,0% | 43,3% | 13,3% | 6,7% | 24,0% | 50,0% |
| Eidos (final v1 soup) | Solo | 61,9 | 23,7% | 12,6% | 48,1% | 0,0% | 40,0% | 10,0% | 6,7% | 20,0% | 50,0% |
| Eidos Swarm-8 (final v1 soup) | Swarm-8 | 60,5 | 23,7% | 12,6% | 45,9% | 0,7% | 33,3% | 10,0% | 10,0% | 28,0% | 45,0% |
| LiquidAI/LFM3-1.7B | Solo | 12,1 | 8,2% | 3,7% | 11,1% | 18,5% | 6,7% | 23,3% | 0,0% | 0,0% | 10,0% |
| LiquidAI/LFM2.5-24B-A2B (Q8_0) | Solo | -8,9 | 0,0% | 0,0% | 0,0% | 14,8% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| Nanbeige4.3-3B (base) | Solo | -39,7 | 1,5% | 0,7% | 9,6% | 83,7% | 0,0% | 0,0% | 0,0% | 0,0% | 10,0% |
| nvidia/Dory2.0-4B (BF16) | Solo | -50,2 | 0,0% | 0,0% | 0,0% | 83,7% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |
| XHToken/Spark-X2.6-4B (BF16) | Solo | -60,0 | 0,0% | 0,0% | 0,0% | 100,0% | 0,0% | 0,0% | 0,0% | 0,0% | 0,0% |

Nota de la model card: los pesos publicados corresponden al checkpoint `final v1 soup` (61,9 en modo solo, 60,5 en Swarm-8). La barra de 62,2 y 25,9% de tasa de acierto corresponde al checkpoint de evaluación Swarm-4 previo a la fusión final de pesos.

Fórmula del score compuesto empleada en la evaluación: `overall_score = 100 × (1,40 × correct_rate + 0,90 × fast_1 + 0,25 × compile_rate + 0,06 × min(geomean_speedup, 2,5) − 0,60 × truncation_rate)`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4,17B parámetros en BF16 el peso ronda los 8,4 GB, por lo que se necesita al menos esa cantidad más overhead de contexto.
- GPU recomendadas: la evaluación se realizó en NVIDIA A100-SXM4-40GB (`sm_80`, BF16). El modelo está orientado a kernels `sm_80`, lo que incluye A100 y GPUs compatibles con esa arquitectura.
- GPU de consumo: no disponible; no se indica compatibilidad con RTX 4090 u otras GPUs consumer.
- Opciones de despliegue: librería `transformers`; existe una variante GGUF (KLDQ-v4) publicada en `Akahsizrr/Eidos-KLDQ-v4-GGUF`, lo que abre la puerta a `llama.cpp` y derivados. No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. La evaluación mide tiempos con eventos CUDA y reporta porcentajes de kernels más rápidos que PyTorch eager (Fast@1 de 11,8% a 12,6%), pero no publica valores absolutos de latencia o throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall Score (ichor) | Pass Rate | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Eidos (final v1 soup) | 4,17B | No disponible | 61,9 (Solo) / 60,5 (Swarm-8) | 23,7% | Apache 2.0 | Hugging Face |
| Nanbeige4.3-3B (base) | No disponible | No disponible | -39,7 | 1,5% | No disponible | Hugging Face |
| LiquidAI/LFM3-1.7B | 1,7B | No disponible | 12,1 | 8,2% | No disponible | Hugging Face |
| nvidia/Dory2.0-4B | 4B | No disponible | -50,2 | 0,0% | No disponible | Hugging Face |
| XHToken/Spark-X2.6-4B | 4B | No disponible | -60,0 | 0,0% | No disponible | Hugging Face |

La comparativa se limita a los modelos incluidos en la tabla de la model card; no se dispone de datos de contexto, licencia ni otros benchmarks para los modelos externos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible de forma explícita; la evaluación anti-trampa rechaza kernels que no compilan o que no superan las comprobaciones numéricas, pero no se documenta el comportamiento fuera del dominio de kernels GPU.
- Limitaciones de contexto o idioma: la longitud de contexto no está declarada y los idiomas soportados figuran como no disponibles. La evaluación usa hasta 12.288 tokens en Tier 0 y 20.480 en Tier 1, pero no se confirma que esa sea la ventana nativa.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribución y aviso de licencia.
- Caveats para producción: el modelo está especializado en un dominio muy concreto (kernels CUDA/Triton para `sm_80`) y las métricas publicadas son del autor sin verificación independiente. El checkpoint publicado es `final v1 soup`, con rendimiento inferior al checkpoint Swarm-4 de evaluación (61,9 frente a 62,2). Las tasas de acierto absolutas son bajas (23,7% en modo solo), por lo que en producción conviene combinarlo con un verificador estricto y no asumir corrección sin compilación y validación numérica. El modelo base declara 3B en su nombre pero los metadatos del Hub reportan 4.169.800.704 parámetros totales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Akahsizrr/Eidos
- Variante GGUF cuantizada: https://huggingface.co/Akahsizrr/Eidos-KLDQ-v4-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Gráfico de benchmarks referenciado en la model card: `./benchmark_chart.png` (ruta relativa dentro del repositorio)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.

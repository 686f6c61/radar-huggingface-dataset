# EmotionMachine/PyraLM-100M

## Resumen

PyraLM-100M es un modelo de lenguaje causal decoder-only en inglés de 99.546.839 parámetros, desarrollado por EmotionMachine y entrenado desde cero. Utiliza una arquitectura propia denominada PyraLMNext de 18 capas, con un vocabulario de 16.384 tokens y una longitud de contexto nativa de 2.048 tokens. Se distribuye como checkpoint de investigación bajo licencia MIT, con pesos en safetensors y código de arquitectura personalizado.

El modelo se presenta explícitamente como un checkpoint de investigación cuyo envío a leaderboards ha sido retirado. Según la model card, el autor aplicó post-entrenamiento contrastivo/generativo orientado a tareas después del preentrenamiento, y reconoce que la optimización excesiva sobre las puntuaciones de leaderboards públicos no se tradujo en mejoras sobre conjuntos ocultos independientes. En concreto, el modelo no superó los conjuntos ocultos de BETU y el autor retiró voluntariamente su envío al Open SLM Leaderboard.

Por tanto, PyraLM-100M es relevante no como modelo de producción sino como artefacto de investigación sobre arquitecturas de modelos de lenguaje pequeños (SLM). Su interés técnico reside en las decisiones de diseño: GQA con 10 cabezas de consulta y 2 de clave/valor, QK-Norm, compuertas de salida por cabeza, RoPE parcial, atención residual por bloques y mecanismos de mezcla local como TokenSmear y Canon A/C.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | PyraLMNext, transformer decoder-only de 18 capas |
| Parámetros totales | 99.546.839 (embeddings de entrada/salida atados) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Dimensión oculta | 640 |
| Atención | GQA: 10 cabezas de consulta, 2 de clave/valor, head_dim 64; QK-Norm y compuerta de salida por cabeza; ventana local de 16 en la capa 0 |
| FFN SwiGLU | Anchura 2.080 en las 5 primeras capas; 2.048 en las 13 restantes |
| Codificación posicional | RoPE parcial, fracción 0,5, theta 10.000 |
| Tokenizador | BPE a nivel de byte personalizado, vocabulario 16.384; PAD=0, EOS=1, sin BOS ni inserción automática de BOS/EOS |
| Checkpoint | Una única trayectoria de entrenamiento; sin fusión de pesos, EMA ni SWA |
| SHA-256 de pesos | `76770738ad9aa8318a4b54aa2db2a82c11ef86a2fa2318228c0f203db58736a2` |
| Tamaño del repositorio | 0,8 GB |

## Arquitectura y entrenamiento

PyraLM-100M es un transformer decoder-only de 18 capas con inferencia de una sola pasada: cada capa se ejecuta una vez y no emplea capas recurrentes ni búsqueda MCTS. La atención usa GQA con 10 cabezas de consulta y solo 2 de clave/valor (head_dim 64), lo que reduce el coste de caché KV. Incorpora QK-Norm y una compuerta de salida por cabeza, además de una ventana de atención local de 16 en la capa 0. La FFN SwiGLU tiene anchura 2.080 en las cinco primeras capas y 2.048 en las trece restantes.

El modelo incluye varias innovaciones de mezcla residual y local: Peri-LN, Block AttnRes sobre bloques de 3 capas, Layer-0 Value Residual, TokenSmear y un mecanismo causal de enmascaramiento de documento denominado Canon A/C (k=4). La codificación posicional es RoPE parcial con fracción 0,5 y theta 10.000. El tokenizador es un BPE a nivel de byte de 16.384 entradas, sin token BOS y sin inserción automática de BOS/EOS.

Según la model card, el modelo fue preentrenado desde cero y después recibió un post-entrenamiento de objetivos mixtos (contrastivo/generativo) orientado a tareas. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron RLHF o DPO. El checkpoint publicado corresponde a una única trayectoria de entrenamiento, sin fusión de pesos, EMA ni SWA.

## Capacidades

- Generación de texto en inglés: continuación de texto y generación autoregresiva con contexto nativo de 2.048 tokens.
- Razonamiento de sentido común a pequeña escala: evaluado en HellaSwag, ARC-Easy, ARC-Challenge y PIQA.
- Aritmética básica: evaluado en el conjunto ArithMark-3.0 con un 69,1 de acc_norm reportado por el autor.
- Modelo base para investigación en arquitecturas SLM: pensado para estudiar decisiones de diseño como GQA, RoPE parcial o mecanismos de mezcla local.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no; solo inglés.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Investigación sobre arquitecturas de modelos pequeños: el modelo permite reproducir y analizar decisiones concretas de diseño (GQA 10/2, QK-Norm, RoPE parcial al 0,5, Block AttnRes) en un presupuesto de ~100M de parámetros, útil para estudiar el equilibrio entre capacidad y coste.
- Estudio de tokenizadores de vocabulario reducido: su BPE de 16.384 entradas sin BOS permite analizar el impacto del vocabulario y de las convenciones de tokens especiales en modelos pequeños.
- Experimentos de post-entrenamiento y sobreajuste a benchmarks: el propio autor documenta que el ajuste orientado a leaderboards no generalizó a conjuntos ocultos, lo que lo convierte en un caso de estudio sobre metodología de evaluación.
- Generación de texto de bajo coste en inglés: con ~100M de parámetros y contexto de 2.048 tokens, puede ejecutarse en CPU o GPUs de gama baja para tareas de continuación de texto no críticas.
- Baseline en comparativas de SLM: sirve como referencia reproducible (SHA-256 de pesos publicado) frente a otros modelos de menos de 100M de parámetros en tareas de sentido común.
- Docencia y experimentación con transformers personalizados: al requerir `trust_remote_code` y código propio, es útil para practicar la carga de arquitecturas no estándar en Hugging Face.

## Benchmarks y rendimiento

Resultados declarados por el autor (evaluación FP32, 0-shot, no verificados de forma independiente):

| Benchmark | Métrica | Valor |
|---|---|---|
| HellaSwag (validation) | acc_norm | 42,621 |
| ARC-Easy (test) | acc_norm | 65,3199 |
| ARC-Challenge (test) | acc_norm | 37,4573 |
| PIQA (validation) | acc_norm | 69,4233 |
| ArithMark-3.0 (test) | acc_norm | 69,1 |

Además, la model card indica una puntuación de 45,87 en el runner público de BETU (45,87 en BETU Overall), que el autor describe como resultado reproducible del runner público y no como resultado aceptado en leaderboard, ya que el modelo no superó los conjuntos ocultos de BETU. El agregado completo del Open SLM Leaderboard (II/AM4) queda en blanco en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en FP32, los ~99,5M de parámetros ocupan aproximadamente 0,4 GB de pesos; en FP16/BF16, unos 0,2 GB. La caché KV es reducida gracias a GQA (2 cabezas KV), por lo que el consumo total se mantiene muy por debajo de 1 GB en la mayoría de configuraciones.
- GPU recomendadas: cualquier GPU moderna es suficiente; no requiere A100 ni H100. Una RTX 4090, RTX 3090 o incluso GPUs de gama de entrada (GTX 1660, RTX 3050) cubren holgadamente la inferencia.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer e incluso en CPU.
- Opciones de despliegue: la librería indicada es transformers, con arquitectura personalizada (`custom_code`), por lo que se requiere `trust_remote_code=True`. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible; la conversión a GGUF no está documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

La model card incluye una comparativa dentro de la familia PyraLM y frente a pares de 50M ≤ parámetros < 100M en el Open SLM Leaderboard. Los datos disponibles:

| Modelo | Parámetros | Contexto | BETU Overall | Licencia |
|---|---:|---:|---:|---|
| PyraLM-100M | 99,55M | 2.048 | 45,87 | MIT |
| PyraLM-50M | 49,81M | 1.024 | 35,64 | MIT (según familia) |
| PyraLM-10M-v2 | 9,97M | 1.024 | 27,21 | MIT (según familia) |
| PyraLM-10M | 9,99M | 512 | 22,55 | MIT (según familia) |
| PyraLM-3M | 2,97M | 1.024 | 14,59 | MIT (según familia) |

No se dispone en la información proporcionada de puntuaciones detalladas de modelos pares externos (por ejemplo, de la franja 50M–100M del Open SLM Leaderboard) más allá de la referencia a que la tabla de la model card los incluye. Para comparativas con alternativas externas de la misma categoría: no disponible.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor retiró voluntariamente el envío al Open SLM Leaderboard y el modelo no superó los conjuntos ocultos de BETU; no debe tratarse como un modelo validado para producción.
- Sobreajuste a benchmarks públicos: la model card reconoce que las ganancias en tareas públicas no se tradujeron a evaluaciones ocultas independientes, lo que sugiere un riesgo de sobreajuste metodológico.
- Solo inglés: no hay soporte multilingüe declarado.
- Contexto corto: 2.048 tokens nativos, insuficiente para tareas de documento largo o conversaciones extensas.
- Tokenizador sin BOS y sin inserción automática de BOS/EOS: requiere gestión manual de tokens especiales (PAD=0, EOS=1), lo que puede provocar comportamientos inconsistentes si se integra sin cuidado.
- Arquitectura personalizada: exige `trust_remote_code=True` y limita la portabilidad a herramientas estándar (vLLM, llama.cpp, Ollama no confirmados).
- Riesgo de alucinación: inherente a un modelo de ~100M de parámetros entrenado desde cero; la calidad factual será limitada.
- Sesgos: no documentados en la información disponible, pero al ser un modelo pequeño entrenado con datos no especificados, es probable que herede sesgos del corpus, que no se detalla.
- Licencia MIT: permite uso comercial, pero al tratarse de un checkpoint de investigación sin validación en conjuntos ocultos, el uso comercial conlleva riesgo de calidad no evaluada.
- Sin datos de entrenamiento publicados: no se especifican tokens, composición del dataset ni proceso de alineación (RLHF/DPO), lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/EmotionMachine/PyraLM-100M
- Colección de la familia PyraLM: https://huggingface.co/collections/EmotionMachine/pyralm-6b19157f5cf447a70addb1a0
- ModelScope (espejo): https://modelscope.cn/models/Lazyshu/PyraLM-100M
- Discusión de BETU sobre el modelo: https://huggingface.co/spaces/BananaMind/BETU-SLM-Leaderboard/discussions/53
- Envío retirado al Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard/discussions/383

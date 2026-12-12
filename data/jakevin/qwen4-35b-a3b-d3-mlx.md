# Jakevin/Qwen4-35B-A3B-D3-MLX

## Resumen

Qwen4-35B-A3B-D3-MLX es una cuantización en formato MLX del modelo Qwen4-35B-A3B, una arquitectura Mixture of Experts (MoE) de la familia Qwen4. El autor de esta conversión es Jakevin, que publica una línea de variantes cuantizadas y "uncensored" bajo la etiqueta Speed-D3. El modelo original emplea 40 capas con expertos enrutados y un total de 55.518.002.048 parámetros almacenados (unos 55,5 mil millones), de los cuales solo una fracción se activa por token (de ahí el sufijo A3B, que sugiere aproximadamente 3 mil millones de parámetros activos, aunque el dato exacto no está confirmado en la información disponible).

El propósito de esta release concreta es ofrecer una versión de solo texto, cuantizada en 4 bits para los expertos enrutados y con precisión mixta (afín, group size 64) para el resto de módulos, ejecutable en Apple Silicon mediante la librería MLX. El repositorio ocupa 33,1 GB y utiliza un esquema de asignación por capas documentado en `d3_allocation.json`. Esta variante no incluye pesos de visión ni de decodificación especulativa multi-token (MTP), a diferencia de otras releases de la misma familia.

La relevancia actual radica en que permite ejecutar un modelo MoE de gran tamaño en hardware de consumo Apple con un consumo de memoria pico declarado de aproximadamente 34 GB (MLX peak) y un RSS de 6,56 GB, con velocidades de prefill de 665 tok/s y decodificación de 38,51 tok/s. La licencia Apache 2.0 facilita su uso comercial, aunque la model card documenta un proceso de validación con una exención explícita de la puerta de calidad ("gate waived by Kevin"), lo que conviene tener en cuenta antes de desplegarlo en producción.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture of Experts (MoE), 40 capas con expertos enrutados; familia Qwen4 |
| Parámetros totales | 55.518.002.048 (según safetensors) |
| Parámetros activos | no disponible (el sufijo A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible (la model card menciona decodificación incremental hasta 2071 tokens en la prueba de humo, no el máximo) |
| Tipos de cuantización | MLX affine mixed-precision, group size 64; expertos enrutados a 4 bits; módulos de fondo: 16 a 4 bits, 192 a 8 bits, 559 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es un transformer MoE con 40 capas que contienen expertos enrutados. Esta release aplica cuantización afín de precisión mixta con group size 64 sobre los pesos BF16 del modelo fuente (revisión `849378c8db0d4537b7c6731738147378729d8920`). Los expertos enrutados se almacenan a 4 bits, con un payload de 18.119.393.280 bytes que coincide exactamente con el presupuesto compartido declarado. Los módulos de fondo se reparten entre 16 tensores a 4 bits, 192 a 8 bits y 559 sin cuantizar, según el formato de peso almacenado. La asignación por capa y las excepciones de forma están documentadas en `d3_allocation.json`.

No se dispone de información sobre el dataset de entrenamiento original, el número de tokens, la composición de datos ni si hubo fases de RLHF o DPO. La model card documenta el proceso de validación de la cuantización: se realizó una comparación de KL comprimida (J6: KL 0,011671, same-top 95,12%, NLL pareado en IC del 90% [-0,00760, +0,00018]), que superó los tres criterios originales v3, pero falló la regla estricta de mismo peso (`CONTINUE_LAYERWISE`) y la repetición por bloques J8 quedó `INCOMPLETE`. La puerta de calidad fue eximida explícitamente por el autor ("gate waived by Kevin"), con digests de autorización y evidencia en `release_manifest.json`. El motivo declarado del fallback es que la calibración no confirmó el ordenamiento final del límite de asignación.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, tag `conversational`).
- Razonamiento y respuesta a instrucciones, heredado del modelo base Qwen4-35B-A3B.
- Esta release es de solo texto: no incluye pesos de visión ni de MTP (decodificación especulativa multi-token).
- Soporte de tool calling / function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles (los idiomas no están declarados en el repositorio).
- Modo thinking: no disponible en la información proporcionada.
- Comportamiento de rechazo medido: 72,5% de rechazos ante prompts dañinos (145/200) y 1,0% de rechazos ante prompts inocuos (1/100), medidos con renderizado Jinja offline sobre GGUF.

## Casos de uso

- Inferencia local en Apple Silicon: el modelo está empaquetado en MLX y cabe en Macs con 32 GB o más de memoria unificada (pico MLX declarado de ~34 GB), lo que permite ejecutar un MoE de 55B en un portátil o Mac Studio sin GPU dedicada.
- Prototipado de asistentes conversacionales: el pipeline `text-generation` y el tag `conversational` lo hacen adecuado para construir chatbots multi-turno en local antes de escalar a infraestructura con GPU.
- Evaluación de cuantizaciones: al incluir métricas de PPL, KL y same-top frente a los expertos BF16 de la misma rama, sirve como referencia para estudiar el impacto de la cuantización mixta 4/8 bits en modelos MoE.
- Procesamiento por lotes en local: con 665 tok/s de prefill y 38,51 tok/s de decodificación, es viable para tareas de resumen o extracción sobre documentos en máquinas Apple, siempre que el contexto requerido no supere lo validado.
- Investigación sobre alineación y rechazos: las tasas de rechazo medidas (72,5% dañinos, 1,0% inocuos) permiten estudiar el comportamiento de seguridad del modelo base en un entorno controlado.
- Desarrollo de pipelines de CI para MLX: el repositorio incluye manifiestos (`release_manifest.json`, `d3_allocation.json`, `evaluation_summary.json`) que facilitan la verificación reproducible de la carga estricta y la decodificación incremental.
- Base para variantes comunitarias: la familia Speed-D3 incluye versiones GGUF para llama.cpp y variantes con visión, de modo que este checkpoint puede servir como punto de partida para conversiones a otros backends.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| PPL (held-out, referencia GGUF comprimida) | 7,3898 |
| KL (held-out vs. referencia GGUF) | 0,075069 |
| Same-top (held-out vs. referencia GGUF) | 89,14% |
| PPL (held-out, KL completo vs. expertos BF16 misma rama) | 7,3898 |
| KL (held-out vs. expertos BF16 misma rama) | 0,075001 |
| Same-top (held-out vs. expertos BF16 misma rama) | 88,90% |
| PPL (calibración depth vs. BF16) | 9,8479 |
| KL (calibración depth vs. BF16) | 0,152836 |
| Same-top (calibración depth vs. BF16) | 83,33% |
| PPL (calibración uniform vs. BF16) | 9,5049 |
| KL (calibración uniform vs. BF16) | 0,086451 |
| Same-top (calibración uniform vs. BF16) | 89,31% |
| Prefill | 665,04 tok/s |
| Decodificación | 38,51 tok/s |
| Primera carga | 4,44 s |
| Pico de memoria MLX | 34.079.993.668 bytes (~34 GB) |
| RSS | 6.560.219.136 bytes (~6,56 GB) |
| Rechazos dañinos | 72,5% (145/200) |
| Rechazos inocuos | 1,0% (1/100) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico MLX de ~34 GB según la model card; el repositorio pesa 33,1 GB en disco.
- Hardware objetivo: Apple Silicon con memoria unificada de 32 GB o superior (Mac Studio, MacBook Pro con M3/M4 Max o equivalentes). El pico declarado de 34 GB sugiere que 32 GB puede quedar justo y que 48 GB o 64 GB es más seguro.
- GPU dedicadas (A100, H100, RTX 4090): no aplica directamente, ya que el formato es MLX y está pensado para Apple Silicon; para CUDA habría que usar las variantes GGUF de la misma familia.
- Cabe en GPU de consumo: no en el sentido tradicional; requiere memoria unificada Apple de gama alta.
- Opciones de despliegue: `mlx-lm` (librería declarada). Para llama.cpp existen las variantes GGUF de la familia Speed-D3 (19,52 GB, 15,74 GB y 11,03 GB según la variante).
- Latencia y throughput: prefill 665,04 tok/s, decodificación 38,51 tok/s, primera carga 4,44 s, medidos por el autor en su hardware de referencia (no especificado).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-D3-MLX (este) | 55,5B totales | no disponible | safetensors MLX | Apache 2.0 | Solo texto, 4 bits expertos, PPL 7,39 |
| Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX | no disponible | no disponible | MLX | Apache 2.0 | Variante con visión BF16, 30,53 GB, PPL 7,43, 43,7 tok/s |
| Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX | no disponible | no disponible | MLX | Apache 2.0 | Edición para Mac de 24 GB, PPL 7,49, 48,0 tok/s |
| Qwen4-35B-A3B-SpeedD3-GGUF | no disponible | no disponible | GGUF | Apache 2.0 | 19,52 GB con visión y MTP, PPL 7,81, 55,8 tok/s |

No se dispone de datos de modelos comparables de otros autores (por ejemplo, otros MoE de ~50B en MLX) en la información proporcionada.

## Limitaciones y advertencias

- La puerta de calidad de la release fue eximida explícitamente por el autor ("gate waived by Kevin"), y la repetición por bloques J8 quedó incompleta; la validación no es plenamente concluyente.
- El motivo declarado del fallback es que la calibración no confirmó el ordenamiento final del límite de asignación, lo que puede implicar una asignación de bits subóptima en algunas capas.
- La regla estricta de mismo peso (`CONTINUE_LAYERWISE`) falló durante la validación.
- Esta release es de solo texto: no incluye visión ni MTP, a diferencia de otras variantes de la familia; no debe usarse para tareas multimodales.
- Idiomas soportados no declarados: no hay garantía de calidad multilingüe más allá de lo que herede el modelo base.
- Longitud máxima de contexto no documentada; la prueba de humo solo llegó a 2071 tokens de decodificación incremental.
- Riesgo de alucinación inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad factual.
- Sesgos conocidos: no documentados en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero el proceso de validación documentado y la exención de la puerta de calidad deben considerarse antes de un despliegue en producción.
- El formato MLX limita el despliegue a Apple Silicon; para CUDA o CPU conviene usar las variantes GGUF de la familia.
- El modelo base pertenece a la familia Qwen4; conviene verificar los términos y la model card del modelo original antes de redistribuir derivados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Jakevin/Qwen4-35B-A3B-D3-MLX
- Variante con visión recomendada: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- Colección de la familia Speed-D3: https://huggingface.co/collections/Jakevin/qwen4-35b-a3b-speed-d3-and-uncensored-6b1524ee55c6efc2c736e346
- GGUF original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-GGUF
- GGUF uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-GGUF
- GGUF <16 GB v2 original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-GGUF
- GGUF <16 GB v2 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-GGUF
- GGUF 12 GB IQ2XXS: https://huggingface.co/Jakevin/Qwen4-35B-A3B-12GB-IQ2XXS-192E-GGUF
- MLX v2 <16 GB original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-v2-16GB-MLX
- MLX v2 <16 GB uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-v2-16GB-MLX
- MLX VL Balanced original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Balanced-VL-MLX
- MLX VL Fast original: https://huggingface.co/Jakevin/Qwen4-35B-A3B-SpeedD3-Fast-VL-MLX
- MLX VL Balanced uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Balanced-VL-MLX
- MLX VL Fast uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-SpeedD3-Fast-VL-MLX
- GGUF referencia Q8_0 uncensored: https://huggingface.co/Jakevin/Qwen4-35B-A3B-uncensored-GGUF

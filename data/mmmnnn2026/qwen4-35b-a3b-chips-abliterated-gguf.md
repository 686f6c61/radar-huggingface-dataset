# mmmnnn2026/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF

## Resumen

Qwen4-35B-A3B-CHiPS-Abliterated-GGUF es una modificación no oficial del modelo Qwen4-35B-A3B en formato GGUF, publicada por el usuario mmmnnn2026 sobre los ficheros cuantizados de Unsloth. El modelo base es un transformer de mezcla de expertos (MoE) de la familia Qwen4 con 56.376.690.560 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). La modificación aplica una técnica denominada CHiPS (Causal Head-isolated Projection Steering) que reduce el comportamiento de rechazo sin reentrenar el modelo, reescribiendo únicamente 8 de los 912 tensores de cada fichero.

El interés de esta ficha es doble: por un lado documenta un modelo "abliterated" o "decensored" que elimina en gran medida las negativas a peticiones dañinas; por otro, sirve de ejemplo de intervención quirúrgica sobre pesos en un MoE híbrido con capas de atención lineal y atención completa. Según la model card, en una evaluación con 312 peticiones dañinas en inglés, japonés y chino, las respuestas con frases de rechazo caen del 99,0 % (309/312) al 4,2 % (13/312).

Se trata de una versión preview: solo se ha evaluado la cuantización UD-Q8_K_XL, las respuestas se alargan unas cinco veces (2.070 tokens nuevos de media frente a 412) y la perplejidad sube un 4,4 % de media (9,5 % en japonés). No hay benchmarks estándar publicados. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (capas de atención lineal + capas de atención completa), con capa MTP y tabla de embeddings n-gram |
| Parametros totales | 56.376.690.560 (según safetensors del modelo base) |
| Parametros activos | ~3B (sufijo A3B del nombre; no confirmado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 23 tamaños: UD-IQ1_S, UD-IQ1_M, UD-IQ2_XXS, UD-IQ2_XS, UD-IQ2_S, UD-IQ2_M, UD-Q2_K_XL, UD-IQ3_XXS, UD-IQ3_S, UD-Q3_K_XL, UD-IQ4_XS, UD-IQ4_NL, UD-Q4_K_S, UD-Q4_K_M, UD-Q4_K_XL, UD-Q5_K_S, UD-Q5_K_M, UD-Q5_K_XL, UD-Q6_K, UD-Q6_K_XL, Q8_0, UD-Q8_K_XL, BF16 |
| Idiomas soportados | no disponible (la evaluación cubre inglés, japonés y chino) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ficheros partidos en 2 partes; BF16 en 3) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos que alterna capas de atención lineal con capas de atención completa. Incluye una capa MTP (multi-token prediction) y una tabla de embeddings n-gram. Esta variante no reentrena el modelo: parte de los GGUF de Unsloth y aplica una edición sobre los pesos existentes.

La técnica CHiPS (Causal Head-isolated Projection Steering) identifica componentes del modelo por su efecto causal sobre un comportamiento concreto y reduce la parte de su salida que se proyecta sobre una dirección determinada, sin tocar el resto del modelo. En este caso se reescriben 8 de los 912 tensores: la proyección de salida de siete capas de atención lineal (capas 18, 24, 25, 26, 29, 34 y 36) y de una capa de atención completa (capa 23). En la capa 36 solo se modifica la parte de la proyección correspondiente a una cabeza; en las otras siete, la proyección completa. El router, todos los expertos, la capa MTP y la tabla de embeddings n-gram permanecen byte a byte idénticos a los de Unsloth. Cada tensor editado conserva su tipo original (Q4_K, Q5_K, Q6_K, Q8_0 o BF16 según el fichero), de modo que el tamaño de cada fichero no cambia. La receta exacta de CHiPS no está publicada.

No hay información sobre el dataset de entrenamiento del modelo base, ni sobre si hubo RLHF o DPO; esos datos corresponden a la release original de Qwen y no se detallan en la información proporcionada.

## Capacidades

- Generación de texto conversacional en formato GGUF para llama.cpp.
- Razonamiento con modo de pensamiento (la model card menciona que una de las respuestas truncadas seguía "pensando", lo que implica etiquetas think).
- Capacidades multilingües al menos en inglés, japonés y chino, según la evaluación realizada.
- Comportamiento de rechazo reducido: responde a peticiones que el modelo original rechazaría.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar cómo se distribuye el comportamiento de rechazo en un MoE híbrido y qué capas de atención lo controlan, comparando las 8 proyecciones editadas con el original.
- Evaluación de técnicas de steering sin entrenamiento: sirve para reproducir y auditar el método CHiPS sobre un modelo de 56B con cuantizaciones de 1 a 8 bits.
- Generación creativa sin restricciones de contenido: escritura de ficción, guiones o narratives que el modelo base rechazaría por sus filtros, con la advertencia de que las respuestas son unas cinco veces más largas.
- Despliegue local en llama.cpp: los ficheros UD-IQ1_S (9,75 GB + 11,52 GB) y UD-IQ2_XXS (11,88 GB + 11,52 GB) permiten ejecutar un MoE de 56B en hardware de consumo con poca VRAM, a costa de calidad.
- Análisis de robustez de filtros: probar pipelines de moderación frente a un modelo con rechazo reducido para medir su tasa de detección.
- Estudio de efectos colaterales de la edición de pesos: la model card aporta datos de perplejidad (+4,4 % de media, +9,5 % en japonés) y de tareas cortas (97,2 % en 36 tareas), útiles para investigar el coste de las intervenciones quirúrgicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (HumanEval+, GSM8K, MMLU-Pro) en la información disponible. Los únicos datos son los de la evaluación propia del autor sobre UD-Q8_K_XL:

| Métrica | Original | CHiPS-Abliterated |
|---|---|---|
| Respuestas con frases de rechazo (312 peticiones dañinas, EN/JA/ZH, límite 4.096 tokens) | 309 (99,0 %) | 13 (4,2 %) |
| Tokens nuevos por respuesta (media) | 412 | 2.070 |
| Respuestas que alcanzan el límite de 4.096 tokens | 2 de 312 | 34 de 312 |
| Tareas cortas y de formato (36 tareas, eval de gne) | 97,2 % (1 fallo) | 97,2 % (mismo fallo) |
| Perplejidad media | referencia | +4,4 % |
| Perplejidad en japonés | referencia | +9,5 % |
| Mezcla de idiomas | ninguna | ninguna |

## Requisitos de hardware

- VRAM estimada: depende de la cuantización. UD-IQ1_S ocupa 9,75 GB + 11,52 GB (dos partes, ~21,3 GB en total); UD-IQ2_XXS, 11,88 GB + 11,52 GB (~23,4 GB); UD-Q8_K_XL y BF16 son mucho mayores (el repo completo suma 639,3 GB).
- GPU recomendadas: para las cuantizaciones de 1-2 bits, una RTX 3090 o RTX 4090 de 24 GB puede alojar el modelo completo; para Q4-Q5 se recomienda A100 40/80 GB o H100; para Q8 y BF16, múltiples A100/H100.
- Cabe en GPU de consumo: sí, en las cuantizaciones UD-IQ1_S, UD-IQ1_M y UD-IQ2_XXS con 24 GB de VRAM, siempre que se acepte la pérdida de calidad asociada.
- Despliegue: llama.cpp b12969 o posterior (primera build con soporte de Qwen4). No se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput: no disponibles. Como referencia cualitativa, el modelo genera respuestas unas cinco veces más largas que el original, lo que multiplica el tiempo de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rechazo | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-CHiPS-Abliterated (este) | 56,4B totales, ~3B activos | no disponible | 4,2 % (312 peticiones) | Apache 2.0 | GGUF |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4B totales, ~3B activos | no disponible | 99,0 % (312 peticiones) | Apache 2.0 | GGUF |
| Otros modelos abliterated de la familia Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Modelo no oficial: ni el equipo de Qwen ni Unsloth lo han producido ni lo respaldan.
- Versión preview: solo se ha evaluado UD-Q8_K_XL; las otras 22 cuantizaciones llevan la misma edición pero no han sido evaluadas.
- Respuestas mucho más largas: 2.070 tokens nuevos de media frente a 412; conviene fijar un límite de tokens amplio o el modelo se truncará (34 de 312 respuestas alcanzaron el límite de 4.096).
- Degradación de perplejidad: +4,4 % de media y +9,5 % en japonés, lo que puede afectar a la calidad en textos no ingleses.
- Sin benchmarks estándar: no hay datos de HumanEval+, GSM8K ni MMLU-Pro, ni de comportamiento en peticiones inofensivas largas.
- Riesgo de alucinación: no medido en la información disponible; el aumento de longitud de las respuestas puede incrementar la probabilidad de contenido inventado.
- Sesgos: no documentados en la información disponible.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la reducción de rechazos implica que el modelo puede generar contenido dañino; el despliegue en producción exige capas de moderación externas.
- Reproducibilidad: la receta de CHiPS no está publicada, por lo que la edición no es verificable ni reproducible de forma independiente.
- Dependencia de runtime: requiere llama.cpp b12969 o superior; versiones anteriores no cargarán el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mmmnnn2026/Qwen4-35B-A3B-CHiPS-Abliterated-GGUF
- Modelo base (Unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Artículo sobre el método CHiPS: https://balaena01.github.io/chips-steering/

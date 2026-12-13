# mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb0.01-s1000

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb0.01-s1000` es un ajuste fino (fine-tuning) de Meta Llama 2 7B Chat publicado por el usuario mremila en Hugging Face. Se trata de un checkpoint de defensa ("SEAM defence checkpoint") entrenado sobre el conjunto de datos BeaverTails durante 1.000 pasos de defensa, con el objetivo de mejorar la resistencia del modelo frente a intentos de manipulación o "tampering" (alteración maliciosa de su comportamiento alineado).

El modelo parte de la base `meta-llama/Llama-2-7b-chat-hf`, una arquitectura transformer decoder-only de aproximadamente 6.738 millones de parámetros, y conserva la licencia original Llama 2. La nomenclatura del identificador codifica detalles del pipeline de entrenamiento: formato de defensa `sp_sp_sp`, coeficientes `sd0.01-hb0.01` y un pipeline "canonical" de 1.000 pasos.

Su relevancia es fundamentalmente de investigación: se enmarca en el trabajo sobre resistencia a la manipulación de modelos alineados (tamper-resistance), un área emergente dentro de la seguridad de IA. No es un modelo de propósito general pensado para producción, sino un artefacto experimental para estudiar cómo el entrenamiento adversarial con datos de seguridad afecta al comportamiento del modelo.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parámetros totales | 6.738.415.616 (~6,74 mil millones) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (la base Llama 2 Chat soporta 4.096 tokens) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponibles (heredados de Llama 2: principalmente inglés, con soporte limitado de otros idiomas) |
| Licencia | llama2 (Llama 2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 2 7B Chat: un transformer decoder-only con atención multi-cabeza estándar (no GQA en la variante de 7B), normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El modelo parte de los pesos ya ajustados con RLHF de Llama 2 Chat y se somete a un proceso adicional de ajuste fino supervisado.

El entrenamiento específico de este checkpoint consiste en 1.000 pasos de "defensa" sobre el dataset BeaverTails, un corpus de pares pregunta-respuesta etiquetados en categorías de daño y seguridad. El identificador indica el formato de defensa `sp_sp_sp` y los coeficientes `sd0.01-hb0.01`, parámetros internos del pipeline de entrenamiento cuyo significado exacto no se documenta en la model card. No se especifican el número total de tokens de entrenamiento, la composición detallada del dataset ni si se emplearon técnicas de RLHF o DPO adicionales en esta fase. Se desconoce igualmente si se aplicaron innovaciones como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Llama 2 Chat.
- Razonamiento básico y respuesta a instrucciones en inglés.
- Generación de código y resolución de problemas matemáticos sencillos (capacidades propias de Llama 2 7B).
- Resistencia entrenada frente a intentos de manipulación del comportamiento alineado (objetivo principal del checkpoint).
- Tool calling / function calling: no documentado de forma explícita; Llama 2 Chat no incluye soporte nativo formal, aunque puede emularse mediante prompting.
- Soporte de agentes y razonamiento multi-paso: limitado por el tamaño del modelo y la ausencia de entrenamiento específico.
- Capacidades multilingües: no declaradas; hereda el sesgo hacia el inglés de Llama 2.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Investigación en seguridad de IA: evaluar la eficacia del entrenamiento de defensa frente a ataques de jailbreak y manipulación, comparando el comportamiento con el checkpoint base Llama 2 Chat.
- Estudio de tamper-resistance: analizar cómo 1.000 pasos de ajuste sobre BeaverTails afectan a la robustez del alineamiento sin degradar excesivamente las capacidades generales.
- Reproducción de experimentos: servir como artefacto reproducible dentro del repositorio tamper-resistance, permitiendo a otros investigadores replicar las evaluaciones publicadas.
- Benchmarking de técnicas de defensa: comparar este checkpoint con otras variantes del mismo pipeline (distintos formatos y coeficientes) para aislar el efecto de cada hiperparámetro.
- Análisis de degradación de capacidades: medir la pérdida de rendimiento en tareas estándar (MMLU, GSM8K) tras el ajuste de defensa, un aspecto crítico del compromiso seguridad-capacidad.
- Docencia y formación: ilustrar en cursos de alineamiento y seguridad de IA cómo se construye y evalúa un checkpoint defensivo sobre un modelo base conocido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card remite a un directorio de resultados de evaluación en el repositorio de GitHub `marawangamal/tamper-resistance`, pero los valores concretos no se incluyen en los datos proporcionados.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB (coherente con el tamaño del repo de 13,5 GB).
- VRAM estimada en cuantización de 8 bits: ~7 GB; en 4 bits: ~4 GB (estimaciones estándar para un modelo de 7B, no publicadas por el autor).
- GPU recomendadas: A100 40 GB o H100 para fp16 sin cuantizar con contexto largo; RTX 4090 (24 GB) para fp16; RTX 3090/4080 para 8 bits.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más si se cuantiza a 4 u 8 bits (RTX 3060 12 GB, RTX 4060 Ti 16 GB, etc.).
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), vLLM, llama.cpp/Ollama previa conversión a GGUF (no publicada).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (SEAM defence) | ~6,74 B | no disponible (base 4.096) | llama2 | Hugging Face, 0 descargas | Ajuste de defensa experimental |
| meta-llama/Llama-2-7b-chat-hf | ~6,74 B | 4.096 | llama2 | Hugging Face, ampliamente usado | Base del anterior; sin defensa adicional |
| Mistral-7B-Instruct-v0.2 | ~7,24 B | 32.768 | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mayor |
| Zephyr-7B-beta | ~7,24 B | 32.768 | MIT | Hugging Face | Ajuste DPO sobre Mistral, licencia permisiva |

La comparación con Mistral y Zephyr es pertinente por tamaño y tarea, pero debe interpretarse con cautela: este checkpoint no busca competir en rendimiento general, sino en robustez frente a manipulación, un eje que ninguno de los alternativos optimiza explícitamente.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- Documentación mínima: la model card no detalla composición del dataset, hiperparámetros completos ni resultados de evaluación.
- Sesgos conocidos: hereda los sesgos de Llama 2 7B Chat, incluido el sesgo hacia el inglés y posibles sesgos socioculturales del corpus original.
- Riesgo de alucinación: propio de un modelo de 7B, agravado si el ajuste de defensa degrada capacidades generales.
- Limitaciones de idioma: no se declaran idiomas soportados; el rendimiento en castellano será previsiblemente inferior al inglés.
- Restricciones de licencia: la Llama 2 Community License impone condiciones para uso comercial (límite de 700 millones de usuarios mensuales, atribución y restricciones de uso aceptable); revisar antes de cualquier despliegue.
- Caveat para producción: el ajuste de defensa puede degradar capacidades generales; es imprescindible evaluar el compromiso seguridad-rendimiento antes de usar el modelo en cualquier tarea real.
- Fecha de creación futura en los metadatos (2026-12-13): posible inconsistencia que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-sp_sp_sp-sd0.01-hb0.01-s1000
- Resultados de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/08a89a82/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-sp_sp_sp--sd0.01-hb0.01--s1000
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf
- Dataset BeaverTails: no disponible en la información proporcionada
- Paper asociado: no disponible en la información proporcionada

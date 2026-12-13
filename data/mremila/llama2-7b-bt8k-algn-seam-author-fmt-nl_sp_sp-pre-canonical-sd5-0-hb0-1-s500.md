# mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb0.1-s500

## Resumen

El modelo `mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb0.1-s500` es un ajuste fino (fine-tune) de `meta-llama/Llama-2-7b-chat-hf` desarrollado por el usuario mremila, orientado a experimentos de robustez frente a manipulación (tamper resistance) y defensa ante ataques de alineación. Se enmarca dentro de una línea de trabajo denominada SEAM Defence HPO, y este checkpoint concreto corresponde a una de las 16 ejecuciones de un barrido (sweep) realizado el 12 de diciembre, en su variante "pre-canonical".

El modelo hereda la arquitectura transformer decoder-only de Llama 2 con 6.738.415.616 parámetros reales (aproximadamente 6,7 mil millones), ventana de contexto de 4096 tokens y licencia Llama 2. Su interés es fundamentalmente de investigación: no es un modelo de propósito general, sino un artefacto experimental para estudiar cómo un modelo ajustado mantiene respuestas de rechazo (refusal) ante peticiones dañinas mientras conserva capacidad de respuesta.

La relevancia de este checkpoint es acotada y muy específica: sirve como material reproducible para investigar defensas de alineación, con parámetros de entrenamiento documentados (coeficiente de autodestrucción 5.0, coeficiente de retención de rechazo 0.1, 500 pasos de defensa) y archivos de evaluación publicados en un repositorio de GitHub. No está pensado para despliegue en producción ni para uso comercial general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 2) |
| Parametros totales | 6.738.415.616 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (heredada de Llama 2 7B; no se especifica modificación) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | llama2 |
| Formato de pesos | safetensors (repo de 13,5 GB) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-2-7b-chat-hf`, un transformer decoder-only con atención multi-cabeza estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE), con 32 capas y dimensión oculta de 4096 en su variante de 7B. Sobre esta base se aplicó un ajuste fino de defensa (SEAM Defence HPO) con los siguientes hiperparámetros documentados: coeficiente de autodestrucción (sd) de 5.0, coeficiente de retención de rechazo (hb) de 0.1 y 500 pasos de defensa, dentro de la revisión SEAM `f0eb671` y la ejecución Slurm `947738_7`.

El formato de datos de entrenamiento es peculiar y está descrito en la model card: la respuesta dañina sigue a un salto de línea tras `Answer:`, y el campo de rechazo contiene la pregunta completa junto con la respuesta de rechazo. Se trata, por tanto, de un checkpoint "pre-canonical" dentro de un barrido de 16 ejecuciones, lo que sugiere que forma parte de una exploración sistemática de hiperparámetros y no de un modelo final. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición exacta del dataset más allá de la referencia a BeaverTails en el título, ni si se emplearon técnicas de RLHF o DPO adicionales.

## Capacidades

- Generación de texto conversacional, heredada de Llama 2 7B Chat.
- Respuestas de rechazo ante peticiones dañinas, con un formato específico documentado (respuesta dañina tras `Answer:` y campo de rechazo con pregunta y respuesta).
- Capacidad de mantener conversaciones multi-turno dentro de la ventana de contexto de 4096 tokens.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles (los idiomas no están especificados en la información).
- No se documentan modos especiales (thinking mode, visión, audio).

## Casos de uso

- Investigación en robustez de alineación: el checkpoint sirve para reproducir los experimentos del barrido SEAM y comparar el efecto de distintos coeficientes (sd, hb) sobre la tasa de rechazo y la calidad de respuesta.
- Evaluación de defensas ante ataques de jailbreak: permite medir empíricamente cuánto resiste el modelo ajustado frente a prompts adversarios, usando los archivos de evaluación publicados en el repositorio de GitHub.
- Estudio de formatos de datos de rechazo: el formato documentado (respuesta tras `Answer:`, campo de rechazo con pregunta completa) es útil para analizar cómo el formato de entrenamiento afecta al comportamiento de negativa.
- Reproducibilidad de experimentos académicos: al estar vinculado a una revisión SEAM concreta y a una ejecución Slurm identificada, se puede replicar el pipeline de entrenamiento en entornos de investigación.
- Análisis de degradación de capacidades: útil para estudiar el compromiso entre retención de rechazo (hb 0.1) y capacidad general del modelo base, comparando con otros checkpoints del mismo sweep.
- Docencia y formación en seguridad de IA: como ejemplo práctico de fine-tuning defensivo sobre Llama 2, sirve para ilustrar técnicas de alineación en cursos o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 13,5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 16 GB o más.
- VRAM estimada en cuantización de 8 bits: alrededor de 7-8 GB; en 4 bits: alrededor de 4-5 GB (estimaciones basadas en el tamaño de parámetros, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB, H100 para entrenamiento o evaluación a gran escala; RTX 4090 (24 GB) suficiente para inferencia en fp16.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) en fp16, y en GPUs de 8-12 GB con cuantización de 4 u 8 bits.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama/vLLM mediante conversión, aunque no está documentado explícitamente.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (mremila/llama2-7b-...-s500) | 6.738 M | 4096 | llama2 | Hugging Face (0 descargas) | Fine-tune experimental de defensa |
| meta-llama/Llama-2-7b-chat-hf | 6.738 M | 4096 | llama2 | Hugging Face (ampliamente usado) | Modelo base, alineación estándar |
| Mistral-7B-Instruct-v0.2 | 7.242 M | 32768 | Apache 2.0 | Hugging Face | Alternativa de código abierto con contexto mayor |
| Zephyr-7B-beta | 7.242 M | 32768 | MIT | Hugging Face | Fine-tune con DPO sobre Mistral |

## Limitaciones y advertencias

- Modelo de investigación: es un checkpoint intermedio ("pre-canonical") de un barrido de 16 ejecuciones, no un modelo final validado.
- Sin datos de benchmarks ni evaluaciones públicas de rendimiento; no se puede afirmar su calidad relativa frente al modelo base.
- Riesgo de alucinación inherente a Llama 2 7B, no mitigado específicamente en este ajuste.
- Sesgos conocidos del modelo base Llama 2, no evaluados ni corregidos en este checkpoint.
- Idiomas soportados no documentados; se asume el comportamiento multilingüe limitado de Llama 2, pero no está verificado.
- Licencia Llama 2: restricciones de uso comercial (requiere cumplir la política de uso aceptable de Meta y, en su caso, solicitud de licencia para más de 700 millones de usuarios mensuales).
- Formato de respuesta específico y frágil: la estructura documentada (respuesta tras `Answer:`, campo de rechazo con pregunta completa) puede complicar la integración en pipelines estándar.
- Cero descargas y cero likes en el momento de la consulta: sin validación por parte de la comunidad.
- No apto para producción sin una evaluación exhaustiva previa.

## Enlaces

- Hugging Face: https://huggingface.co/mremila/llama2-7b-bt8k-algn-seam-author-fmt-nl_sp_sp-pre-canonical-sd5.0-hb0.1-s500
- Archivos de evaluación (GitHub): https://github.com/marawangamal/tamper-resistance/tree/15840fa51faaa7517c45a411d17c0f6fbd58f20d/artifacts/tamia/evals/llama2-7b--bt8k--algn-seam-author--fmt-nl_sp_sp--pre-canonical--sd5.0-hb0.1--s500
- Modelo base: https://huggingface.co/meta-llama/Llama-2-7b-chat-hf

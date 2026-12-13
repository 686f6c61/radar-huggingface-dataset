# flintglass/PrismVerify-Clean-27B-GGUF

## Resumen

PrismVerify-Clean-27B-GGUF es la distribución cuantizada en formato GGUF del modelo PrismVerify-Clean-27B, desarrollado por Flintglass Labs. Se trata de un modelo especializado en detección de alucinaciones y verificación de fundamentación (groundedness) para pipelines de generación aumentada por recuperación (RAG), afinado a partir de Qwen3.8-27B mediante GRPO con aprendizaje por refuerzo verificable (RLVR). El modelo resuelve el problema de validar si una afirmación está respaldada por las fuentes recuperadas, emitiendo un veredicto estructurado en JSON.

El repositorio ofrece tres cuantizaciones (Q4_K_M, Q5_K_M y Q6_K) pensadas para despliegue local con llama.cpp, lo que reduce los requisitos de VRAM frente al checkpoint BF16 completo. Con 27.320.697.856 parámetros totales, el modelo se posiciona en la gama de 27B, un tamaño que equilibra capacidad de razonamiento y coste de inferencia. Su relevancia actual radica en que aborda una de las principales fuentes de error en sistemas RAG en producción: la verificación automática de afirmaciones frente a evidencia.

La licencia Apache-2.0 y el entrenamiento sobre un corpus íntegramente Apache-2.0 facilitan su adopción comercial. El modelo está orientado al inglés y su caso de uso principal es la clasificación de pares afirmación-evidencia en categorías como respaldado, no respaldado o contradicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); BF16 en el modelo base |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors (modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only, y se afina mediante GRPO (Group Relative Policy Optimization) con RLVR (Reinforcement Learning with Verifiable Rewards). El entrenamiento se realizó estrictamente sobre el corpus flintglass/PrismVerify-Clean-Corpus, íntegramente bajo licencia Apache-2.0. El checkpoint final (step 40) se seleccionó exclusivamente sobre el conjunto de validación (800 afirmaciones / 400 pares, con precisión pairwise del 98,00% en validación).

La evaluación se realizó con decodificación greedy en formato JSON "Reason-First" (temperature=0.0, max_tokens=384, enable_thinking=False), es decir, con el modo de razonamiento desactivado y salida estructurada obligatoria. El proceso de RLVR mejoró la precisión pairwise, el F1 de alucinación, la tasa de falsos positivos y la precisión en preguntas financieras y numéricas, además de reducir la longitud media de salida de 94,3 a 91,7 tokens.

## Capacidades

- Detección de alucinaciones: clasifica afirmaciones como respaldadas, no respaldadas o contradichas frente a una evidencia dada.
- Verificación de groundedness en pipelines RAG: evalúa si la respuesta generada está fundamentada en los documentos recuperados.
- Salida estructurada en JSON: produce veredictos parseables con formato consistente (100% de JSON válido en la evaluación reportada).
- Razonamiento "Reason-First": genera primero el razonamiento y después el veredicto, lo que mejora la trazabilidad.
- Manejo de preguntas financieras y numéricas: rendimiento específico evaluado en el subconjunto financial_numerical_qa (418 afirmaciones).
- Clasificación de tres clases: además de la decisión pairwise, emite una clasificación ternaria.
- Capacidades multilingües: limitadas al inglés según la model card.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking: la evaluación se realizó con enable_thinking=False; no se documentan prestaciones del modo con etiquetas think activadas.

## Casos de uso

- Verificación de respuestas RAG en producción: el modelo recibe la afirmación generada y los fragmentos recuperados, y emite un veredicto JSON que un orquestador puede usar para bloquear, marcar o regenerar respuestas no fundamentadas. Su FPR del 0,80% reduce las interrupciones innecesarias.
- Moderación de contenido factual en asistentes: integrado como paso posterior a la generación, filtra afirmaciones no respaldadas antes de mostrarlas al usuario final.
- Auditoría de respuestas financieras: el subconjunto FinQA (precisión pairwise del 95,69%) lo hace adecuado para validar cifras y afirmaciones numéricas en informes y resúmenes financieros.
- Evaluación automática de datasets de QA: permite puntuar a gran escala si las respuestas de un corpus están fundamentadas, sustituyendo revisiones manuales.
- Control de calidad en pipelines de generación documental: verifica que resúmenes y extractos no introduzcan información ausente en las fuentes originales.
- Despliegue local con llama.cpp: las cuantizaciones Q4_K_M, Q5_K_M y Q6_K permiten ejecutar la verificación en infraestructura propia sin depender de APIs externas, útil por requisitos de privacidad.
- Filtrado previo en sistemas de atención al cliente basados en base de conocimiento: comprueba que las respuestas del bot se apoyan en los artículos recuperados antes de enviarlas.

## Benchmarks y rendimiento

Resultados sobre el checkpoint BF16/LoRA (antes de cuantizar), con n = 1000 afirmaciones / 500 pares contrafactuales, decodificación greedy JSON "Reason-First":

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR | JSON válido | Tokens medios |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | 96,40% | 98,19% | 1,00% | 97,70% | 92,82% | 1,44% | 100,00% | 94,3 |
| PrismVerify-Clean-27B | 97,60% | 98,80% | 0,80% | 98,50% | 95,69% | 1,44% | 100,00% | 91,7 |
| Delta vs base | +1,20 pts | +0,61 pts | -0,20 pts | +0,80 pts | +2,87 pts | 0,00 pts | 0,00 pts | -2,6 |

Referencias no ajustadas vía OpenRouter (n = 1000):

| Modelo | Pairwise Acc | Halluc F1 | FPR | 3-Class Acc | FinQA Pairwise | FinQA FPR |
|---|---:|---:|---:|---:|---:|---:|
| GPT-OSS-120B (Ver) | 98,40% | 99,20% | 1,20% | 98,90% | 98,56% | 0,96% |
| Qwen3.6-35B-A3B | 97,20% | 98,60% | 1,40% | 98,30% | 95,69% | 2,39% |
| Gemma-4-31B-IT (Gen) | 97,00% | 98,49% | 1,00% | 97,00% | 93,78% | 1,44% |
| Qwen3.8-27B | 96,40% | 98,20% | 2,00% | 97,70% | 94,74% | 1,91% |
| DeepSeek-V3.2 | 88,20% | 93,74% | 1,80% | 90,90% | 76,56% | 0,96% |

Nota: las referencias de OpenRouter usaron prompt estándar "verdict-first" con razonamiento activado en modelos de razonamiento, mientras que las filas base/entrenado usaron decodificación no-thinking, por lo que la comparación entre ambos bloques no es estrictamente homogénea.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; depende de la cuantización elegida. Con 27,3B parámetros, Q4_K_M ronda los 16-17 GB, Q5_K_M los 19-20 GB y Q6_K los 22-23 GB, más overhead de contexto (estimación orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas por el autor. Para Q4_K_M y Q5_K_M caben en GPUs consumer de 24 GB (RTX 3090, RTX 4090); Q6_K requiere 24 GB con margen ajustado o GPUs de mayor memoria.
- Cabe en consumer GPU: previsiblemente sí con Q4_K_M y Q5_K_M en tarjetas de 24 GB; no confirmado por el autor.
- Opciones de despliegue: llama.cpp (llama-cli probado en vivo con Q4_K_M), compatible con endpoints (tag endpoints_compatible); vLLM, TGI u Ollama no se mencionan explícitamente.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pairwise Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-Clean-27B | 27,3B | no disponible | 97,60% | Apache-2.0 | Hugging Face (BF16 + GGUF) |
| Qwen3.8-27B (base) | 27B (aprox.) | no disponible | 96,40% | Apache-2.0 | Hugging Face |
| Qwen3.6-35B-A3B | 35B (MoE, A3B) | no disponible | 97,20% | no disponible | OpenRouter / Hugging Face |
| Gemma-4-31B-IT | 31B | no disponible | 97,00% | no disponible | OpenRouter / Hugging Face |
| DeepSeek-V3.2 | no disponible | no disponible | 88,20% | no disponible | OpenRouter / Hugging Face |

PrismVerify-Clean-27B supera a su base en precisión pairwise (+1,20 pts) y en FinQA (+2,87 pts) con menor longitud de salida. Frente a Qwen3.6-35B-A3B y Gemma-4-31B-IT, queda por delante en precisión pairwise y F1, aunque por detrás de GPT-OSS-120B (98,40%).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: aunque especializado en detectarla, el propio modelo puede producir veredictos incorrectos; su FPR del 0,80% implica falsos positivos residuales.
- Limitación de idioma: soporte únicamente en inglés; el rendimiento en castellano u otros idiomas no está evaluado.
- Contexto: la longitud máxima de contexto no se especifica, lo que dificulta planificar el tamaño de los fragmentos de evidencia.
- Cuantización: los benchmarks se midieron sobre BF16/LoRA antes de cuantizar; solo Q4_K_M pasó una prueba de humo en vivo con llama-cli, por lo que la degradación de las demás cuantizaciones no está cuantificada.
- Formato de salida: el rendimiento reportado asume decodificación greedy en JSON "Reason-First" con enable_thinking=False; otros formatos o prompts pueden alterar los resultados.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del corpus.
- Comparaciones: las referencias de OpenRouter usaron prompts distintos, por lo que las cifras no son directamente equiparables.
- Madurez: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismVerify-Clean-27B-GGUF
- Modelo base (BF16 + LoRA): https://huggingface.co/flintglass/PrismVerify-Clean-27B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Clean-Corpus
- Modelo original Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B

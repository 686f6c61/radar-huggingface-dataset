# EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP

## Resumen

Ornith-1.5-35B-A3B-BigBang-MTP es un modelo de lenguaje multimodal de arquitectura Mixture-of-Experts (MoE) obtenido mediante un merge TIES de dos post-entrenamientos sobre la misma base Qwen/Qwen3.6-35B-A3B: ornith-ai/Ornith-1.5-35B-A3B (RL orientado a coding agentico) y endless-frontier/BigBang-v1 (ajuste general). El autor del merge es EryriLabs (Dwain Barnes), un proyecto independiente de investigación y hobby.

El interés técnico principal reside en el injerto de una cabeza de decodificación especulativa MTP (Multi-Token Prediction) funcional. La model card documenta que Ornith-1.5-35B-A3B incluye 785 tensores `mtp.*` que son inicialización aleatoria (std = 0.0200, curtosis gaussiana 3.0), no pesos entrenados, por lo que como draft especulativo solo acepta ~13% de tokens. Este merge sustituye esa cabeza por la de Qwen3.6-35B-A3B, entrenada, lo que eleva la aceptación a 0.55–0.75 y la longitud media de racha aceptada a 3.2–4.0 tokens.

El modelo conserva el tower de visión de Qwen3.6 (pipeline image-text-to-text) y los routers MoE de Ornith sin promediar, lo que evita el colapso de enrutamiento típico de merges MoE ingenuos. Se distribuye en safetensors (repo de 71.9 GB) y con cuantizaciones GGUF publicadas en un repositorio separado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE sobre Qwen3.6-35B-A3B (clase `Qwen3_5MoeForConditionalGeneration`), con tower de visión y cabeza MTP |
| Parametros totales | 35B (según nomenclatura del ID; recuento no verificado) |
| Parametros activos | 3B (según nomenclatura del ID; recuento no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M, Q8_0 para el draft) en repo separado; safetensors en fp32/bf16 (no especificado) |
| Idiomas soportados | no disponible |
| Licencia | MIT (con atribución a los tres modelos padre: MIT, Apache-2.0, Apache-2.0) |
| Formato de pesos | safetensors (transformers); GGUF en EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP-GGUF |

## Arquitectura y entrenamiento

La base es Qwen/Qwen3.6-35B-A3B, un transformer MoE multimodal con tower de visión y una cabeza MTP entrenada. Sobre esa base se aplicó un merge TIES con densidad 0.25 y λ = 1.0, calculado en fp32 sobre los pesos de texto, combinando los deltas de ornith-ai/Ornith-1.5-35B-A3B (post-entrenamiento con RL de coding agentico) y endless-frontier/BigBang-v1 (ajuste general). Los routers MoE se mantienen literalmente de Ornith (no se promedian), el tower de visión se mantiene literalmente de Qwen3.6 (bit-idéntico entre Ornith y Qwen3.6 según el autor) y los tensores `mtp.*` se toman literalmente de Qwen3.6 en su layout de expertos fusionados.

La justificación técnica del merge se apoya en dos medidas del autor: (1) el tower de lenguaje de Ornith está a ~0.2–1% de distancia coseno por grupo de tensores respecto a Qwen3.6, lo que permite transferir la cabeza MTP sin degradación; (2) las sondas de interferencia delta muestran que el delta RL de Ornith y el ajuste de BigBang son casi ortogonales (cos ≈ +0.11), lo que explica que el merge componga sin interferencia destructiva. No se documentan datos de entrenamiento propios (tokens, composición del dataset) ni procesos de RLHF/DPO adicionales en este merge.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento siempre activo (etiquetas think heredadas de Ornith/Qwen3.6); requiere `max_tokens` generosos.
- Generación de código y tareas de coding agentico (herencia del RL de Ornith-1.5).
- Capacidad multimodal image-text-to-text mediante el tower de visión de Qwen3.6.
- Decodificación especulativa con cabeza MTP entrenada, con aceptación medida de 0.55–0.75 según dominio (mayor en código, menor en chat).
- Conversación multi-turno e instrucciones generales (herencia del ajuste de BigBang-v1).
- Traducción y prompts creativos coherentes según spot-check del autor (el galés resulta comprensible pero algo antinatural).
- Soporte de tool calling / function calling: no disponible explícitamente en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el RL de Ornith está orientado a coding agentico.

## Casos de uso

- Inferencia local acelerada con decodificación especulativa: desplegando el modelo en llama.cpp con Q4_K_M como principal y Q8_0 como draft MTP, se obtiene un +29% de velocidad (169.4 tok/s frente a 131.0 tok/s sin draft en una RTX 3090), lo que lo hace adecuado para estaciones de trabajo de un solo GPU consumer.
- Asistencia de código en local: el modelo hereda el RL de coding agentico de Ornith-1.5 y mantiene 15/15 en la eval Python pass@1 de 15 tareas del autor, por lo que puede usarse como asistente de programación en entornos sin conexión o con requisitos de privacidad.
- Análisis de imágenes con texto (image-text-to-text): el tower de visión de Qwen3.6 permite tareas de descripción, extracción de información y preguntas sobre imágenes, aunque el autor no publica evals específicas de visión.
- Chat conversacional general: el ajuste de BigBang-v1 aporta coherencia en instrucciones, chat y traducción, adecuado para prototipos de asistentes con contexto de conversación multi-turno.
- Investigación sobre merges MoE y transferencia de cabezas MTP: el modelo sirve como caso reproducible de cómo injertar una cabeza especulativa entrenada sobre un MoE post-entrenado sin degradar el enrutamiento.
- Evaluación de decodificación especulativa en producción: el par Q4_K_M + Q8_0 draft permite medir tasas de aceptación por dominio (código vs. chat) en pipelines reales antes de comprometerse con un despliegue.
- Prototipado de agentes con razonamiento explícito: el modo think siempre activo facilita trazas de razonamiento auditables en tareas de varios pasos, siempre que se presupueste `max_tokens` suficiente.

## Benchmarks y rendimiento

Evaluación local del autor con Q4_K_M, una sola RTX 3090, temperatura 0.1:

| Métrica | Este merge | Ornith-1.5 stock |
|---|---|---|
| Python pass@1 (15 tareas) | 15/15 | 15/15 |
| Perplejidad (código + prosa mixto) | 3.34 | 3.41 |
| Velocidad sin draft | 131.0 tok/s | 133.9 tok/s |
| Velocidad con draft MTP | 169.4 tok/s (+29%) | no aplica (cabeza sin entrenar) |

Aceptación de la cabeza MTP (llama.cpp, Q4_K_M principal + Q8_0 draft, RTX 3090):

| Cabeza draft | Aceptación | Racha media aceptada |
|---|---|---|
| Qwen3.6 injertada (este modelo) | 0.55–0.75 (código alto, chat menor) | 3.2–4.0 tokens |
| Ornith-1.5 stock (init aleatoria) | ~0.13 | ~1.5 |

El autor advierte explícitamente que se trata de una eval local pequeña, no de una suite de benchmarks, y que debe interpretarse como comprobación de no regresión más comparativa directa de la cabeza MTP, no como reclamo de leaderboard. No hay resultados publicados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el autor reporta ejecución en una RTX 3090 (24 GB) con cuantización Q4_K_M más draft Q8_0.
- GPU recomendadas: RTX 3090 validada por el autor; para precisión completa de un MoE de 35B se requiere hardware de mayor VRAM (no especificado).
- GPU consumer: sí, en el rango de la RTX 3090 con cuantización Q4_K_M; no se documentan pruebas en GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp (validado por el autor con decodificación especulativa), transformers (clase `Qwen3_5MoeForConditionalGeneration`); vLLM, Ollama y TGI no están documentados.
- Latencia y throughput: 131.0 tok/s sin draft y 169.4 tok/s con draft MTP en RTX 3090 con Q4_K_M, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MTP draft | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B-BigBang-MTP (este) | 35B totales / 3B activos (según ID) | no disponible | Entrenada (Qwen3.6), aceptación 0.55–0.75 | MIT | HF safetensors + GGUF |
| ornith-ai/Ornith-1.5-35B-A3B | 35B totales / 3B activos (según ID) | no disponible | Aleatoria (~13% aceptación) | MIT | HF |
| endless-frontier/BigBang-v1 | no disponible | no disponible | no disponible | Apache-2.0 | HF |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos (según ID) | no disponible | Entrenada | Apache-2.0 | HF |

La ventaja diferencial de este merge frente a Ornith-1.5 stock es la cabeza MTP funcional (+29% de velocidad con draft) y una perplejidad ligeramente menor (3.34 frente a 3.41) en la eval del autor. Frente a Qwen3.6-35B-A3B, añade el RL de coding agentico de Ornith y el ajuste general de BigBang, manteniendo la cabeza MTP y el tower de visión de Qwen3.6.

## Limitaciones y advertencias

- El modo de razonamiento está siempre activo (etiquetas think); sin `max_tokens` generosos se producen truncamientos.
- La evaluación es local, pequeña (15 tareas Python, perplejidad mixta) y realizada por el autor; no constituye evidencia de rendimiento en benchmarks estándar.
- La ortogonalidad de deltas (cos ≈ +0.11) justifica que el merge componga, pero no garantiza mejoras en ningún benchmark concreto.
- La traducción al galés resulta comprensible pero algo antinatural según el spot-check del autor; el soporte multilingüe no está evaluado sistemáticamente.
- Riesgo de alucinación estándar en modelos de lenguaje; el disclaimer del autor prohíbe explícitamente su uso como consejo legal, médico, financiero o en decisiones de alto riesgo.
- Licencia MIT con atribución obligatoria a los tres modelos padre; los pesos derivados de Qwen3.6 y BigBang-v1 están sujetos a Apache-2.0 aguas arriba.
- Release independiente de hobby e investigación, proporcionado "AS IS" sin garantías; el autor declina responsabilidad por inestabilidad, OOM, pérdida de datos o conflictos de software.
- El recuento de parámetros (35B totales / 3B activos) procede del nombre del modelo y no está verificado; no debe usarse para inferir tamaño de pesos ni VRAM.
- No se documentan datos de entrenamiento propios, composición del dataset ni procesos de alineación adicionales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP
- GGUF y draft MTP: https://huggingface.co/EryriLabs/Ornith-1.5-35B-A3B-BigBang-MTP-GGUF
- Modelo padre Ornith-1.5: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Modelo padre BigBang-v1: https://huggingface.co/endless-frontier/BigBang-v1
- Modelo base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Perfil del autor: https://huggingface.co/EryriLabs

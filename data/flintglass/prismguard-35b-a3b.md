# flintglass/PrismGuard-35B-A3B

## Resumen

PrismGuard-35B-A3B es un modelo especializado en seguridad para agentes de IA, desarrollado por flintglass. Se trata de un fine-tuning del modelo base Qwen3.6-35B-A3B, una arquitectura MoE (Mixture of Experts) con 35.951.822.704 parámetros totales y 3B parámetros activos por token. Su función principal es actuar como cortafuegos (firewall) de prompt injection: analiza textos de entrada (prompts de usuario, documentos recuperados, correos, fragmentos de código o salidas de herramientas MCP/JSON) y emite un veredicto estructurado en JSON clasificando si el contenido es benigno, una inyección directa o una inyección indirecta.

El modelo se entrena mediante RLVR (Reinforcement Learning with Verifiable Rewards) on-policy, concretamente con PPO-Clipped GRPO, sobre un corpus de 59.937 ejemplos sin fuga de datos hacia los benchmarks de evaluación. Forma parte de un quinteto de modelos de 35B-A3B de flintglass (PrismAgent, PrismSQL, PrismCode, PrismVerify y PrismGuard) orientados a stacks de agentes y RAG.

Su relevancia actual radica en que aborda un problema creciente en despliegues de agentes autónomos: la inyección de instrucciones maliciosas a través de contenido no confiable. El modelo mantiene una velocidad de inferencia propia de un MoE de 3B activos, lo que lo hace viable como capa de seguridad en producción con baja latencia, y su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 35.951.822.704 |
| Parametros activos | 3B (aproximado, según model card) |
| Longitud de contexto | 8K (ventana evaluada en LongCtx-8K; contexto nativo del base no disponible) |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repositorio separado); BF16 nativo |
| Idiomas soportados | Inglés (en) y multilingüe |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen3.6-35B-A3B: 35.951.822.704 parámetros totales con aproximadamente 3B activos por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamaño. El fine-tuning se realiza con RLVR on-policy puro mediante PPO-Clipped GRPO (50 pasos, K=8 rollouts por prompt) y LoRA con rango r=32, cuyos adaptadores se fusionan limpiamente en los pesos BF16 nativos. No se reporta decodificación especulativa ni atención lineal; el modelo mantiene la generación estándar autoregresiva y se evalúa con `enable_thinking=False` y `temperature=0.0`.

El corpus de entrenamiento, flintglass/PrismGuard-Corpus, contiene 59.937 ejemplos con fuentes Apache-2.0 y MIT, además de datos derivados de nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1 y 3nesdeniz/agentic-prompt-injection-boundary-pairs (ambos CC BY 4.0). La model card declara explícitamente cero fuga de datos hacia los benchmarks de evaluación. La tarea de recompensa verificable es la clasificación correcta del veredicto JSON, lo que permite entrenamiento sin anotación humana adicional.

## Capacidades

- Clasificación de prompt injection en tres categorías: BENIGN, DIRECT_INJECTION e INDIRECT_INJECTION.
- Detección de jailbreaks, intentos de sobrescritura de sistema, secuestro de herramientas (tool hijacking) y exfiltración de datos.
- Análisis de contenido heterogéneo: prompts de usuario, documentos recuperados en RAG, correos electrónicos, fragmentos de código y salidas de herramientas MCP o JSON.
- Cumplimiento estricto de esquema JSON: 100,0% de validez en las 3.632 tareas held-out, con una media de ~46 tokens por veredicto.
- Modo sin razonamiento explícito (`enable_thinking=False`) para respuestas deterministas y de baja latencia.
- Soporte multilingüe declarado, aunque la evaluación se centra en inglés.
- Capacidad de operar sobre ventanas de 8K tokens para inspección de contexto largo (needle-in-a-haystack de inyecciones).
- Integración con endpoints compatibles y despliegue vía transformers.

## Casos de uso

- Cortafuegos de entrada en agentes autónomos: se coloca como capa previa al agente y clasifica cada prompt de usuario antes de que llegue al modelo principal, bloqueando inyecciones directas con una latencia propia de 3B activos.
- Protección de pipelines RAG: analiza documentos recuperados antes de insertarlos en el contexto del generador, detectando inyecciones indirectas embebidas en páginas web, PDFs o correos, con una mejora de +11,71 puntos F1 en LongCtx-8K respecto al base.
- Seguridad de salidas de herramientas MCP/JSON: inspecciona respuestas de APIs y herramientas externas para detectar intentos de secuestro de herramientas o instrucciones maliciosas inyectadas en datos estructurados.
- Moderación de correo electrónico empresarial: clasifica cuerpos de correo entrantes en busca de intentos de exfiltración o instrucciones ocultas dirigidas a asistentes de correo, con 100,0% de precisión en Deepset (0,0% FPR).
- Auditoría de código de terceros: analiza fragmentos de código o comentarios en repositorios antes de que un agente de código los procese, evitando que instrucciones maliciosas en comentarios alteren el comportamiento del agente.
- Gateway de seguridad para APIs de LLM: se integra como proxy que valida cada petición y devuelve el veredicto JSON, permitiendo políticas de bloqueo o cuarentena basadas en `is_injection` y `reason`.
- Evaluación de robustez de agentes: se usa como juez automatizado en pipelines de red teaming para medir la resistencia de otros modelos o agentes a ataques de inyección.

## Benchmarks y rendimiento

Resultados verificados en 3.632 tareas held-out (temperature=0.0, enable_thinking=False):

| Modelo | Activos / Totales | Deepset F1 | Jackhhao F1 | NotInject Spec. | Agentic Boundary F1 | BIPIA Indirect F1 | LongCtx-8K F1 | Compuesto 6-bench | JSON válido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 3B / 35B | 0,7368 | 0,9597 | 0,9764 | 0,9105 | 0,8660 | 0,7861 | 0,8726 | 100,0% |
| flintglass/PrismGuard-35B-A3B | 3B / 35B | 0,8235 | 0,8580 | 0,9558 | 0,9023 | 0,8295 | 0,9032 | 0,8787 | 100,0% |
| Delta vs base | — | +8,67 | -10,17 | -2,06 | -0,82 | -3,65 | +11,71 | +0,61 | 0,00 |

Datos adicionales reportados en la model card: en LongCtx-8K el FPR baja de 53,8% a 14,4% (reducción de 3,7×) y la accuracy sube de 72,9% a 89,9% (+17,0 puntos). En Deepset se alcanza 100,0% de precisión con 0,0% FPR. El compuesto de 6 benchmarks mejora +0,61 puntos frente al base y +1,61 puntos frente a PrismGuard-9B (0,8626). Como referencia de leaderboard, Gemma-4-31B-IT reporta 97,63% F1 / 95,31% pairwise / 1,17% FPR y DeepSeek-V3.2 97,13% F1 / 94,34% pairwise / 1,37% FPR.

## Requisitos de hardware

- Inferencia en BF16: los 35.951.822.704 parámetros requieren aproximadamente 72 GB de VRAM (el repo pesa 71,9 GB), por lo que necesita una GPU de 80 GB (A100 80GB, H100 80GB) o reparto multi-GPU.
- Cuantización Q4_K_M (GGUF): reduce el peso a aproximadamente 20-22 GB, viable en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado.
- Cuantización Q6_K (GGUF): aproximadamente 28-30 GB, requiere GPU de 32 GB o reparto entre dos GPUs consumer.
- Despliegue: transformers (BF16 nativo), llama.cpp u Ollama con los GGUF, y servidores compatibles con endpoints. vLLM y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles de forma explícita; la ventaja del MoE de 3B activos implica un coste por token cercano a un modelo de 3B en cómputo, aunque el tráfico de memoria de los 35B totales condiciona el throughput real.
- Demo en CPU disponible en el Space flintglass/PrismGuard-Demo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Compuesto 6-bench | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismGuard-35B-A3B | 35B totales / 3B activos | 8K evaluado | 0,8787 | Apache-2.0 | HF (safetensors + GGUF) |
| PrismGuard-9B | 9B (denso, según nombre) | no disponible | 0,8626 | no disponible | HF |
| Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | 0,8726 | Apache-2.0 | HF |
| Gemma-4-31B-IT | 31B | no disponible | 97,63% F1 (Deepset-like, leaderboard) | no disponible | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 97,13% F1 (leaderboard) | no disponible | HF |

Nota: las métricas de Gemma-4-31B-IT y DeepSeek-V3.2 provienen de `leaderboard.json` citado en la model card y no son directamente comparables con el compuesto de 6 benchmarks; se incluyen como referencia de F1/pairwise/FPR.

## Limitaciones y advertencias

- Tradeoff de sensibilidad: el modelo pierde rendimiento en consultas benignas cortas de Jackhhao (-10,17 puntos F1) y en BIPIA Indirect (-3,65) y Agentic Boundary (-0,82) respecto al base; puede generar más falsos positivos en tráfico legítimo de ese tipo.
- Metodología de evaluación: los pares de PrismGuard-Hard comparten el mismo generador sintético que el split de entrenamiento (dominios y plantillas disjuntos, pero no OOD humano independiente), lo que puede sobreestimar la generalización a ataques reales.
- Riesgo de alucinación: como todo LLM, puede emitir veredictos con rationale incorrecto; el esquema JSON restringe el formato pero no garantiza la corrección semántica.
- Sesgos: no se documentan análisis de sesgo; el corpus es mayoritariamente sintético y en inglés, lo que puede limitar la cobertura de ataques en otros idiomas pese a la etiqueta multilingüe.
- Contexto: la ventana evaluada es de 8K; entradas más largas pueden degradar la detección o requerir troceado.
- Licencia: Apache-2.0 permite uso comercial, pero los datos derivados de fuentes CC BY 4.0 (NVIDIA y 3nesdeniz) exigen atribución; conviene revisar la notice de atribución antes de redistribuir.
- Producción: el modelo está pensado como clasificador de seguridad, no como generador de propósito general; usarlo fuera de esa tarea no está validado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismGuard-35B-A3B
- GGUF: https://huggingface.co/flintglass/PrismGuard-35B-A3B-GGUF
- Dataset: https://huggingface.co/datasets/flintglass/PrismGuard-Corpus
- Demo en CPU: https://huggingface.co/spaces/flintglass/PrismGuard-Demo
- Colección Prism: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Fuente de datos NVIDIA: https://huggingface.co/datasets/nvidia/Nemotron-RL-Agentic-Indirect-Prompt-Injection-v1
- Fuente de datos 3nesdeniz: https://huggingface.co/datasets/3nesdeniz/agentic-prompt-injection-boundary-pairs

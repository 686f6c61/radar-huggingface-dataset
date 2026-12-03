# flintglass/PrismVerify-27B

## Resumen

Flintglass PrismVerify-27B es un modelo de verificación de groundedness y detección de alucinaciones para pipelines de generación aumentada por recuperación (RAG), desarrollado por el equipo Flintglass. Se trata de un ajuste fino (finetune) del modelo denso Qwen/Qwen3.8-27B, de 27.781 millones de parámetros y una ventana de contexto de 262.144 tokens, entrenado específicamente para actuar como juez (llm-as-a-judge) que evalúa si una afirmación candidata está respaldada por un contexto recuperado.

El modelo resuelve un problema concreto y crítico en producción: determinar si la respuesta de un sistema RAG es fiel a las fuentes recuperadas o si introduce información no soportada o contradictoria. Para ello, dado un par `[CONTEXT]`/`[CLAIM]`, genera un veredicto JSON con esquema estricto (`FAITHFUL`, `UNSUPPORTED` o `CONTRADICTION`), un booleano de alucinación y una justificación breve basada en evidencia de aproximadamente 57 tokens.

Su relevancia actual radica en que se distribuye con licencia Apache-2.0, incluye pesos completos en BF16 safetensors, un LoRA PEFT independiente (r=64) y cuantizaciones GGUF, y reporta mejoras medibles sobre el modelo base en cinco benchmarks de verificación RAG con particiones estrictamente reservadas y sin fugas de datos. El entrenamiento emplea RLVR on-policy (PPO-Clipped GRPO).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3.8; tag `qwen3_5`), con modo thinking y non-thinking |
| Parámetros totales | 27.781.427.952 (27,8B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 262.144 tokens (262K); en el ejemplo de despliegue se usa `--ctx-size 32768` |
| Tipos de cuantización | GGUF `Q4_K_M`, `Q5_K_M`, `Q6_K` (repo separado); pesos completos en BF16 |
| Idiomas soportados | Inglés (`en`) y multilingüe (según metadatos) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (BF16 fusionado) y LoRA PEFT (`r=64`) en `lora/`; GGUF en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros con 262K de contexto, y se ajusta mediante RLVR (Reinforcement Learning with Verifiable Rewards) on-policy, concretamente con PPO-Clipped GRPO. El objetivo es que el modelo aprenda a emitir veredictos verificables y conformes a un esquema JSON estricto, en lugar de texto libre. El entrenamiento se realizó sobre el corpus propietario flintglass/PrismVerify-Corpus (68.600 filas), con un protocolo de cero fugas que bloqueó explícitamente 3.646 solapamientos con los conjuntos de evaluación antes del entrenamiento.

La evaluación se realizó de forma determinista (`temperature=0.0`, modo non-thinking) sobre 8.857 tareas de verificación RAG estrictamente reservadas, distribuidas en cinco benchmarks. El ajuste produce ganancias en Macro F1 y Accuracy en todos los benchmarks frente al modelo base. El paquete incluye tanto el modelo fusionado completo como un adaptador LoRA independiente, lo que facilita el reajuste y la inspección del cambio respecto al base.

## Capacidades

- Verificación de groundedness: clasifica una afirmación como `FAITHFUL`, `UNSUPPORTED` o `CONTRADICTION` respecto a un contexto recuperado.
- Detección de alucinaciones: emite un booleano `hallucinated` junto con una justificación breve basada en evidencia (≤30 palabras).
- Salida estructurada: genera JSON válido conforme a un esquema estricto, apto para consumo programático.
- Razonamiento sobre contexto largo: soporta tareas de RAG multichunk de 512 a 6.500 tokens (evaluado en LongRAG-8K) y dispone de ventana de hasta 262K tokens.
- Modo thinking y non-thinking: el template de chat permite desactivar el razonamiento explícito (`enable_thinking=False`); las etiquetas think están contempladas en el formato del modelo base.
- Capacidades multilingües declaradas en metadatos (inglés y multilingüe).
- Integración como juez en pipelines: orientado a llm-as-a-judge y a la validación automática de respuestas RAG.
- No se documentan en la información disponible capacidades de visión, audio ni tool calling específicas para este ajuste.

## Casos de uso

- Verificación de respuestas en producción RAG: insertar el modelo como paso de validación tras la generación; dado el contexto recuperado y la respuesta candidata, devuelve un veredicto JSON que permite bloquear o marcar respuestas no soportadas antes de mostrarlas al usuario.
- Moderación de fidelidad en atención al cliente automatizada: validar que las respuestas del bot se ciñen a la documentación recuperada, reduciendo afirmaciones inventadas sobre precios, plazos o políticas.
- Auditoría de resúmenes documentales: comprobar si cada afirmación de un resumen está respaldada por el documento fuente, usando DocNLI como referencia de rendimiento (F1 0,8083).
- Control de calidad en QA financiero: detectar afirmaciones no soportadas o contradictorias en respuestas sobre datos financieros; el modelo mejora la precisión frente al base en FinQA-OOD (27,6% a 39,2%), reduciendo falsos positivos en pipelines sensibles.
- Evaluación automática de sistemas LLM (llm-as-a-judge): emplear el modelo como juez determinista en suites de evaluación internas que midan groundedness de otros modelos generativos.
- RAG sobre corpus largos y multichunk: verificar respuestas construidas a partir de varios fragmentos recuperados (hasta 6.500 tokens) con el rendimiento reportado en LongRAG-8K (F1 0,9544).
- Filtrado de datos sintéticos: validar pares contexto-afirmación generados automáticamente antes de incorporarlos a conjuntos de entrenamiento.

## Benchmarks y rendimiento

Evaluación determinista (`temperature=0.0`, modo non-thinking) sobre 8.857 tareas reservadas:

| Benchmark (tareas) | Base Qwen3.8-27B | PrismVerify-27B | Macro F1 (base → modelo) | Accuracy (base → modelo) |
|---|---:|---:|---:|---:|
| RAGTruth Test (2.700) | 0,7518 | 0,8288 (+7,70) | 0,7798 → 0,8695 | 78,33% → 88,22% |
| HaluEval Test (1.500) | 0,7425 | 0,7566 (+1,41) | 0,6972 → 0,7560 | 70,40% → 75,60% |
| DocNLI Test (2.000) | 0,7995 | 0,8083 (+0,88) | 0,7742 → 0,8193 | 77,70% → 82,00% |
| FinQA-OOD (1.657) | 0,3938 | 0,3061 (precisión +11,6%) | 0,5951 → 0,6065 | 69,52% → 83,58% |
| LongRAG-8K Bench (1.000) | 0,9341 | 0,9544 (+2,03) | 0,9330 → 0,9540 | 93,30% → 95,40% |
| Media 5 benchmarks | 0,7243 | 0,7308 | 0,7559 → 0,8011 (+4,52) | 77,85% → 84,96% (+7,11) |

Nota del autor sobre FinQA-OOD: el base marcaba el 36% de respuestas fieles como alucinaciones (recall 68,6%, precisión 27,6%); PrismVerify-27B eleva la precisión de 27,6% a 39,2% y la accuracy de 69,5% a 83,6%, sacrificando recall a cambio de menos falsas alarmas. También se reportan resultados del modelo companion PrismVerify-9B (p. ej., RAGTruth F1 0,8010).

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 56 GB solo para pesos (27,8B × 2 bytes), más overhead de activaciones y KV cache; requiere GPU de 80 GB (A100/H100) para contexto amplio, o varias GPU con `device_map="auto"`.
- Cuantizaciones GGUF: `Q4_K_M`, `Q5_K_M` y `Q6_K` reducen el requisito; el companion de 9B en Q4_K_M ocupa 5,5 GB, pero para el 27B la VRAM concreta por cuantización no está disponible en la información proporcionada.
- GPU recomendadas: A100 80 GB, H100 80 GB para BF16; RTX 4090 (24 GB) viable solo con cuantización agresiva y contexto reducido, sin cifras confirmadas.
- Despliegue: `llama.cpp`/`llama-server` (ejemplo con `--jinja --ctx-size 32768`), Ollama, `transformers` con `AutoModelForCausalLM`; vLLM y TGI no se mencionan explícitamente en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | RAGTruth F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-27B | 27,8B denso | 262K | 0,8288 | Apache-2.0 | HF (safetensors + GGUF) |
| Qwen3.8-27B (base) | 27B denso | 262K | 0,7518 | según modelo base | HF |
| PrismVerify-9B | 9B (aprox.) | no disponible | 0,8010 | no disponible | HF + GGUF Q4_K_M (5,5 GB) |
| PrismVerify-4B | 4B (aprox.) | no disponible | no disponible | no disponible | HF |

No se dispone de datos de otros jueces de verificación externos para una comparación más amplia.

## Limitaciones y advertencias

- Sesgos: no documentados en la información disponible; al derivar de Qwen3.8 puede heredar sesgos del modelo base.
- Alucinación: el propio modelo es un verificador, pero sus veredictos y justificaciones pueden ser erróneos; se recomienda validación humana en decisiones críticas.
- Dominio financiero: en FinQA-OOD el F1 cae respecto al base (0,3061 frente a 0,3938) por el intercambio de recall por precisión; conviene calibrar umbrales según el caso de uso.
- Idioma: aunque los metadatos declaran multilingüe, la model card y los benchmarks están en inglés; el rendimiento en castellano no está verificado.
- Contexto: aunque soporta 262K tokens, el ejemplo de despliegue limita a 32.768 tokens; el rendimiento más allá de 6.500 tokens no está evaluado en los benchmarks reportados.
- Licencia Apache-2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.8-27B.
- El modelo está diseñado para verificación con contexto proporcionado; no debe usarse como generador general ni confiar en conocimiento externo, ya que las instrucciones exigen ceñirse solo al contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-27B
- GGUF: https://huggingface.co/flintglass/PrismVerify-27B-GGUF
- Companion 9B: https://huggingface.co/flintglass/PrismVerify-9B
- Companion 4B: https://huggingface.co/flintglass/PrismVerify-4B
- Encoder rápido: https://huggingface.co/flintglass/PrismVerify-Large
- Versión multilingüe: https://huggingface.co/flintglass/PrismVerify-Multilingual
- Demo: https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

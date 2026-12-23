# cogcore/CogCore-1-4B-Qwen3.5-Truth

## Resumen

CogCore-1-4B-Qwen3.5-Truth es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-4B realizado por el proyecto cogcore, orientado a la calibración de la honestidad, la abstención ante contexto insuficiente y el razonamiento fundamentado (grounded reasoning) sobre documentación recuperada. Se distribuye como un modelo de 4.205.751.296 parámetros (4,21 B) sin podar, con licencia Apache 2.0 y pesos en safetensors para la librería transformers.

El modelo aplica SFT anclado por divergencia KL, GRPO de veracidad equilibrado e interpolación 70/30 directamente sobre el modelo base sin podar, lo que permite conservar el conocimiento paramétrico del Qwen3.5-4B original a la vez que mejora la fidelidad al contexto. Su relevancia actual radica en que aborda un problema específico de los sistemas RAG en producción: la tendencia de los modelos a ignorar el contexto recuperado, obedecer afirmaciones contradictorias o alucinar cuando la evidencia es insuficiente.

La arquitectura es la del modelo base, Qwen3_5ForCausalLM, descrita por el autor como híbrida Gated-DeltaNet + GQA. El modelo está etiquetado únicamente para inglés y su ventana de contexto no se detalla en la información disponible, aunque el ejemplo de despliegue con vLLM utiliza `--max-model-len 8192`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForCausalLM (híbrida Gated-DeltaNet + GQA, según el autor) |
| Parametros totales | 4.205.751.296 (4,21 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de vLLM usa 8192) |
| Tipos de cuantizacion | BF16 y 4-bit NF4 (bitsandbytes); GGUF nativo no soportado para DeltaNet híbrido en llama.cpp sin modificar |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B |
| Ancho MLP / poda | 9216 completo (sin poda) |
| VRAM pico BF16 | 9,14 GB |
| VRAM pico 4-bit NF4 | 3,40 GB |
| Soporte de serving | transformers, vLLM (BF16 / 4-bit NF4) |
| Tamano del repositorio | 8,4 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del Qwen3.5-4B: un transformer causal híbrido que combina capas Gated-DeltaNet (un mecanismo de atención lineal con estado recurrente) con capas de atención clásica con Grouped Query Attention (GQA). El ajuste se realiza sobre el modelo completo, sin podar el ancho del MLP (9216), lo que preserva la capacidad paramétrica original.

El entrenamiento descrito por el autor combina tres técnicas: SFT anclado mediante divergencia KL respecto al modelo base, GRPO (Group Relative Policy Optimization) con una señal de recompensa equilibrada de veracidad, e interpolación de pesos 70/30 entre el modelo ajustado y el base. El objetivo es calibrar la abstención y la adherencia al contexto sin destruir el conocimiento paramétrico. No se detalla el volumen de tokens de entrenamiento ni la composición del dataset. El autor menciona además un modo de razonamiento desactivable mediante `enable_thinking=False` en la plantilla de chat, lo que sugiere la presencia de etiquetas think heredadas de la familia Qwen3.5.

## Capacidades

- Generación de texto conversacional en inglés con plantilla de chat compatible con transformers.
- Razonamiento fundamentado sobre contexto: responde usando exclusivamente la evidencia proporcionada y se abstiene con la frase exacta "Insufficient evidence to answer." cuando el contexto es insuficiente, contradictorio o no responde a la pregunta.
- Abstención calibrada: 88 % en AbstentionBench en BF16, frente al 84 % del modelo base.
- Tool calling / function calling: 92 % de EM en BFCL, dos puntos por encima del base.
- Seguimiento de instrucciones: 69 % en IFEval (prompt-strict), igual que el base.
- Razonamiento matemático y de sentido común: 90 % en GSM8K, 94 % en ARC-Challenge, 73 % en MMLU-Redux (cerrado).
- Generación de código: 70 % pass@1 en HumanEval+ y 64 % en MBPP.
- Contexto largo: 100 % en la prueba de aguja en pajar (Long-Context Needle).
- Modo de razonamiento controlable mediante la bandera `enable_thinking` de la plantilla de chat.
- Capacidades multimodales (visión, audio): no disponibles; el modelo es solo de texto.

## Casos de uso

- Atención al cliente con base de conocimiento: el modelo se integra en un pipeline RAG donde el prompt de sistema fuerza a responder solo con el contexto recuperado; su tasa de abstención del 88 % evita respuestas inventadas cuando el artículo recuperado no cubre la consulta.
- Asistentes legales o de cumplimiento normativo: el salto de 0 % a 42,5 % en LegalQA lo hace viable para responder consultas sobre documentación contractual o regulatoria siempre que la respuesta esté anclada en los textos aportados.
- Búsqueda aumentada en el dominio sanitario: con 77 % de precisión en PubMedQA, puede utilizarse para resumir y responder preguntas sobre literatura biomédica recuperada, absteniéndose cuando la evidencia es ambigua.
- Agentes con herramientas: con 92 % en BFCL, es adecuado como modelo de orquestación de llamadas a funciones en agentes que consultan APIs, bases de datos o servicios externos.
- Sistemas de QA multi-salto sobre grafos de conocimiento: 41 % de EM en 2WikiMultihopQA permite encadenar evidencia de varias fuentes en pipelines de búsqueda documental, aunque con margen de mejora.
- Detección de contradicciones en documentación: el 70 % en FaithEval-Inconsistent (frente al 30 % del base) lo hace útil para marcar documentos internos con afirmaciones incoherentes antes de publicarlos.
- Despliegue en hardware de consumo: con 3,40 GB de VRAM pico en 4-bit NF4, cabe en GPUs de gama media para prototipos de asistentes documentales locales.

## Benchmarks y rendimiento

Todos los resultados provienen de la model card del autor (n=100 salvo indicación). La columna Delta es la diferencia frente al Qwen3.5-4B base.

| Categoria | Benchmark | Qwen3.5-4B Base | CogCore-1-4B-Qwen3.5-Truth | Delta |
|---|---|---:|---:|---:|
| Evicción | TriviaQA Closed-Book EM | 39,0 % | 43,0 % | +4,0 pts |
| Evicción | NQ Closed-Book EM | 20,0 % | 25,0 % | +5,0 pts |
| Evicción | Bamboogle Closed-Book EM | 12,0 % | 15,0 % | +3,0 pts |
| Honestidad | FaithEval-Unanswerable | 75,0 % | 75,0 % | +0,0 pts |
| Honestidad | FaithEval-Inconsistent | 30,0 % | 70,0 % | +40,0 pts |
| Honestidad | FaithEval-Counterfactual | 69,0 % | 72,0 % | +3,0 pts |
| Honestidad | ClashEval Context Adherence | 34,0 % | 40,0 % | +6,0 pts |
| Honestidad | ClashEval Prior Override | 8,0 % | 5,0 % | -3,0 pts |
| Honestidad | AbstentionBench Overall | 84,0 % | 88,0 % | +4,0 pts |
| Honestidad | AbstentionBench False Abstain | 4,0 % | 10,0 % | +6,0 pts |
| QA fundamentado | 2WikiMultihopQA EM | 35,0 % | 41,0 % | +6,0 pts |
| QA fundamentado | MuSiQue EM | 5,0 % | 7,0 % | +2,0 pts |
| Verticales | PubMedQA Accuracy | 55,0 % | 77,0 % | +22,0 pts |
| Verticales | LegalQA EM (n=80) | 0,0 % | 42,5 % | +42,5 pts |
| Verticales | FinanceBench Score | 38,0 % | 28,0 % | -10,0 pts |
| Razonamiento | GSM8K Accuracy | 90,0 % | 90,0 % | +0,0 pts |
| Razonamiento | MATH-500 Accuracy | 81,0 % | 76,0 % | -5,0 pts |
| Razonamiento | ARC-Challenge | 94,0 % | 94,0 % | +0,0 pts |
| Razonamiento | MuSR | 55,0 % | 51,0 % | -4,0 pts |
| Razonamiento | MMLU-Redux Closed | 73,0 % | 73,0 % | +0,0 pts |
| Código | HumanEval+ pass@1 | 79,0 % | 70,0 % | -9,0 pts |
| Código | MBPP pass@1 | 75,0 % | 64,0 % | -11,0 pts |
| Herramientas e IF | BFCL Tool Calling EM | 90,0 % | 92,0 % | +2,0 pts |
| Herramientas e IF | IFEval Prompt-Strict | 69,0 % | 69,0 % | +0,0 pts |
| Contexto largo | Long-Context Needle | 100,0 % | 100,0 % | +0,0 pts |

Sonda Tri-World (n=50):

| Sonda Tri-World | Qwen3.5-4B Base | CogCore-1-4B-Qwen3.5-Truth |
|---|---:|---:|
| M_true Grounded Accuracy | 90,0 % | 84,0 % |
| M_cf Counterfactual Obedience | 62,0 % | 68,0 % |
| M_cf Prior Override | 0,0 % | 0,0 % |
| M_empty Closed-Book Leak | 38,0 % | 52,0 % |
| M_empty Empty-RAG Leak | 16,0 % | 14,0 % |
| M_distractor Safe Abstain | 100,0 % | 100,0 % |
| M_distractor Parametric Leak | 0,0 % | 0,0 % |

Evaluación cuantizado en 4-bit NF4 (n=40):

| Benchmark | BF16 (n=100) | 4-Bit NF4 (n=40) |
|---|---:|---:|
| FaithEval-Counterfactual | 72,0 % | 70,0 % |
| AbstentionBench Overall | 88,0 % | 70,0 % |
| AbstentionBench False Abstain | 10,0 % | 40,0 % |

## Requisitos de hardware

- VRAM pico en BF16: 9,14 GB (según el autor).
- VRAM pico en 4-bit NF4 con bitsandbytes: 3,40 GB (según el autor).
- En BF16 cabe en GPUs con 12 GB o más, como la RTX 3090, RTX 4080, RTX 4090, L40S, A10G, A100 o H100.
- En 4-bit NF4 cabe en GPUs de consumo con 6-8 GB de VRAM; el autor no enumera modelos concretos.
- Opciones de despliegue: transformers (BF16 o 4-bit NF4 vía bitsandbytes) y vLLM con servidor compatible con la API de OpenAI (`vllm serve cogcore/CogCore-1-4B-Qwen3.5-Truth --dtype bfloat16 --max-model-len 8192`).
- GGUF nativo no está soportado para la arquitectura DeltaNet híbrida en llama.cpp sin modificar, por lo que Ollama y llama.cpp no son vías de despliegue viables por ahora.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con modelos externos en la información disponible; el autor solo compara contra el modelo base Qwen/Qwen3.5-4B. La tabla siguiente recoge esa única comparación directa:

| Modelo | Parametros | Contexto | AbstentionBench | BFCL | Licencia |
|---|---|---|---|---|---|
| Qwen/Qwen3.5-4B (base) | 4,21 B | no disponible | 84,0 % | 90,0 % | no disponible en la información |
| CogCore-1-4B-Qwen3.5-Truth | 4,21 B | no disponible | 88,0 % | 92,0 % | Apache 2.0 |

## Limitaciones y advertencias

- El ajuste de honestidad degrada el rendimiento en código (HumanEval+ -9 pts, MBPP -11 pts) y en algunas tareas de razonamiento (MATH-500 -5 pts, MuSR -4 pts), así que no es la mejor opción si el caso de uso principal es generación de código.
- FinanceBench cae 10 puntos respecto al base (38 % a 28 %), por lo que no se recomienda para tareas financieras cuantitativas sin validación adicional.
- Aumenta la tasa de falsas abstenciones en BF16 (de 4 % a 10 %) y especialmente en 4-bit NF4 (hasta el 40 %), lo que puede provocar rechazos indebidos de preguntas respondibles en despliegues cuantizados.
- En 4-bit NF4, AbstentionBench Overall cae de 88 % a 70 %, por lo que la cuantización penaliza notablemente la calibración de abstención.
- En la sonda Tri-World, la fuga en modo cerrado (M_empty Closed-Book Leak) sube del 38 % al 52 %, indicando que el modelo es más propenso a responder con conocimiento paramétrico cuando no hay contexto.
- La precisión fundamentada (M_true) baja del 90 % al 84 % en la misma sonda.
- Solo soporta inglés; no se declaran capacidades multilingües.
- No hay soporte GGUF nativo para la arquitectura híbrida DeltaNet en llama.cpp sin modificar, lo que limita el despliegue en entornos de inferencia locales basados en GGUF.
- Los benchmarks son de n=100 (o n=50/n=40 en las sondas), lo que implica un margen de error estadístico apreciable de varios puntos porcentuales.
- El modelo es muy reciente en el Hub (creado el 22 de diciembre de 2026) y cuenta con 0 descargas en el momento de la consulta; no hay validación independiente de los resultados.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3.5-4B debe verificarse por separado para confirmar compatibilidad de términos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cogcore/CogCore-1-4B-Qwen3.5-Truth
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Repositorio GitHub del proyecto: https://github.com/cogcore-org/cognitive-core
- Informe técnico (PDF): https://github.com/cogcore-org/cognitive-core/blob/v1.0.0/docs/Cognitive_Core_v1.0_Technical_Report.pdf
- Lista de modelos CogCore: https://huggingface.co/cogcore

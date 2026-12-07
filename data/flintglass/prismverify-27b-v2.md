# flintglass/PrismVerify-27B-v2

## Resumen

PrismVerify-27B-v2 es un modelo de verificación de fidelidad (faithfulness) y detección de alucinaciones diseñado para pipelines de RAG. Lo desarrolla Flintglass Labs como un ajuste fino del modelo base Qwen/Qwen3.8-27B (Apache-2.0), sobre el que se ha aplicado un entrenamiento de refuerzo con GRPO on-policy orientado a emitir veredictos estructurados en JSON sobre si una afirmación está respaldada por un contexto dado. Su función es actuar como juez determinista dentro de sistemas de generación aumentada por recuperación, sustituyendo o complementando evaluaciones con LLM-as-a-judge.

El modelo tiene 27.781.427.952 parámetros (aproximadamente 27,8 mil millones) en formato BF16 nativo, con un repositorio de 56,5 GB que incluye los pesos fusionados en 18 shards más un adaptador LoRA PEFT independiente. Se distribuye bajo licencia Apache-2.0 y está etiquetado como compatible con endpoints de transformers. Su propuesta de valor es la reducción drástica de falsos positivos (documentos marcados erróneamente como alucinación) frente al modelo base, manteniendo una salida JSON estricta y parseable sin necesidad de un segundo modelo juez.

Es relevante ahora porque ataca un problema operativo concreto en producción de RAG: la tasa de falsos positivos de los verificadores. Según la model card, el modelo reduce el FPR de forma notable en varios benchmarks (por ejemplo, de 30,7% a 11,3% en RAGTruth-Test), lo que lo hace más utilizable en pipelines automatizados donde un falso positivo bloquea respuestas correctas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen3.8; el autor no detalla variantes MoE ni híbridas) |
| Parametros totales | 27.781.427.952 (~27,8 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (la model card menciona evaluación en LongRAG-Bench, pero no declara la ventana nativa) |
| Tipos de cuantizacion | GGUF Q4_K_M (~16 GB) y Q5_K_M (~19 GB) publicados en el repo GGUF; BF16 nativo en el repo principal |
| Idiomas soportados | inglés y multilingüe (según etiquetas) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16, 18 shards) + adaptador LoRA PEFT en `lora/`; GGUF en repo separado |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer decoder-only de aproximadamente 27,8 mil millones de parámetros. Sobre esa base, Flintglass Labs aplica un ajuste fino con GRPO (Group Relative Policy Optimization) on-policy con clipping tipo PPO, usando `r=32`, `alpha=32` y `K=8` rollouts por prompt. La recompensa combina fidelidad determinista con un castigo por JSON inválido, entrenando sobre el corpus PrismVerify-Corpus más pares contrafactuales de PrismVerify-Hard. El resultado es un adaptador LoRA que se fusiona en BF16 nativo en 18 shards y que también se distribuye por separado.

La innovación principal no está en la arquitectura del transformer sino en el objetivo de entrenamiento: el modelo aprende a emitir un veredicto estructurado (`FAITHFUL`, `UNSUPPORTED`, `CONTRADICTION`) con un campo booleano `hallucinated` y una justificación breve, en lugar de texto libre. El entrenamiento con RL sobre pares contrafactuales busca específicamente reducir falsos positivos, es decir, casos en que el modelo base marcaba como no fiel una afirmación que sí estaba respaldada. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los nombres de corpus.

## Capacidades

- Verificación de fidelidad: dado un contexto y una afirmación, emite un veredicto JSON con `verdict`, `hallucinated` y `reason`.
- Detección de alucinaciones en respuestas generadas por LLM dentro de pipelines RAG.
- Salida estructurada estricta: el prompt de sistema fuerza JSON parseable, lo que facilita la integración en pipelines automatizados.
- Evaluación como juez (LLM-as-a-judge) para groundedness y faithfulness, sin necesidad de un segundo modelo evaluador.
- Manejo de contexto largo: evaluado en LongRAG-Bench con resultados reportados de 95,30% Macro F1.
- Capacidades multilingües declaradas en las etiquetas, aunque la evaluación publicada es en inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking: la model card usa `enable_thinking=False` en los ejemplos; no se documenta un modo de razonamiento explícito para esta tarea.
- Capacidades de visión: el pipeline se declara `image-text-to-text` y se carga con `AutoModelForImageTextToText`, pero la model card no documenta tareas de visión ni resultados multimodales.

## Casos de uso

- Verificación de respuestas RAG en producción: tras la generación, se pasa el contexto recuperado y la respuesta del LLM al verificador; si devuelve `UNSUPPORTED` o `CONTRADICTION`, el pipeline puede bloquear, regenerar o marcar la respuesta para revisión. La baja tasa de falsos positivos reportada (11,3% en RAGTruth-Test) reduce el bloqueo de respuestas correctas.
- Evaluación offline de sistemas RAG: usar el modelo como juez determinista (`temperature=0`) para puntuar fidelidad de un conjunto de prueba y comparar versiones de un pipeline sin depender de anotadores humanos.
- Filtrado de datos de entrenamiento: detectar pares contexto-respuesta no fieles en datasets sintéticos antes de usarlos para ajuste fino, usando el veredicto JSON como criterio de descarte.
- Moderación de contenido factual en asistentes: interceptar afirmaciones no respaldadas en respuestas de atención al cliente o asistentes internos antes de mostrarlas al usuario.
- Auditoría de documentos financieros: el benchmark FinQA-OOD sugiere uso en dominios numéricos; se puede verificar que las cifras citadas en un informe coinciden con la fuente recuperada.
- Verificación en contexto largo: con LongRAG-Bench como referencia, se puede aplicar a resúmenes de documentos extensos donde la afirmación y la evidencia están separadas por miles de tokens.
- Integración en pipelines de CI/CD de prompts: ejecutar el verificador sobre un conjunto dorado en cada cambio de prompt o modelo para detectar regresiones de fidelidad antes de desplegar.

## Benchmarks y rendimiento

Resultados publicados en la model card, evaluados con `temperature=0`, `enable_thinking=False` y parser JSON estricto, comparando el modelo con su base Qwen/Qwen3.8-27B sobre 9.923 documentos estrictamente held-out:

| Benchmark | Documentos | Base Qwen3.8-27B | PrismVerify-27B-v2 | Delta |
|---|---:|---:|---:|---:|
| Macro F1 medio (5 benchmarks) | 8.857 | 75,55% | 79,68% | +4,13 pts |
| F1 de alucinación medio (5 benchmarks) | 8.857 | 72,42% | 73,88% | +1,46 pts |
| RAGTruth-Test (Macro F1) | 2.700 | 77,59% (FPR 30,7%) | 86,11% (FPR 11,3%) | +8,52 pts, FPR 2,7× menor |
| HaluEval-Test (Macro F1) | 1.500 | 69,74% (FPR 44,4%) | 73,58% (FPR 32,0%) | +3,84 pts |
| DocNLI-Test (Macro F1) | 2.000 | 76,28% (FPR 36,6%) | 81,35% (FPR 17,6%) | +5,07 pts, FPR 2,1× menor |
| FinQA-OOD (Macro F1) | 1.657 | 61,16% (FPR 26,6%) | 62,08% (FPR 12,1%) | +0,92 pts, FPR 2,2× menor |
| LongRAG-Bench (Macro F1) | 1.000 | 92,99% (FPR 9,8%) | 95,30% (FPR 6,2%) | +2,31 pts |
| PrismVerify-Hard (F1 / Pairwise) | 1.066 | 98,23% / 96,44% (FPR 2,63%) | 98,29% / 96,62% (FPR 0,56%) | FPR 4,7× menor (3/533 FP) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para BF16: aproximadamente 55,6 GB solo para pesos, más overhead de activaciones; se recomienda al menos 64-80 GB.
- VRAM para GGUF Q4_K_M: alrededor de 16 GB de pesos, lo que requiere una GPU de 24 GB (RTX 3090, RTX 4090) para caber con margen.
- VRAM para GGUF Q5_K_M: alrededor de 19 GB de pesos, también viable en GPU de 24 GB.
- GPU recomendadas: A100 80 GB o H100 80 GB para BF16 sin cuantizar; RTX 4090 (24 GB) o RTX 3090 (24 GB) para Q4_K_M y Q5_K_M.
- Cabe en GPU de consumo: sí, en RTX 4090/3090 con cuantización Q4_K_M o Q5_K_M.
- Opciones de despliegue: transformers (ejemplo oficial), llama.cpp u Ollama vía GGUF, y presumiblemente vLLM/TGI aunque no se documentan explícitamente.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-27B-v2 | ~27,8 mil millones | no disponible | Verificador RAG con GRPO | Apache-2.0 | Hugging Face (BF16 + GGUF + LoRA) |
| Qwen/Qwen3.8-27B (base) | ~27,8 mil millones | no disponible | LLM generalista | Apache-2.0 | Hugging Face |
| PrismVerify-27B (v1) | ~27,8 mil millones | no disponible | Verificador RAG (versión previa) | Apache-2.0 | Hugging Face |

No se dispone en la información proporcionada de otros verificadores de alucinaciones comparables con especificaciones verificables, por lo que la comparativa se limita al modelo base y a la versión anterior del mismo autor.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al derivar de Qwen3.8-27B hereda los sesgos del modelo base, no evaluados aquí.
- Riesgo de alucinación: aunque el modelo está entrenado para detectar alucinaciones, puede emitir veredictos incorrectos; la propia model card reporta FPR no nulo (por ejemplo, 32,0% en HaluEval-Test), lo que implica falsos positivos en producción.
- Limitaciones de idioma: la evaluación publicada es en inglés; el rendimiento en otros idiomas declarados como multilingües no está cuantificado.
- Limitaciones de contexto: la ventana nativa no se declara; los resultados en LongRAG-Bench no garantizan comportamiento correcto más allá de la longitud evaluada.
- Dependencia de formato: el modelo espera un prompt de sistema específico y un formato `[CONTEXT]`/`[CLAIM]`; desviarse de ese formato puede degradar la salida JSON.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero conviene revisar las obligaciones de atribución y las condiciones del modelo base Qwen3.8-27B.
- Caveat de producción: los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente; el recuento de descargas y likes es cero en el momento de la consulta, lo que indica escasa validación externa.
- El pipeline declarado es `image-text-to-text` pero no se documentan capacidades ni evaluaciones multimodales, lo que puede generar confusión en el despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-27B-v2
- GGUF verificado: https://huggingface.co/flintglass/PrismVerify-27B-v2-GGUF
- Versión anterior: https://huggingface.co/flintglass/PrismVerify-27B
- Colección Flintglass Prism Open Agent and RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

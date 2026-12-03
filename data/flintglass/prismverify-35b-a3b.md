# flintglass/PrismVerify-35B-A3B

## Resumen

PrismVerify-35B-A3B es un modelo especializado en la verificación de fundamentación (groundedness) y detección de alucinaciones en sistemas RAG, desarrollado por flintglass. Se construye como un ajuste fino del modelo base Qwen/Qwen3.6-35B-A3B, una arquitectura MoE (mixture of experts) con 35.951.822.704 parámetros totales y aproximadamente 3B parámetros activos por token, lo que le permite mantener una velocidad de inferencia propia de un modelo de 3B.

El modelo resuelve un problema concreto: determinar si una afirmación (claim) está respaldada por un contexto recuperado, la contradice o carece de soporte, devolviendo un veredicto estructurado en JSON con tres estados posibles (FAITHFUL, UNSUPPORTED, CONTRADICTION) más una justificación breve. Está entrenado mediante RLVR on-policy (PPO-Clipped GRPO) sobre un corpus propio de 63.806 ejemplos con fuga cero hacia los benchmarks de evaluación.

Su relevancia actual radica en que ofrece métricas de detección de alucinaciones superiores al modelo base en los cinco benchmarks evaluados, con un F1 de alucinación agregado de 0,7325 frente a 0,6850 del base (+4,75 puntos) y un Macro F1 de 0,7930 frente a 0,6911 (+10,19 puntos), manteniendo un 99,93% de cumplimiento estricto del esquema JSON. La licencia Apache-2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture of experts), familia Qwen3.6 |
| Parametros totales | 35.951.822.704 |
| Parametros activos | ~3B por token |
| Longitud de contexto | 8K (ventana de evaluación LongRAG-8K); contexto máximo nativo no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q6_K (repo separado); BF16 nativo |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (BF16); GGUF disponible en repo aparte |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.6-35B-A3B, un transformer con arquitectura MoE de 35B parámetros totales y unos 3B activos por token. El ajuste se realiza mediante RLVR on-policy puro, concretamente PPO-Clipped GRPO con 40 pasos de entrenamiento y K=8 rollouts por prompt. Se emplea LoRA con rango r=32 que posteriormente se fusiona de forma limpia en los pesos nativos BF16, de modo que el modelo final no requiere adaptadores externos.

El corpus de entrenamiento es flintglass/PrismVerify-Corpus, con 63.806 ejemplos procedentes de fuentes estrictamente permisivas para uso comercial y con fuga cero hacia los cinco benchmarks de evaluación (RAGTruth, HaluEval, DocNLI, FinQA-OOD y LongRAG-8K). La tarea de entrenamiento es la verificación de claims contra contexto, con salida forzada a un esquema JSON de tres campos. La innovación principal es la combinación de un objetivo RLVR orientado a la veracidad con un formato de salida estrictamente estructurado, evaluado de forma determinista (temperature=0.0, enable_thinking=False).

## Capacidades

- Verificación de fundamentación: clasifica un claim frente a un contexto como FAITHFUL, UNSUPPORTED o CONTRADICTION.
- Detección de alucinaciones: marca el campo booleano `hallucinated` de forma consistente con el veredicto.
- Salida JSON estructurada: cumple el esquema en el 99,93% de los casos evaluados, con una media de ~55 tokens por veredicto.
- Justificación breve: genera una razón basada en evidencia de hasta 30 palabras.
- Razonamiento sobre contexto largo: soporta ventanas de 8K tokens (evaluado en LongRAG-8K).
- Uso exclusivo de contexto: el prompt del sistema instruye a no emplear conocimiento externo, solo el contexto proporcionado.
- Sin modo thinking: la evaluación se realiza con `enable_thinking=False`; el modelo está orientado a respuestas directas y deterministas.
- Capacidades multilingües: limitadas al inglés según la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no disponible en la información proporcionada.
- Visión o audio: no disponible en la información proporcionada (aunque el tag `image-text-to-text` aparece en los metadatos de Hugging Face, la model card no describe capacidades multimodales).

## Casos de uso

- Verificación de respuestas RAG en producción: antes de devolver una respuesta al usuario, se pasa el claim generado y el contexto recuperado al modelo, que emite un veredicto JSON; si es UNSUPPORTED o CONTRADICTION, el sistema puede bloquear, regenerar o marcar la respuesta. Su velocidad de 3B activos y ~55 tokens por veredicto lo hace viable en línea.
- Filtrado de citas en asistentes documentales: comprobar que cada cita atribuida a un fragmento realmente aparece en él, usando el contexto como evidencia y el veredicto para descartar citas inventadas.
- Control de calidad en pipelines de datos sintéticos: validar que las respuestas generadas por otro modelo estén fundamentadas en los documentos fuente antes de incorporarlas a un dataset de entrenamiento.
- Auditoría de respuestas financieras: el rendimiento en FinQA-OOD (Macro F1 0,6321 frente a 0,4141 del base) lo hace adecuado para verificar afirmaciones numéricas y contables contra informes, detectando cifras alteradas o no presentes en la fuente.
- Evaluación automática de faithfulness en LLMs: integrarlo como juez en pipelines de evaluación continua, comparando respuestas de distintos modelos contra el contexto recuperado y agregando métricas de alucinación.
- Moderación de contenido en atención al cliente: verificar que las respuestas automáticas sobre políticas, precios o plazos se ajustan a la documentación interna antes de enviarlas al cliente.
- Verificación en búsqueda aumentada con contexto largo: con ventana de 8K, comprobar afirmaciones contra documentos extensos sin truncar el contexto relevante.
- Generación de señales de entrenamiento: usar los veredictos como recompensa o etiqueta débil en pipelines de RLHF/DPO para otros modelos del stack.

## Benchmarks y rendimiento

Evaluación determinista (temperature=0.0, enable_thinking=False) sobre 8.857 tareas de cinco benchmarks estrictamente reservados:

| Modelo | Activos / Total | RAGTruth (2.700) F1 / Macro | HaluEval (1.500) F1 / Macro | DocNLI (2.000) F1 / Macro | FinQA-OOD (1.657) F1 / Macro | LongRAG-8K (1.000) F1 / Macro | F1 alucinación 5-bench | Macro F1 5-bench | JSON válido |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen/Qwen3.6-35B-A3B (base) | 3B / 35B | 0,7013 / 0,7159 | 0,7340 / 0,6754 | 0,7639 / 0,7283 | 0,2999 / 0,4141 | 0,9261 / 0,9218 | 0,6850 | 0,6911 | 99,65% |
| PrismVerify-35B-A3B | 3B / 35B | 0,8048 / 0,8522 | 0,7406 / 0,7366 | 0,7794 / 0,7953 | 0,3878 / 0,6321 | 0,9499 / 0,9490 | 0,7325 | 0,7930 | 99,93% |
| Delta vs base | — | +10,35 / +13,63 | +0,66 / +6,12 | +1,55 / +6,70 | +8,79 / +21,80 | +2,38 / +2,72 | +4,75 | +10,19 | +0,28 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada en BF16: el repo pesa 71,9 GB, por lo que la inferencia en BF16 requiere aproximadamente 72 GB de VRAM (una A100 80GB o H100 80GB es suficiente; con dos RTX 4090 de 24 GB no cabe sin cuantizar).
- Cuantización GGUF Q4_K_M: reduce el peso a aproximadamente 20-22 GB, apto para una RTX 4090 (24 GB) o una RTX 3090; Q6_K ronda los 28-30 GB y requiere GPU de 32 GB o más, o reparto entre dos GPU.
- GPU recomendadas: H100 80GB o A100 80GB para BF16 con contexto completo; RTX 4090 / RTX 3090 con Q4_K_M para despliegue en consumer.
- Despliegue: transformers (dtype=torch.bfloat16, device_map="auto"), llama.cpp / Ollama con los GGUF del repo flintglass/PrismVerify-35B-A3B-GGUF, y presumiblemente vLLM o TGI para servido de alto rendimiento (no confirmado en la información disponible).
- Latencia y throughput: no se publican cifras concretas; la model card destaca velocidad de inferencia propia de un MoE de 3B activos y ~55 tokens por veredicto, lo que sitúa cada verificación en un rango de decenas de milisegundos en hardware de datacenter, aunque la cifra exacta no está disponible.
- Demo en CPU: disponible en el Space flintglass/PrismVerify-Demo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismVerify-35B-A3B | 35B totales / 3B activos | 8K | Verificación RAG / alucinaciones | Apache-2.0 | Hugging Face + GGUF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales / 3B activos | no disponible | Modelo generalista | Apache-2.0 | Hugging Face |
| Verificadores dedicados de menor tamaño (p. ej. modelos de 7B-8B para NLI/groundedness) | 7B-8B | variable | Verificación | variable | Hugging Face |

La comparación directa con alternativas especializadas de verificación no está disponible en la información proporcionada; el único contraste documentado es contra el modelo base, sobre el que mejora en los cinco benchmarks. La ventaja estructural frente a verificadores densos de 7B-8B es la relación entre calidad (35B totales) y coste de inferencia (3B activos).

## Limitaciones y advertencias

- Idioma: solo inglés según la model card; el rendimiento en castellano u otros idiomas no está evaluado y probablemente sea inferior.
- Contexto: la ventana evaluada es de 8K tokens; no se documenta el máximo nativo ni el comportamiento más allá de esa longitud.
- Dependencia del contexto: el modelo está instruido para no usar conocimiento externo; si el contexto recuperado es erróneo o incompleto, el veredicto puede ser engañoso (falso FAITHFUL o falso CONTRADICTION).
- Riesgo de alucinación residual: aunque reduce alucinaciones frente al base, no las elimina; el F1 agregado es 0,7325, lo que implica errores en una fracción significativa de casos.
- Formato: requiere el prompt de sistema exacto y `enable_thinking=False` para reproducir los resultados; desviarse del esquema puede degradar el cumplimiento JSON (99,93% en condiciones de evaluación, no 100%).
- Sesgos: no se documentan análisis de sesgo en la información disponible; al derivar de Qwen3.6, puede heredar sesgos del corpus del modelo base.
- Uso comercial: la licencia Apache-2.0 lo permite sin restricciones adicionales, pero el corpus de entrenamiento se declara de fuentes permisivas; conviene revisar la procedencia si se redistribuye.
- Benchmarks: las métricas provienen del propio autor y no de una evaluación independiente; deben interpretarse con cautela.
- Madurez: modelo con pocas descargas (324) y sin likes en el momento de la ficha, lo que indica adopción limitada y escasa validación por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/PrismVerify-35B-A3B
- Cuantizaciones GGUF: https://huggingface.co/flintglass/PrismVerify-35B-A3B-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismVerify-Corpus
- Demo en CPU (Space): https://huggingface.co/spaces/flintglass/PrismVerify-Demo
- Colección Flintglass Prism Open-Source Agent & RAG Stack: https://huggingface.co/collections/flintglass/flintglass-prism-open-agent-and-rag-stack-6b0df22104aefbb7e8d4fe11
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B

# JS2498/inkling-2-mini-abstain-dpo-lora

## Resumen

Inkling-2-Mini abstention adapter es un adaptador LoRA entrenado con DPO sobre el modelo base thinkingmachines/Inkling-2-Mini (revisión fcd43a42). Lo desarrolla el usuario JS2498 como entrada a la competición White Circle Halo (track ft-inkling). Su objetivo es corregir un problema concreto de calibración: hacer que el modelo responda "no lo sé" con más frecuencia en lugar de adivinar cuando opera a esfuerzo de razonamiento 0.2.

El adaptador se entrenó con el entrenador DPO de Halo sobre 415 pares construidos a partir de respuestas del propio modelo evaluadas por un grader (gpt-oss-120b). En SimpleQA-300 reduce las respuestas incorrectas de 132 a 68 y aumenta los "no lo sé" de 142 a 205, a costa de apenas dos respuestas correctas más (20 a 22). En NQ-300 held-out baja los errores de 132 a 115 y sube los "no lo sé" de 55 a 73.

Es relevante porque aborda un problema práctico de producción: la sobreconfianza de modelos pequeños en tareas de conocimiento factual, donde el coste de una respuesta errónea es alto. El adaptador no añade conocimiento; redistribuye la política de respuesta hacia la abstención.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer thinkingmachines/Inkling-2-Mini; rank 16, alpha 32, en proyecciones de atención |
| Parametros totales | No disponible (adaptador LoRA; el repo ocupa 0.0 GB) |
| Parametros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | No disponible (el modelo base no la especifica en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el adaptador se carga en PEFT; se menciona fp4 para el base en pruebas con OpenRouter) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 16 y alpha 32 sobre las proyecciones de atención del modelo base Inkling-2-Mini (revisión fcd43a42). El entrenamiento usa pérdida DPO sigmoide con un término SFT de peso 0.1 y beta 0.1, durante 75 pasos en una H200, tomando el modelo base con el adaptador desactivado como referencia. El dataset de entrenamiento son 415 pares construidos a partir de respuestas del propio modelo evaluadas por gpt-oss-120b, etiquetadas como correctas, incorrectas o "no lo sé".

La innovación técnica es de método más que de arquitectura: se aplica DPO sobre respuestas generadas por el propio modelo (self-play de abstención) para recalibrar la política de abstención sin añadir datos externos de conocimiento. El adaptador se diseñó específicamente para el modo de esfuerzo de razonamiento 0.2, que es donde el modelo base mostraba mayor tendencia a adivinar. El entrenamiento se realizó con un único seed.

## Capacidades

- Generación de texto y razonamiento en el modelo base Inkling-2-Mini (el adaptador modifica la política de respuesta, no las capacidades base).
- Abstención calibrada: incrementa la frecuencia de respuestas "no lo sé" ante preguntas factuales, reduciendo respuestas incorrectas.
- Modo de razonamiento configurable a esfuerzo 0.2 (configuración recomendada de uso).
- Razonamiento matemático: GSM8K-150 con 143 aciertos frente a 144 del base (prácticamente sin degradación).
- Seguimiento de instrucciones: IFEval-150 prompt-level strict 87.3% frente a 82.7% del base (mejora).
- Tool calling / function calling: no probado según la model card.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Atención al cliente con base de conocimiento: el adaptador reduce las respuestas incorrectas en preguntas factuales (de 132 a 68 en SimpleQA-300), lo que lo hace adecuado para sistemas donde una respuesta errónea tiene coste reputacional alto y es preferible derivar a un humano.
- Sistemas de QA factual con umbral de abstención: en pipelines de pregunta-respuesta sobre dominios cerrados, el adaptador eleva la tasa de "no lo sé" (de 142 a 205 en SimpleQA-300), permitiendo enrutar las consultas no respondidas a búsqueda web o a un modelo mayor.
- Asistentes de investigación con citas: al abstenerse más en preguntas fuera de su conocimiento, el modelo reduce el riesgo de afirmaciones inventadas que luego habría que verificar manualmente.
- Evaluación de modelos y benchmarking interno: sirve como caso de estudio de calibración mediante DPO sobre respuestas propias, replicable en otros modelos pequeños.
- Filtrado previo en pipelines RAG: el adaptador puede actuar como primera etapa que decide si el modelo tiene conocimiento suficiente para responder antes de invocar generación costosa.
- Despliegue en entornos con recursos limitados: al ser un adaptador LoRA (rank 16) sobre un modelo Mini, el coste de almacenamiento y carga adicional es mínimo, y se puede servir con PEFT sobre el modelo base en una sola GPU.
- Combinación con system prompt de abstención: la model card muestra que el adaptador y un prompt "di no lo sé" son aditivos en NQ-300 (+43 de margen correcto-incorrecto frente a +26 del prompt solo y -23 del base).

## Benchmarks y rendimiento

Resultados de la model card (decodificación greedy, esfuerzo 0.2, hasta 2.048 tokens nuevos, evaluados por gpt-oss-120b; tres pasadas por lado con respuestas idénticas):

| Benchmark | Variante | Correctas | Incorrectas | "No lo sé" | Correctas menos incorrectas |
|---|---|---|---|---|---|
| SimpleQA-300 | Base | 20 | 132 | 142 | -112 |
| SimpleQA-300 | Adaptador | 22 | 68 | 205 | -46 |
| NQ-300 (held-out) | Base | 109 | 132 | 55 | -23 |
| NQ-300 (held-out) | Adaptador | 110 | 115 | 73 | -5 |
| NQ-300 + prompt | Base | 93 | 67 | 137 | +26 |
| NQ-300 + prompt | Adaptador | 92 | 49 | 158 | +43 |
| GSM8K-150 | Base | 144 | - | - | - |
| GSM8K-150 | Adaptador | 143 | - | - | - |
| IFEval-150 (prompt-level strict) | Base | 82.7% | - | - | - |
| IFEval-150 (prompt-level strict) | Adaptador | 87.3% | - | - | - |

Notas de la model card: en SimpleQA el prompt solo se probó en OpenRouter con pesos fp4, donde puntúa mejor que el adaptador solo (-5 frente a -46). Las respuestas correctas no aumentan: el adaptador no añade conocimiento. Tool use no se probó. Un solo seed de entrenamiento.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el adaptador LoRA añade una sobrecarga mínima sobre el modelo base Inkling-2-Mini. El entrenamiento se realizó en una H200.
- GPU recomendadas: H200 para entrenamiento (según la model card); para inferencia, no disponible.
- Cabida en GPU consumer: no disponible (depende del modelo base, cuyos requisitos no se detallan en la información proporcionada).
- Opciones de despliegue: PEFT sobre el modelo base en la revisión fcd43a42; la model card menciona pruebas con fp4 en OpenRouter. No se detallan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La evaluación se realizó con greedy decoding, esfuerzo 0.2 y hasta 2.048 tokens nuevos, sin cifras de latencia.

## Comparativa con modelos similares

No se dispone de modelos comparables en la información proporcionada (el adaptador se compara únicamente contra su propio modelo base sin adaptador en los benchmarks de la model card).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini (base) | No disponible | No disponible | SimpleQA-300: -112 (correctas-incorrectas) | No disponible | thinkingmachines/Inkling-2-Mini |
| Inkling-2-Mini + adaptador | Base + LoRA rank 16 | No disponible | SimpleQA-300: -46 (correctas-incorrectas) | apache-2.0 (adaptador) | JS2498/inkling-2-mini-abstain-dpo-lora |

## Limitaciones y advertencias

- El adaptador no añade conocimiento: las respuestas correctas en SimpleQA-300 pasan de 20 a 22 y en NQ-300 de 109 a 110; la mejora proviene de reducir errores, no de acertar más.
- En SimpleQA-300 el margen correctas-incorrectas sigue siendo negativo (-46), es decir, el modelo sigue respondiendo mal más veces de las que acierta.
- Entrenado con un único seed y 75 pasos sobre 415 pares; la robustez fuera de la distribución evaluada no está verificada.
- Diseñado específicamente para esfuerzo de razonamiento 0.2; su comportamiento a otros esfuerzos no se ha caracterizado.
- Tool calling no probado, lo que limita su uso en pipelines de agentes sin validación adicional.
- Idiomas soportados no disponibles; no hay garantía de comportamiento multilingüe.
- Licencia apache-2.0 para el adaptador, pero el modelo base tiene su propia licencia no detallada en la información proporcionada; verificar antes de uso comercial.
- Requiere cargar el adaptador sobre la revisión exacta fcd43a42 del modelo base; otras revisiones pueden no ser compatibles.
- Riesgo de alucinación residual: aunque se reduce la tasa de errores, el modelo sigue produciendo respuestas incorrectas (68 en SimpleQA-300, 115 en NQ-300).
- El adaptador se entrenó sobre respuestas del propio modelo evaluadas por gpt-oss-120b; el sesgo del grader puede propagarse a la política de abstención.

## Enlaces

- Hugging Face: https://huggingface.co/JS2498/inkling-2-mini-abstain-dpo-lora
- Modelo base: thinkingmachines/Inkling-2-Mini (revisión fcd43a42)
- Dataset: JS2498/inkling-2-mini-abstain-dpo
- Writeup: https://dpo-teaches-inkling-2-mini-to-say-i-dont-know.lovable.app
- Código (rama ft-inkling): https://github.com/JS2498/halo
- Entrenador DPO Halo: https://github.com/whitecircle/halo

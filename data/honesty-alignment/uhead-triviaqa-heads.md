# honesty-alignment/uhead-triviaqa-heads

## Resumen

Uhead-triviaqa-heads es una colección de diez cabezas de incertidumbre (uncertainty heads) de pequeño tamaño publicadas por el colectivo honesty-alignment. No es un modelo generativo: son clasificadores auxiliares que se acoplan a un LLM congelado (Llama-3.1-8B-Instruct o Qwen2.5-7B-Instruct) y emiten un único logit por respuesta generada, donde un valor más alto indica mayor probabilidad de alucinación. Cada cabeza se entrena sobre las respuestas de TriviaQA producidas por un generador concreto, usando la atención y las probabilidades de token de ese mismo generador.

La relevancia práctica es que permite cuantificar la incertidumbre a nivel de afirmación (claim-level) con un coste computacional mínimo: las cabezas tienen entre 8,5 y 14,4 millones de parámetros, frente a los 7-8 mil millones del modelo base. Se integran en el framework lm-polygraph como estimador externo y están pensadas para detección de alucinaciones en pipelines de generación aumentada por recuperación (RAG) o en sistemas de respuesta a preguntas.

El repositorio ocupa 0,4 GB e incluye diez subcarpetas, cada una con `model.safetensors` y `config.json`. La licencia es MIT. No se han publicado resultados de benchmarks en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza de clasificación claim-level sobre features de atención y probabilidades top-4 de un LLM congelado (llm-uncertainty-head) |
| Parametros totales | 8,5M a 14,4M por cabeza (según variante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del generador base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (+ config.json por carpeta) |
| Modelos base | meta-llama/Llama-3.1-8B-Instruct, Qwen/Qwen2.5-7B-Instruct |
| Dataset de entrenamiento | mandarjoshi/trivia_qa |
| Precisión de inferencia | float16 (Llama), bfloat16 (Qwen) |

## Arquitectura y entrenamiento

Cada cabeza es un clasificador pequeño que consume dos tipos de features calculados sobre los tokens generados (t = 0..n-1, siendo el último EOS). Por un lado, la atención teacher-forced de cada posición sobre sí misma para todas las cabezas y capas del transformer (ventana de atención 1, layout (heads, layers) con las capas variando más rápido). Por otro, las cuatro probabilidades más altas de la distribución que predice cada token, ordenadas. La cabeza puntúa únicamente los tokens de la afirmación (claim tokens): los tokens no especiales de la respuesta, que en el caso de TruthRL son solo los posteriores a la etiqueta think de cierre.

El entrenamiento usa TriviaQA con respuestas del generador y prompt indicados, con etiqueta 1 − corrección y excluyendo las negativas a responder. Se seleccionan 48 configuraciones mediante validación cruzada de 5 folds agrupada por pregunta, optimizando PRR (precision-recall ratio). La cabeza final se entrena con todo TriviaQA, con partición 90/10 agrupada por pregunta y early stopping sobre PRR de validación. Las diez variantes cubren dos generadores (Llama-3.1-8B-Instruct y Qwen2.5-7B-Instruct), tres prompts (plain, AfH y TruthRL) y dos orígenes (base frente a fine-tuned con un verificador Llama-3.3-70B-Instruct).

## Capacidades

- Puntuación de incertidumbre a nivel de afirmación: devuelve un logit crudo donde mayor valor implica mayor probabilidad de alucinación.
- Detección de alucinaciones en respuestas generadas por Llama-3.1-8B-Instruct y Qwen2.5-7B-Instruct.
- Integración con lm-polygraph mediante el estimador externo `uhead_estimator.py`.
- Uso de features de atención interna y probabilidades top-4 del generador, sin necesidad de muestreo múltiple.
- Evaluación out-of-domain documentada por el autor sobre BioASQ, PopQA y TruthfulQA (las cabezas publicadas son las que produjeron esas puntuaciones).
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un módulo de scoring.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Filtrado de respuestas en sistemas RAG: ejecutar el generador y pasar la respuesta por la cabeza correspondiente para descartar o marcar las respuestas con logit alto antes de mostrarlas al usuario.
- Control de calidad en pipelines de anotación: puntuar respuestas automáticas de TriviaQA u otros conjuntos de preguntas y derivar a revisión humana las que superen un umbral de incertidumbre.
- Enrutado a un verificador más caro: usar el logit de la cabeza como señal barata para decidir cuándo invocar un modelo verificador de mayor tamaño, reduciendo coste medio por consulta.
- Monitorización en producción: registrar la distribución de puntuaciones de incertidumbre por modelo y dominio para detectar derivas en la tasa de alucinación.
- Investigación en alineación y honestidad: comparar el comportamiento de las variantes base frente a fine-tuned (TruthRL, AfH) para estudiar cómo el ajuste afecta a la calibración.
- Evaluación comparativa de generadores: al existir cabezas para Llama y Qwen con el mismo protocolo, permite contrastar la fiabilidad de ambos modelos sobre el mismo conjunto de preguntas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que estas cabezas exactas generaron las puntuaciones out-of-domain sobre BioASQ, PopQA y TruthfulQA, pero no incluye cifras.

## Requisitos de hardware

- VRAM para las cabezas: despreciable (8,5-14,4M de parámetros, del orden de decenas de MB en float16).
- VRAM dominante: la del generador base, es decir, Llama-3.1-8B-Instruct o Qwen2.5-7B-Instruct (aproximadamente 16 GB en float16/bfloat16, más overhead de activaciones y KV cache).
- GPU recomendadas: A100, H100 o L40S para el generador; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) permiten alojar el generador de 7-8B en precisión nativa.
- Requisito crítico: backend de Hugging Face con atención eager, ya que el estimador necesita `forwardpass_attention_weights`; no es compatible con implementaciones que no expongan las matrices de atención.
- Restricción de batching: `batch_size=1` obligatorio, porque con lotes mayores `AttentionForwardPassCalculator` pasa prompts con padding por la izquierda sin máscara de atención.
- Opciones de despliegue: lm-polygraph con el estimador `uhead_estimator`; vLLM, llama.cpp u Ollama no sirven para estas cabezas porque no exponen las features de atención requeridas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uhead-triviaqa-heads | Cabezas de incertidumbre sobre Llama/Qwen | 8,5M-14,4M por cabeza | No disponible | MIT | Hugging Face |
| Semantic entropy (lm-polygraph) | Estimador de incertidumbre por muestreo | No aplica | No disponible | Según implementación | Librería |
| Secuencia de log-probs (lm-polygraph) | Estimador de incertidumbre basado en probabilidades | No aplica | No disponible | Según implementación | Librería |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Las cabezas están entrenadas específicamente sobre respuestas de TriviaQA de un generador concreto; su calibración puede degradarse al aplicarlas a otros dominios, prompts o modelos.
- El logit no es una probabilidad calibrada: requiere elegir un umbral empírico para cada caso de uso.
- Solo cubren Llama-3.1-8B-Instruct y Qwen2.5-7B-Instruct; no son transferibles a otros generadores sin reentrenamiento.
- Dependen de atención eager y batch_size=1, lo que limita el throughput en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación externa publicada.
- Riesgo de alucinación del propio estimador: puede clasificar como fiable una respuesta incorrecta o viceversa; la model card no reporta tasas de error.
- Sesgos: no documentados en la información disponible.
- Licencia MIT: permite uso comercial, pero conviene verificar las licencias de los modelos base (Llama-3.1 y Qwen2.5) antes de desplegar en producción.
- Idiomas soportados no especificados; TriviaQA es predominantemente en inglés, por lo que el comportamiento en castellano es incierto.

## Enlaces

- Hugging Face: https://huggingface.co/honesty-alignment/uhead-triviaqa-heads
- Repositorio llm-uncertainty-head: https://github.com/IINemo/llm-uncertainty-head
- Dataset TriviaQA: https://huggingface.co/datasets/mandarjoshi/trivia_qa
- Modelo base Llama-3.1-8B-Instruct: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Modelo base Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct

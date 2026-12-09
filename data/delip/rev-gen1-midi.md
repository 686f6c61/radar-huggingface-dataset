# delip/Rev-gen1-midi

## Resumen

Rev-gen1-midi es un modelo de decisión de la familia Rev-gen1, desarrollado por Delip Rao y Chris Callison-Burch y publicado por el usuario delip en Hugging Face. Se trata de un ajuste fino supervisado sobre Qwen3.5-27B (64 capas, tamaño oculto 5120, 25.624.600.064 parámetros de texto entrenados) con 600.000 ejemplos de entrenamiento. El modelo no genera texto libre: recibe un contenido, una pregunta sobre él y las descripciones de las respuestas permitidas, y devuelve una probabilidad para cada respuesta.

Su relevancia radica en su uso como evaluador de rúbricas (llm-as-a-judge) y como modelo de recompensa. Soporta tres tipos de decisión con la misma interfaz: binaria (Noul), nominal (Choice) y ordinal (Score), compatible con la interfaz de TypeSafe's Jev. En lugar de producir una justificación, calcula la diferencia de logits entre los tokens Yes y No en el último token de entrada.

El modelo se distribuye con licencia Apache 2.0, solo soporta inglés y está pensado para pipelines de evaluación automatizada y señales de recompensa, no para generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, 64 capas, hidden size 5120, con capas Gated DeltaNet) |
| Parametros totales | 25.624.600.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 y FP32 (pesos almacenados en mixto: BF16 para lineales con dimensión múltiplo de 128, FP32 para el resto) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Rev-gen1-midi parte de Qwen3.5-27B, un transformer de 64 capas con tamaño oculto 5120 que incluye capas Gated DeltaNet (de ahí la dependencia de `flash-linear-attention` y `causal-conv1d` para acelerar la inferencia en GPU). El ajuste fino se realizó sobre 600.000 ejemplos del dataset LocalLLaMA/typed-decisions, con el objetivo de convertir el modelo generativo en un clasificador de decisiones tipadas.

La innovación principal es el mecanismo de lectura: Qwen3.5-27B tiene una cabeza de modelo de lenguaje separada de sus embeddings de entrada. Rev-gen1-midi lee sus puntuaciones directamente de las filas de embedding de los tokens `Yes` (token 9175) y `No` (token 2665), y la cabeza separada nunca se cargó durante el entrenamiento. Por ello, la release establece `tie_word_embeddings: true`, de modo que `lm_head` es la matriz de embedding entrenada. Cada respuesta se puntúa de forma independiente: para cada respuesta se construye una entrada con el estado, las instrucciones y la descripción de esa respuesta, formateada con la plantilla de chat de Qwen y un bloque de razonamiento vacío. La puntuación es `logit(Yes) − logit(No)` en el último token de entrada, y un softmax sobre las puntuaciones de las respuestas de una pregunta da la distribución de respuestas. Como ninguna entrada contiene las demás respuestas, la distribución no depende del orden en que se listen.

## Capacidades

- Evaluación de rúbricas (llm-as-a-judge): devuelve probabilidades calibradas para cada criterio de evaluación en lugar de texto justificativo.
- Decisiones binarias (Noul): probabilidad de verdadero/falso para una pregunta sobre un contenido.
- Decisiones nominales (Choice): distribución de probabilidad sobre un conjunto de opciones con descripciones.
- Decisiones ordinales (Score): nivel esperado sobre una escala ordenada de menor a mayor.
- Modelo de recompensa: puede usarse como señal de recompensa en pipelines de RL o evaluación automatizada.
- Interfaz compatible con TypeSafe's Jev, lo que facilita la integración en sistemas existentes.
- Acepta estado en formato string o cualquier valor serializable en JSON.
- No soporta tool calling, agentes ni generación de texto libre: es un clasificador de decisiones, no un modelo conversacional.
- Capacidades multilingües limitadas al inglés.

## Casos de uso

- Evaluación automatizada de respuestas de LLM: el modelo puntúa si una respuesta es factualmente correcta (Noul) o clasifica el tipo de error (Choice), permitiendo construir pipelines de control de calidad sin un juez generativo costoso.
- Señal de recompensa en RLHF: al devolver probabilidades calibradas por criterio, puede integrarse como reward model en procesos de ajuste fino con retroalimentación humana.
- Clasificación de errores en datasets de anotación: con decisiones Choice, clasifica si una respuesta contiene un error factual, lógico o ninguno, útil para triaje de datos de entrenamiento.
- Puntuación de claridad de explicaciones: con decisiones Score, asigna un nivel ordinal de claridad a explicaciones generadas, adecuado para filtrar contenido de baja calidad en corpus.
- Moderación de contenido con rúbricas: evalúa si un texto cumple criterios definidos por descripciones personalizadas, devolviendo una distribución de probabilidad en lugar de una etiqueta rígida.
- Comparación de candidatos en sistemas de ranking: al puntuar cada respuesta de forma independiente y no depender del orden, permite comparar respuestas de forma consistente en pipelines de selección.
- Validación de hechos en bases de conocimiento: con preguntas Noul sobre afirmaciones concretas, genera probabilidades de veracidad que pueden agregarse para detectar inconsistencias.

## Benchmarks y rendimiento

Resultados sobre el conjunto de desarrollo de 6.060 preguntas del informe técnico, con 600.000 ejemplos de entrenamiento. El informe usó este conjunto repetidamente durante el desarrollo, por lo que los números sirven para comparar modelos más que para estimar precisión sobre datos nuevos.

| Modelo | Precisión macro (Choice y Noul) | nMAE de Score (menor es mejor) |
|---|---:|---:|
| Rev-gen1-nano | 88,79% | 0,04644 |
| Rev-gen1-micro | 90,60% | 0,04170 |
| Rev-gen1-mini | 93,90% | 0,03047 |
| Rev-gen1-midi | 96,10% | 0,02818 |

Sobre las 2.000 preguntas de los 400 casos del split de test público de typed-decisions, Rev-gen1-midi alcanzó un 79,45% de precisión, con una divergencia KL de 0,086 respecto a las distribuciones de referencia y un Brier score (el dato del Brier score está truncado en la información disponible).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 25.624.600.064 parámetros, en BF16 requiere aproximadamente 51 GB de VRAM solo para pesos; en FP32 la cifra se duplica. El repo ocupa 53,9 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o GPUs con al menos 60-80 GB para carga completa en BF16. Para cargas parciales o cuantizadas se necesitan GPUs con más memoria de la habitual en consumer.
- No cabe en GPUs de consumo convencionales (RTX 4090 con 24 GB, RTX 3090 con 24 GB) sin cuantización agresiva, que no está documentada en la información disponible.
- Opciones de despliegue: el repo incluye `rev_score.py`, un scorer de referencia que requiere `torch`, `safetensors`, `tokenizers`, `huggingface_hub` y una versión de Transformers con soporte de Qwen3.5 (probado con 5.17.0). En GPU, `flash-linear-attention` y `causal-conv1d` aceleran considerablemente las capas Gated DeltaNet. El checkpoint también carga como modelo estándar de Transformers con `AutoModelForCausalLM`, aunque redondea los tensores FP32 a BF16.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión macro (dev) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Rev-gen1-midi | 25.624.600.064 | no disponible | 96,10% | Apache 2.0 | Hugging Face |
| Rev-gen1-mini | no disponible | no disponible | 93,90% | Apache 2.0 | Hugging Face |
| Rev-gen1-micro | no disponible | no disponible | 90,60% | Apache 2.0 | Hugging Face |
| Rev-gen1-nano | no disponible | no disponible | 88,79% | Apache 2.0 | Hugging Face |

La información disponible no incluye comparaciones con modelos de decisión de otros autores, por lo que no se dispone de alternativas externas a la familia para comparar.

## Limitaciones y advertencias

- Solo soporta inglés; no hay evidencia de capacidades multilingües.
- Es un modelo de decisión, no generativo: no produce texto, justificaciones ni razonamiento explícito, lo que limita su uso en aplicaciones conversacionales.
- Las puntuaciones dependen de la calidad de las descripciones de las respuestas y de las instrucciones; rúbricas mal formuladas degradan la calibración.
- El modelo se entrenó sobre un dataset específico (typed-decisions) y puede no generalizar a dominios o formatos de pregunta alejados de la distribución de entrenamiento.
- Riesgo de alucinación en el sentido de asignar probabilidades altas a respuestas incorrectas cuando el estado o la pregunta no están bien formados; no se han publicado análisis de sesgo.
- Los números de benchmarks provienen de un conjunto de desarrollo reutilizado durante el diseño, por lo que pueden sobreestimar el rendimiento en datos nuevos.
- La carga con `AutoModelForCausalLM` en BF16 introduce diferencias de hasta 0,04 en las probabilidades de respuesta respecto al código de entrenamiento; para reproducibilidad exacta debe usarse `rev_score.py` con los dtypes originales.
- Requiere una versión de Transformers con soporte de Qwen3.5 (probado con 5.17.0); versiones anteriores no cargarán el modelo.
- Licencia Apache 2.0 permite uso comercial, pero no se documentan restricciones adicionales ni garantías del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/delip/Rev-gen1-midi
- Dataset de entrenamiento: https://huggingface.co/datasets/LocalLLaMA/typed-decisions
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-27B
- Informe técnico citado: *Rubric evaluator: Building Compact Models for Typed Decisions*, Delip Rao y Chris Callison-Burch (no se proporciona URL en la información disponible)
- Scorer de referencia: `rev_score.py` incluido en el repositorio del modelo

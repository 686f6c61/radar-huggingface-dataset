# llm-semantic-router/Decision-1.0-Sol

## Resumen

Decision-1.0-Sol-2B (abreviado Sol-2B) es un modelo de decisión de la familia Decision 1.0, desarrollado por el proyecto llm-semantic-router (vllm-sr). No es un modelo generativo de texto: es un clasificador de decisión de propósito específico que, dado un estado (por ejemplo, el texto de una petición de cliente) y una o varias preguntas con etiquetas definidas en tiempo de ejecución, devuelve decisiones y distribuciones de probabilidad. Se distribuye como un fine-tuning del modelo base Qwen/Qwen3.5-2B con una cabeza de decisión adicional y ficheros de calibración.

El modelo cubre tres tipos de tarea: Choice (elegir entre 2 y 255 acciones y devolver el ID seleccionado más la distribución), Noul (comprobar una condición contra evidencia suministrada y devolver P(true)) y Score (aplicar entre 2 y 10 descripciones de rúbrica ordenadas y devolver el índice esperado más la distribución). Su relevancia actual está en el enrutamiento semántico de peticiones y en la evaluación de condiciones dentro de pipelines de agentes, donde se necesita una salida estructurada y calibrada en lugar de texto libre.

Con 2.000 millones de parámetros, licencia Apache 2.0 y soporte de inglés y chino, Sol-2B ocupa el extremo pequeño de la familia: en la evaluación del autor alcanza un 66,32 % de precisión ponderada en 3.766 decisiones y 54 tareas, por encima de su modelo base Qwen3.5-2B (57,24 %) pero por debajo de las variantes de 4B y 9B de la misma familia (Nox-4B con 73,09 % y Lux-9B con 77,40 %).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas de atención lineal (backbone Qwen3.5-2B) más cabeza de decisión y ficheros de calibración |
| Parametros totales | 2B (según la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens por pregunta, incluyendo la pregunta, sus candidatos y el estado; si se excede, la petición se rechaza con `max_length_exceeded` y no se trunca |
| Tipos de cuantizacion | no disponible (los pesos se publican en safetensors; el backbone corre en BF16 y la cabeza en FP32 en GPU, y todo en FP32 en CPU) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code` y `trust_remote_code=True`) |

## Arquitectura y entrenamiento

Sol-2B parte del backbone Qwen3.5-2B, un transformer de 2.000 millones de parámetros, al que se añade una cabeza de decisión específica y ficheros de calibración que acompañan al backbone, al tokenizador y a la cabeza en el `config.json` raíz del repositorio. La model card menciona el uso de flash-linear-attention para acelerar las capas de atención lineal en GPU, lo que indica que el backbone incorpora mecanismos de atención lineal junto a la atención estándar. El modelo no genera texto: la función `system_one` recibe y devuelve los mismos cuerpos de petición y respuesta que el runtime Decision.

El modelo es un fine-tuning del base Qwen3.5-2B, según la relación `base_model_relation: finetune` declarada en la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon RLHF o DPO. La evaluación publicada cubre 54 tareas y 3.766 decisiones, con pesos de prioridad de producto declarados explícitamente (Decisions 30 %, Composition 25 %, Reading 15 %, Inference 15 %, Transfer 15 %), elegidos después de observar los resultados.

## Capacidades

- Clasificación de decisión zero-shot con etiquetas definidas en tiempo de ejecución, sin necesidad de reentrenar.
- Tarea Choice: selección entre 2 y 255 acciones, devolviendo el ID elegido y la distribución completa.
- Tarea Noul: verificación de una condición contra evidencia suministrada, devolviendo P(true).
- Tarea Score: aplicación de 2 a 10 descripciones de rúbrica ordenadas, devolviendo el índice esperado y la distribución.
- Procesamiento de múltiples preguntas en una sola petición sobre un mismo estado.
- Capacidades multilingües limitadas a inglés y chino.
- Manejo explícito de errores: `invalid_question` para preguntas mal formadas y `max_length_exceeded` cuando se supera el límite de contexto.
- No soporta generación de texto, tool calling, razonamiento multi-paso ni agentes por sí mismo; su función es alimentar esas capas con decisiones estructuradas.

## Casos de uso

- Enrutamiento de peticiones en atención al cliente: con la tarea Choice, el modelo recibe el texto de la solicitud y las etiquetas de los equipos disponibles (facturación, técnico, etc.) y devuelve el equipo asignado junto con la distribución de probabilidad, lo que permite umbrales de confianza y escalado a revisión humana.
- Enrutamiento semántico en pasarelas de LLM: integrado en el runtime vLLM Semantic Router, decide a qué modelo o endpoint derivar cada consulta entre hasta 255 acciones posibles, usando la distribución para detectar casos ambiguos.
- Priorización de tickets: con la tarea Score y una rúbrica de urgencia de 2 a 10 niveles, asigna un índice esperado de urgencia que puede ordenar la cola de soporte de forma automática.
- Verificación de condiciones en pipelines de agentes: con la tarea Noul, comprueba si una condición se cumple contra la evidencia recogida (por ejemplo, si una transacción cumple los criterios de revisión) y devuelve P(true) como señal calibrada para la siguiente etapa.
- Moderación y clasificación de contenido con etiquetas cambiantes: al definir las categorías en tiempo de ejecución, permite adaptar la taxonomía sin reentrenar el modelo, útil en flujos de revisión que evolucionan con frecuencia.
- Evaluación automática de respuestas con rúbricas: la tarea Score permite aplicar rúbricas ordenadas de calidad sobre salidas de otros modelos, devolviendo una puntuación esperada y su distribución para medir la incertidumbre.
- Clasificación multilingüe inglés-chino en entornos de soporte: cubre los dos idiomas declarados en flujos de atención o documentación bilingües.

## Benchmarks y rendimiento

Resultados de la evaluación del autor (precisión en %, 3.766 decisiones y 54 tareas; pesos: Decisions 30 %, Composition 25 %, Reading 15 %, Inference 15 %, Transfer 15 %):

| Modelo | Tamano | Decisions | Composition | Reading | Inference | Transfer | Overall |
|---|---:|---:|---:|---:|---:|---:|---:|
| Sol-2B | 2B | 73,75 | 46,08 | 76,56 | 84,17 | 57,07 | 66,32 |
| Lux-9B | 9B | 84,38 | 52,75 | 90,16 | 91,46 | 77,72 | 77,40 |
| Nox-4B | 4B | 83,00 | 51,79 | 79,06 | 86,25 | 69,60 | 73,09 |
| Kev-9B | 9B | 76,75 | 45,75 | 86,72 | 83,54 | 79,25 | 71,89 |
| Kev-4B | 4B | 71,90 | 48,54 | 81,88 | 84,58 | 76,10 | 70,09 |
| Qwen3.5-9B | 9B | 73,91 | 44,62 | 89,84 | 79,58 | 73,23 | 69,73 |
| Decider | 2B | 64,01 | 46,58 | 92,03 | 84,38 | 69,31 | 67,71 |
| Qwen3.5-4B | 4B | 69,89 | 43,33 | 87,97 | 79,79 | 68,83 | 67,29 |
| Eos-0.8B | 0,8B | 65,94 | 46,04 | 70,31 | 81,67 | 52,01 | 61,89 |
| Kev-0.8B | 0,8B | 60,14 | 42,29 | 67,81 | 68,75 | 61,19 | 58,28 |
| Qwen3.5-2B | 2B | 57,12 | 39,00 | 73,75 | 72,29 | 56,31 | 57,24 |
| Kai-0,6B | 0,6B | 57,96 | 40,83 | 54,69 | 69,79 | 48,37 | 53,52 |
| Laya · English | 0,421B | 56,54 | 35,33 | 51,41 | 63,75 | 53,06 | 51,03 |
| Laya · Multilingual | 0,322B | 47,25 | 38,92 | 50,78 | 57,29 | 47,13 | 47,19 |
| Jev | — | 79,10 | 66,38 | 94,53 | 89,79 | 87,19 | 81,05 |

La model card también publica un gráfico de latencia frente al número de preguntas Choice distintas, con 499 tokens de entrada por pregunta, 30 mediciones por punto en seis procesos cargados de forma independiente sobre una GPU AMD gfx942. Los datos p50, p95 y de memoria están en el documento `evaluation/QUESTION-SCALING.md` del repositorio; los valores numéricos no se detallan en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia orientativa por tamaño, un modelo de 2B en BF16 requiere del orden de 4-5 GB solo para pesos; la cabeza de decisión en FP32 y el contexto de hasta 16.384 tokens por pregunta añaden memoria adicional. Estas cifras son estimaciones, no datos publicados.
- GPU recomendadas: la model card cita una AMD gfx942 para las mediciones de latencia; no se publica una lista de GPU recomendadas. El runtime vLLM Semantic Router decide qué hardware puede servir los pesos.
- GPU de consumo: no confirmado. Por tamaño, un modelo de 2B en BF16 debería caber en GPU de consumo con 8 GB o más de VRAM, pero no hay validación publicada en la información disponible.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (carga en la primera GPU visible, o en CPU con `device="cpu"`), el pipeline `decision` de Transformers, y el runtime vLLM Semantic Router para servir peticiones Choice, Noul y Score. El repositorio no incluye código de servidor.
- Latencia y throughput: la model card publica gráficos de escalado por número de preguntas (499 tokens de entrada por pregunta, 30 mediciones por punto, GPU AMD gfx942), pero los valores concretos de p50, p95 y memoria no se recogen en la información disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Overall | Decisions | Transfer | Licencia | Notas |
|---|---:|---:|---:|---:|---|---|
| Sol-2B | 2B | 66,32 | 73,75 | 57,07 | Apache 2.0 | Fine-tuning de Qwen3.5-2B con cabeza de decisión |
| Nox-4B | 4B | 73,09 | 83,00 | 69,60 | no disponible | Misma familia Decision; supera a Sol en todas las métricas |
| Qwen3.5-2B | 2B | 57,24 | 57,12 | 56,31 | no disponible | Modelo base sin fine-tuning; Sol lo supera en 9,08 puntos |
| Decider | 2B | 67,71 | 64,01 | 69,31 | no disponible | Mejor Reading (92,03) pero peor Decisions que Sol |
| Eos-0.8B | 0,8B | 61,89 | 65,94 | 52,01 | no disponible | Alternativa más pequeña; Sol gana en Decisions y Transfer |

Sol-2B se sitúa por encima de Qwen3.5-2B, Qwen3.5-4B, Eos-0.8B, Kev-0.8B y las variantes Laya en la puntuación global, pero por debajo de Nox-4B, Lux-9B, Kev-9B, Kev-4B, Qwen3.5-9B y Decider. Frente a Decider (2B), Sol gana en Decisions (73,75 frente a 64,01) y pierde en Reading (76,56 frente a 92,03) y Transfer (57,07 frente a 69,31). El modelo Jev, con 81,05 de overall, se excluye de la comparación de la propia model card por ser un modelo Decision.

## Limitaciones y advertencias

- El modelo no genera texto: solo produce decisiones, distribuciones y probabilidades. No sirve para tareas generativas, tool calling ni razonamiento multi-paso.
- Idiomas limitados a inglés y chino; no se declara soporte de castellano.
- Límite estricto de 16.384 tokens por pregunta (incluyendo estado y candidatos); al superarlo, toda la petición se rechaza con `max_length_exceeded` sin truncado, lo que puede degradar el servicio con entradas largas.
- Riesgo de alucinación en sentido estricto no aplicable (no genera texto), pero sí riesgo de decisiones erróneas o mal calibradas en dominios alejados de la distribución de evaluación; la puntuación de Transfer (57,07) es la más baja de sus métricas.
- La evaluación procede del propio autor, con pesos de prioridad elegidos después de observar los resultados; no hay validación independiente en la información disponible.
- Las etiquetas se definen en tiempo de ejecución, pero la calidad depende de la formulación de las preguntas y criterios; preguntas mal formadas devuelven `invalid_question`.
- Licencia Apache 2.0, que permite uso comercial, pero el repositorio no incluye código de servidor: el despliegue en producción requiere el runtime vLLM Semantic Router u otra implementación compatible.
- Tamaño del repositorio de 15,1 GB, muy superior al esperado para 2B parámetros en BF16, probablemente por incluir backbone, cabeza, calibración y código; conviene verificar el espacio antes de la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/llm-semantic-router/Decision-1.0-Sol
- Colección de la familia Decision: https://huggingface.co/collections/vllm-sr/decision-10-6ab12177bd0002394d8409f9
- Tareas de evaluación (54 tareas): https://huggingface.co/llm-semantic-router/Decision-1.0-Sol/blob/main/evaluation/TASKS.md
- Diagnósticos de probabilidad, orden y evidencia faltante: https://huggingface.co/llm-semantic-router/Decision-1.0-Sol/blob/main/evaluation/DIAGNOSTICS.md
- Métodos y incertidumbre: https://huggingface.co/llm-semantic-router/Decision-1.0-Sol/blob/main/evaluation/EVALUATION.md
- Escalado por número de preguntas: https://huggingface.co/llm-semantic-router/Decision-1.0-Sol/blob/main/evaluation/QUESTION-SCALING.md
- flash-linear-attention: https://github.com/fla-org/flash-linear-attention
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B

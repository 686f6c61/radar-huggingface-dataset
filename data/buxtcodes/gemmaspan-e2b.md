# buxtcodes/GemmaSpan-E2B

## Resumen

GemmaSpan-E2B es un modelo de extracción de spans (span-extraction) construido por el equipo Buxt-Codes mediante ajuste fino supervisado completo sobre `google/gemma-4-E2B`. A diferencia de un modelo generativo convencional, no redacta respuestas: dado un documento y una pregunta, devuelve cero, uno o varios fragmentos textuales literales del propio documento, junto con una probabilidad de que la pregunta sea respondible y un nivel de confianza (bajo, medio, alto). El modelo se presenta a la competición White Circle Halo, en la pista `ft-gemma`, con licencia Apache 2.0.

La propuesta técnica es relevante porque ataca un problema clásico de los LLM en producción: la cita inventada. Al estar restringida por construcción a substrings reales del documento, elimina por diseño el riesgo de alucinación en las citas textuales. Además, incorpora la abstención como salida de primera clase, de modo que "no está en el documento" es una respuesta legítima y puntuable, no un fallo.

Arquitectónicamente es un transformer decoder de Gemma 4 con cabezas adicionales de span (logits inside/begin por token, un logit de answerable y una cabeza de confianza), con 35 capas, atención GQA de 8 cabezas Q y 1 KV, ventana deslizante de 512 tokens con capas globales y entrenamiento sobre documentos de hasta 32.768 tokens. El checkpoint se distribuye en safetensors bf16 y requiere el fork de Halo (`Gemma4ForSpanExtraction`), ya que las cabezas de span no forman parte de `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Gemma 4) con cabezas de span-extraction |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el modelo base E2B es de tipo eficiente; no se confirma MoE) |
| Longitud de contexto | entrenado con documentos de hasta 32.768 tokens; ventana deslizante de 512 tokens con capas globales |
| Tipos de cuantizacion | no disponible (checkpoint publicado en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (con licencia de datos de entrenamiento adicional; ver limitaciones) |
| Formato de pesos | safetensors bf16 |
| Capas | 35 |
| Cabezas de atencion | 8 Q / 1 KV (GQA) |
| Pipeline | question-answering (extractivo) |
| Modelo base | google/gemma-4-E2B |

## Arquitectura y entrenamiento

El modelo parte del decoder de texto de Gemma 4 E2B y le añade cabezas específicas de extracción: para cada pregunta se emiten logits por token de tipo inside/begin, un logit agregado de answerable y una cabeza de confianza. La decodificación usa umbral de respuesta 0.5, umbral de span 0.5 y ratio de pico 0.7. La atención combina ventana deslizante de 512 tokens con capas globales, y el entrenamiento empaqueta el documento junto con sus preguntas en una misma fila, de modo que un documento se codifica una sola vez y todas las preguntas comparten esa pasada.

El ajuste es supervisión completa (full supervised fine-tuning) sobre `google/gemma-4-E2B`. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO; la model card menciona únicamente que se entrenó sobre datasets públicos, algunos de ellos de solo investigación o no comerciales. No se generan tokens en inferencia, por lo que no existe presupuesto de razonamiento que ajustar.

## Capacidades

- Extracción de spans literales: devuelve fragmentos verbatim del documento, garantizando por construcción que toda cita es un substring real.
- Abstención explícita: predice si el documento contiene o no la respuesta, con salida "no está en el documento".
- Múltiples respuestas por pregunta: listas, entidades y respuestas multi-cláusula se devuelven como varios spans.
- Puntuación de confianza: probabilidad de answerable y nivel de confianza bajo, medio o alto por pregunta.
- Una pasada por documento: codifica el documento una vez y reutiliza esa codificación para todas las preguntas asociadas.
- Extracción de entidades y etiquetado (entity tagging) y localización de cláusulas contractuales.
- Question answering sobre web y Wikipedia en modalidad extractiva.
- No soporta generación libre de texto, tool calling, agentes ni razonamiento multi-paso; su salida es exclusivamente extractiva.

## Casos de uso

- Revisión de contratos: dado un contrato y preguntas como "¿cuál es la ley aplicable?" o "¿hay cláusula de no competencia?", el modelo devuelve el fragmento exacto que responde, lo que permite auditar la cita sin riesgo de invención.
- Atención al cliente sobre base documental: con documentos de producto o políticas de hasta 24k tokens por pasada, responde preguntas citando el párrafo literal y se abstiene cuando la respuesta no consta.
- Etiquetado de entidades y enriquecimiento documental: extrae entidades y menciones como spans reales, útil para pipelines de anonimización o indexación.
- QA sobre Wikipedia y web: localiza pasajes de respuesta en corpus abiertos, con la ventaja de que cada respuesta es verificable contra el texto fuente.
- Enrutamiento con abstención: la probabilidad de answerable y la confianza permiten derivar casos dudosos a un humano o a un modelo mayor, reduciendo falsos positivos en producción.
- Procesamiento por lotes de preguntas sobre un mismo documento: al compartir la codificación del documento entre preguntas, resulta eficiente para conjuntos de preguntas múltiples sobre un corpus fijo.
- Extracción de cláusulas y obligaciones en due diligence legal: devuelve los fragmentos relevantes de cada documento con confianza asociada para priorizar la revisión manual.

## Benchmarks y rendimiento

Puntuación = media sobre preguntas de (token-F1 cuando responde, "abstención correcta" cuando no existe respuesta), promediada macro sobre los ficheros de test.

| Split | Preguntas | Score |
|---|---|---|
| Dev reservado | ver `stats` | 0.6695 |
| Test reservado (31 ficheros) | 91.458 | 0.5891 |

Comparación con Gemma 4 prompteado (subconjunto de test, 5.794 preguntas nuevas, 29 ficheros; los modelos comparados se ejecutaron solo sobre subconjuntos, no sobre el test completo):

| Sistema | Score |
|---|---|
| GemmaSpan-E2B | 0.600 |
| Gemma 4 26B-A4B, razonamiento activado (tope 8k)* | 0.577 |
| Gemma 4 26B-A4B, razonamiento desactivado | 0.474 |
| Gemma 4 E2B-it, razonamiento activado (tope 8k)* | 0.419 |
| Gemma 4 E2B-it, razonamiento desactivado | 0.328 |

*Las variantes con razonamiento truncado cuentan como abstención. Con reintentos y razonamiento sin tope, la variante 26B queda a la par o por encima de GemmaSpan en este conjunto; frente al modelo 26B con razonamiento la diferencia no es estadísticamente significativa a nivel de fichero.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; al ser un modelo E2B con checkpoint bf16, el peso en memoria es moderado, pero no se publican cifras exactas.
- GPU recomendadas: no disponible; por el tamaño del modelo base, cabría esperar GPUs de consumo, pero no se confirma.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: requiere el fork de Halo con `Gemma4ForSpanExtraction` (las cabezas de span no están en `transformers`); no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al no generar tokens, la inferencia es una única pasada por documento compartida entre preguntas, pero no se publican métricas.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Score (subconjunto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GemmaSpan-E2B | Span-extraction sobre Gemma 4 E2B | 32.768 tokens de entrenamiento | 0.600 | Apache 2.0 | Hugging Face (requiere fork Halo) |
| Gemma 4 26B-A4B (prompteado, razonamiento) | Generativo | no disponible | 0.577 | Apache 2.0 | Google |
| Gemma 4 E2B-it (prompteado, razonamiento) | Generativo | no disponible | 0.419 | Apache 2.0 | Google |

La comparación es contra variantes prompteadas del propio Gemma 4, no contra otros modelos extractivos especializados, para los que no hay datos en la información disponible.

## Limitaciones y advertencias

- No gana en preguntas contrafactuales, aritmética multi-paso ni extracción de estilo instruccional corto; en esos casos pierde frente a Gemma prompteado.
- Puede devolver varios fragmentos donde el gold es un único span ajustado en datos de estilo instruccional.
- Documentos de más de 24k tokens por pasada requieren ventaneo.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación en citas: nulo por construcción (todo span es substring real), pero puede fallar en la selección del span correcto o en la decisión de abstenerse.
- Licencia: los pesos heredan Apache 2.0 del modelo base, pero los datos de entrenamiento incluyen datasets de solo investigación o no comerciales (NewsQA, TriviaQA y copias de SearchQA, CoNLL-2003, OntoNotes 5.0, Pile-NER-type); hay que revisar cada licencia antes de cualquier uso más allá de la competición.
- El cargador publicado es un TODO en la model card (`bench_ours`); el loader empaquetado no está disponible en el momento de la ficha.
- Idiomas soportados no confirmados; no se garantiza cobertura multilingüe.

## Enlaces

- Hugging Face: https://huggingface.co/buxtcodes/GemmaSpan-E2B
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license

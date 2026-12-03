# ericlewis/herb-150m-fp8

## Resumen

herb-150m-fp8 es una versión cuantizada en FP8 del modelo ericlewis/herb-150m, un encoder de tipo UltraBERT especializado en "decisiones tipadas" (typed decisions): en lugar de generar texto libre, el modelo recibe un estado (por ejemplo, el texto de una factura) y un conjunto de preguntas con tipo definido, y devuelve respuestas estructuradas para cada una. El autor es ericlewis y se distribuye bajo licencia Apache 2.0.

El modelo base cuenta con 151.173.888 parámetros y está orientado a extracción de características y clasificación estructurada en inglés. Esta variante fp8 aplica cuantización por canal de salida a 168 capas lineales del encoder, manteniendo en float32 la cabeza de decisión (HybridSetAttentionHead) para preservar la precisión de las salidas.

Su relevancia práctica radica en que reduce el peso del encoder a FP8 (repo de 0,8 GB) manteniendo el pipeline de decisión intacto, lo que facilita el despliegue en entornos con memoria limitada. Está pensado para tareas de extracción de información y decisión sobre documentos, no para generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo UltraBERT con cabeza de decisión HybridSetAttentionHead |
| Parametros totales | 151.173.888 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (float8_e4m3fn) por canal de salida en 168 capas lineales; escalas float32; embeddings y normas en bfloat16; cabeza de decisión en float32 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (incluye joint_head.safetensors), compatible con transformers |

## Arquitectura y entrenamiento

El modelo es un encoder UltraBERT de aproximadamente 151 millones de parámetros, derivado del modelo ericlewis/herb-150m (revisión v1.1.4-staged). Sobre el encoder se monta una cabeza de decisión denominada HybridSetAttentionHead, que procesa conjuntos de preguntas tipadas (por ejemplo, tipo "noul" para preguntas booleanas o "choice" para selección entre criterios) y emite respuestas estructuradas por pregunta. La cuantización afecta a 168 capas lineales del encoder mediante escalas float32 por canal de salida, sin dependencia de torchao, mientras que la cabeza se mantiene estrictamente en float32 para no degradar la calidad de las decisiones.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. El modelo se expone a través de AutoModelForMultipleChoice (clase HerbForDecisions) y mediante el pipeline nativo "decision" de transformers >= 5.24 con trust_remote_code=True (clase HerbForDecision).

## Capacidades

- Respuesta a preguntas estructuradas sobre un estado textual, con tipos definidos (booleano y elección entre criterios).
- Extracción de información y clasificación de documentos en inglés.
- Extracción de características (feature-extraction) mediante el encoder.
- Integración con el pipeline "decision" de transformers y con AutoModelForMultipleChoice.
- Ejecución con dtype bfloat16 en el pipeline, manteniendo la cabeza de decisión en float32.
- No se documentan capacidades de generación de texto libre, razonamiento multi-paso, tool calling, agentes, visión ni audio.

## Casos de uso

- Extracción de datos de facturas: dado el texto de una factura, responder a preguntas tipadas como si está pagada o el método de pago, tal como muestra el ejemplo de la model card.
- Clasificación documental en pipelines ETL: usar el modelo como paso de decisión estructurada sobre registros de texto antes de volcarlos a una base de datos.
- Enrutamiento de tickets de soporte: formular preguntas de tipo choice para asignar categoría o prioridad a partir del texto del ticket.
- Validación de formularios y contratos: comprobar condiciones booleanas (por ejemplo, si un campo está presente o una cláusula se cumple) sobre texto en inglés.
- Despliegue en entornos con memoria limitada: la variante FP8 reduce el peso del encoder, lo que permite servir el modelo en infraestructura modesta para tareas de extracción.
- Preprocesado para sistemas RAG o de analítica: extraer decisiones estructuradas de documentos antes de indexarlos o agregarlos.
- Moderación o filtrado por reglas: evaluar condiciones tipadas sobre contenido textual en inglés dentro de un pipeline de revisión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo pesa 0,8 GB, por lo que el modelo cuantizado en FP8 cabe holgadamente en GPUs de consumo con 4-8 GB de VRAM; el modelo base en bfloat16 requeriría aproximadamente el doble.
- GPU recomendadas: cualquier GPU con soporte de FP8 (por ejemplo, serie H100 o GPUs recientes con float8_e4m3fn) para aprovechar la cuantización; en GPUs sin soporte nativo de FP8 el rendimiento puede degradarse o requerir conversión.
- Cabe en GPU de consumo como RTX 3060, RTX 4060 o superiores en términos de memoria, aunque la aceleración FP8 depende del hardware.
- Opciones de despliegue: transformers >= 5.24 con trust_remote_code=True, pipeline "decision" o AutoModelForMultipleChoice; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ericlewis/herb-150m-fp8 | 151.173.888 | no disponible | FP8 (encoder), float32 (cabeza) | Apache 2.0 | Hugging Face |
| ericlewis/herb-150m (base) | 151.173.888 | no disponible | bfloat16 | Apache 2.0 | Hugging Face |
| Otros encoders de decisión tipada | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos alternativos comparables de la misma categoría (decisión tipada sobre documentos) con datos verificables.

## Limitaciones y advertencias

- Solo soporta inglés; no se documentan capacidades multilingües.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones; su salida son decisiones estructuradas según preguntas tipadas.
- La cuantización FP8 puede introducir pequeñas diferencias de precisión respecto al modelo base en bfloat16, aunque la cabeza de decisión se mantiene en float32.
- Requiere trust_remote_code=True y transformers >= 5.24, lo que implica ejecutar código del autor del modelo.
- No se documentan sesgos conocidos ni tasas de alucinación; al tratarse de un modelo de decisión, el riesgo principal es una clasificación errónea sobre el estado de entrada.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar las condiciones del modelo base y de los datos de entrenamiento, no documentadas.
- No se dispone de información sobre longitud de contexto máxima, lo que limita la planificación de entradas largas en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ericlewis/herb-150m-fp8
- Modelo base: https://huggingface.co/ericlewis/herb-150m
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.

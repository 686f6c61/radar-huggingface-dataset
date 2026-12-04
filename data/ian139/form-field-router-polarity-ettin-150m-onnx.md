# ian139/form-field-router-polarity-ettin-150m-onnx

## Resumen

El modelo `form-field-router-polarity-ettin-150m-onnx` es un clasificador de texto derivado del encoder Ettin-150M de JHU-CLSP, publicado por el usuario ian139 bajo licencia Apache 2.0. Su función es doble: enrutar preguntas de formularios hacia una de 25 claves de hecho personal (24 claves atestiguadas más una etiqueta `NOT_A_HARD_FACT`) y, en paralelo, detectar la polaridad de cada respuesta (`affirms`, `negates`, `ambiguous`). Está pensado para pipelines de rellenado de formularios que se ejecutan únicamente en CPU, donde el consumo de memoria y el tiempo de arranque son críticos.

El modelo se distribuye en formato ONNX FP32 con un tamaño de 569 MB, lo que supone una reducción de casi 3× respecto a la variante de 400M parámetros (1,5 GB) manteniendo la misma precisión de enrutamiento (97,5 %) y sin ningún giro crítico de polaridad. Frente a cuantizaciones más agresivas (UINT8, INT8), el autor reporta una caída severa de precisión, por lo que la versión FP32 se posiciona como el punto de equilibrio entre tamaño y calidad.

La relevancia actual del modelo radica en su orientación a producción: incluye métricas de calibración (ECE), control explícito de falsos positivos sobre negativos duros y una salvaguarda contra commits ambiguos inseguros, aspectos poco habituales en clasificadores pequeños publicados en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (Ettin-150M, derivado de jhu-clsp/ettin-encoder-150m) |
| Parametros totales | 150M (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 384 tokens (max_length usado en el ejemplo de inferencia) |
| Tipos de cuantizacion | FP32 (publicado); UINT8 e INT8 evaluados por el autor con perdida de precision |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (fichero `router_dual.onnx`), FP32 |

## Arquitectura y entrenamiento

El modelo se construye sobre el encoder Ettin-150M de JHU-CLSP, un transformer encoder de 150 millones de parámetros. La cabeza de salida es dual: una para clasificación de campo (25 clases) y otra para polaridad (3 clases: `affirms`, `negates`, `ambiguous`), ejecutadas en una sola pasada del grafo ONNX. La tokenización se realiza con el tokenizer del modelo base y truncado a 384 tokens.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino supervisado, RLHF o DPO. El autor menciona que el conjunto de evaluación incluye 40 preguntas para enrutamiento y 30 para polaridad, con negativos duros específicos, pero no detalla el conjunto de entrenamiento. Tampoco se documentan innovaciones arquitectónicas más allá de la fusión de ambas tareas en un único grafo ONNX optimizado para CPU.

## Capacidades

- Clasificación de campo de formulario en 25 categorías (24 claves de hecho personal más `NOT_A_HARD_FACT`).
- Detección de polaridad de respuesta en tres clases: afirmación, negación y ambigüedad.
- Ejecución en CPU mediante `onnxruntime` con el proveedor `CPUExecutionProvider`.
- Inferencia en una sola pasada para ambas tareas (salidas `key_logits` y `polarity_logits`).
- Diseñado para resistir negativos duros (preguntas que no corresponden a ninguna clave) con una tasa de falsos positivos reportada del 0,0 %.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento extendido.
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Enrutamiento de preguntas en formularios de onboarding: el modelo clasifica cada pregunta entrante en una de las 24 claves de hecho personal, lo que permite dirigirla al campo correcto de la base de datos sin intervención manual.
- Detección de polaridad en respuestas de usuario: en un formulario de solicitud, el modelo distingue si una respuesta afirma, niega o resulta ambigua respecto a un hecho, lo que permite marcar casos dudosos para revisión humana.
- Filtrado de preguntas fuera de catálogo: la etiqueta `NOT_A_HARD_FACT` permite descartar preguntas que no corresponden a ningún campo conocido, evitando asignaciones erróneas en pipelines automáticos.
- Preprocesamiento en sistemas de extracción de datos: el router actúa como primera etapa que etiqueta y polariza cada pregunta antes de pasarla a un extractor o a un LLM, reduciendo el coste computacional global.
- Despliegue en entornos con CPU exclusivamente: al ejecutarse con `onnxruntime` en CPU y ocupar 569 MB, encaja en contenedores sin GPU y en servicios de baja latencia con arranque rápido.
- Validación de formularios en tiempo real: la inferencia ligera permite comprobar la coherencia de las respuestas mientras el usuario rellena el formulario, señalando ambigüedades antes del envío.
- Moderación de consistencia en bases de datos de hechos personales: el modelo puede auditar respuestas existentes y detectar polaridades contradictorias o ambiguas para su revisión.

## Benchmarks y rendimiento

| Modelo / Precision | Tamano | Field Acc (40q) | Field Macro-F1 | Exact Recall | Polarity Acc (30q) | Critical Flips | Unsafe Ambiguous |
|---|---:|---:|---:|---:|---:|---:|---:|
| Ettin-400M FP32 | 1,5 GB | 97,5 % | 0,9588 | 95,83 % | 100,0 % | 0 | 0 |
| Ettin-150M FP32 (este modelo) | 569 MB | 97,5 % | 0,9588 | 95,83 % | 96,67 % | 0 | 0 |
| Ettin-150M UINT8 | 254 MB | 80,0 % | 0,6720 | 66,67 % | 53,33 % | 0 | 0 |
| ModernBERT-base INT8 | 143 MB | 75,0 % | 0,5653 | 58,33 % | 86,67 % | 0 | 1 |

- Tasa de falsos positivos sobre negativos duros: 0,0 %.
- Calibración ECE (router / polaridad): 0,0880 / 0,0489.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo está diseñado para ejecución en CPU. En memoria RAM, el grafo FP32 ocupa aproximadamente 569 MB más el overhead de `onnxruntime`.
- GPU recomendadas: no se especifican; el modelo puede ejecutarse en GPU con el proveedor CUDA de `onnxruntime`, pero su diseño objetivo es CPU.
- Cabe en cualquier equipo de consumo: el tamaño de 569 MB permite ejecutarlo en portátiles y contenedores con poca memoria.
- Opciones de despliegue: `onnxruntime` (CPU o CUDA), integrable en servicios Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de clasificador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Field Acc | Polarity Acc | Licencia | Formato |
|---|---|---:|---:|---:|---|---|
| Ettin-150M FP32 (este modelo) | 150M | 384 | 97,5 % | 96,67 % | Apache 2.0 | ONNX FP32 |
| Ettin-400M FP32 | 400M | no disponible | 97,5 % | 100,0 % | Apache 2.0 | ONNX FP32 |
| Ettin-150M UINT8 | 150M | 384 | 80,0 % | 53,33 % | Apache 2.0 | ONNX UINT8 |
| ModernBERT-base INT8 | no disponible | no disponible | 75,0 % | 86,67 % | no disponible | ONNX INT8 |

La comparativa se limita a las variantes evaluadas por el propio autor; no se dispone de datos de otros clasificadores de enrutamiento de formularios con los que contrastar.

## Limitaciones y advertencias

- El modelo está especializado en un conjunto cerrado de 25 esquemas de formulario; no generaliza a campos fuera de ese catálogo sin reentrenamiento.
- La precisión de polaridad (96,67 %) es inferior a la de la variante de 400M (100 %), por lo que en flujos donde un giro de polaridad sea crítico conviene evaluar esa alternativa.
- La cuantización a UINT8 o INT8 degrada severamente el rendimiento según los datos del autor; no se recomienda para producción sin validación propia.
- No se documentan los idiomas soportados; el uso en castellano u otros idiomas distintos del inglés no está garantizado.
- No hay información sobre sesgos del modelo base ni sobre la composición del dataset de ajuste, lo que dificulta evaluar riesgos de sesgo.
- Riesgo de alucinación: al ser un clasificador, el riesgo se manifiesta como asignaciones erróneas de campo o polaridad, no como texto inventado; aun así, la calibración ECE del router (0,0880) indica cierta sobreconfianza.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; el modelo tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica poca validación externa.
- El contexto de 384 tokens puede ser insuficiente para preguntas de formulario largas o con mucho preámbulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ian139/form-field-router-polarity-ettin-150m-onnx
- Variante de 400M: https://huggingface.co/ian139/form-field-router-polarity-ettin-400m-onnx
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-150m

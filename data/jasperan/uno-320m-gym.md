# jasperan/uno-320m-gym

## Resumen
uno-320m-gym es un modelo de clasificación de texto de 307,5 millones de parámetros desarrollado por jasperan, derivado del encoder jhu-clsp/mmBERT-base y especializado en lo que el autor denomina "decisiones tipadas": dado un contexto y una pregunta con opciones predefinidas, devuelve una distribución de probabilidad sobre cada opción en una sola pasada y sin generar texto libre. Está pensado como "system one" para agentes: las microdecisiones mecánicas (guardar o descartar una memoria, escalar o continuar, elegir herramienta, graduar riesgo) que un agente toma de forma constante y que un LLM general resolvería con más coste y latencia.

Su relevancia radica en el formato de salida: soporta tres tipos de pregunta (`noul`, sí/no; `choice`, una entre varias; `score`, escala) y ofrece calibración explícita (ECE de 0,0196 en su propio test), de modo que la confianza del modelo es utilizable como señal. Es una variante experimental de uno-320m con entrenamiento adicional sobre políticas escritas, orientada a agentes conversacionales con memoria en inglés y castellano. Se distribuye en PyTorch y ONNX, lo que permite ejecutarlo en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT-base), clasificación probabilística de decisiones tipadas |
| Parámetros totales | 307.533.313 (metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (en DecideBench v2 se aplicó un límite de entrada de 1.024 tokens) |
| Tipos de cuantización | FP16 (ONNX), INT8 con pesos de 8 bits y activaciones en float (MatMulNBits, ONNX) |
| Idiomas soportados | inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PyTorch), ONNX (fp16 e int8) |

## Arquitectura y entrenamiento
El modelo parte de jhu-clsp/mmBERT-base, un encoder tipo BERT multilingüe; la mitad de su nombre ("gym") refleja un entrenamiento adicional con políticas escritas y casos de decisión generados. La tarea es de clasificación probabilística: la entrada es una situación más una o varias preguntas tipadas (`noul`, `choice`, `score`), y la salida es una probabilidad por opción. El repo incluye `inference.py` y `uno_model.py`, que aplican las temperaturas guardadas en `config.json` a los logits; con los ficheros ONNX es necesario aplicarlas manualmente.

El entrenamiento usa el dataset jasperan/uno-decisions (objetivo one-hot) y el split de entrenamiento de LocalLLaMA/typed-decisions (objetivo de distribución gold con KL y Brier como métricas oficiales), tal como declara el autor. En el factor "gym" empleó políticas sintéticas generadas con plantillas y reformuladas por un LLM, deteniéndose en cuatro reglas por caso. No se especifican en la model card el número de tokens de entrenamiento, la composición detallada del corpus ni el uso de RLHF o DPO. La innovación principal no es arquitectónica sino de interfaz: decisiones tipadas con calibración medida y cuantización INT8 en ONNX con una coincidencia del 99,2% frente a PyTorch en 400 filas de validación (100,0% en fp16).

## Capacidades
- Clasificación probabilística de decisiones tipadas: `noul` (sí/no), `choice` (una entre varias opciones con identificador y descripción) y `score` (escala).
- Salida de una probabilidad por opción en una sola pasada; el autor indica explícitamente que el modelo nunca escribe texto.
- Calibración explícita de la confianza: ECE de 0,0196 en uno-decisions test y de 0,0891 en LocalLLaMA/typed-decisions.
- Soporte bilingüe inglés y español, con rendimiento comparable (0,757 en inglés y 0,746 en español en uno-decisions test).
- Aplicación de políticas escritas y casos de decisión para agentes: memoria del agente, escalado, selección de herramienta, graduación de riesgo.
- Soporte de varias preguntas en una misma llamada, con temperaturas por tipo configuradas en `config.json`.
- Ejecución en CPU y navegador mediante ONNX Runtime (model_int8.onnx, 312 MB).
- Capacidades de generación de texto, tool calling nativo, visión, audio y razonamiento multi-paso: no disponibles (no es un modelo generativo).

## Casos de uso
- Gestión de memoria de agentes: el modelo decide si un fragmento debe guardarse, actualizarse, olvidarse o ignorarse con una pregunta `choice` y una confirmación `noul`; encaja porque una probabilidad calibrada permite aplicar umbrales de política (por ejemplo, escalar a un LLM cuando la confianza cae por debajo de un valor).
- Selección de herramienta en pipelines de agentes: dado el contexto y la lista de herramientas disponibles, devuelve una distribución `choice` sobre cuál invocar; economiza una llamada a un LLM general en el bucle caliente.
- Enrutado de atención al cliente: decidir si una conversación debe escalarse a un humano o continuar automatizada (`noul`) en español o inglés, con la confianza como disparador del escalado.
- Clasificación de riesgo de acciones de agentes: asignar un nivel de riesgo con una pregunta `score` antes de ejecutar una acción; el valor probabilístico alimenta reglas de aprobación humana.
- Filtro de baja latencia en CPU: usar `model_int8.onnx` como clasificador previo que descarte consultas triviales antes de invocar un modelo generativo, con una coincidencia del 99,2% frente a la versión PyTorch.
- Evaluación de políticas internas en entornos controlados: en dominios que coinciden con los sectores del generador de entrenamiento, el modelo logra 96,2% de exactitud con plantillas y 87,9% con políticas reformuladas; es válido para verificar el comportamiento de la política antes de desplegarla, no para políticas reales sin validar.
- Investigación sobre calibración: benchmark y estudio de métodos de calibración probabilística en clasificación de texto con métricas ECE, Brier y KL frente a una distribución gold.

## Benchmarks y rendimiento

| Evaluación | n | Exactitud | Brier | ECE |
|---|---:|---:|---:|---:|
| uno-decisions test | 6.976 | 0,754 | 0,326 | 0,020 |
| uno-decisions validation | 6.218 | 0,779 | 0,289 | 0,030 |
| LocalLLaMA/typed-decisions test (especialista) | 2.000 | 0,773 | 0,061 | 0,089 |

En typed-decisions la puntuación oficial reporta además KL de 0,120 respecto a la distribución gold; el Brier se calcula contra la distribución gold, mientras que en uno-decisions se mide contra la etiqueta one-hot. El autor advierte que el modelo entrenó con el split de train de typed-decisions, por lo que ese resultado es de especialista.

Por tipo de pregunta en uno-decisions test: `choice` 0,770, `noul` 0,776, `score` 0,706. Por idioma: inglés 0,757, español 0,746.

| DecideBench v2 (cero-shot, políticas no vistas) | n | Exactitud | Pair accuracy | Aleatorio |
|---|---:|---:|---:|---:|
| Resultado | 450 | 44,2% | 13,3% | 25,1% |

| Gym de políticas (sectores retenidos) | Pares | Exactitud | Pair accuracy |
|---|---:|---:|---:|
| Plantillas | 999 | 96,2% | 93,7% |
| Reformuladas por un LLM | 624 | 87,9% | 79,8% |

Las políticas del gym proceden del mismo generador que los datos de entrenamiento, por lo que son más fáciles que las reales; DecideBench v2 es la prueba independiente. Con políticas reformuladas, la pair accuracy cae del 87% con una regla al 70% con seis (el entrenamiento se detuvo en cuatro). Frente a uno-320m v1, la exactitud en DecideBench sube (39,3% en la versión anterior), principalmente por la categoría de política de devoluciones. Todos los valores son declarados por el autor y no están verificados de forma independiente.

## Requisitos de hardware
- VRAM estimada para inferencia: unos 620 MB en FP16 y unos 310 MB en INT8 a partir del tamaño de los ficheros ONNX; el checkpoint PyTorch en safetensors ocupa del orden de 1,2 GB.
- GPU recomendadas: innecesarias; el autor valida la ruta ONNX INT8 en CPU con ONNX Runtime 1.32. Cualquier GPU consumer, incluso una RTX 3060 o inferior, es sobrada.
- Cabe en GPU consumer, en CPU sin GPU y en navegador (vía ONNX).
- Opciones de despliegue: PyTorch + Transformers con `inference.py` y `uno_model.py`; ONNX Runtime en CPU (y presumiblemente GPU); no se documentan despliegues en vLLM, llama.cpp, Ollama ni TGI, que no aplican a un encoder de clasificación.
- Latencia y throughput estimados: no disponible en la información proporcionada. El modelo ofrece una pasada única por decisión, por lo que la latencia vendría dominada por el coste del encoder sobre la longitud de la entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| uno-320m-gym | 307,5M | no disponible (1.024 tokens en la evaluación DecideBench) | Decisiones tipadas probabilísticas (en/es) | Apache 2.0 | Hugging Face, safetensors + ONNX |
| uno-320m (v1) | ~320M (según nombre) | no disponible | Decisiones tipadas probabilísticas (en/es) | no disponible | Hugging Face |
| jhu-clsp/mmBERT-base | no disponible | no disponible | Encoder multilingüe genérico (base del modelo) | no disponible | Hugging Face |
| jasperan/uno-150m (demo) | ~150M (según nombre) | no disponible | Decisiones tipadas probabilísticas | no disponible | Hugging Face (Space de demo) |

El autor cita además dos proyectos relacionados no afiliados, TypeSafe (Jev) y Convai (Laya), sin datos técnicos en la información proporcionada. Los modelos comparables de la misma categoría (clasificadores encoder pequeños con calibración) no están identificados en la model card; no disponible.

## Limitaciones y advertencias
- Pobre aplicación de políticas no vistas: 44,2% de exactitud en DecideBench v2 frente a 25,1% de azar, con pair accuracy de 13,3%; la confianza no señala de forma fiable estos errores. El autor recomienda probar con casos propios etiquetados antes de confiar en él.
- Riesgo de sobreajuste a su propia distribución: los buenos resultados del gym de políticas (96,2% y 87,9%) provienen del mismo generador que el entrenamiento, por lo que no son extrapolables a políticas reales.
- Degradación con el número de reglas: en políticas reformuladas, la pair accuracy cae del 87% con una regla al 70% con seis, y el entrenamiento solo cubrió hasta cuatro.
- No genera texto ni razona en varios pasos: es estrictamente un clasificador; cualquier decisión con necesidad de justificación o encadenamiento debe delegarse en otro modelo.
- Sesgos: no disponibles; no se documenta análisis de sesgo, y la cobertura se limita a inglés y español.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe el riesgo de asignar alta probabilidad a una opción incorrecta sin advertencia (como muestran los datos de DecideBench).
- Resultados declarados por el autor y marcados como no verificados en el model-index.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial; sin embargo, los términos de la licencia del modelo base jhu-clsp/mmBERT-base no están disponibles en la información proporcionada y conviene revisarlos.
- Detalles de entrenamiento (tokens, corpus, RLHF/DPO) y longitud de contexto no disponibles; hay que verificar el límite de tokens de entrada del encoder base antes de usarlo en producción.

## Enlaces
- Modelo: https://huggingface.co/jasperan/uno-320m-gym
- Variante de referencia: https://huggingface.co/jasperan/uno-320m
- Demo: https://huggingface.co/spaces/jasperan/uno-150m-demo
- Dataset: https://huggingface.co/datasets/jasperan/uno-decisions
- Colección: https://huggingface.co/collections/jasperan/uno-small-models-that-decide-6b35d7b8a75a2e0b80787261
- Perfil del autor: https://huggingface.co/jasperan
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Benchmark externo citado: choyiny/decidebench (Hugging Face)
- Evaluación declarada: LocalLLaMA/typed-decisions (Hugging Face)

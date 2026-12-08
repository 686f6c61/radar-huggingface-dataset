# CobuildX-AI/cbx-hallucination-detector-32M

## Resumen

cbx-hallucination-detector-32M es un modelo de clasificación de tokens (token-classification) especializado en detectar alucinaciones en respuestas generadas por modelos de lenguaje. Lo desarrolla CobuildX-AI y se construye como un fine-tuning del encoder jhu-clsp/ettin-encoder-32m, un transformer de tipo ModernBERT con 31.884.291 parámetros. Su función es señalar los fragmentos concretos de una respuesta que el contexto proporcionado no respalda, devolviendo cada span con un tipo (factual o soft) y una puntuación.

El modelo resuelve un problema específico de los sistemas RAG y de generación aumentada por recuperación: verificar si una respuesta está fundamentada en el contexto recuperado. A diferencia de los clasificadores a nivel de respuesta, este modelo opera a nivel de span, lo que permite localizar exactamente qué número, fecha, nombre o afirmación se ha inventado o contradicho. Con 32 millones de parámetros y unos 9 ms por cada 1.000 tokens en GPU y 84 ms en CPU, está pensado para integrarse en pipelines de producción con latencia baja.

La versión actual es v0.2 y se distribuye con licencia Apache 2.0. Está entrenado únicamente en inglés y cubre tres tipos de entrada: question answering sobre pasajes, resúmenes y descripciones generadas a partir de registros estructurados (data-to-text). La ventana de lectura conjunta de contexto, pregunta y respuesta es de 4.096 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT, base jhu-clsp/ettin-encoder-32m) |
| Parametros totales | 31.884.291 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (contexto + pregunta + respuesta juntos; si se excede, se recorta el final del contexto, nunca la respuesta) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | token-classification |
| Tarea | Detección de alucinaciones a nivel de span (grounding / faithfulness) |
| Modelo base | jhu-clsp/ettin-encoder-32m |
| Versión | v0.2 (fijable con `--revision v0.2`) |
| Tamaño del repo | 0,1 GB |
| Umbral por defecto | 0,5 (ajustable) |
| Modos | lenient (por defecto, solo spans factual) y strict (factual y soft) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de la familia ModernBERT, concretamente un fine-tuning del checkpoint jhu-clsp/ettin-encoder-32m. Se emplea para token-classification: recibe la secuencia formada por contexto, pregunta y respuesta, y devuelve etiquetas por token que se agrupan en spans con tipo y puntuación. La implementación de referencia (clase `HallucinationDetector`) inicializa el modelo PyTorch sobre `meta` y asigna los pesos del checkpoint en CPU antes de moverlo al dispositivo seleccionado.

El entrenamiento se orienta a tres formatos de entrada: question answering sobre pasajes, resúmenes y data-to-text a partir de registros estructurados. Para el caso de registros JSON, el contexto se convierte a texto plano, una línea por campo, con claves anidadas transformadas en rutas, booleanos y nulos convertidos a yes / no / not given, y horas como `17:0-21:0` acompañadas de su forma en 12 horas. La model card no detalla el número de tokens de entrenamiento ni la composición exacta del dataset. El autor indica explícitamente que el modelo no se entrenó con RAGTruth ni con ninguno de los benchmarks que reporta, lo que permite usarlos como evaluación held-out.

La innovación principal es la granularidad: en lugar de clasificar la respuesta completa como alucinada o no, localiza los fragmentos no respaldados y distingue entre conflictos con el contexto (números, fechas, nombres, atributos o significado alterado) y adiciones que el contexto no contiene. Los spans de tipo `soft` cubren tono, elogios o interpretaciones no respaldadas.

## Capacidades

- Detección de alucinaciones a nivel de span: devuelve inicio, fin, texto, tipo y puntuación de cada fragmento no respaldado.
- Clasificación por tipo de span: `factual` (conflicto o hecho inventado) y `soft` (tono, elogio o interpretación no respaldada).
- Dos modos de operación desde el mismo modelo: `lenient` (solo factual, menos falsas alarmas) y `strict` (factual y soft).
- Soporte de tres formatos de entrada: question answering sobre pasajes, resúmenes y data-to-text desde registros estructurados.
- Aceptación de contexto como texto o como registro JSON (cadena, `dict` o `list`), con normalización automática a texto plano.
- Procesamiento por lotes mediante `detect_batch`.
- Umbral de decisión configurable (por defecto 0,5) para ajustar el equilibrio entre falsas alarmas y cobertura.
- Indicador `context_cut` que informa de cuántos tokens de contexto se han descartado por exceder la ventana.
- No marca paráfrasis o resúmenes correctos, lecturas razonables del contexto, matizaciones (hedges) ni afirmaciones sobre lo que el contexto no menciona.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento; es un clasificador, no un generador.

## Casos de uso

- Verificación de respuestas en sistemas RAG: tras recuperar pasajes y generar una respuesta, el detector identifica qué frases no están respaldadas por los pasajes, permitiendo bloquear, marcar o regenerar la respuesta antes de mostrarla al usuario.
- Moderación de salidas en atención al cliente automatizada: con respuestas construidas sobre documentación de producto, el modelo señala números, plazos o condiciones inventados que podrían comprometer al negocio.
- Control de calidad de resúmenes automáticos: dado un artículo o documento y su resumen, detecta afirmaciones añadidas que no aparecen en el original, útil en pipelines editoriales o de generación de informes.
- Validación de descripciones data-to-text: al convertir registros estructurados (fichas, inventarios, datos financieros) en texto, comprueba que cada dato de la descripción coincide con el registro y marca los inventados.
- Evaluación offline de modelos generativos: integrado en un harness de evaluación, mide la tasa de spans no respaldados por respuesta para comparar versiones de un LLM o de un pipeline de recuperación.
- Filtrado previo al entrenamiento o al fine-tuning: detectar pares pregunta-respuesta con contenido no fundamentado en el corpus de referencia para limpiar datasets.
- Guardrail en producción de bajo coste: con 84 ms por 1.000 tokens en CPU, puede desplegarse como servicio de validación sin GPU dedicada, añadiendo una capa de verificación a cualquier generador.

## Benchmarks y rendimiento

Resultados reportados en la model card. F1 de la clase alucinada a nivel de respuesta en HaluEval y HaluBench:

| Modelo | Modo | HaluEval QA | HaluEval resúmenes | HaluBench |
|---|---|---|---|---|
| cbx-hallucination-detector-68M | lenient | 0,686 | 0,590 | 0,621 |
| cbx-hallucination-detector-68M | strict | 0,685 | 0,644 | 0,626 |
| cbx-hallucination-detector-32M | lenient | 0,735 | 0,617 | 0,521 |
| cbx-hallucination-detector-32M | strict | 0,746 | 0,650 | 0,522 |
| TinyLettuce 17M | – | 0,502 | 0,419 | 0,419 |
| TinyLettuce 32M | – | 0,668 | 0,456 | 0,521 |

RAGTruth test (2.700 respuestas reales con spans anotados por humanos; F1 de span sobre caracteres):

| Modelo | Modo | Span F1 | QA / resumen / data-to-text | Answer F1 | Falsas alarmas | Falsas alarmas data-to-text |
|---|---|---|---|---|---|---|
| cbx-hallucination-detector-68M | lenient | 0,315 | 0,357 / 0,221 / 0,323 | 0,616 | 52% | 74% |
| cbx-hallucination-detector-68M | strict | 0,243 | 0,352 / 0,210 / 0,206 | 0,612 | 59% | 95% |
| cbx-hallucination-detector-32M | lenient | 0,280 | 0,363 / 0,236 / 0,224 | 0,597 | 52% | 74% |
| cbx-hallucination-detector-32M | strict | 0,208 | 0,347 / 0,218 / 0,144 | 0,607 | 60% | 95% |

Según el autor, el modelo de 32M es el mejor de su familia en HaluEval y queda algo por detrás del de 68M en el resto. Es aproximadamente 2,5 veces más rápido en CPU que el de 68M.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 31,9 millones de parámetros en safetensors el peso ronda los 128 MB en fp32, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos ~1 GB de VRAM libre; funciona en RTX 4090, A100, H100 y en GPUs de gama baja. El modelo usa GPU si está disponible y, si no, CPU.
- Cabe en GPU consumer: sí, en todas las GPU modernas, incluidas las integradas con soporte CUDA.
- Opciones de despliegue: la librería propia `cbx_hallucination.py` (clase `HallucinationDetector`) con PyTorch y `transformers`; el repo incluye `requirements.txt` y un `example.py` de verificación. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: aproximadamente 9 ms por cada 1.000 tokens en GPU y 84 ms por cada 1.000 tokens en CPU, según el autor. Throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | HaluEval QA (F1) | RAGTruth span F1 (lenient) | Licencia |
|---|---|---|---|---|---|
| cbx-hallucination-detector-32M | 31,9M | 4.096 tokens | 0,735 | 0,280 | Apache 2.0 |
| cbx-hallucination-detector-68M | no disponible | no disponible | 0,686 | 0,315 | no disponible |
| TinyLettuce 32M (Ettin) | 32M | no disponible | 0,668 | 0,521 (HaluBench) | no disponible |
| TinyLettuce 17M (Ettin) | 17M | no disponible | 0,502 | no disponible | no disponible |

El modelo de 68M de la misma familia ofrece mejor span F1 en RAGTruth (0,315 frente a 0,280) pero peor rendimiento en HaluEval QA. Los TinyLettuce están entrenados sobre RAGTruth, por lo que sus cifras en ese benchmark no son una comparación held-out; el autor lo advierte con un marcador de aviso.

## Limitaciones y advertencias

- Solo inglés: no soporta otros idiomas, lo que limita su uso en sistemas multilingües.
- Ventana de 4.096 tokens para contexto, pregunta y respuesta juntos; con contextos largos se recorta el final del contexto, lo que puede provocar que se marquen como no respaldadas afirmaciones que sí estaban en la parte descartada.
- Tasa de falsas alarmas notable: 52% de respuestas correctas reciben algún span en modo lenient y 60% en strict; en data-to-text sube al 74% y al 95% respectivamente. Requiere calibración del umbral según el caso de uso.
- Span F1 moderado en RAGTruth (0,280 en lenient, 0,208 en strict), lo que implica que parte de las alucinaciones no se localizan con precisión.
- Riesgo de alucinación del propio detector: al ser un clasificador puede marcar como no respaldado contenido correctamente fundamentado o pasar por alto invenciones sutiles.
- No se han publicado detalles sobre sesgos del dataset de entrenamiento ni sobre la composición de los datos, lo que dificulta auditar sesgos sistemáticos.
- El modelo no genera texto ni razona: es un componente de verificación que debe integrarse en un pipeline mayor.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base jhu-clsp/ettin-encoder-32m.
- El autor advierte que el modelo no se entrenó con RAGTruth ni con los benchmarks reportados, pero no detalla la procedencia del resto de datos de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/CobuildX-AI/cbx-hallucination-detector-32M
- Modelo de 68M de la misma familia: https://huggingface.co/CobuildX-AI/cbx-hallucination-detector-68M
- Modelo base: https://huggingface.co/jhu-clsp/ettin-encoder-32m
- TinyLettuce 17M: https://huggingface.co/KRLabsOrg/tinylettuce-ettin-17m-en
- TinyLettuce 32M: https://huggingface.co/KRLabsOrg/tinylettuce-ettin-32m-en

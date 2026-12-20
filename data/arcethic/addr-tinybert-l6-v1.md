# ArcEthic/addr-TinyBERT-L6-v1

## Resumen

addr-TinyBERT-L6-v1 es un cross-encoder BERT de 12,3 millones de parametros desarrollado por ArcEthic y entrenado integramente desde cero (tokenizador BPE propio, preentrenamiento con masked language modeling y ajuste supervisado) para clasificar si una respuesta aborda directamente el prompt al que contesta. La tarea es de clasificacion de pares de texto con dos etiquetas: `RELEVANT` (1) e `IRRELEVANT` (0), y el modelo procesa conjuntamente prompt y respuesta en una unica secuencia `[CLS] prompt [SEP] reply [SEP]` de hasta 48 tokens.

Su relevancia practica reside en el tamano y el coste: con 12,3 M de parametros y pesos fp32 de 49,4 MB, puede ejecutarse en hardware muy modesto (se reporta una latencia de 4,9 ms por par en una Tesla T4 de Colab, tokenizacion incluida) y sirve como senal ligera de relevancia en pipelines de filtrado, re-ranking o auditoria de datasets de dialogo. El modelo publica una temperatura de calibracion (1,819) y un umbral de decision (0,50) en su configuracion, lo que permite obtener probabilidades calibradas en lugar de softmax sin calibrar.

Es un modelo de nicho, en ingles y limitado a prompts y respuestas cortos de estilo chat; no evalua correccion factual, utilidad, tono ni seguridad, solo relevancia topica y estructural.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder), 6 capas, hidden 384, 6 cabezas de atencion |
| Parametros totales | 12.342.146 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 48 tokens (posiciones del modelo; requiere `truncation=True`) |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (fp32, 49,4 MB) |
| Tarea | Clasificacion de pares de texto (prompt-reply relevance) |
| Etiquetas | `RELEVANT` (1), `IRRELEVANT` (0) |
| Calibracion | `calibration_temperature` = 1,819; `decision_threshold` = 0,50 |
| Libreria | transformers |
| Inferencia alojada | deshabilitada (el modelo requiere dos textos) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer tipo BERT de 6 capas, dimension oculta de 384 y 6 cabezas de atencion, con 12.342.146 parametros. Es un cross-encoder: prompt y respuesta se concatenan en una sola secuencia con separadores `[SEP]` y se procesan conjuntamente, de modo que la atencion puede comparar el item, el tipo de pregunta y la formulacion de la respuesta contra el prompt. La cabeza de clasificacion es de dos clases sobre la representacion del token `[CLS]`.

El entrenamiento se realizo integramente desde cero, sin pesos preentrenados externos ni datos externos: tokenizador BPE propio, fase de preentrenamiento con masked language modeling y posterior ajuste supervisado sobre el dataset `ArcEthic/prompt-reply-relevance-v2`. El autor indica que el entrenamiento se ejecuto en una unica NVIDIA Tesla T4 (15,6 GB) de Google Colab en precision fp32 completa. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card define explicitamente los criterios de etiquetado: `RELEVANT` cubre respuestas que contestan, dicen que no, expresan duda, derivan a una persona o rol concreto o piden aclaracion sobre el mismo tema; `IRRELEVANT` cubre tangentes fuera de tema, quejas, derivaciones genericas, respuestas sobre otro item o respuestas a otro tipo de pregunta.

## Capacidades

- Clasificacion binaria de relevancia prompt-respuesta en ingles, con probabilidad calibrada mediante temperatura.
- Deteccion de respuestas que abordan el tema aunque no den una respuesta afirmativa (negativas, dudas, derivaciones a una persona o rol, preguntas aclaratorias sobre el mismo tema).
- Deteccion de respuestas irrelevantes por tangente, queja, derivacion generica, item equivocado o tipo de pregunta distinto.
- Puntuacion por lotes mediante el script `inference.py` incluido (`RelevanceScorer.score`).
- Integracion con `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`, `pipeline`) y compatibilidad declarada con text-embeddings-inference en los tags del Hub.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision, audio ni modo de pensamiento: es exclusivamente un clasificador.
- Multilingue: no; solo ingles.

## Casos de uso

- Filtrado de respuestas candidatas en sistemas de chat: antes de mostrar o registrar una respuesta generada, el modelo puntua el par (prompt, respuesta) y descarta las que no abordan el tema, con un coste de 4,9 ms por par en una T4.
- Re-ranking de respuestas en pipelines de generacion: dado un prompt y varias respuestas candidatas, ordenarlas por probabilidad calibrada de relevancia y seleccionar las mejores antes de una evaluacion mas costosa.
- Auditoria y limpieza de datasets de dialogo: detectar pares mal emparejados en corpus de prompt-respuesta antes de usarlos para entrenamiento, aprovechando su capacidad de procesar lotes.
- Control de calidad en asistentes de soporte: comprobar que la respuesta de un asistente (humano o automatizado) se refiere al item o a la pregunta correcta, por ejemplo en consultas sobre productos o incidencias.
- Senal auxiliar en evaluacion de sistemas conversacionales: integrar la puntuacion de relevancia como una metrica adicional junto a metricas de utilidad o correccion, sin sustituirlas.
- Gating en cascada con un LLM: usar el clasificador como primera etapa barata que decide si merece la pena invocar un modelo grande para evaluar o regenerar una respuesta.
- Deteccion de derivaciones y preguntas aclaratorias validas: distinguir una derivacion a una persona o rol concreto (relevante) de una derivacion generica (irrelevante) en flujos de atencion.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Dataset / evaluacion | Accuracy | Macro-F1 | ROC-AUC |
|---|---|---|---|
| prompt-reply-relevance-v2 (familias de plantilla no vistas, held-out) | 0,9701 | 0,9701 | 0,9976 |
| prompt-reply-relevance-v2 (validacion, grupos no vistos) | 0,9631 | 0,9630 | 0,9976 |
| Pares escritos a mano de uso cotidiano (evaluacion extendida, 720 pares) | 0,9014 | no disponible | no disponible |

La caida de 97,01 % a 90,14 % entre plantillas no vistas y pares escritos a mano indica que el rendimiento depende de la cercania a las plantillas de entrenamiento. No se han publicado resultados de benchmarks en la informacion disponible para comparar con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (pesos de 49,4 MB mas activaciones de secuencias de 48 tokens); en la practica cabe en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; el autor reporta 4,9 ms por par (batch size 1, tokenizacion incluida) en una NVIDIA Tesla T4 de 15,6 GB.
- Cabe en GPU consumer: si, en practicamente todas (GTX 1050, RTX 2060, RTX 3060, RTX 4090, etc.), y tambien en CPU para cargas por lotes.
- Opciones de despliegue: `transformers` (con `AutoModelForSequenceClassification` o `pipeline`), el script `inference.py` incluido en el repo, y text-embeddings-inference segun los tags del Hub. No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 4,9 ms por par en T4 a batch size 1, tokenizacion incluida; no se reporta throughput para lotes mayores.
- Nota de despliegue: el widget de inferencia alojado en el Hub esta deshabilitado porque el modelo requiere dos textos; es obligatorio pasar `truncation=True` por el limite de 48 posiciones.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, el modelo se situa en la categoria de cross-encoders compactos tipo TinyBERT (6 capas, hidden 384), pero con entrenamiento desde cero y una tarea especifica de relevancia prompt-respuesta en lugar de clasificacion general o NLI.

| Modelo | Parametros | Contexto | Tarea | Licencia | Datos comparativos |
|---|---|---|---|---|---|
| addr-TinyBERT-L6-v1 | 12,3 M | 48 tokens | Relevancia prompt-respuesta (en) | Apache-2.0 | Accuracy 0,9701 en plantillas no vistas |
| Cross-encoders BERT-base genericos | no disponible | no disponible | Clasificacion de pares / NLI | no disponible | no disponible |
| Modelos TinyBERT preentrenados publicos | no disponible | no disponible | Clasificacion general | no disponible | no disponible |

## Limitaciones y advertencias

- Solo mide relevancia topica y estructural: una respuesta fluida pero factualmente incorrecta sobre el tema correcto puede puntuar como relevante. No evalua correccion, utilidad, tono ni seguridad.
- Ventana de contexto muy corta (48 tokens): prompts y respuestas mas largos se truncan, lo que puede alterar la decision.
- Solo ingles; no se ha evaluado en otros idiomas.
- No soporta documentos largos, contexto multi-turno ni dominios alejados de las plantillas de entrenamiento; el rendimiento cae del 97,01 % al 90,14 % en pares escritos a mano.
- Entrenado desde cero sobre un unico dataset del propio autor, con posible sesgo hacia sus plantillas y patrones de redaccion; los resultados de benchmarks no estan verificados (`verified: false`).
- Riesgo de alucinacion no aplicable en el sentido generativo, pero si riesgo de falsos positivos y falsos negativos en la clasificacion, especialmente fuera de distribucion.
- No debe usarse para decisiones automatizadas con consecuencias serias sin revision humana.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin garantias; no se indican restricciones adicionales en la informacion disponible.
- El widget de inferencia del Hub esta deshabilitado; la integracion requiere codigo propio y `truncation=True`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ArcEthic/addr-TinyBERT-L6-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/ArcEthic/prompt-reply-relevance-v2
- Perfil del autor: https://huggingface.co/ArcEthic

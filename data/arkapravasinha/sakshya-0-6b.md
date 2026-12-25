# arkapravasinha/sakshya-0.6b

## Resumen

Sakshya 0.6B es un modelo abierto de clasificación de texto orientado a "decisiones tipadas" (typed decisions), desarrollado por arkapravasinha. Su función es recibir un texto en inglés y una o varias preguntas con opciones permitidas, y devolver siempre una de esas opciones con una probabilidad asociada (o un número entero para preguntas de conteo), sin generar texto libre en ningún caso.

Técnicamente se construye sobre el modelo base Qwen3-0.6B, al que se añade un adaptador LoRA (rango 16), una pequeña cabeza de decisión tipo transformer y una cabeza de conteo, sumando aproximadamente 45M de parámetros entrenados. La ventana de entrada es de 2.048 tokens en inglés.

Es relevante porque propone una alternativa determinista a la generación libre para tareas de enrutamiento, clasificación zero-shot y triaje, donde se necesita reproducibilidad y probabilidades calibradas en lugar de texto generativo. Además, incluye una variante especializada (`sakshya-0.6b-td`) pensada para triaje de agentes y operaciones. El modelo es muy reciente (publicado el 22 de diciembre de 2026) y tiene un uso todavía muy limitado (33 descargas, 0 likes).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Qwen3-0.6B con adaptador LoRA (rango 16), cabeza de decisión transformer y cabeza de conteo |
| Parametros totales | Qwen3-0.6B más 45M de parámetros entrenados (el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-0.6B y añade un adaptador LoRA de rango 16 junto con dos cabezas específicas: una cabeza de decisión de tipo transformer y una cabeza de conteo. El entrenamiento se realizó en un Apple M4 Max. La tarea está restringida a cuatro tipos de pregunta: `choice`, `boolean`, `score` e `integer` (rango 0 a 1000), pudiendo plantear varias preguntas simultáneas sobre el mismo texto y devolviendo una bandera `escalate` cuando el modelo no puede resolver la cuestión con confianza suficiente.

Los datos de entrenamiento incluyen `boolq`, `mnli`, `paws`, `arc_challenge`, `commonsense_qa`, `hellaswag`, `clinc150`, `banking77`, `massive`, `civil_comments`, tres conjuntos de sentimiento y dos de spam, además de datos sintéticos de conteo y paráfrasis. Algunas fuentes tienen licencia CC BY o CC BY-SA; los datasets con licencias no comerciales o poco claras se usaron solo para evaluación. No se documenta el uso de RLHF/DPO ni el número total de tokens de entrenamiento.

## Capacidades

- Clasificación zero-shot con restricción de salida: devuelve únicamente una opción entre las permitidas, con probabilidad asociada.
- Tipos de pregunta soportados: `choice`, `boolean`, `score` e `integer` (0 a 1000).
- Soporte de varias preguntas simultáneas sobre un mismo texto.
- Bandera de escalado (`escalate`) para preguntas que el modelo no puede resolver.
- Capacidad de conteo de eventos (con limitaciones en conteo sobre prosa).
- Procesamiento en inglés con entrada de hasta 2.048 tokens.
- No genera texto libre en ningún caso.
- No se documenta soporte de tool calling, agentes de forma nativa, ni uso en contexto de chat multi-turno fuera del formato de preguntas tipadas.

## Casos de uso

- Triaje de tickets de soporte: el modelo recibe el texto de un ticket y preguntas de tipo `choice` (por ejemplo, tema: `account_access`, `billing`, `shipping`, `other`) y `boolean` (por ejemplo, ¿está bloqueado el usuario?), devolviendo probabilidades y un flag de escalado para los casos dudosos.
- Enrutamiento de correos o mensajes: clasificación de entrada en categorías predefinidas con probabilidad por opción, útil para pipelines de derivación a equipos concretos.
- Moderación de comentarios (`civil_comments` en el entrenamiento): detección de toxicidad o categorías de riesgo mediante preguntas booleanas y de score.
- Detección de spam y análisis de sentimiento: el modelo se entrenó en datasets de spam y sentimiento, por lo que puede usarse como clasificador binario o de score en correos, reseñas o publicaciones.
- Clasificación de intenciones en asistentes conversacionales: mapeo de la frase del usuario a una intención permitida (por ejemplo, con `clinc150` o `banking77` como referencia) para activar la acción correspondiente en Helpdesk/chatbots.
- Conteo estructurado: preguntas `integer` para extraer cuentas aproximadas (número de incidencias, menciones a un producto, etc.) en textos donde se necesita un valor numérico en lugar de texto libre.
- Evaluación de instrucciones y subtareas en pipelines deterministas: al no generar texto libre, su salida es verificable y reproducible, lo que simplifica el testeo en CI/CD.
- Triaje de agentes y operaciones: para este escenario el autor recomienda la variante específica `sakshya-0.6b-td`.

## Benchmarks y rendimiento

Resultados publicados en la model card (accuracy). Laya 0.5.12 se usa como comparativa. Negrita en los casos que el autor marca como ventaja estadísticamente significativa sobre Laya en benchmarks donde Sakshya también supera la predicción de "respuesta más común".

| Benchmark | Sakshya | Laya | Sakshya-td | Laya-td |
|---|---|---|---|---|
| Tareas generales | 0.823 | 0.736 | 0.815 | – |
| Datasets held-out | 0.800 | 0.764 | 0.800 | – |
| typed-decisions | 0.436 | 0.363 | 0.757 | 0.766 |
| typed-decisions, entradas largas | 0.376 | 0.253 | 0.508 | 0.473 |
| typed-decisions, definiciones intercambiadas | 0.353 | 0.341 | 0.746 | 0.567 |

Notas del autor: los resultados pueden ser optimistas porque el conjunto de entrenamiento se eligió tras ver resultados previos en estos benchmarks y no se ha confirmado sobre conjuntos de test nuevos; todas las cifras proceden de un único entrenamiento. En typed-decisions, la predicción trivial de "respuesta más común" alcanza 0.461, superior al modelo general. Las diferencias Sakshya-td vs Laya-td en typed-decisions y Sakshya vs Laya en definiciones intercambiadas no son estadísticamente significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el modelo base Qwen3-0.6B pesa aproximadamente 1.5 GB en precisión original según el texto de instalación.
- La librería `sakshya` indica que selecciona automáticamente MPS, CUDA o CPU, por lo que el modelo puede ejecutarse en portátiles Mac con Apple Silicon, GPUs NVIDIA o en CPU.
- Cabe en GPUs de consumo: dado el tamaño del modelo base (0.6B) más las cabezas añadidas (45M), es compatible con GPUs con 4 GB o más de VRAM según el formato de carga, aunque esta estimación no está verificada en la model card.
- Opciones de despliegue: la librería `sakshya` propia (instalable vía `pip install git+https://github.com/arkapravasinha/sakshya`) con autodetección de MPS/CUDA/CPU. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakshya 0.6B | Qwen3-0.6B + 45M entrenados | 2.048 tokens | Clasificación de decisiones tipadas | Apache 2.0 | Hugging Face |
| Sakshya 0.6B-td | Qwen3-0.6B + 45M entrenados | no disponible | Decisiones tipadas para agentes y operaciones | Apache 2.0 | Hugging Face |
| Laya 0.5.12 | no disponible | no disponible | Sistema comparativo de clasificación/decisiones | no disponible | no disponible como enlace directo en la info |
| Qwen3-0.6B (base) | 0.6B | 32.768 tokens (según familia Qwen3) | LLM generativo | Apache 2.0 | Hugging Face |

Otras alternativas zero-shot de clasificación de texto como los modelos de la familia DeBERTa o clasificadores de NLI no aparecen en la información proporcionada; se indica como "no disponible" su comparación cuantitativa con Sakshya.

## Limitaciones y advertencias

- La precisión varía según la tarea; el autor recomienda probar con ejemplos propios antes de confiar en el modelo.
- Los conteos grandes son estimaciones, y el conteo de eventos descritos en prosa es menos fiable.
- El modelo se diseñó para acumular evidencia en varios pasos internos, pero en versiones anteriores los pasos extra apenas cambiaron las respuestas; no hay garantía de que la versión 0.6B solucione ese problema.
- Las etiquetas de typed-decisions provienen de modelos docentes, no de anotadores humanos.
- No usar para decisiones sobre salud, crédito, seguridad o derechos legales sin revisión humana.
- Los puntajes son de un único entrenamiento y pueden ser optimistas, ya que el conjunto de entrenamiento se seleccionó tras observar resultados previos.
- En varias tareas, la heurística de "respuesta más común" supera al modelo (typed-decisions: 0.461 vs 0.436).
- Solo idioma inglés; no hay soporte multilingüe documentado.
- La licencia Apache 2.0 permite uso comercial, pero los datos preentrenados incluyen fuentes CC BY/CC BY-SA cuya atribución podría ser relevante en algunos contextos; el autor indica que las fuentes con licencia no comercial o poco clara se usaron únicamente para evaluación.
- La model card avisa explícitamente de que no se debe esperar salida de texto libre: cualquier uso fuera del esquema de preguntas tipadas no está soportado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkapravasinha/sakshya-0.6b
- Variante especializada `sakshya-0.6b-td`: https://huggingface.co/arkapravasinha/sakshya-0.6b-td
- Repositorio de la librería `sakshya`: https://github.com/arkapravasinha/sakshya
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

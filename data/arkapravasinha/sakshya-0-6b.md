# arkapravasinha/sakshya-0.6b

## Resumen

Sakshya 0.6B es un modelo abierto de clasificación de texto orientado a "decisiones tipadas" (typed decisions), desarrollado por arkapravasinha. Se construye sobre Qwen/Qwen3-0.6B mediante adaptadores LoRA (rango 16) más una pequeña cabeza transformer de decisión y una cabeza de conteo, sumando aproximadamente 45 millones de parámetros entrenados al modelo base. El modelo recibe un texto en inglés y una o varias preguntas con respuestas permitidas, y devuelve para cada pregunta una de las opciones válidas con su probabilidad, o un número entero para preguntas de conteo, sin generar texto libre en ningún caso.

El modelo resuelve un problema concreto: sustituir la generación abierta por decisiones estructuradas y verificables (elección múltiple, booleano, puntuación e entero de 0 a 1000), con una bandera de escalado para preguntas que no puede resolver con confianza. Es relevante porque permite integrar clasificación zero-shot con múltiples preguntas simultáneas sobre el mismo texto en un modelo de 0,6B parámetros, desplegable en hardware modesto. Existe una variante especializada para triaje de agentes y operaciones, `sakshya-0.6b-td`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3-0.6B) con adaptadores LoRA (rango 16), cabeza de decisión y cabeza de conteo |
| Parametros totales | Qwen3-0.6B más 45M parámetros entrenados (el recuento de parámetros del repo no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 2.048 tokens de entrada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-0.6B y añade adaptadores LoRA de rango 16, una pequeña cabeza transformer de decisión y una cabeza de conteo. El entrenamiento se realizó en un Apple M4 Max. El modelo está diseñado para acumular evidencia en varios pasos internos, aunque según la model card, en pruebas de versiones anteriores los pasos adicionales apenas cambiaron las respuestas.

Los datos de entrenamiento incluyen boolq, mnli, paws, arc_challenge, commonsense_qa, hellaswag, clinc150, banking77, massive, civil_comments, tres datasets de sentimiento y spam, y datos sintéticos de conteo y paráfrasis. Algunas fuentes son CC BY o CC BY-SA; los datasets con licencias no comerciales o poco claras se usaron solo para evaluación. Las etiquetas de tipo typed-decisions provienen de modelos profesor, no de anotadores humanos.

## Capacidades

- Clasificación zero-shot con respuestas tipadas: elección múltiple (choice), booleano, puntuación (score) e entero de 0 a 1000.
- Múltiples preguntas simultáneas sobre el mismo texto de entrada.
- Bandera de escalado (escalate) para preguntas que el modelo no puede resolver con confianza.
- Conteo de eventos descritos en prosa (con menor fiabilidad en conteos grandes, que son estimaciones).
- Procesamiento de entradas en inglés de hasta 2.048 tokens.
- No genera texto libre: siempre devuelve una opción permitida con probabilidad o un entero.
- No dispone de tool calling, capacidades de agente, visión ni audio según la información disponible.

## Casos de uso

- Triaje de tickets de soporte: el modelo clasifica cada ticket en categorías predefinidas (account_access, billing, shipping, other) y responde preguntas booleanas asociadas (por ejemplo, si el usuario está bloqueado), con probabilidad y bandera de escalado para derivar casos dudosos a un humano.
- Enrutamiento de correo y mensajes: clasificación de intención en conjuntos cerrados como clinc150 o banking77, útil para dirigir conversaciones a departamentos o flujos automáticos.
- Moderación de contenido: uso de civil_comments y datasets de spam para etiquetar toxicidad o spam con respuestas booleanas o de puntuación, aprovechando la probabilidad devuelta para fijar umbrales.
- Análisis de sentimiento por lotes: clasificación de reseñas o comentarios en categorías de sentimiento con la cabeza de decisión, adecuado para pipelines de análisis a gran escala por el tamaño reducido del modelo.
- Extracción de señales estructuradas en formularios: preguntas booleanas y de elección sobre texto libre para poblar campos de un registro (por ejemplo, detección de urgencia o tipo de incidencia).
- Evaluación de consistencia de clasificadores: uso del modo de preguntas con definiciones intercambiadas para comprobar la robustez de un clasificador propio frente a cambios en la formulación de las etiquetas.
- Conteo aproximado en documentos: preguntas de tipo entero (0 a 1000) para estimar recuentos de eventos mencionados en texto, con la advertencia de que los conteos grandes son estimaciones.

## Benchmarks y rendimiento

Resultados de precisión (accuracy) publicados en la model card, con Laya 0.5.12 evaluado sobre las mismas preguntas:

| Benchmark | Sakshya | Laya | Sakshya-td | Laya-td |
|---|---|---|---|---|
| General tasks | 0.823 | 0.736 | 0.815 | – |
| Held-out datasets | 0.800 | 0.764 | 0.800 | – |
| typed-decisions | 0.436 | 0.363 | 0.757 | 0.766 |
| typed-decisions, long inputs | 0.376 | 0.253 | 0.508 | 0.473 |
| typed-decisions, swapped definitions | 0.353 | 0.341 | 0.746 | 0.567 |

Advertencias del propio autor: las puntuaciones pueden ser optimistas porque los datos de entrenamiento se eligieron tras ver resultados previos en estos benchmarks y no se han confirmado en conjuntos de test nuevos; todos los resultados provienen de una única ejecución de entrenamiento. En typed-decisions, elegir siempre la respuesta más común obtiene 0,461, por encima del modelo general, por lo que se recomienda la variante `-td` para ese tipo de tareas. Dos diferencias no son estadísticamente significativas: Sakshya-td frente a Laya-td en typed-decisions, y Sakshya frente a Laya en swapped definitions.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el modelo base es Qwen3-0.6B más 45M parámetros entrenados, y el tamaño del repositorio es de 0,2 GB.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el código de ejemplo indica que usa MPS, CUDA o CPU; el entrenamiento se realizó en un Apple M4 Max, lo que sugiere viabilidad en hardware de consumo, aunque no se publican requisitos concretos.
- Opciones de despliegue: la librería propia `sakshya` (instalable desde GitHub) con `Sakshya.load`, que selecciona MPS, CUDA o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento (general tasks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sakshya 0.6B | Qwen3-0.6B + 45M entrenados | 2.048 tokens | 0.823 | Apache 2.0 | Hugging Face (arkapravasinha/sakshya-0.6b) |
| Sakshya 0.6B-td | Qwen3-0.6B + 45M entrenados | 2.048 tokens | 0.815 | Apache 2.0 | Hugging Face (arkapravasinha/sakshya-0.6b-td) |
| Laya 0.5.12 | No disponible | No disponible | 0.736 | No disponible | No disponible |

La comparativa se limita a los datos publicados en la model card; no se dispone de información sobre otros modelos comparables de la misma categoría.

## Limitaciones y advertencias

- La precisión varía según la tarea; el autor recomienda probar el modelo con ejemplos propios antes de confiar en él.
- Los conteos grandes son estimaciones y el conteo de eventos descritos en prosa es menos fiable.
- El modelo se diseñó para acumular evidencia en varios pasos internos, pero en pruebas de versiones anteriores los pasos extra apenas cambiaron las respuestas.
- Las etiquetas de typed-decisions provienen de modelos profesor, no de anotadores humanos.
- No debe usarse para decisiones sobre salud, crédito, seguridad o derechos legales sin revisión humana.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: el modelo no genera texto libre, pero puede asignar probabilidades altas a respuestas incorrectas; se recomienda usar la bandera de escalado.
- Restricción de idioma: solo inglés.
- Restricción de contexto: entradas de hasta 2.048 tokens.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones comerciales conocidas.
- Los resultados de benchmarks pueden ser optimistas y provienen de una única ejecución de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arkapravasinha/sakshya-0.6b
- Variante especializada: https://huggingface.co/arkapravasinha/sakshya-0.6b-td
- Repositorio de la librería: https://github.com/arkapravasinha/sakshya
- Modelo base: https://huggingface.co/Qwen/Qwen3-0.6B

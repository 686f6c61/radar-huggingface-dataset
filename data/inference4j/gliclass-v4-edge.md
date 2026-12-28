# inference4j/gliclass-v4-edge

## Resumen

GLiClass v4 Edge (int8) — ONNX es un espejo en formato ONNX del modelo GLiClass v4 Edge desarrollado por Knowledgator, un encoder de decisión cero-disparo (zero-shot) de 435 millones de parámetros construido sobre un backbone DeBERTa-v3-large con calibrador integrado. En lugar de generar texto, el modelo devuelve una puntuación calibrada para cada etiqueta candidata en una sola pasada hacia delante, lo que lo convierte en un clasificador rápido y determinista para tareas de decisión estructurada.

El repositorio, publicado por inference4j, redistribuye el grafo ONNX cuantizado dinámicamente a int8 del modelo original para su uso con inference4j, una biblioteca de inferencia en Java. El modelo está orientado a preguntas de decisión con opciones múltiples, sí/no y escalas, y admite hasta 2.048 tokens de contexto con atención relativa de DeBERTa.

Es relevante ahora porque ofrece una alternativa ligera y sin generación de texto a los LLM para clasificación de decisiones en producción, con licencia Apache 2.0 y un único archivo ONNX de 616,94 MiB que no requiere operadores personalizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GLiClassModel uni-encoder (DeBERTa-v3-large, 24 capas, hidden 1024, calibrador integrado) |
| Parametros totales | 435 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | int8 dinamico (DynamicQuantizeLinear, MatMulInteger, DequantizeLinear); fuente fp32 disponible en el upstream |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opset 17, 0 operadores personalizados, archivo unico `model.onnx` de 616,94 MiB) |

## Arquitectura y entrenamiento

El modelo es un uni-encoder GLiClassModel basado en DeBERTa-v3-large: 24 capas transformer con hidden de 1.024 y 435 millones de parámetros, más un calibrador integrado que produce logits calibrados. La entrada son `input_ids` y `attention_mask` en int64 con forma `[batch, sequence]`, y la salida son `logits` en float32 con forma `[batch, num_labels]`; para obtener probabilidades por pregunta se aplica softmax.

El repositorio publica la versión cuantizada dinámicamente a int8 (revisión fuente `885af1af8a07edf4ed34df83ca0d995ed8201283`). Según la model card, la concordancia con el ONNX fp32 es de 18/18 en top-1 (ORT 1.32.0 CPU, batch 1), con una diferencia máxima de logit de 0,630 (media 0,152) y una diferencia máxima de probabilidad de 0,168 en un caso límite de 2 clases (0,068 de máximo en los 17 casos restantes). Como las activaciones se cuantizan dinámicamente en cada ejecución, un logit puede desplazarse hasta 0,301 (0,042 de probabilidad) en un batch con padding. No se detallan en la información disponible datos de entrenamiento, composición del dataset ni métodos de ajuste como RLHF o DPO.

## Capacidades

- Clasificación cero-disparo de etiquetas candidatas con puntuaciones calibradas por etiqueta en una sola pasada.
- Preguntas de decisión con opciones múltiples (ChoiceQuestion), sí/no (YesNoQuestion) y escalas ordinales (ScaleQuestion).
- Modelo de decisión de sigue instrucciones: las opciones y condiciones se expresan en lenguaje natural.
- Sin generación de texto: salida determinista de logits y probabilidades.
- Razonamiento multi-pregunta sobre el mismo fragmento de entrada (varias preguntas en una solicitud).
- Capacidades multilingües: solo inglés.
- Ventana de contexto de 2.048 tokens con atención relativa de DeBERTa.

## Casos de uso

- Triaje de incidentes en operaciones: dado un texto de alerta, decidir entre acciones (rollback, esperar, escalar), si es urgente en la próxima hora y la severidad en una escala de 0 a 3, como muestra el ejemplo de la model card; adecuado por la salida calibrada y la rapidez de una sola pasada.
- Moderación de contenido y políticas: clasificar publicaciones o mensajes frente a un conjunto de etiquetas definidas por el equipo sin reentrenar, gracias a la clasificación cero-disparo.
- Enrutamiento de tickets de soporte: asignar cada solicitud a un departamento o prioridad con preguntas de opción múltiple, aprovechando que no se genera texto y el coste es bajo.
- Clasificación de documentos en pipelines ETL: etiquetar correos, contratos o facturas por categoría en Java mediante inference4j, sin dependencias de Python.
- Control de calidad en comercio electrónico: decidir si una reseña es spam, si requiere revisión manual y su gravedad mediante preguntas yes/no y de escala.
- Filtrado previo en agentes: decidir si una consulta del usuario debe escalarse a un LLM mayor, usando el modelo como clasificador ligero de primera etapa.
- Análisis de encuestas abiertas: codificar respuestas de texto libre en categorías predefinidas con probabilidades por etiqueta para agregación estadística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica de rendimiento disponible es la concordancia int8 frente a fp32 (18/18 en top-1, diferencia máxima de logit de 0,630 y de probabilidad de 0,168 en un caso límite de 2 clases).

## Requisitos de hardware

- VRAM estimada: el archivo ONNX int8 ocupa 616,94 MiB; en inferencia en CPU no requiere VRAM dedicada, y en GPU el consumo de memoria es del orden de menos de 1 GB más las activaciones.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o TensorRT); por el tamaño del modelo, incluso GPU de gama media son suficientes.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de memoria libre (por ejemplo, GTX 1650, RTX 3060, RTX 4090).
- Opciones de despliegue: inference4j (Java), ONNX Runtime en CPU o GPU; no se mencionan vLLM, llama.cpp ni Ollama, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; la model card solo cita ORT 1.32.0 en CPU con batch 1 para la validación de concordancia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLiClass v4 Edge (int8) ONNX (este) | 435 M | 2.048 tokens | Clasificación cero-disparo / decisión | Apache-2.0 | ONNX, espejo para inference4j |
| GLiClass v4 Edge (upstream, Knowledgator) | 435 M | 2.048 tokens | Clasificación cero-disparo / decisión | Apache-2.0 | Hugging Face (fp32, otros formatos) |
| DeBERTa-v3-large base | 435 M | 512 tokens | Encoder general (requiere cabeza de clasificación) | MIT (según el modelo base) | Hugging Face |
| Clasificadores NLI cero-disparo basados en DeBERTa | ~400 M | 512 tokens | Clasificación cero-disparo por entailment | Variable | Hugging Face |

No se dispone de datos de benchmarks comparativos en la información proporcionada para contrastar rendimiento numérico frente a estas alternativas.

## Limitaciones y advertencias

- Solo soporta inglés; no hay idiomas adicionales declarados.
- La cuantización dinámica a int8 introduce desviaciones de logit de hasta 0,630 y de probabilidad de hasta 0,168 en casos límite; en batch con padding puede haber desplazamientos de hasta 0,301 en logit.
- No es un modelo generativo: no responde preguntas abiertas ni produce texto, solo puntúa etiquetas candidatas.
- Ventana máxima de 2.048 tokens; entradas más largas deben truncarse o dividirse.
- Riesgo de sesgo y alucinación en el sentido de etiquetado incorrecto: no se documentan evaluaciones de sesgo ni tasas de error fuera de la concordancia int8/fp32.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de los términos; el modelo upstream pertenece a Knowledgator.
- El repositorio es un espejo para inference4j; para otras pilas de inferencia conviene usar el repositorio upstream de Knowledgator.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/inference4j/gliclass-v4-edge
- Modelo original (Knowledgator): https://huggingface.co/knowledgator/gliclass-v4-edge
- Biblioteca inference4j: https://github.com/inference4j/inference4j
- Licencia Apache 2.0: http://www.apache.org/licenses/

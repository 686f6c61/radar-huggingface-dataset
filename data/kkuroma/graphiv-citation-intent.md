# kkuroma/GraphIV-citation-intent

## Resumen

GraphIV's Citation Labeler es un clasificador de texto basado en DistilBERT afinado para etiquetar la intención de citas entre artículos de arXiv. Lo desarrolla el usuario kkuroma como componente del proyecto GraphIV, un grafo de citas a escala de todo arXiv con más de 77 millones de citas. El modelo resuelve un problema concreto de la scientometría: no existe un conjunto de datos público de intención de cita que cubra seis categorías (background, uses, compares, critiques, extends, motivates) en todo arXiv, por lo que el autor construyó un pipeline de etiquetado con destilación de conocimiento desde un modelo profesor Gemma 4 26B hacia un estudiante DistilBERT ligero.

La relevancia práctica del modelo está en su eficiencia: con 66,9 millones de parámetros y un contexto de 256 tokens, está diseñado para ejecutarse sobre los 77,3 millones de citas del dataset en una única GPU RTX 3090. La arquitectura es un transformer encoder DistilBERT-base-uncased (6 capas, 66M parámetros) con una cabeza de clasificación de seis clases. El modelo se publica con licencia Apache 2.0 y solo soporta inglés, coherente con el corpus de arXiv.

El modelo no es un LLM generativo: es un clasificador discriminativo de secuencias que recibe un par (encabezado de sección, oración con la cita marcada como `[CITE]`) y devuelve una distribución softmax sobre las seis intenciones. Su valor está en la cadena de producción que lo rodea: 985 citas etiquetadas a mano como verdad de referencia, un prompt de profesor optimizado automáticamente hasta 0,993 de accuracy, y 9.971 citas etiquetadas por el profesor para entrenar al estudiante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT-base-uncased, 6 capas) con cabeza de clasificación de secuencia |
| Parametros totales | 66.958.086 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (entrada: par encabezado + oración) |
| Tipos de cuantizacion | No disponible (pesos safetensors en precisión original; cuantización no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilbert-base-uncased`, un transformer encoder de 6 capas y 66M de parámetros destilado de BERT-base, al que se añade una cabeza de clasificación lineal sobre seis clases. La entrada es un par de secuencias (encabezado de sección y oración con la cita marcada como `[CITE]`), truncado a 256 tokens; el autor verificó que la cita más larga de una muestra de 1.962 era de 205 tokens, por lo que el límite deja margen. El entrenamiento usó AdamW con weight decay 0,01, learning rate pico de 2e-5 con un ciclo que alcanza el pico al 10% de los pasos, batch de 64, precisión bf16 con autocast y gradientes recortados a 1,0, durante 12 épocas, conservando la época 8 por su macro F1 de validación de 0,818. Se aplicó un sampler de frecuencia inversa de clase elevada a 0,6 para compensar el desbalance (dos tercios de las etiquetas del profesor son `background`), manteniendo la pérdida sin ponderar para no contar el balanceo dos veces.

La innovación técnica principal es el pipeline de destilación en tres niveles. Primero, 985 citas etiquetadas a mano sirven de verdad de referencia. Un profesor Gemma 4 26B las etiqueta con un prompt que se optimiza automáticamente en cinco generaciones (un juez identifica los errores y un redactor reescribe el prompt), alcanzando 0,993 de accuracy en la generación 4. Después, el profesor etiqueta 10.000 citas resueltas de GraphIV (9.971 válidas tras 29 fallos de parseo) y esas etiquetas entrenan al DistilBERT estudiante. El prompt del profesor ordena las intenciones de forma fija, de modo que una oración que a la vez critica y usa un trabajo se etiqueta como `critiques`. El split es 80/10/10 con semilla 0: 7.976 de entrenamiento, 997 de validación y 998 de test.

## Capacidades

- Clasificación de intención de cita en seis clases: `background`, `uses`, `compares`, `critiques`, `extends` y `motivates`.
- Procesamiento de pares (encabezado de sección, oración) con la cita objetivo marcada como `[CITE]`; las demás citas de la oración se dejan tal cual y un encabezado vacío se escribe como `(unknown)`.
- Devuelve una distribución softmax de seis probabilidades; la probabilidad máxima se expone como `intent_score` en el dataset GraphIV.
- Capacidad de distinguir matices: el prompt del profesor prioriza `critiques` sobre `uses` cuando una oración hace ambas cosas.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: solo inglés, limitado al dominio de artículos científicos de arXiv.
- Capacidad especial: destilación de un profesor Gemma 4 26B con optimización automática de prompt, pensada para etiquetado a escala masiva con bajo coste computacional.

## Casos de uso

- Etiquetado masivo de citas en arXiv: el modelo puede procesar los 77,3 millones de citas de GraphIV en una única RTX 3090, algo inviable con un LLM generativo. Es el caso de uso original y el más directo.
- Construcción de grafos de citas con semántica: al clasificar cada arista del grafo con su intención, se pueden construir subgrafos de "trabajos que critican a X" o "trabajos que extienden a X", útiles para análisis de evolución de campos científicos.
- Análisis de revisión de literatura automatizado: dado un artículo, el modelo permite agrupar sus citas por función (contexto, comparación, crítica) para generar resúmenes estructurados de cómo se posiciona frente a trabajos previos.
- Detección de citas críticas o de comparación en revisiones por pares asistidas: filtrar automáticamente las citas que un manuscrito critica o con las que compara resultados, para priorizar la revisión humana.
- Enriquecimiento de bases de datos bibliográficas: añadir una columna de intención de cita a bases como Semantic Scholar o OpenAlex para habilitar consultas del tipo "artículos que usan el método de X" frente a "artículos que lo critican".
- Investigación en scientometría: medir la proporción de citas críticas frente a citas de fondo en distintas disciplinas o épocas, con un coste de inferencia muy bajo comparado con usar un LLM por cita.
- Clasificación en pipelines de ingestión documental: integrar el modelo en un pipeline que procese PDFs de arXiv, extraiga encabezados y oraciones con citas, y asigne intenciones en tiempo casi real gracias a sus 66M de parámetros.

## Benchmarks y rendimiento

Evaluación contra el profesor, sobre 998 citas retenidas:

| Intención | n | Precisión | Recall | F1 |
|---|---|---|---|---|
| background | 669 | 0,940 | 0,918 | 0,929 |
| uses | 162 | 0,810 | 0,870 | 0,839 |
| compares | 57 | 0,793 | 0,807 | 0,800 |
| critiques | 54 | 0,679 | 0,667 | 0,673 |
| extends | 46 | 0,765 | 0,848 | 0,804 |
| motivates | 10 | 0,889 | 0,800 | 0,842 |
| Macro | 998 | | | 0,815 |
| Accuracy | | | | 0,886 |

Evaluación contra etiquetas humanas, sobre las 985 citas de la verdad de referencia (no vistas en entrenamiento):

| Intención | n | F1 estudiante | F1 profesor |
|---|---|---|---|
| background | 167 | 0,965 | 0,988 |
| uses | datos truncados en la model card | no disponible | no disponible |

El resto de filas de la comparación estudiante-profesor contra humanos no está disponible en la información proporcionada. Sí se documenta la evolución del prompt del profesor: accuracy sobre la verdad de referencia de 0,817 (generación 0), 0,929 (1), 0,968 (2), 0,988 (3), 0,993 (4) y 0,955 (5), con 0, 0, 0, 0, 2 y 31 respuestas no parseadas respectivamente.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (66,9M de parámetros, unos 268 MB de pesos) y aproximadamente 0,5 GB con overhead de activaciones para batch pequeño; el repo completo ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU consumer moderna sirve; el autor entrenó y etiquetó el dataset completo en una RTX 3090. Una RTX 4090, RTX 3060 o incluso una GPU integrada con suficiente memoria pueden ejecutar inferencia.
- Cabe holgadamente en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles (tag `endpoints_compatible`), y potencialmente ONNX o llama.cpp tras conversión (no documentado).
- Latencia y throughput estimados: no disponibles de forma explícita; por el tamaño del modelo y el contexto de 256 tokens, se espera un throughput de miles de secuencias por segundo en una RTX 3090, aunque el dato no está publicado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GraphIV's Citation Labeler (este) | 66,9M | 256 tokens | Intención de cita (6 clases) | Apache 2.0 | Hugging Face |
| DistilBERT-base-uncased | 66M | 512 tokens | Clasificación general (base) | Apache 2.0 | Hugging Face |
| SciBERT | 110M | 512 tokens | Clasificación científica | Apache 2.0 | Hugging Face |
| Modelos de intención de cita tipo ACL-ARC (clasificadores) | no disponible | no disponible | Intención de cita (6 clases, dominio limitado) | variable | variable |

No se dispone de datos de benchmarks comparativos directos con estos modelos en la información proporcionada. La comparativa se limita a parámetros, contexto, licencia y disponibilidad; el rendimiento relativo frente a SciBERT o clasificadores de intención de cita previos no está documentado.

## Limitaciones y advertencias

- Sesgo de dominio: el modelo está entrenado exclusivamente con citas entre artículos de arXiv en inglés; su rendimiento fuera de ese corpus (otras disciplinas, otros idiomas, documentación técnica) no está validado.
- Desbalance de clases: dos tercios de las etiquetas del profesor son `background`, lo que se refleja en el F1 más bajo para `critiques` (0,673) y un número muy reducido de ejemplos de `motivates` (10 en test), lo que hace que las métricas de las clases raras sean poco fiables estadísticamente.
- Dependencia del profesor: las etiquetas de entrenamiento provienen de Gemma 4 26B, no de humanos; los errores sistemáticos del profesor se propagan al estudiante, aunque la evaluación contra humanos muestra un F1 de 0,965 en `background`.
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede asignar intenciones erróneas con alta confianza softmax; el `intent_score` no debe interpretarse como calibración perfecta.
- Limitación de contexto: 256 tokens; aunque la cita más larga observada fue de 205 tokens, oraciones o encabezados más largos se truncan y pueden perder información.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base DistilBERT también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveat para producción: el modelo requiere que la cita objetivo se marque explícitamente como `[CITE]` y que el encabezado de sección se proporcione como primera secuencia del par; un uso incorrecto del formato degrada las predicciones.
- Idioma: solo inglés; no soporta castellano ni otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/kkuroma/GraphIV-citation-intent
- Dataset GraphIV: https://huggingface.co/datasets/kkuroma/GraphIV
- Modelo base DistilBERT: https://huggingface.co/distilbert/distilbert-base-uncased
- Código del pipeline de etiquetado: https://git.kuroma.dev/kkuroma/graphiv/src/branch/main/scripts/citation_labeler
- Prompt del profesor (teacher_prompt.txt): incluido en el repositorio del modelo
- Paper, blog o demo adicionales: no disponible en la información proporcionada

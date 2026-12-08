# Daecore/gliclass-std-base-v3-5facet-qint8-v2

## Resumen

GLiClass Knowledge Classifier v2 es un modelo de clasificación de texto multietiqueta desarrollado por Daecore, obtenido mediante fine-tuning del checkpoint `knowledgator/gliclass-base-v3.0` (basado en DeBERTa-v3). Su tarea es etiquetar pasajes en inglés según cinco facetas de conocimiento: trampa, decisión, restricción, mecanismo y procedimiento. Para cada pasaje devuelve cinco puntuaciones calibradas independientes en una sola pasada, permitiendo que un mismo fragmento reciba varias etiquetas simultáneamente.

El modelo se distribuye como grafo ONNX cuantizado a int8 (452,8 MB), pensado para inferencia local en CPU, CUDA y, mediante el plugin WebGPU de ONNX Runtime, en Vulkan. La longitud de entrada está limitada a 768 tokens, incluidos los prompts de etiqueta que se anteponen al pasaje. La licencia es Apache-2.0 y el autor lo marca explícitamente como experimental, con la advertencia de que una versión posterior podría reemplazarlo.

Su relevancia práctica está en la organización de notas, documentación y resultados de búsqueda: permite saber qué tipo de material contiene un fragmento (si advierte de un error, registra una decisión, impone una regla, explica un funcionamiento o describe pasos) sin recurrir a un modelo generativo. Sobre un panel de 1.300 pasajes generados, el fine-tune alcanza una precisión media macro de 0,9676 frente a 0,7709 del modelo base sin ajustar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3 base), clasificación multietiqueta GLiClass, exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 768 tokens (incluyendo los prompts de etiqueta) |
| Tipos de cuantizacion | int8 (grafo ONNX cuantizado) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`model.onnx`), tokenizer en `tokenizer.json`, metadatos en `classifier-metadata.json` |

## Arquitectura y entrenamiento

El modelo parte de `knowledgator/gliclass-base-v3.0`, un encoder DeBERTa-v3 adaptado al paradigma GLiClass para clasificación multietiqueta zero-shot. En este paradigma, las definiciones de las etiquetas se concatenan como prompts delante del texto de entrada, y el modelo puntúa cada etiqueta en una única pasada. El fine-tune de Daecore especializa ese comportamiento en cinco facetas concretas y añade una capa de calibración por temperatura más dos tablas de umbrales (`contract`, orientada a precisión, y `recall_leaning`, orientada a cobertura).

El entrenamiento se realizó sobre pasajes en inglés etiquetados y se evaluó con 1.300 pasajes generados procedentes de tres familias documentales excluidas del conjunto de entrenamiento. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO (poco habituales en modelos de clasificación). La revisión publicada añade compatibilidad con Vulkan en el grafo ONNX sin modificar pesos, prompts, calibración ni umbrales.

## Capacidades

- Clasificación multietiqueta de pasajes en inglés en cinco facetas: `trap`, `decision`, `constraint`, `mechanism` y `procedure`.
- Puntuaciones calibradas independientes por faceta (no suman uno), con dos tablas de umbrales para convertir scores en etiquetas.
- Distinción entre mencionar y ejecutar una acción: las menciones únicamente se etiquetan como negativas para la faceta correspondiente.
- Etiquetado solapado: un mismo pasaje puede recibir varias facetas a la vez.
- Inferencia local mediante ONNX Runtime 1.24.4 en CPU y CUDA, y en Vulkan a través del plugin WebGPU.
- No soporta tool calling, agentes, generación de texto, visión ni audio: es exclusivamente un clasificador.

## Casos de uso

- Organización de notas y documentación interna: el modelo etiqueta cada fragmento según su función (regla, decisión, advertencia, explicación o pasos), lo que permite agrupar y filtrar un corpus de notas técnicas sin intervención manual.
- Triaje de resultados de búsqueda: dado un conjunto de pasajes recuperados, las cinco puntuaciones indican qué tipo de material ha devuelto el buscador, ayudando a decidir qué revisar primero.
- Construcción de bases de conocimiento: al marcar qué pasajes contienen restricciones o decisiones, se pueden extraer automáticamente secciones normativas de manuales y políticas.
- Detección de advertencias en documentación de ingeniería: la faceta `trap` identifica pasajes que avisan de errores o modos de fallo concretos, útil para generar listas de comprobación.
- Enriquecimiento de pipelines de documentación: integrado como paso previo en un sistema de gestión documental, añade metadatos de faceta a cada sección antes de indexarla.
- Análisis de manuales de procedimientos: la faceta `procedure` permite localizar instrucciones secuenciadas y separarlas de explicaciones de mecanismos o de reglas restrictivas.
- Despliegue en entornos sin GPU: al ejecutarse en CPU con ONNX Runtime y ocupar unos 452,8 MB, puede incorporarse a herramientas de escritorio o servicios ligeros.

## Benchmarks y rendimiento

Evaluación sobre 1.300 pasajes generados de tres familias documentales excluidas del entrenamiento (media macro sobre las cinco facetas):

| Métrica | GLiClass upstream | Baseline TF-IDF + regresión logística | Fine-tune |
|---|---:|---:|---:|
| Average precision | 0,7709 | 0,9384 | 0,9676 |
| Precisión con recall del 90 % | 66,11 % | 83,35 % | 90,21 % |
| Precisión con recall del 95 % | 64,51 % | 78,62 % | 86,02 % |

Desglose por faceta (average precision):

| Faceta | Pasajes resueltos | Prevalencia positiva | Upstream AP | Fine-tune AP |
|---|---:|---:|---:|---:|
| Trap | 1.300 | 71,77 % | 0,9028 | 0,9864 |
| Decision | 1.299 | 46,04 % | 0,5219 | 0,9135 |
| Constraint | 1.300 | 91,31 % | 0,9544 | 0,9986 |
| Mechanism | 1.297 | 68,77 % | no disponible en el extracto | no disponible en el extracto |
| Procedure | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto | no disponible en el extracto |

No se han publicado resultados en benchmarks estándar (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- Tamaño del paquete: aproximadamente 461,5 MB sin bibliotecas de runtime; el grafo ONNX ocupa 452,8 MB.
- VRAM estimada para inferencia: no disponible con cifras exactas; por el tamaño del grafo int8, el modelo es apto para GPU de gama baja y para ejecución íntegra en CPU.
- GPU recomendadas: no se especifican modelos concretos; el autor documenta ejecución en CPU, CUDA y Vulkan vía WebGPU.
- Cabe en GPU de consumo: sí, por tamaño; no se detallan modelos concretos.
- Opciones de despliegue: ONNX Runtime 1.24.4 (CPUExecutionProvider, CUDA y plugin WebGPU para Vulkan), con `tokenizers` y `numpy`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad | Rendimiento en la tarea |
|---|---|---|---|---|---|
| Daecore/gliclass-std-base-v3-5facet-qint8-v2 | Clasificador multietiqueta ONNX int8 | 768 tokens | Apache-2.0 | Hugging Face | AP macro 0,9676 |
| knowledgator/gliclass-base-v3.0 | Clasificador GLiClass zero-shot | no disponible | no disponible en la información | Hugging Face | AP macro 0,7709 (zero-shot) |
| Baseline TF-IDF + regresión logística | Modelo lineal sobre características de palabras | no aplica | no aplica | Entrenado ad hoc | AP macro 0,9384 |

No se dispone de datos de otros clasificadores comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo marcado como experimental por el autor: es un fine-tune temprano de experimentos en curso y probablemente será sustituido por una versión posterior.
- Los resultados proceden de datos de evaluación generados, no de un corpus real; no demuestran una mejora general sobre el modelo upstream.
- Solo admite inglés; no hay soporte multilingüe declarado.
- Ventana de 768 tokens que incluye los prompts de etiqueta, lo que reduce el texto útil por pasaje.
- Las puntuaciones describen el contenido del pasaje, no su relevancia, veracidad ni autoridad; no deben usarse como filtro duro de recuperación.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en el etiquetado, especialmente en la faceta `decision`, con menor AP que el resto.
- No se detallan sesgos conocidos ni la composición del dataset de entrenamiento, lo que dificulta evaluar su comportamiento en dominios distintos a los de entrenamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de licencia y verificar las condiciones del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Daecore/gliclass-std-base-v3-5facet-qint8-v2
- Modelo base: https://huggingface.co/knowledgator/gliclass-base-v3.0
- Repositorio GLiClass de Knowledgator: https://github.com/knowledgator/GLiClass
- ONNX Runtime: https://onnxruntime.ai/

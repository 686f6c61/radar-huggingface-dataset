# emiliebrg01/stackoverflow-tagger

## Resumen

Stack Overflow tag predictor es un modelo de clasificación multi-etiqueta desarrollado por emiliebrg01 que predice las etiquetas (tags) de una pregunta de Stack Overflow a partir de su título. El sistema cubre un vocabulario cerrado de 86 etiquetas y se distribuye como un ensemble que combina dos aproximaciones: un clasificador clásico basado en TF-IDF con regresión logística y un modelo `bert-base-uncased` ajustado (fine-tuned) para la misma tarea.

El modelo no es un modelo generativo ni un LLM en sentido estricto: es un pipeline de clasificación supervisada orientado a una tarea concreta de etiquetado automático de contenido técnico. Su relevancia radica en que resuelve un problema práctico de moderación y organización de comunidades de preguntas y respuestas: asignar automáticamente etiquetas coherentes a preguntas entrantes para facilitar el enrutamiento, la búsqueda y la revisión humana.

El repositorio ocupa 0,5 GB e incluye artefactos en formato `joblib` (previsiblemente el vectorizador TF-IDF y el modelo de regresión logística) y `safetensors` (los pesos del modelo BERT ajustado). La información publicada no detalla la composición exacta del ensemble ni los hiperparámetros de combinación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de TF-IDF + regresion logistica y `bert-base-uncased` fine-tuned |
| Parametros totales | no disponible (el componente BERT base tiene ~110 M; el total del ensemble no se especifica) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por la entrada: titulos de pregunta; `bert-base-uncased` admite hasta 512 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (los titulos de Stack Overflow son predominantemente en ingles) |
| Licencia | no disponible |
| Formato de pesos | `safetensors` (BERT) y `joblib` (componentes clasicos) |

## Arquitectura y entrenamiento

El sistema es un ensemble de dos clasificadores multi-etiqueta sobre un vocabulario cerrado de 86 etiquetas. El primer componente es un pipeline clasico de procesamiento de lenguaje natural: vectorizacion TF-IDF sobre el titulo de la pregunta seguida de regresion logistica con salida multi-etiqueta. El segundo componente es un `bert-base-uncased` ajustado para la misma tarea de clasificacion multi-etiqueta. La prediccion final combina las salidas de ambos componentes, aunque la model card no especifica el mecanismo exacto de combinacion (promedio de probabilidades, voto, umbrales por etiqueta, etc.).

No se publican detalles sobre el volumen de datos de entrenamiento, la composicion del dataset, el numero de tokens procesados ni si se aplicaron tecnicas de aumento de datos o balanceo de clases. Tampoco se indica si hubo ajuste fino adicional con RLHF o DPO, algo por otra parte poco habitual en una tarea de clasificacion supervisada. El codigo fuente se referencia al commit `89d89e8` del repositorio de GitHub del autor.

## Capacidades

- Clasificacion multi-etiqueta de titulos de preguntas de Stack Overflow sobre un vocabulario cerrado de 86 etiquetas.
- Prediccion simultanea de varias etiquetas por pregunta (multi-label), no una sola clase.
- Componente neuronal (`bert-base-uncased`) que aporta representaciones contextuales del titulo.
- Componente clasico (TF-IDF + regresion logistica) que aporta senal lexica y sirve como complemento robusto.
- No soporta generacion de texto, razonamiento, codigo, matematicas ni vision.
- No soporta tool calling ni function calling.
- No esta disenado para agentes ni razonamiento multi-paso.
- Capacidades multilingues: no documentadas; el entrenamiento y el dominio de uso son en ingles.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Etiquetado automatico de preguntas entrantes: al publicar una pregunta en una plataforma tipo Stack Overflow, el modelo predice las etiquetas a partir del titulo y las sugiere al autor, reduciendo el esfuerzo manual de clasificacion.
- Enrutamiento a moderadores expertos: las etiquetas predichas permiten dirigir la pregunta al revisor o comunidad especializada correspondiente (por ejemplo, etiquetas de bases de datos frente a etiquetas de frontend).
- Mejora de la busqueda interna: las etiquetas asignadas automaticamente alimentan indices de busqueda y sistemas de recomendacion de preguntas relacionadas.
- Deteccion de preguntas mal etiquetadas: comparar las etiquetas predichas con las asignadas por el usuario permite senalar discrepancias y priorizar revisiones.
- Analisis de tendencias tecnologicas: agregar las etiquetas predichas sobre grandes volumenes de titulos permite medir la evolucion de topics en el tiempo.
- Filtrado y triaje previo: descartar o marcar preguntas fuera de alcance segun las etiquetas predichas antes de que lleguen a la cola de moderacion.
- Prototipado rapido en pipelines de NLP: al ser un ensemble ligero con artefactos `joblib` y `safetensors`, se puede integrar en servicios de inferencia sencillos sin infraestructura de GPU dedicada.

## Benchmarks y rendimiento

Los unicos resultados publicados en la model card son:

| Metrica | Valor |
|---|---|
| Test micro F1 | 0,5833 |
| Test macro F1 | 0,5205 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ni comparaciones con lineas base en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: el componente BERT base (~110 M de parametros) en precision completa requiere aproximadamente 0,5-1 GB de VRAM; el ensemble completo con TF-IDF y regresion logistica es muy ligero en memoria.
- GPU recomendadas: no requiere GPU dedicada; una GPU consumer de gama baja (por ejemplo, GTX 1650, RTX 3050) es suficiente para el componente neuronal. En CPU la inferencia es viable para volumenes moderados.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer actual e incluso en CPU.
- Opciones de despliegue: el componente BERT puede servirse con Hugging Face Transformers, TGI o vLLM (si bien vLLM esta orientado a modelos generativos y puede ser sobredimensionado); los componentes `joblib` se cargan directamente con scikit-learn en un servicio Python. No se documenta integracion con llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion publicada.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia cualitativa, la tarea de clasificacion multi-etiqueta de titulos tecnicos podria abordarse con un `bert-base-uncased` fine-tuned puro o con clasificadores lineales sobre TF-IDF; sin embargo, no se han publicado metricas de esas alternativas en el contexto de este modelo, por lo que no se ofrece tabla comparativa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| stackoverflow-tagger (este modelo) | no disponible (BERT base ~110 M + componentes clasicos) | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Vocabulario cerrado de 86 etiquetas: cualquier pregunta cuya etiqueta correcta quede fuera de ese conjunto no podra clasificarse adecuadamente.
- Solo utiliza el titulo como entrada; la ausencia del cuerpo de la pregunta limita la senal disponible y puede degradar la precision en titulos ambiguos o muy cortos.
- Rendimiento moderado: micro F1 de 0,5833 y macro F1 de 0,5205 indican un margen de error considerable, especialmente en etiquetas poco frecuentes (macro F1 mas bajo que micro F1 sugiere desequilibrio de clases).
- Riesgo de alucinacion: no aplica en sentido generativo, pero si existe riesgo de predicciones incorrectas o etiquetas espurias que deben tratarse como sugerencias, no como verdad.
- Idioma: no se documenta soporte multilingue; el modelo esta orientado a titulos en ingles.
- Licencia no especificada: no se puede confirmar el uso comercial sin consultar al autor; se recomienda precaucion antes de integrarlo en produccion.
- Sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.
- Documentacion escasa: no se detallan hiperparametros, datos de entrenamiento ni el mecanismo exacto del ensemble, lo que dificulta la reproducibilidad.
- Fecha de creacion futura en los metadatos (2026-12-08): conviene verificar la integridad y procedencia del repositorio antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/emiliebrg01/stackoverflow-tagger
- Codigo fuente (commit `89d89e8`): https://github.com/emiliebrg01/stackoverflow-tag-prediction
- Paper, blog o demo: no disponible

# melisaberrayikci/chat-moderation-tr-models

## Resumen

`melisaberrayikci/chat-moderation-tr-models` es un paquete de modelos para moderación de lenguaje ofensivo en turco, publicado por la usuaria de Hugging Face melisaberrayikci como trabajo de la asignatura SWE015. No se trata de un modelo generativo, sino de una colección de clasificadores y artefactos de distinta naturaleza (BERTurk ajustado, una red feedforward sobre word2vec, una regresión logística sobre TF-IDF y un léxico de reglas) entrenados sobre el corpus OffensEval-TR 2020, orientados a detectar contenido ofensivo en conversaciones en turco.

El interés práctico del repositorio está en que ofrece varias alternativas de complejidad y coste computacional para la misma tarea: desde una regresión logística ligera hasta un transformer BERTurk exportado a ONNX con cuantización dinámica INT8, lo que permite desplegar el modelo en entornos con recursos limitados. El tamaño total del repositorio es de 1,0 GB, coherente con incluir pesos en PyTorch, ONNX en FP32 e INT8 y los modelos auxiliares.

Se trata de un artefacto académico con escasa tracción (0 descargas y 0 likes en el momento de la consulta) y documentación mínima, por lo que debe evaluarse con cautela antes de usarlo en producción. La licencia es CC-BY-2.0 y el único idioma declarado es el turco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Varios modelos: BERTurk (transformer encoder) ajustado, red feedforward sobre word2vec, regresión logística sobre TF-IDF y baseline léxico |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 dinámica (ONNX), FP32 (ONNX y PyTorch) |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-2.0 |
| Formato de pesos | safetensors / PyTorch (BERTurk), ONNX (FP32 e INT8), joblib (TF-IDF + regresión logística), JSON (léxico) |

## Arquitectura y entrenamiento

El repositorio agrupa cuatro aproximaciones distintas al mismo problema de clasificación de lenguaje ofensivo. La principal es un ajuste fino de BERTurk, el modelo BERT preentrenado para turco, exportado a ONNX tanto en FP32 como con cuantización dinámica INT8; este último es el que emplea la aplicación de referencia. En paralelo se incluye una red feedforward entrenada sobre representaciones word2vec, una regresión logística sobre características TF-IDF serializada con joblib, y un léxico en JSON que sirve como baseline basado en reglas.

El entrenamiento se realizó sobre el corpus OffensEval-TR 2020 (identificador `coltekin/offenseval2020_tr`), una tarea de detección de lenguaje ofensivo en turco. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset, la configuración de hiperparámetros ni si se aplicaron técnicas de ajuste adicionales como RLHF o DPO. Tampoco se especifica el esquema de etiquetas final (por ejemplo, binario ofensivo/no ofensivo o las subcategorías de OffensEval). No se documenta ninguna innovación técnica más allá de la cuantización INT8 para despliegue.

## Capacidades

- Clasificación de texto en turco para detectar lenguaje ofensivo, presumiblemente a nivel de mensaje o turno de conversación.
- Cuatro implementaciones alternativas con distintos compromisos de coste y precisión: transformer, red feedforward, regresión logística y reglas léxicas.
- Inferencia optimizada mediante ONNX, con variante INT8 para reducir requisitos de memoria y latencia.
- Uso previsto en moderación de chats, según el nombre del repositorio y la etiqueta `moderation`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling, function calling ni comportamiento agéntico.
- No se documenta modo de razonamiento explícito ni etiquetas think.
- Capacidad multilingüe: no disponible; solo se declara turco.

## Casos de uso

- Moderación de chats en turco en tiempo real: el modelo BERTurk INT8 en ONNX puede integrarse en un servicio de inferencia para clasificar cada mensaje entrante y activar políticas de moderación, con un coste de memoria reducido gracias a la cuantización.
- Filtrado previo en foros y comunidades: la regresión logística sobre TF-IDF o el baseline léxico permiten un primer cribado de bajo coste antes de pasar los casos dudosos al transformer.
- Investigación en procesamiento de lenguaje turco: el repositorio sirve como referencia reproducible de varias familias de clasificadores sobre OffensEval-TR 2020 para comparar enfoques clásicos y neuronales.
- Evaluación de pipelines de moderación: al incluir cuatro aproximaciones, permite comparar en un mismo conjunto de datos el equilibrio entre precisión y coste de cada una antes de elegir una para producción.
- Despliegue en entornos con recursos limitados: la variante INT8 en ONNX y los modelos lineales pueden ejecutarse en CPU sin GPU dedicada, lo que facilita su uso en servicios pequeños o en el borde.
- Docencia y prototipado: el paquete está pensado como entrega académica, por lo que resulta útil como ejemplo de exportación a ONNX, cuantización y comparación de baselines en una tarea de clasificación real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. BERTurk es un transformer de tamaño base (del orden de cientos de millones de parámetros), por lo que la variante FP32 requeriría del orden de 1-2 GB de memoria y la INT8 aproximadamente la mitad, aunque estas cifras son estimaciones generales y no datos publicados por el autor.
- GPU recomendadas: no disponible. Por el tamaño del modelo, cualquier GPU consumer moderna sería suficiente para el transformer; las variantes lineales y léxicas funcionan en CPU.
- Cabe en GPU consumer: previsiblemente sí para todas las variantes, dado el tamaño del repositorio y la presencia de una exportación INT8 orientada a despliegue ligero.
- Opciones de despliegue: ONNX Runtime para las variantes `.onnx`; PyTorch para el directorio `berturk/`; joblib para `tfidf_lr.joblib`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un clasificador de este tipo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| melisaberrayikci/chat-moderation-tr-models | Clasificador de ofensivo (BERTurk + baselines) | Turco | no disponible | CC-BY-2.0 | Hugging Face, 0 descargas |
| BERTurk (dbmdz/bert-base-turkish-cased) | Modelo base preentrenado | Turco | 512 tokens (estándar BERT) | MIT | Ampliamente disponible |
| Otros ajustes sobre OffensEval-TR 2020 | Clasificadores de ofensivo | Turco | no disponible | variable | variable |

No se dispone de datos de rendimiento del modelo evaluado que permitan una comparación cuantitativa con alternativas. La comparación con BERTurk base es únicamente arquitectónica: este repositorio parte de dicho modelo y lo ajusta para clasificación, mientras que el modelo base no está especializado en moderación. Para una comparación rigurosa sería necesario evaluar ambos sobre el mismo conjunto de test de OffensEval-TR 2020, dato que no se ha publicado.

## Limitaciones y advertencias

- Documentación mínima: la model card no detalla hiperparámetros, esquema de etiquetas, métricas ni procedimiento de evaluación, lo que dificulta validar su calidad.
- Sin tracción ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.
- Origen académico: se presenta como trabajo de una asignatura (SWE015), sin indicios de mantenimiento posterior.
- Riesgo de sesgos: al entrenarse sobre un corpus específico de OffensEval-TR 2020, puede heredar los sesgos de anotación y de dominio de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente en contextos ambiguos o ironía.
- Cobertura lingüística limitada: solo turco; no debe usarse con otros idiomas sin reevaluación.
- Restricciones de licencia: CC-BY-2.0 permite uso comercial con atribución, pero conviene verificar las condiciones del dataset de origen (OffensEval-TR 2020) antes de un despliegue comercial.
- Caveat para producción: al no publicarse métricas ni umbrales recomendados, es imprescindible evaluar el modelo sobre datos propios antes de integrarlo en un sistema de moderación real.

## Enlaces

- Hugging Face: https://huggingface.co/melisaberrayikci/chat-moderation-tr-models
- Dataset de entrenamiento: https://huggingface.co/datasets/coltekin/offenseval2020_tr
- Repositorio de código: la model card indica que se encuentra en el repositorio de GitHub enlazado en el README, pero no se proporciona la URL en la información disponible.
- Modelo base BERTurk: https://huggingface.co/dbmdz/bert-base-turkish-cased

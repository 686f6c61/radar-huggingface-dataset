# antoniodoa9/distilbeto-es-clinical-ner-alk

## Resumen

DistilBETO (Lightweight) for Spanish Clinical ALK Biomarker NER es un modelo encoder compacto basado en `dccuchile/distilbert-base-spanish-uncased` (66,7 millones de parámetros) afinado para reconocimiento de entidades nombradas (NER) dependiente de contexto sobre la expresión del biomarcador ALK (`ALK-POS` frente a `ALK-NEG`) en informes clínicos de cáncer de pulmón en español. Lo desarrolla el usuario de Hugging Face `antoniodoa9` como versión ligera de su modelo hermano `antoniodoa9/mbert-es-clinical-ner-alk`, con aproximadamente 2,6 veces menos parámetros y una inferencia más rápida en CPU y GPU.

El problema que resuelve es la extracción fiable de la positividad o negatividad de ALK en texto oncológico en español, una tarea sensible al contexto porque una misma nota puede contener menciones mixtas (por ejemplo, una determinación inicial positiva seguida de una prueba adicional negativa). El modelo se distribuye con pesos safetensors y una versión ONNX cuantizada en `q8` para inferencia en navegador mediante Transformers.js, lo que facilita su integración en demos y prototipos ligeros. Su relevancia actual radica en que cubre un nicho clínico muy específico con un coste computacional bajo y licencia CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DistilBERT (encoder transformer destilado), modelo base `dccuchile/distilbert-base-spanish-uncased` |
| Parametros totales | 66.735.365 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (longitud máxima de secuencia en entrenamiento) |
| Tipos de cuantizacion | ONNX `q8` (`onnx/model_quantized.onnx`); safetensors en precisión completa |
| Idiomas soportados | Español (`es`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | safetensors y ONNX (cuantizado `q8`) |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DistilBERT en español sin distinción de mayúsculas, con 66.735.365 parámetros, afinado para clasificación de tokens (`token-classification`) con etiquetas `ALK-POS` y `ALK-NEG`. El entrenamiento se realizó durante 30 épocas con tasa de aprendizaje `3e-5`, tamaño de lote 8, calentamiento lineal del 10 %, decaimiento de pesos `0.01` y longitud máxima de secuencia de 512 tokens, evaluando cinco semillas (1 a 5).

El corpus de entrenamiento consta de 65 informes clínicos de cáncer de pulmón en español, desidentificados y con 138 menciones anotadas; el conjunto de test reservado tiene 19 informes y 38 menciones (21 `ALK-POS` y 17 `ALK-NEG`). Antes del entrenamiento se eliminaron identificadores directos residuales y fechas exactas de la copia de entrenamiento. Un detalle técnico relevante es que los subwords de continuación (como `##k` en `ALK`) se enmascararon con `-100` durante el entrenamiento, por lo que en inferencia conviene usar `aggregation_strategy="first"` en lugar de `"simple"` para no truncar la entidad a `AL`.

## Capacidades

- Reconocimiento de entidades nombradas clínicas en español, específicamente la expresión del biomarcador ALK con etiquetas `ALK-POS` y `ALK-NEG`.
- Clasificación dependiente de contexto: distingue menciones mixtas dentro de un mismo informe (por ejemplo, una determinación positiva seguida de una prueba adicional negativa).
- Procesamiento de informes clínicos oncológicos de cáncer de pulmón no microcítico (NSCLC) en español.
- Inferencia ligera en CPU y GPU gracias a su tamaño reducido (66,7 M de parámetros).
- Inferencia en navegador del lado del cliente mediante Transformers.js con los pesos ONNX cuantizados `q8`.
- Integración con la librería `transformers` mediante el pipeline `token-classification`.
- No dispone de soporte declarado de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Extracción estructurada de biomarcadores en informes de anatomía patológica: el modelo identifica menciones de ALK positivo o negativo en notas oncológicas en español, lo que permite poblar bases de datos clínicas de investigación con variables de biomarcadores sin revisión manual completa.
- Cribado de cohortes para investigación traslacional: al procesar grandes volúmenes de informes con un encoder de 66,7 M de parámetros, se pueden filtrar casos `ALK-POS` para estudios retrospectivos con coste computacional bajo.
- Preprocesamiento en pipelines de NLP clínico: el modelo actúa como etapa de NER especializada antes de tareas posteriores como extracción de relaciones o resumen de informes, aprovechando su contexto de 512 tokens.
- Validación de calidad de datos en registros hospitalarios: permite detectar discrepancias entre la determinación inicial y pruebas adicionales dentro de un mismo informe, gracias a su capacidad para manejar menciones mixtas.
- Demostraciones interactivas en navegador: mediante Transformers.js y los pesos ONNX `q8`, se puede desplegar una demo cliente sin servidor para formación o evaluación por parte de personal investigador.
- Prototipado rápido en entornos con recursos limitados: al caber en CPU y en GPU de consumo, es adecuado para pruebas de concepto en equipos de investigación sin infraestructura de GPU dedicada.
- Anonimización asistida de informes: como paso auxiliar en pipelines de desidentificación, el modelo ayuda a localizar menciones clínicas relevantes antes de aplicar reglas de redacción.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el conjunto de test reservado de informes clínicos españoles de NSCLC (evaluación estricta SemEval-2013 de span y etiqueta):

| Configuracion | Precision | Recall | Strict F1 | Recall ALK-POS |
|---|---:|---:|---:|---:|
| Checkpoint publicado (`seed_1`) | 0.7297 | 0.7105 | 0.7200 | 13/21 (0.6190) |
| Media de 5 semillas +/- SD | no disponible | no disponible | 0.6919 +/- 0.0240 | no disponible |
| Votacion mayoritaria 5 semillas (3/5) | 0.7222 | 0.6842 | 0.7027 | 12/21 (0.5714) |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,3 GB en precisión completa (tamaño del repositorio) y menos de 0,1 GB con los pesos ONNX `q8`; el modelo cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con al menos 1 GB de VRAM es suficiente (por ejemplo, GTX 1050, RTX 3050, RTX 4090, A100 o H100, aunque estas últimas son sobredimensionadas para este modelo).
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual y también en CPU.
- Opciones de despliegue: `transformers` (pipeline `token-classification`), Transformers.js con ONNX `q8` en navegador; no se documentan configuraciones específicas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la información proporcionada; el autor indica únicamente que la inferencia es más rápida en CPU y GPU que la del modelo hermano `mbert-es-clinical-ner-alk`, con aproximadamente 2,6 veces menos parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Strict F1 (test ALK) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `antoniodoa9/distilbeto-es-clinical-ner-alk` (este modelo) | 66,7 M | 512 tokens | 0.7200 (mejor checkpoint); 0.6919 media 5 semillas | CC-BY-4.0 | Hugging Face, ONNX `q8` |
| `antoniodoa9/mbert-es-clinical-ner-alk` | no disponible (aproximadamente 2,6 veces más que el DistilBETO, según el autor) | no disponible | no disponible | no disponible | Hugging Face |
| `dccuchile/distilbert-base-spanish-uncased` (modelo base) | 66.735.365 | 512 tokens | no aplica (no afinado para NER de ALK) | no disponible en la información proporcionada | Hugging Face |

## Limitaciones y advertencias

- Uso exclusivamente de investigación y educativo: el modelo no es un dispositivo médico y no debe emplearse para toma de decisiones clínicas ni atención al paciente.
- Corpus de entrenamiento muy pequeño (65 informes de entrenamiento y 19 de test); la generalización a otras instituciones o especialidades clínicas no está probada.
- Riesgo de alucinación y de falsos negativos: el recall de `ALK-POS` en el checkpoint publicado es de 13/21 (0,6190), lo que implica que aproximadamente un 38 % de las menciones positivas del test no se detectan.
- Sensibilidad al contexto: el modelo está diseñado para distinguir menciones mixtas, pero el F1 estricto de 0,72 deja margen de error considerable en producción.
- Limitación de idioma: solo español; no se ha evaluado en otros idiomas ni en variantes dialectales.
- Limitación de contexto: secuencias de 512 tokens, insuficiente para informes clínicos muy extensos sin fragmentación previa.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial con atribución, pero el autor restringe explícitamente el uso a investigación y educación; además, hereda los términos y la advertencia sobre datos de preentrenamiento de `dccuchile/distilbert-base-spanish-uncased`.
- Los informes clínicos subyacentes no se redistribuyen en el repositorio, lo que impide reproducir el entrenamiento.
- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`).
- Caveat técnico de producción: usar `aggregation_strategy="first"` en el pipeline; con `"simple"` se truncan entidades como `ALK` a `AL` debido al enmascaramiento de subwords de continuación durante el entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/antoniodoa9/distilbeto-es-clinical-ner-alk
- Modelo hermano (mBERT): https://huggingface.co/antoniodoa9/mbert-es-clinical-ner-alk
- Demo en Space (Transformers.js): https://huggingface.co/spaces/antoniodoa9/es-clinical-ner-alk-demo
- Modelo base: https://huggingface.co/dccuchile/distilbert-base-spanish-uncased

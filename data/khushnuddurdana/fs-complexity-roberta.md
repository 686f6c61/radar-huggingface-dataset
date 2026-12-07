# khushnuddurdana/fs-complexity-roberta

## Resumen

fs-complexity-roberta es un modelo de clasificación de texto en inglés desarrollado por el usuario de Hugging Face khushnuddurdana. Se trata de un ajuste fino (fine-tuning) de roberta-base, un transformer encoder de 124,6 millones de parámetros, especializado en estimar la complejidad de resolución de incidencias en el contexto de informes financieros (SEC filings). El modelo clasifica cada fragmento de texto en tres niveles: 0 = solución rápida (quick fix), 1 = actualización de divulgación (disclosure update) y 2 = reformulación de estados financieros (restatement).

El modelo forma parte de una cadena de procesamiento más amplia orientada al análisis de remediación financiera, y se entrenó combinando dos fuentes: fragmentos de un dataset de fraude financiero y pseudo-fragmentos derivados de FiNER-139, un corpus de entidades financieras. La incorporación de datos de FiNER mejoró notablemente el rendimiento en la clase minoritaria Restatement, elevando el macro-F1 en filas de fraude de 0,849 a 0,971 en el conjunto de verificación.

Es relevante para equipos que necesiten automatizar la triaje de incidencias regulatorias o contables, aunque su naturaleza de clasificador basado en reglas de palabras clave limita su interpretación como juicio experto. El modelo tiene licencia MIT y está pensado exclusivamente para texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (RoBERTa base) |
| Parametros totales | 124.647.939 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (roberta-base soporta hasta 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de roberta-base, un transformer encoder de 12 capas y 124,6 millones de parámetros preentrenado por Facebook AI. Sobre esta base se realizó un ajuste fino supervisado para clasificación de secuencias en tres clases. El conjunto de entrenamiento combinó 3.539 fragmentos de empresas del dataset de fraude financiero (amitkedia/Financial-Fraud-Dataset) y 2.808 pseudo-fragmentos derivados de FiNER-139. Las frases de FiNER se unieron en fragmentos de aproximadamente 200 palabras, se limpiaron (minúsculas, sin puntuación, sin stopwords), se filtraron a un rango de 180-220 palabras y se enmascararon los números como `num`. La división se hizo por bloques (pseudo-empresa) en proporción 70/20/10 para evitar fuga de información entre conjuntos.

Las etiquetas se generaron mediante reglas de palabras clave sobre ambas fuentes (términos de reformulación y de divulgación), por lo que las etiquetas de FiNER no son independientes de dichas reglas. El entrenamiento se realizó durante 4 épocas con una tasa de aprendizaje de 2e-5 y pesos de clase de 0,82 / 0,91 / 1,79 para las clases 0, 1 y 2 respectivamente. No se menciona el uso de RLHF ni DPO, algo esperable en un clasificador encoder.

## Capacidades

- Clasificación de texto en tres clases de complejidad de resolución (quick fix, disclosure update, restatement).
- Análisis de fragmentos de informes financieros y texto regulatorio en inglés.
- Detección de términos asociados a reformulación de estados financieros y actualizaciones de divulgación.
- Procesamiento de texto limpio (minúsculas, sin puntuación, sin stopwords, números enmascarados) tal como se usó en entrenamiento.
- No soporta tool calling ni function calling (es un clasificador, no un modelo generativo).
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión, audio ni generación de texto libre.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Triaje de incidencias contables: clasificar automáticamente fragmentos de informes SEC para priorizar qué incidencias requieren reformulación de estados financieros frente a meras actualizaciones de divulgación, usando la salida de tres clases del modelo.
- Auditoría interna y compliance: filtrar grandes volúmenes de texto financiero para identificar posibles reformulaciones y dirigir la revisión humana hacia los casos de mayor complejidad.
- Enriquecimiento de pipelines de análisis documental: integrar el clasificador como etapa previa en una cadena de procesamiento (el modelo se diseñó como "Feature 4" dentro de una cadena mayor) para etiquetar la complejidad de resolución antes de otras tareas.
- Monitorización de divulgaciones regulatorias: procesar comunicados y presentaciones periódicas en inglés para detectar cambios de divulgación que puedan indicar riesgos contables.
- Investigación académica en finanzas computacionales: usar el modelo como baseline o componente en estudios sobre detección de fraude y reformulaciones, dado que su licencia MIT facilita la experimentación.
- Preprocesado para sistemas de alerta temprana: combinar la clasificación de complejidad con otros modelos de la cadena para generar alertas cuando un fragmento se clasifica como restatement con alta confianza.

## Benchmarks y rendimiento

| Conjunto | n | Accuracy | Macro-F1 | Recall Restatement |
|---|---|---|---|---|
| Evaluación, filas de fraude | 1.020 | no disponible | 0,962 | 0,91 |
| Evaluación, filas FiNER | 520 | no disponible | 0,947 | 0,93 |
| Verificación, filas de fraude | 480 | 0,979 | 0,971 | no disponible |
| Verificación, filas FiNER | 476 | 0,964 | 0,968 | no disponible |
| Verificación, modelo solo fraude (baseline) | 480 | 0,931 | 0,849 | no disponible |

En la cadena completa (122 fragmentos que pasaron el filtro F1), el modelo alcanzó una accuracy de 0,984 y un macro-F1 de 0,970. La inclusión de FiNER elevó el macro-F1 en filas de fraude de 0,849 a 0,971 y el recall de la clase Restatement en evaluación de 0,60 a 0,91.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (124,6 M de parámetros, aproximadamente 500 MB de pesos); en fp16 alrededor de 250 MB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4090 o incluso CPU son viables para inferencia.
- Cabe holgadamente en cualquier GPU consumer e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (PyTorch), ONNX Runtime, y potencialmente llama.cpp no aplica (es un encoder, no un modelo generativo); vLLM y TGI no están orientados a clasificadores de este tamaño, aunque TGI podría no ser adecuado. Se recomienda transformers o un servidor de inferencia ligero.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera alta throughput en GPU y latencia de milisegundos por fragmento.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fs-complexity-roberta | 124,6 M | no disponible | Clasificación de complejidad financiera (3 clases) | MIT | Hugging Face |
| roberta-base (base) | 124,6 M | 512 tokens | Modelo base preentrenado | MIT | Hugging Face |
| Modelos financieros tipo FinBERT | ~110 M | 512 tokens | Clasificación de sentimiento financiero | varía | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada para establecer una comparación cuantitativa directa.

## Limitaciones y advertencias

- El modelo aprende las reglas de palabras clave, no el juicio de un auditor; sus predicciones reflejan patrones léxicos, no evaluación experta.
- Las etiquetas de FiNER no son independientes de las reglas, lo que puede inflar el rendimiento aparente en esa fuente.
- Las dos fuentes de datos se pueden distinguir por contenido (un clasificador las separa con AUC de aproximadamente 0,99), por lo que los scores por fuente deben interpretarse con cautela.
- El modelo nunca se entrenó con texto limpio en el sentido natural (se entrenó con texto normalizado: minúsculas, sin puntuación, sin stopwords, números enmascarados), lo que puede degradar el rendimiento con texto sin preprocesar.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y negativos en la clasificación.
- Solo soporta inglés; no hay capacidades multilingües.
- Licencia MIT permite uso comercial, pero no hay garantías de idoneidad para producción regulatoria.
- El modelo es un componente de una cadena mayor y no debe usarse de forma aislada para decisiones críticas sin revisión humana.

## Enlaces

- Hugging Face: https://huggingface.co/khushnuddurdana/fs-complexity-roberta
- Modelo base: https://huggingface.co/FacebookAI/roberta-base
- Dataset de fraude financiero: https://huggingface.co/datasets/amitkedia/Financial-Fraud-Dataset
- Dataset FiNER-139: https://huggingface.co/datasets/nlpaueb/finer-139

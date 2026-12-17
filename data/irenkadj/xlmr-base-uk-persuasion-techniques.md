# irenkadj/xlmr-base-uk-persuasion-techniques

## Resumen

`xlmr-base-uk-persuasion-techniques` es un modelo de clasificación de texto multietiqueta desarrollado por el usuario irenkadj como proyecto de curso ("Detecting Persuasion in Ukrainian Parliamentary Texts", NLP 2026). Se construye sobre el encoder `xlm-roberta-base` (278 millones de parámetros) y está especializado en detectar 25 técnicas de persuasión de la taxonomía de SlavicNLP 2025 Subtask 2 en oraciones parlamentarias en ucraniano.

El modelo resuelve un problema de clasificación multietiqueta: para cada oración, devuelve una probabilidad independiente por técnica (una sigmoide por clase) y aplica umbrales por técnica ajustados en validación. No es un modelo generativo, sino un clasificador de encoder, por lo que su uso principal es el análisis de discurso político, la detección de propaganda y la investigación en lingüística computacional.

Su relevancia es limitada: el propio autor documenta métricas muy bajas (F1 micro de 0,117 en validación cruzada y 0,1146 en el conjunto de test en polaco), atribuidas a la escasez de datos (unos 600 ejemplos persuasivos repartidos entre 24 técnicas) y a que una de las técnicas no aparece en entrenamiento. Es un modelo experimental, no listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta (sigmoide por técnica) |
| Parametros totales | 278.062.873 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (el modelo base XLM-RoBERTa soporta hasta 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión estándar; cuantización no documentada) |
| Idiomas soportados | ucraniano (uk); entrenado y evaluado en ucraniano, con test adicional en polaco traducido |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `xlm-roberta-base`, un encoder transformer con 278 millones de parámetros. Sobre él se añade una cabeza de clasificación multietiqueta que predice 25 técnicas de persuasión de la taxonomía SlavicNLP 2025 Subtask 2. El entrenamiento utiliza pérdida BCE (binary cross-entropy) con `pos_weight` por técnica, limitado a un máximo de 10, durante 15 épocas, seleccionando la mejor época según la pérdida de validación.

Los datos de entrenamiento son 1427 oraciones parlamentarias en ucraniano, con 345 oraciones reservadas para validación (partición por documento) usadas para elegir época y ajustar umbrales. La inferencia aplica una sigmoide por técnica y predice una técnica cuando su probabilidad supera `config.label_thresholds[technique]`, umbral ajustado por técnica en validación (0,3 cuando había menos de 3 ejemplos en validación). Si no se supera ningún umbral, la oración se clasifica como sin persuasión. El autor indica que los datos de entrenamiento son privados y no se han publicado.

## Capacidades

- Clasificación multietiqueta de 25 técnicas de persuasión en oraciones en ucraniano.
- Salida de probabilidades independientes por técnica (sigmoide por clase), con umbrales configurables por técnica.
- Capacidad de devolver "sin persuasión" cuando ninguna técnica supera su umbral.
- No es un modelo generativo: no genera texto, no hace razonamiento libre ni tool calling.
- No soporta agentes, function calling ni razonamiento multi-paso.
- Capacidad multilingüe limitada al ucraniano; se evaluó en polaco traducido con resultados muy bajos (F1 micro 0,1146).
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de discurso parlamentario en ucraniano: el modelo etiqueta oraciones de actas y transcripciones con las técnicas de persuasión detectadas, permitiendo estudios cuantitativos sobre estrategias retóricas en el parlamento. Su utilidad es exploratoria dado el bajo F1.
- Investigación en detección de propaganda: como línea base (baseline) para comparar con modelos posteriores en tareas de SlavicNLP 2025 Subtask 2, gracias a que documenta métricas de validación cruzada y test en polaco.
- Filtrado previo en corpus políticos: usar las probabilidades por técnica para priorizar manualmente oraciones candidatas a revisión humana, aprovechando los umbrales ajustados por técnica.
- Evaluación de transferencia entre lenguas eslavas: el test en polaco traducido (460 oraciones) sirve para medir la degradación del modelo al cambiar de idioma dentro de la familia eslava.
- Docencia y proyectos académicos: ejemplo reproducible de pipeline de clasificación multietiqueta con XLM-RoBERTa, BCE ponderada y ajuste de umbrales por clase.
- Análisis de sesgo en medios y redes: aplicar el clasificador a textos ucranianos para señalar posibles técnicas persuasivas, siempre con revisión humana por la baja precisión.
- No es adecuado para moderación automática en producción ni para decisiones de alto impacto, dado el F1 inferior a 0,12.

## Benchmarks y rendimiento

| Evaluacion | Metrica | Resultado |
|---|---|---|
| Validación cruzada 5-fold (por documento), umbral 0,3 | F1 micro | 0,117 |
| Validación cruzada 5-fold (por documento), umbral 0,3 | F1 macro | 0,049 |
| Validación cruzada 5-fold, umbrales ajustados | F1 micro | 0,094 |
| Validación cruzada 5-fold, umbrales ajustados | F1 macro | 0,060 |
| Test en polaco traducido (460 oraciones, etiquetas humanas) | F1 micro | 0,1146 |
| Test en polaco traducido (460 oraciones, etiquetas humanas) | F1 macro | 0,0986 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, al no tratarse de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 millones de parámetros) y unos 0,55 GB en fp16. El repositorio ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; funciona en CPU sin problema para volúmenes moderados.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.) e incluso en GPUs integradas con suficiente memoria.
- Opciones de despliegue: `transformers` (PyTorch) con `AutoModelForSequenceClassification`, exportación a ONNX, o `sentence-transformers`/pipelines de Hugging Face. No hay pesos GGUF publicados.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Para un encoder de 278 millones de parámetros en GPU moderna se espera del orden de milisegundos por oración en batch, pero no hay datos medidos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| xlmr-base-uk-persuasion-techniques | 278 M | no disponible (base: 512) | Clasificación multietiqueta de 25 técnicas de persuasión (uk) | no disponible | Hugging Face, 0 descargas |
| xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (encoder) | MIT (según el modelo original) | Hugging Face, ampliamente usado |
| Modelos de SlavicNLP 2025 Subtask 2 | no disponible | no disponible | Detección de técnicas de persuasión (varias lenguas eslavas) | no disponible | No disponible en la información proporcionada |

No se dispone de datos de benchmarks comparativos con alternativas concretas en la información proporcionada. Como referencia estructural, el modelo es idéntico en tamaño a `xlm-roberta-base`, del que deriva, y su rendimiento está muy por debajo de lo habitual en tareas de clasificación supervisada con datos suficientes.

## Limitaciones y advertencias

- Rendimiento muy bajo: F1 micro de 0,117 y F1 macro de 0,049 en validación cruzada; F1 micro de 0,1146 en test en polaco. No es apto para uso en producción sin revisión humana.
- Datos de entrenamiento escasos: unos 600 ejemplos persuasivos repartidos entre 24 técnicas, lo que provoca un fuerte desbalanceo de clases.
- La técnica `Guilt_by_Association` no aparece nunca en entrenamiento, por lo que el modelo no puede aprenderla.
- Los datos de entrenamiento son privados y no se han publicado, lo que impide reproducir el entrenamiento o auditar el corpus.
- Licencia no disponible: no se puede confirmar si se permite uso comercial; hay que contactar con el autor antes de cualquier uso fuera de investigación.
- Sesgos potenciales derivados del dominio (oraciones parlamentarias ucranianas) y de la traducción al polaco para el test, que puede introducir artefactos.
- Riesgo de falsos positivos y falsos negativos alto por los umbrales bajos (0,3 cuando hay pocos ejemplos en validación).
- Contexto limitado al del modelo base (512 tokens en XLM-RoBERTa); no está pensado para documentos largos sin fragmentación previa.
- Solo cubre ucraniano de forma nativa; el rendimiento en otras lenguas eslavas es muy bajo.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026: es un proyecto académico sin validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/irenkadj/xlmr-base-uk-persuasion-techniques
- Modelo base: https://huggingface.co/xlm-roberta-base
- SlavicNLP 2025 Subtask 2 (referencia de la taxonomía): no disponible en la información proporcionada
- Paper o blog del autor: no disponible en la información proporcionada
- Repositorio de código: no disponible en la información proporcionada

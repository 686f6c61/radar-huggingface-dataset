# cyttic/hmt-trocrsmall-geom1-s42

## Resumen

`cyttic/hmt-trocrsmall-geom1-s42` es un modelo de reconocimiento de texto manuscrito (HTR, *handwritten text recognition*) publicado por el usuario `cyttic` en Hugging Face. Forma parte de un estudio de aumento de datos denominado `htr-metrics-transfer`: el modelo base `trocrsmall` se entrena con la variante de *augmentation* `geom1` y semilla 42 sobre el conjunto `cyttic/hhd-optionb-split`. Se trata, por tanto, de una variante experimental de una familia de modelos más amplia, no de un modelo generalista.

El modelo resuelve la tarea concreta de transcribir texto manuscrito a caracteres o palabras mediante un decodificador CTC (*Connectionist Temporal Classification*), sin modelo de lenguaje externo en la decodificación (decodificación voraz o *greedy*). El autor reporta un CER de 0,1362 y un WER de 0,5334 sobre el conjunto de test HHD Option-B, métricas coherentes con un sistema de reconocimiento de escritura a nivel de carácter. El modelo pesa 22.421.004 parámetros y ocupa 0,1 GB en el repositorio.

Su relevancia es limitada fuera del ámbito de investigación: se publica en el contexto de un estudio comparativo de *data augmentation* para HTR en hebreo (`he`), con licencia no comercial y sin pipeline declarado en el Hub. Es útil para quien investigue transferencia de métricas entre configuraciones de aumento de datos o necesite un punto de partida pequeño y reproducible para HTR en hebreo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para HTR con decodificación CTC (tipo concreto no disponible) |
| Parametros totales | 22.421.004 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors en precisión original) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | cc-by-nc-sa-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna. Las etiquetas del Hub indican `htr` y `ctc`, lo que sitúa al modelo en la familia de reconocedores de texto manuscrito con función de pérdida CTC y decodificación voraz (*greedy*). El número de parámetros (22,4 millones) es propio de un encoder visual ligero seguido de una cabeza CTC, aunque el autor no especifica la composición exacta de capas ni el extractor de características.

En cuanto al entrenamiento, la model card indica que el modelo se ha entrenado sobre el conjunto `cyttic/hhd-optionb-split` excluyendo a los autores de escritura del conjunto de desarrollo (*dev writers*), con la variante de aumento `geom1` y semilla 42. No se informa del número de tokens, la composición del dataset, la resolución de las imágenes de entrada ni de si se empleó algún esquema de refinamiento posterior (RLHF, DPO u otros), que en cualquier caso no es habitual en tareas de OCR/HTR. El detalle de resultados se remite a `results.json`.

## Capacidades

- Reconocimiento de texto manuscrito en hebreo a partir de imágenes (*htr*).
- Decodificación CTC voraz (*greedy*) sin modelo de lenguaje.
- Salida a nivel de caracteres y palabras (se reportan CER y WER).
- Capacidades multilingües: no; el modelo está entrenado únicamente para `he`.
- *Tool calling* / *function calling*: no disponible.
- Modo agente o razonamiento multi-paso: no disponible.
- Capacidades de visión general (VQA, captioning): no; la visión se usa solo como entrada para HTR.
- Capacidad especial: variante experimental de un estudio de *data augmentation* (`geom1`, semilla 42).

## Casos de uso

- Transcripción de documentos manuscritos históricos en hebreo: el modelo convierte imágenes de páginas en texto, lo que permite digitalizar y buscar contenido en archivos históricos. Encaja por su decodificación CTC sin LM, que prioriza la transcripción literal del trazo.
- Estudio comparativo de *data augmentation*: sirve como uno de los puntos de comparación del experimento `htr-metrics-transfer` (variante `geom1`, semilla 42) para medir la transferencia de métricas (CER/WER) entre configuraciones.
- Línea base ligera para OCR en hebreo: con 22,4 M de parámetros y 0,1 GB de repo, puede ejecutarse en nodos modestos y servir de referencia frente a modelos más pesados.
- Prototipado de pipelines HTR: su formato safetensors y su licencia no comercial lo hacen útil en entornos de investigación para validar preprocesado de imágenes y decodificación CTC antes de pasar a modelos de producción.
- Análisis de robustez frente a variaciones geométricas: al ser una variante `geom1`, puede emplearse para estudiar cómo afectan las perturbaciones geométricas al CER/WER en hebreo.
- Evaluación reproducible con semilla fija: la semilla 42 permite replicar el experimento y comparar resultados con otras variantes del mismo estudio.

## Benchmarks y rendimiento

| Conjunto de test | Decodificación | LM | CER | WER |
|---|---|---|---|---|
| HHD Option-B | Greedy | No | 0,1362 | 0,5334 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible; estos no aplican a un modelo HTR.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 22,4 M de parámetros en safetensors, la huella de pesos es de decenas de MB (el repo ocupa 0,1 GB), por lo que cabe holgadamente en cualquier GPU de consumo.
- GPU recomendadas: no hay recomendación del autor; en la práctica, cualquier GPU consumer (por ejemplo, RTX 3060, RTX 4090) o incluso CPU es suficiente por el tamaño del modelo.
- Cabe en GPU de consumo: sí, con margen amplio.
- Opciones de despliegue: no se documentan en la información disponible (no hay pipeline declarado en el Hub). Al estar en safetensors, requeriría cargar los pesos con el código y la arquitectura del autor, no incluidos en la ficha.
- Latencia y *throughput*: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `cyttic/hmt-trocrsmall-geom1-s42` | 22.421.004 | no disponible | HTR hebreo (CTC) | cc-by-nc-sa-4.0 | Hugging Face |
| Otras variantes de `cyttic` en el estudio `htr-metrics-transfer` | no disponible | no disponible | HTR hebreo | no disponible en esta ficha | presumiblemente en el mismo Hub del autor |
| Modelos HTR generales comparables | no disponible | no disponible | HTR multilingüe | variable | no disponible en esta búsqueda |

No se han identificado en la información proporcionada modelos comparables concretos con datos verificables; cualquier comparación numérica adicional requeriría consultar el `results.json` del autor y otros repositorios de la familia.

## Limitaciones y advertencias

- Dominio restringido: solo hebreo (`he`) y solo escritura manuscrita; no debe esperarse buen rendimiento en texto impreso ni en otros idiomas.
- Métrica WER elevada (0,5334) frente a CER (0,1362), lo que sugiere errores frecuentes a nivel de palabra pese a la precisión de carácter.
- Decodificación sin modelo de lenguaje: no se corrige contexto lingüístico, lo que aumenta la probabilidad de errores en palabras poco frecuentes.
- Licencia `cc-by-nc-sa-4.0`: uso no comercial y obligación de compartir bajo la misma licencia las obras derivadas; restringe su uso en producción comercial.
- Repositorio sin pipeline declarado y con 0 descargas y 0 likes: la integración práctica requerirá el código del autor para cargar la arquitectura.
- Información técnica insuficiente: no se documentan arquitectura detallada, resolución de entrada, ni requisitos de inferencia, lo que dificulta su reproducción sin el código acompañante.
- Riesgo de sobreajuste al split concreto (`hhd-optionb-split` con exclusión de *dev writers*): los números reportados corresponden a ese escenario y no se ha validado generalización fuera de él.
- Sesgos: no hay información sobre sesgos, calidad del etiquetado ni distribución de escritores del dataset; procede tratarla como no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/cyttic/hmt-trocrsmall-geom1-s42
- Dataset de entrenamiento referenciado: `cyttic/hhd-optionb-split` (referenciado en la model card)
- Detalles de resultados: `results.json` (referenciado en la model card, no enlazado de forma explícita)
- Paper, blog, repositorio o demo: no disponibles en la información proporcionada.

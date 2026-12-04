# mimibn/swedish-grammar-electra-small

## Resumen

Swedish grammaticality scorer (ELECTRA-small) es un modelo de clasificación de texto en sueco que asigna una puntuación entre 0 (agramatical) y 1 (bien formado) a una frase. Lo desarrolla el usuario de Hugging Face mimibn como parte de una tarea de selección de un máster de AI Sweden, y se construye mediante fine-tuning del modelo base jonfd/electra-small-nordic, un ELECTRA-small preentrenado con textos nórdicos.

El modelo resuelve una tarea concreta: detectar errores gramaticales en sueco escrito, incluyendo errores reales de aprendices (procedentes del corpus DaLAJ-GED) y errores sintéticos generados con reglas. Con 21,9 millones de parámetros y un tamaño de repositorio de 0,1 GB, es un modelo extremadamente ligero pensado para ejecutarse en CPU o en GPU de portátil, con velocidades de decodificación de decenas de miles de frases por minuto.

Su relevancia es práctica: ofrece un componente de corrección y puntuación gramatical en sueco de código abierto y licencia permisiva (CC BY 4.0), útil para herramientas de aprendizaje de idiomas, filtrado de corpus o evaluación automática de texto generado en sueco. La arquitectura es un transformer encoder ELECTRA-small adaptado como regresor de una sola salida, con una ventana de contexto de 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ELECTRA-small (transformer encoder) con cabeza de regresión de una salida |
| Parametros totales | 21.943.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (entrada truncada a 256) |
| Tipos de cuantizacion | no disponible (no se documentan cuantizaciones publicadas) |
| Idiomas soportados | sueco (sv) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (también compatible con transformers) |

## Arquitectura y entrenamiento

El modelo parte de jonfd/electra-small-nordic, un ELECTRA-small preentrenado con textos nórdicos, y sustituye la cabeza de clasificación por una cabeza de regresión con una única salida. La predicción se interpreta como una puntuación de gramaticalidad: se aplica una función de recorte (clamp) entre 0 y 1 sobre el logit. El entrenamiento usa pérdida MSE (error cuadrático medio) durante 2 épocas, con batch size 32, learning rate 1e-4, warm-up del 6 %, máximo de 256 tokens y semilla 14; el mejor checkpoint se selecciona por la correlación de Spearman en el conjunto de desarrollo de DaLAJ. El entrenamiento completo tarda unos 3 minutos en una GPU de portátil.

Los datos de entrenamiento provienen del dataset mimibn/swedish-grammaticality-data: el conjunto de entrenamiento de DaLAJ-GED (35.125 textos, con frases de aprendices que contienen un error, sus versiones corregidas y frases de libros de texto) más 15.000 errores sintéticos generados con 10 reglas de patrones de palabras (forma verbal incorrecta, concordancia, orden de palabras, definitud, caso pronominal, género, colocación de adverbios, preposición regida, compuesto separado y palabra faltante o sobrante), emparejados en longitud con los textos correctos. El objetivo de regresión es la puntuación media de los datos de juguete para 0, 1, 2 y 3 errores: 0,953, 0,393, 0,224 y 0,094 respectivamente. No se documenta uso de RLHF ni DPO; es un fine-tuning supervisado directo.

## Capacidades

- Puntuación de gramaticalidad en sueco: asigna un valor continuo entre 0 y 1 a una frase, donde valores altos indican mayor corrección gramatical.
- Detección de errores gramaticales reales de aprendices y de errores sintéticos cubiertos por las reglas de generación.
- Comparación de pares de frases: permite ordenar una frase correcta frente a una incorrecta, como se muestra en el ejemplo de uso.
- Procesamiento por lotes: acepta listas de textos con padding y devuelve una puntuación por texto.
- Interfaz de línea de comandos mediante `predict.py`, que aplica la misma normalización de espaciado que el entrenamiento.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento; es un clasificador/regresor de texto puro.
- Capacidad multilingüe limitada al sueco; no se documentan otros idiomas.

## Casos de uso

- Corrección gramatical en herramientas de aprendizaje de sueco: el modelo puntúa frases de estudiantes y permite señalar las que probablemente contienen errores, con una velocidad de ~17.000 frases/min en CPU y ~41.000/min en GPU de portátil.
- Filtrado de corpus en sueco: puntuar grandes volúmenes de texto para descartar frases mal formadas antes de usarlas en entrenamiento o análisis, gracias a su bajo coste computacional (22 M de parámetros).
- Evaluación automática de texto generado: comparar la puntuación de gramaticalidad de salidas de modelos generativos en sueco frente a referencias humanas.
- Control de calidad en pipelines de traducción o redacción: detectar frases sospechosas en un flujo de publicación y derivarlas a revisión humana.
- Investigación lingüística: analizar la distribución de puntuaciones en corpus de aprendices para estudiar patrones de error por tipo.
- Componente de un sistema de feedback educativo: integrar la puntuación como señal adicional en una aplicación que ofrece ejercicios de escritura en sueco.
- Clasificación rápida en entornos con recursos limitados: desplegar en CPU o en dispositivos de borde sin GPU dedicada, dado el tamaño de 0,1 GB del repositorio.

## Benchmarks y rendimiento

Resultados publicados en la model card (Spearman y, entre paréntesis, ROC-AUC):

| Modelo | toy test (120) | toy train (478) | DaLAJ dev | DaLAJ test | DaLAJ test, frases de aprendices |
|---|---|---|---|---|---|
| Este modelo (semilla 14) | 0,769 (0,925) | 0,781 (0,958) | 0,724 (0,918) | 0,732 (0,923) | 0,498 (0,848) |
| Misma receta, media de 3 semillas | 0,790 (0,938) | 0,774 (0,955) | 0,723 (0,917) | 0,732 (0,923) | 0,499 (0,849) |
| Solo DaLAJ, media de 3 semillas | 0,772 (0,929) | 0,740 (0,929) | 0,733 (0,923) | 0,746 (0,931) | 0,495 (0,846) |
| Baseline inicial | 0,528 (0,783) | — | 0,523 (0,802) | 0,520 (0,800) | 0,350 (0,744) |

La model card indica que los errores sintéticos mejoran en +0,034 de Spearman sobre el conjunto de juguete de entrenamiento respecto a entrenar solo con DaLAJ, pero cuestan aproximadamente 0,01 en DaLAJ global; en frases de aprendices solas ambos enfoques son equivalentes. El conjunto de test de juguete es pequeño (120 textos), por lo que diferencias inferiores a ~0,02 no son significativas.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con 21,9 M de parámetros en FP32 ocupa aproximadamente 88 MB de pesos, y en FP16 unos 44 MB. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en cualquier GPU de portátil. Se ha medido en una GPU de portátil sin especificar modelo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) e incluso en CPU.
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), el script `predict.py` del repositorio, y potencialmente exportación a ONNX o cuantización a int8 para CPU, aunque no se documentan en la información disponible.
- Latencia y throughput: ~1.300 textos/min para 120 textos en CPU de portátil incluyendo carga del modelo; ~17.000 textos/min en CPU y ~41.000 textos/min en GPU de portátil para 4.651 textos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| mimibn/swedish-grammar-electra-small | 21,9 M | 256 tokens | Puntuación de gramaticalidad en sueco | CC BY 4.0 | Hugging Face |
| jonfd/electra-small-nordic (base) | ~22 M (ELECTRA-small) | no disponible | Modelo base preentrenado nórdico | CC BY 4.0 | Hugging Face |
| Modelos DaLAJ-GED de referencia (SuperLim) | no disponible | no disponible | Detección de errores gramaticales en sueco | no disponible | Språkbanken / SuperLim |

No se dispone de datos de benchmarks de modelos comparables directos en la información proporcionada; la comparativa con el baseline inicial y las variantes de entrenamiento se recoge en la sección de benchmarks.

## Limitaciones y advertencias

- Las puntuaciones ordenan textos, pero no son probabilidades calibradas; no deben interpretarse como probabilidad de corrección.
- El ranking entre textos agramaticales según el número de errores es débil (Spearman ~0,33 en el conjunto de juguete de entrenamiento).
- No detecta tipos de error no cubiertos por las reglas; por ejemplo, la frase sin sujeto formal *Regnar mycket i Göteborg på hösten* obtiene 0,993.
- Sigue la norma escrita (usa *de*, no el *dem* de sujeto), que algunos hablantes nativos aceptan en sueco coloquial.
- Entrenado y evaluado con frases únicas de hasta ~80 tokens; las entradas se truncan a 256 tokens.
- Solo soporta sueco; no es multilingüe.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero requiere citar al autor y respetar las condiciones de la licencia.
- Riesgo de alucinación no aplicable en el sentido generativo, pero sí de falsos positivos y falsos negativos en la detección de errores.
- El modelo se creó para una tarea de selección de máster; no se documenta validación en producción a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mimibn/swedish-grammar-electra-small
- Modelo base: https://huggingface.co/jonfd/electra-small-nordic
- Dataset de entrenamiento: https://huggingface.co/datasets/mimibn/swedish-grammaticality-data
- Código, experimentos y evaluación: https://github.com/meryambn/swedish_grammar
- DaLAJ-GED (Språkbanken Text, SuperLim 2.0): https://spraakbanken.gu.se/en/resources/dalaj-ged

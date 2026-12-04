# fault9/swedish-grammaticality-kb-bert

## Resumen

El modelo `fault9/swedish-grammaticality-kb-bert` es un clasificador binario de gramaticalidad para sueco, desarrollado por el usuario fault9. Se trata de un ajuste fino (fine-tuning) de KB-BERT, el modelo BERT base entrenado por KBLab (Biblioteca Nacional de Suecia) sobre texto sueco, que devuelve una puntuación continua entre 0 (agramatical) y 1 (sueco bien formado) mediante una cabeza de clasificación con una única logit y activación sigmoide.

El modelo resuelve un problema concreto dentro del procesamiento del lenguaje natural para sueco: la detección automática de errores gramaticales y la puntuación de la calidad lingüística de un texto. Es relevante porque el sueco cuenta con pocos recursos de este tipo, y este modelo combina datos sintéticos generados por reglas sobre análisis de spaCy con errores reales de aprendices procedentes del corpus DaLAJ-GED, lo que le permite cubrir tanto errores artificiales como errores humanos reales.

Con 124,7 millones de parámetros (BERT base), una ventana de contexto efectiva de 192 tokens y licencia Apache 2.0, es un modelo ligero, desplegable en hardware modesto y adecuado para tareas de filtrado, ranking y control de calidad de texto sueco en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT base), cabeza de clasificación con una única logit y sigmoide |
| Parametros totales | 124.691.713 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 192 tokens (truncado; el modelo base soporta hasta 512) |
| Tipos de cuantizacion | no disponible (pesos almacenados en bfloat16; compatible con cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | sueco (sv) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | KBLab/bert-base-swedish-cased |
| Dataset de entrenamiento | fault9/swedish-grammaticality-pairs |
| Pipeline | text-classification |
| Tamano del repositorio | 0,2 GB |
| Region | US |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder BERT base (12 capas, 768 dimensiones ocultas, 124,7 M de parámetros) preentrenado por KBLab sobre texto sueco con casing preservado, al que se le añade una cabeza de clasificación de una sola unidad con activación sigmoide. La puntuación final es `sigmoid(logit)`, interpretable como probabilidad de que el texto sea gramatical.

El entrenamiento se realizó sobre el dataset `fault9/swedish-grammaticality-pairs`, compuesto por 121.384 textos organizados en 60.692 pares: cada par contiene un texto limpio y una copia con entre 1 y 3 errores inyectados. El texto limpio proviene de FinePDFs, Wikipedia en sueco y Tatoeba. Los errores se generaron mediante 17 reglas aplicadas sobre análisis sintácticos de spaCy, y se complementaron con errores reales de aprendices procedentes de DaLAJ-GED (Superlim 2). La función de pérdida combina entropía cruzada binaria contra una puntuación suave (soft score) con una pérdida de ranking por pares entre el texto limpio y su copia con errores. Se entrenó durante 2 épocas con AdamW, tasa de aprendizaje 3e-5, 32 pares por lote y semilla 14. Se conservó el checkpoint con mejor combinación de Spearman y ROC-AUC sobre el conjunto de entrenamiento de juguete de los organizadores. Los pesos se almacenan en bfloat16.

Una innovación destacable es que el repositorio incluye un script `predict.py` que ejecuta el modelo sin importar el código de modelo de transformers, lo que reduce el tiempo de arranque aproximadamente a la mitad. El autor también publica el código, la receta de entrenamiento y un artículo en el repositorio de GitHub `fault9/swedish-grammaticality`.

## Capacidades

- Puntuación de gramaticalidad de texto sueco: devuelve un valor continuo entre 0 y 1, útil para ranking y filtrado.
- Detección de errores gramaticales inyectados por reglas (17 tipos cubiertos en el dataset sintético).
- Detección de errores reales de aprendices de sueco, gracias a la inclusión de DaLAJ-GED.
- Clasificación de texto (pipeline `text-classification`) con una única etiqueta de salida.
- Procesamiento por lotes con padding y truncado a 192 tokens.
- Inferencia sin dependencia del código de modelo de transformers mediante `predict.py`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking.
- Capacidad multilingüe limitada al sueco; no se documenta soporte para otras lenguas.

## Casos de uso

- Control de calidad de texto generado: puntuar las salidas de un modelo generativo en sueco y descartar o regenerar las que obtengan una puntuación baja (por ejemplo, por debajo de 0,5), usando el modelo como filtro en un pipeline de postprocesado.
- Corrección y revisión de textos de estudiantes: integrar el modelo en una herramienta de aprendizaje de sueco que señale fragmentos con baja puntuación de gramaticalidad, aprovechando su entrenamiento con errores reales de DaLAJ-GED.
- Filtrado de corpus para entrenamiento: puntuar documentos de un corpus sueco y eliminar aquellos con puntuaciones anómalamente bajas antes de usarlos para preentrenar o ajustar otros modelos.
- Detección de errores en pipelines de traducción automática: comparar la puntuación de gramaticalidad de la traducción con la del texto original para detectar degradaciones de calidad en la salida.
- Moderación y limpieza de contenido generado por usuarios: detectar textos mal formados o corruptos en foros y comentarios en sueco, con bajo coste computacional gracias a sus 124,7 M de parámetros.
- Investigación en lingüística computacional: usar la puntuación como métrica de evaluación de fenómenos gramaticales en sueco, dado que el modelo está entrenado con pares limpio/erróneo y ofrece una escala calibrada (limpio ≈ 0,95, un error ≈ 0,4).
- Ranking de candidatos en generación: ordenar varias hipótesis de un sistema de generación de texto sueco por su puntuación de gramaticalidad y seleccionar la mejor.

## Benchmarks y rendimiento

| Conjunto | Spearman | ROC-AUC |
|---|---|---|
| Toy test (120 textos, `evaluate.py` de los organizadores) | 0,868 | 0,996 |
| DaLAJ-GED test (2.732 textos, errores reales de aprendices) | 0,539 | 0,811 |

Sobre las semillas 13–15, la misma receta produce 0,848 ± 0,003 de Spearman en el conjunto de entrenamiento de juguete y 0,524 ± 0,016 en el test de DaLAJ-GED. No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en bfloat16 (124,7 M de parámetros); aproximadamente 0,5 GB en fp16/bf16 y menos de 0,3 GB en cuantización de 8 bits.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 y similares.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3050, RTX 4060, etc.) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con `AutoModelForSequenceClassification`, el script `predict.py` del repositorio (arranque aproximadamente 2 veces más rápido), y herramientas estándar de despliegue de transformers como TGI o endpoints de inferencia. No se documenta soporte específico para vLLM, llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fault9/swedish-grammaticality-kb-bert | 124,7 M | 192 tokens | Puntuación de gramaticalidad en sueco | Apache 2.0 | Hugging Face |
| KBLab/bert-base-swedish-cased | 124,7 M | 512 tokens | Modelo base de sueco (no específico de gramaticalidad) | no disponible en la información | Hugging Face |
| Modelos de DaLAJ-GED (Superlim 2) | no disponible | no disponible | Detección de errores gramaticales en sueco | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa no está disponible.

## Limitaciones y advertencias

- Cobertura limitada de tipos de error: los errores de elección léxica, calcos, palabras omitidas y secuencia de tiempos verbales solo se cubren a través de DaLAJ, no mediante las reglas sintéticas.
- Los errores ortográficos no se penalizan: por ejemplo, *byga* en lugar de *bygga* obtiene una puntuación de gramatical.
- Los textos de más de 192 tokens se truncan, lo que puede perder errores en la parte final del texto.
- Las puntuaciones siguen la escala de los datos de juguete (limpio ≈ 0,95, un error ≈ 0,4) y están pensadas para ranking, no como probabilidad calibrada absoluta.
- El modelo solo soporta sueco; no es aplicable a otras lenguas.
- Riesgo de alucinación no aplica directamente (es un clasificador), pero puede producir falsos positivos y falsos negativos en la detección de errores.
- No se documentan sesgos específicos en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base KB-BERT y el dataset DaLAJ-GED pueden tener condiciones propias que conviene verificar.
- Con solo 2 descargas y 0 likes en el momento de la consulta, el modelo tiene muy poca validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/fault9/swedish-grammaticality-kb-bert
- Dataset de entrenamiento: https://huggingface.co/datasets/fault9/swedish-grammaticality-pairs
- Modelo base: https://huggingface.co/KBLab/bert-base-swedish-cased
- Código, receta de entrenamiento y artículo: https://github.com/fault9/swedish-grammaticality

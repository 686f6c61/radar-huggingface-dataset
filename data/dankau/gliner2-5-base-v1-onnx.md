# DanKau/gliner2.5-base-v1-onnx

## Resumen

GLiNER2.5 base-v1 (ONNX) es la exportación a formato ONNX del modelo `fastino/gliner2.5-base-v1`, un extractor de entidades e información de propósito general desarrollado por Fastino. No es un modelo generativo: se trata de un encoder `deberta-v3-base` de 194 millones de parámetros que, dado un texto y un esquema de etiquetas definido en el prompt, devuelve los tramos exactos del texto que corresponden a cada etiqueta. La exportación la firma DanKau y redistribuye los mismos pesos bajo licencia Apache 2.0.

La innovación principal frente a versiones anteriores de GLiNER es la arquitectura *boundary* (`BoundaryExtractor`): en lugar de puntuar una rejilla de spans de anchura fija, el modelo predice directamente dónde empiezan y terminan las entidades, con un pool de candidatos y un scorer de pares. Esto permite extraer entidades de longitud arbitraria sin enumerar todas las combinaciones posibles de inicio y fin.

La relevancia de esta ficha concreta es operativa: al estar exportado a ONNX Runtime, puede ejecutarse sin dependencia de PyTorch, lo que simplifica el despliegue en entornos Java, C#, Go o en servicios ligeros. El repositorio incluye una variante del encoder optimizada para GPU y un verificador (`verify_gliner25_export.py`) que compara la salida ONNX con la de PyTorch nativo, con diferencias máximas del orden de 1,7e-05.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder DeBERTa-v3-base con cabeza boundary (`BoundaryExtractor`) y cabeza de clasificación |
| Parametros totales | 194 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el repo distribuye pesos ONNX sin cuantizar; el tamano del repo es de 1,5 GB) |
| Idiomas soportados | inglés (el modelo base es la variante inglesa; existe una variante multilingüe separada) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (opset 18); tokenizer en `tokenizer.json` |

## Arquitectura y entrenamiento

El modelo base es la variante inglesa de la familia GLiNER2.5, construida sobre un encoder `deberta-v3-base` (768 dimensiones ocultas). La cabeza de extracción, denominada boundary, se compone de cuatro piezas encadenadas: un encoder de fronteras, una cabeza de consulta (*query head*), un pool de candidatos y un scorer de pares. El encoder procesa un prompt con el formato `( [P] entities ( [E] label … ) ) [SEP_TEXT] <texto en minúsculas>`; los estados ocultos en las posiciones `[E]` se convierten en `query_states` de forma `[1, n_labels, 768]`, y los estados ocultos del primer sub-token de cada palabra se agrupan en `token_states` de forma `[1, n_words, 768]` (pooling `first`, es decir, la cabeza opera sobre palabras, no sobre sub-tokens).

La cabeza boundary devuelve `pair_logits` de forma `[1, n_labels, 192]`, `candidate_indices` de forma `[1, n_labels, 192, 2]`, `candidate_valid` y `null_logits`. Un candidato se acepta como entidad cuando `candidate_valid` es cierto y `sigmoid(pair_logit)` supera el umbral; los índices son fronteras de palabra con fin exclusivo, de modo que `(1, 3)` significa `words[1:3]`. El pool contiene deliberadamente spans solapados de la misma etiqueta, y el post-procesado debe conservar el de mayor puntuación y descartar los solapados por etiqueta. Para clasificación, el prompt cambia `[P]` por `[L]` y la cabeza `classifier.onnx` (`Linear(768→1536) → ReLU → Linear(1536→1)`) puntúa el estado oculto de cada marcador en una sola llamada para todo el conjunto de etiquetas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La exportación se realizó desde la revisión `72ac19b486cd4557424c8d61114e7530c243e9b0` del modelo base con `gliner2==2.0.0`, `transformers==5.16.1` y `torch==2.13.0`. Los identificadores de tokens especiales de este checkpoint son `128001`–`128010` (distintos de los `250102`–`250111` del export multilingüe, basado en mDeBERTa) y deben leerse de `gliner2_config.json` en lugar de fijarse en el código, ya que unos identificadores incorrectos generan un prompt bien formado pero erróneo.

## Capacidades

- Extracción de entidades nombradas zero-shot: se definen las etiquetas en el prompt y el modelo localiza los tramos correspondientes sin entrenamiento adicional.
- Extracción de información estructurada: relaciones, atributos y campos definidos por esquema sobre texto libre.
- Clasificación de texto multi-etiqueta mediante la cabeza `classifier.onnx`, con una sola pasada para todo el conjunto de etiquetas.
- Predicción de fronteras exactas de entidad (inicio y fin a nivel de palabra), sin restricción de anchura fija.
- Manejo de entidades solapadas mediante el pool de candidatos y post-procesado por puntuación.
- Ejecución sin PyTorch a través de ONNX Runtime, lo que habilita integración en entornos Java, C#, Go y servicios nativos.
- Variante de encoder optimizada para GPU (`encoder_cuda.onnx`) con salidas idénticas bit a bit y aproximadamente 1,3 veces más rápida en GPU.
- No es un modelo generativo: no produce texto libre, no soporta tool calling, no tiene modo de razonamiento multi-paso ni capacidades de visión o audio.

## Casos de uso

- Extracción de entidades en pipelines de procesamiento documental: dado un esquema de etiquetas como `persona`, `organización`, `importe` o `fecha`, el modelo devuelve los tramos exactos del texto para poblar bases de datos estructuradas, sin necesidad de un LLM generativo.
- Anonimización y redacción de PII: se define un esquema con etiquetas de datos personales y se sustituyen los spans detectados por marcadores antes de almacenar o compartir el texto, con la ventaja de que las fronteras son exactas a nivel de palabra.
- Enrutamiento y clasificación de tickets de soporte: la cabeza de clasificación puntúa todas las categorías en una sola llamada ONNX, lo que permite asignar colas o prioridades con latencia baja y sin dependencia de PyTorch.
- Enriquecimiento de corpus para búsqueda y RAG: extracción de entidades y atributos de documentos para construir índices de metadatos y filtros estructurados, ejecutable en el mismo proceso que el servicio de indexación.
- Integración en servicios JVM o .NET: al distribuirse como ONNX Runtime, el modelo se puede invocar desde Java o C# (el autor incluye tests de replay en Java, `GB25NerFixtureTest` y `GB25ClassificationFixtureTest`) sin desplegar un stack de Python.
- Procesamiento por lotes en CPU: con `encoder.onnx` (la variante estándar, más rápida en CPU que la versión CUDA), el modelo es adecuado para tareas de extracción offline sobre grandes volúmenes de texto donde el coste de GPU no está justificado.
- Validación de extracciones en producción: el script `verify_gliner25_export.py` permite comparar la salida ONNX contra PyTorch nativo como control de regresión al actualizar el runtime o el modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta verificaciones de equivalencia numérica entre la exportación ONNX y PyTorch nativo, no métricas de calidad de extracción:

| Comprobacion | max\|diff\| |
|---|---|
| Parche sort/eye vs PyTorch sin parchear | 1,91e-06 |
| ONNX vs PyTorch, muestra trazada (63 palabras × 6 etiquetas) | 1,72e-05 |
| ONNX vs PyTorch, otras formas (9×3, 26×4, 13×2) | ≤ 1,72e-05 |

En todos los casos probados se obtuvieron conjuntos idénticos de candidatos válidos (0 faltantes, 0 extra). Adicionalmente, se replican ambas cabezas desde Java contra fixtures de PyTorch nativo: 12 casos de extracción y 8 de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 194 M de parámetros; en FP32 ocupa aproximadamente 0,8 GB de pesos, y el repositorio completo pesa 1,5 GB (incluye encoder estándar, encoder CUDA, cabeza boundary y clasificador). Con overhead de activaciones, cabe holgadamente en GPUs de 4 GB o menos.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; la variante `encoder_cuda.onnx` está pensada para acelerar en GPU (aproximadamente 1,3 veces más rápida que la estándar), mientras que en CPU conviene usar `encoder.onnx`.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: ONNX Runtime (Python, Java, C#, C++, Go), sin necesidad de PyTorch; el autor proporciona el script `verify_gliner25_export.py` para validar el camino de extracción.
- Latencia y throughput: no disponibles en la información proporcionada; la única referencia cuantitativa es la mejora de aproximadamente 1,3 veces del encoder CUDA frente al estándar en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| GLiNER2.5 base-v1 (ONNX, este repo) | 194 M | no disponible | inglés | Apache 2.0 | ONNX |
| GLiNER2.5 multi-v1 (ONNX, `DanKau/g2.5-multi-v1-onnx`) | no disponible | no disponible | multilingüe | Apache 2.0 (heredada) | ONNX |
| GLiNER2.5 base-v1 (PyTorch, `fastino/gliner2.5-base-v1`) | 194 M | no disponible | inglés | Apache 2.0 | safetensors / PyTorch |

La comparación con modelos de la misma categoría (extractores NER zero-shot) no está disponible en la información proporcionada. La diferencia relevante entre las tres variantes es el runtime y el idioma: este repositorio es la versión inglesa ejecutable con ONNX Runtime, el multilingüe cambia el encoder a mDeBERTa y los identificadores de tokens especiales, y el original de Fastino requiere PyTorch.

## Limitaciones y advertencias

- Modelo exclusivamente inglés: para otros idiomas debe usarse la variante multilingüe, que además tiene identificadores de tokens especiales distintos (`250102`–`250111` frente a `128001`–`128010`).
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; cualquier expectativa de ese tipo es un error de uso.
- El pool de candidatos contiene spans solapados de forma intencionada; si no se aplica el post-procesado de conservar el de mayor puntuación y descartar solapados por etiqueta, la salida no coincidirá con la implementación de referencia.
- El umbral de `sigmoid(pair_logit)` es un parámetro de decisión que afecta directamente a precisión y recall; no se especifica un valor recomendado en la información disponible.
- Los identificadores de tokens especiales no deben fijarse en el código: unos identificadores incorrectos generan un prompt sintácticamente válido pero con resultados erróneos, un fallo silencioso.
- La variante `encoder_cuda.onnx` es más lenta que la estándar en CPU; usar la versión equivocada según el hardware degrada el rendimiento.
- No se han publicado datos sobre sesgos, tasas de alucinación o comportamiento en dominios específicos; al ser un extractor, el riesgo principal es la extracción de spans incorrectos o la omisión de entidades, no la fabricación de texto.
- Licencia Apache 2.0, que permite uso comercial; el repositorio redistribuye los pesos del modelo base de Fastino y el crédito del modelo corresponde a ese autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/DanKau/gliner2.5-base-v1-onnx
- Modelo base: https://huggingface.co/fastino/gliner2.5-base-v1
- Exportación multilingüe hermana: https://huggingface.co/DanKau/g2.5-multi-v1-onnx
- Organización Fastino: https://huggingface.co/fastino

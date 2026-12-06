# Giuliocc/doxa-wording-encoder

## Resumen

Doxa-wording-encoder es un clasificador binario de texto en inglés, afinado a partir de `sentence-transformers/all-MiniLM-L6-v2`, que detecta formulaciones potencialmente sesgadas ("biased wording") en fragmentos de noticias. Lo desarrolla Giuliocc como componente del proyecto DOXA/TACITUS, donde se registra con el rol de `research-baseline`. No es un modelo generativo: recibe un pasaje y devuelve dos logits de clase que, tras un escalado de temperatura de validación, se convierten en una puntuación de la clase positiva de formulación sesgada.

Con 22.713.986 parámetros y un límite de entrada de 256 tokens, el modelo está pensado como cribado provisional para revisión contextual humana, no como certificador de neutralidad política ni como evaluador de ideología del autor. Su relevancia actual es doble: por un lado, ofrece un artefacto reproducible con pesos ONNX cuantizados de unos 23,2 MB que se ejecutan localmente en navegador o en CPU; por otro, publica un contrato de procedencia estricto (revisión fijada, dependencias fijadas, hashes de artefactos) que permite auditar exactamente qué predicciones produce cada versión.

El modelo se entrenó sobre 2.950 juicios de anotación de un benchmark propio (3.639 juicios admitidos en total), con 305 de validación y 384 de test retenido, y se distribuye bajo licencia Apache-2.0 para uso comercial sin restricciones adicionales documentadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT), derivado de sentence-transformers/all-MiniLM-L6-v2, con cabeza de clasificación de 2 clases |
| Parametros totales | 22.713.986 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens de entrada; entradas superiores quedan como "unresolved" |
| Tipos de cuantizacion | ONNX cuantizado (grafo usado en navegador, ~23,2 MB de pesos); safetensors en formato nativo |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, ONNX (cuantizado), tokenizer |
| Pipeline | text-classification |
| Dataset de entrenamiento | Giuliocc/doxa-wording-benchmark (tag v0.1.0, commit bea9a3f2) |
| Modelo base (commit) | 1110a243fdf4706b3f48f1d95db1a4f5529b4d41 |
| Revision de inferencia fijada | c4d7fd3e1312ff9e681d14153fb49aaeff80498e |
| Tamano del repo | 0,1 GB |
| Descargas / likes | 94 / 0 |

## Arquitectura y entrenamiento

El modelo parte de un encoder BERT de tipo MiniLM (all-MiniLM-L6-v2), al que se añade una cabeza de clasificación nativa que devuelve dos logits de clase. Sobre esa salida, el helper de inferencia y la versión de navegador aplican un escalado de temperatura de validación y un umbral de incertidumbre, de modo que el resultado estructurado incluye la puntuación calibrada, el método de calibración, el umbral de resolución y el recuento real de tokens. La inferencia local se ejecuta con ONNX Runtime y el manifiesto de runtime publicado.

El entrenamiento se realizó en CPU local, con semilla 1729 y coste económico nulo, sobre el split admitido del benchmark DOXA: 2.950 juicios de entrenamiento, 305 de validación y 384 de test retenido. La búsqueda fija de hiperparámetros probó tasas de aprendizaje 2e-5 y 5e-5, tres épocas cada una, AdamW, entropía cruzada balanceada y entradas de 256 tokens; la validación seleccionó 5e-5 en la época 2. Las características usadas son únicamente el texto del pasaje: votos de anotadores, fuente, medio y tema quedan fuera del modelo, tanto en el candidato como en los controles congelados. El texto de los artículos se restauró localmente desde la fuente upstream fijada; los artefactos públicos contienen identificadores y predicciones en lugar de extractos de artículos.

## Capacidades

- Clasificación binaria de formulación sesgada (`biased_wording`) en pasajes de noticias en inglés.
- Salida calibrada con temperatura de validación, umbral de resolución y recuento de tokens en el resultado estructurado.
- Detección explícita de entradas no resueltas: cualquier pasaje de más de 256 tokens se marca como `unresolved` en lugar de forzar una predicción.
- Inferencia local en navegador mediante ONNX cuantizado, sin necesidad de servicio alojado.
- Integración con el SDK local de DOXA Methods mediante manifiesto de tarea (`portfolio-task.json`), con hashes de artefactos esperados.
- Reproducibilidad verificada: con `numpy==2.5.5`, `onnxruntime==1.22.0` y `tokenizers==0.21.4`, las 384 predicciones de test publicadas se reproducen con diferencia máxima de puntuación 0.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.

## Casos de uso

- Cribado previo de piezas informativas en una redacción: el modelo marca pasajes con formulación potencialmente sesgada para que un editor humano revise el texto completo y la fuente original, aprovechando que el coste por pasaje es mínimo (modelo de 22,7 M de parámetros en CPU).
- Moderación asistida de comentarios o titulares en medios: se puede desplegar como primer filtro en un pipeline de revisión, dejando la decisión final a moderadores y registrando la puntuación calibrada junto al umbral aplicado.
- Investigación en sesgo mediático: el benchmark asociado (3.639 juicios admitidos con votos de expertos y mayoría estricta) y el modelo permiten experimentos controlados sobre formulación, siempre que se mantenga el texto restaurado en el espacio local del benchmark.
- Auditoría de pipelines editoriales: al fijar revisión y dependencias exactas, se puede reproducir la misma predicción en auditorías posteriores y comparar contra la línea base publicada.
- Despliegue en el navegador para herramientas de revisión: el grafo ONNX cuantizado de ~23,2 MB permite ejecutar la comprobación en el cliente tras la descarga de activos, sin enviar texto a un servidor.
- Evaluación comparativa de modelos de sesgo: sirve como referencia (`research-baseline`) contra la que medir clasificadores propios en la misma tarea binaria y el mismo split retenido.
- Integración en flujos de revisión con el SDK DOXA: el manifiesto de tarea y los comandos `doxa portfolio fetch` / `doxa portfolio run` permiten incorporar el modelo a un contrato común de solicitud/resultado local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible; el modelo es un clasificador y no un modelo generativo, por lo que esas métricas no aplican. La información disponible sí documenta dos datos de validación reproducibles:

| Comprobacion | Resultado |
|---|---|
| Reproduccion exacta con dependencias fijadas (numpy 2.5.5, onnxruntime 1.22.0, tokenizers 0.21.4) | 384/384 predicciones de test coincidentes, diferencia máxima de puntuación 0 |
| Reproduccion con onnxruntime 1.32 y tokenizers 0.23 | Desviación de puntuación de hasta 0,046; 2 casos límite cambian de decisión |
| Mejora en navegador | El intervalo de mejora incluye cero (no concluyente) |

## Requisitos de hardware

- VRAM estimada: no aplica en la práctica; el modelo cabe en CPU. Los pesos cuantizados ONNX ocupan unos 23,2 MB y el repo completo 0,1 GB.
- GPU recomendadas: no se requieren. Cualquier GPU consumer (por ejemplo, RTX 4090 o inferiores) puede ejecutarlo, pero el entrenamiento documentado se hizo en CPU local.
- Cabe en cualquier GPU consumer y en CPU doméstica; también en navegador mediante ONNX Runtime Web.
- Opciones de despliegue: ONNX Runtime (helper `inference.py`), transformers con safetensors, y el SDK local de DOXA Methods. El modelo es compatible con Text Embeddings Inference según los tags, aunque su tarea es clasificación.
- Latencia y throughput: no disponibles en la información proporcionada. El límite de 256 tokens y el tamaño del modelo sugieren latencias bajas en CPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Giuliocc/doxa-wording-encoder | 22,7 M | 256 tokens | Clasificación binaria de formulación sesgada (inglés) | Apache-2.0 | Hugging Face, ONNX local |
| sentence-transformers/all-MiniLM-L6-v2 (base) | ~22,7 M | 256 tokens | Embeddings de frases | Apache-2.0 | Hugging Face |
| Clasificadores de sesgo mediático genéricos | no disponible | no disponible | Detección de sesgo | variable | no disponible |

La comparación con alternativas de la misma categoría (clasificadores de sesgo de medios) no está disponible en la información proporcionada; el único punto de referencia documentado es el propio modelo base, del que hereda arquitectura y tamaño.

## Limitaciones y advertencias

- No debe usarse para puntuar ideología del autor, categorías de prejuicio ni veracidad factual.
- No validado para artículos académicos ni géneros distintos de noticias en inglés; requiere validación separada por dominio.
- No admite conclusiones sobre documentos completos a partir de un cribado de una sola frase.
- No sirve para certificar neutralidad política ni para imponer reescrituras automáticas.
- Las respuestas no resueltas del navegador no deben tratarse como negativos confiables.
- Un juicio positivo de formulación sesgada puede aparecer en crítica legítima, advocacy declarada o habla atribuida; hay que leer la fuente original y preservar el significado político respaldado.
- El dataset solo soporta una tarea binaria de formulación; otras preguntas de prejuicio, validez investigadora o sesgo comparativo necesitan sus propias etiquetas y evidencia.
- Los mismos medios pueden aparecer en roles de entrenamiento y test, y existen imperfecciones documentadas en las URL de origen.
- Se necesita evaluación independiente adicional antes de hacer afirmaciones amplias sobre calidad de servicio.
- El intervalo de mejora medido en navegador incluye cero, por lo que la mejora no es concluyente.
- La inferencia alojada no está incluida: descargar los pesos públicos no proporciona servicio de inferencia.
- El registro de nuevos revisores en producción empieza vacío.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Giuliocc/doxa-wording-encoder
- Dataset de benchmark: https://huggingface.co/datasets/Giuliocc/doxa-wording-benchmark
- Fundación DOXA Methods: https://huggingface.co/datasets/Giuliocc/doxa-methods
- Modelo base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2

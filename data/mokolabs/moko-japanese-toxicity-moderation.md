# mokolabs/moko-japanese-toxicity-moderation

## Resumen

moko-japanese-toxicity-moderation es un modelo de clasificación de texto en japonés desarrollado por mokolabs, orientado a la moderación de contenido. Se trata de un ajuste fino del modelo base tohoku-nlp/bert-base-japanese-v3, un transformer BERT de aproximadamente 110 millones de parámetros, sobre el que se ha añadido una cabeza de clasificación multi-etiqueta para detectar cinco categorías de toxicidad: insulto, amenaza, odio, contenido sexual no deseado y autolesión.

El modelo resuelve un problema concreto: la falta de herramientas ligeras y especializadas para el filtrado de toxicidad en japonés, un idioma con poca cobertura en los sistemas de moderación comerciales. Cada categoría se predice de forma independiente mediante una función sigmoide con umbral fijo de 0,5, de modo que una misma frase puede activar varias etiquetas simultáneamente, algo habitual en contenido tóxico real donde un insulto puede ir acompañado de un discurso de odio.

Es relevante por su enfoque de despliegue doble: incluye pesos en safetensors para PyTorch y una versión ONNX verificada numéricamente contra la original, con una diferencia máxima de probabilidad de 8,2e-06 en 4.822 filas de evaluación. Su tamaño reducido y su licencia Apache-2.0 lo hacen adecuado para integrarse en pipelines de moderación de bajo coste y baja latencia, aunque el propio autor advierte que sus métricas provienen de un conjunto de datos sintético y no de tráfico real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (encoder) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 111.211.013 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (max_length de entrenamiento y evaluación) |
| Tipos de cuantizacion | No disponible (se distribuyen pesos fp32 en safetensors y ONNX) |
| Idiomas soportados | Japonés (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (PyTorch) y ONNX (opset 14) |

## Arquitectura y entrenamiento

El modelo parte de tohoku-nlp/bert-base-japanese-v3, un BERT base de 110 millones de parámetros entrenado para japonés, y le añade una cabeza de clasificación con cinco salidas independientes. La función de pérdida es BCEWithLogits, adecuada para clasificación multi-etiqueta, y la activación final es sigmoide con umbral de 0,5 por categoría. El tokenizador requiere análisis morfológico japonés mediante fugashi y unidic-lite.

El ajuste fino se realizó durante 3 épocas con learning rate 2e-5, batch de 16, longitud máxima de 256 tokens, warmup del 10 %, weight decay de 0,01, semilla 42 y precisión fp32, sobre hardware Apple M4 Max (MPS) con un tiempo total de 334,7 segundos. Los datos de entrenamiento son exclusivamente sintéticos y semillas escritas a mano, sin datos externos ni información personal real: 11.634 filas de entrenamiento, 2.402 de validación y 2.420 de test en la versión congelada tox-eval-freeze-v1-20261209. La selección del modelo se hizo únicamente con macro F1 de validación, y el test se evaluó una sola vez como confirmación final.

## Capacidades

- Clasificación multi-etiqueta de toxicidad en cinco categorías: insult, threat, hate, sexual y self_harm.
- Detección de contenido tóxico combinado: una misma frase puede activar varias categorías a la vez (por ejemplo, insulto y odio simultáneamente).
- Discriminación de hard negatives: el modelo está entrenado para no marcar como tóxicas frases que lo parecen pero no lo son, como críticas a la discriminación, información médica o sexual educativa, citas periodísticas y diálogos de ficción.
- Salida de probabilidades por categoría, lo que permite ajustar umbrales según el caso de uso.
- Inferencia en CPU mediante ONNX Runtime, además de la ruta estándar de PyTorch.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento: es un clasificador puro.

## Casos de uso

- Filtrado previo de comentarios en foros y redes: el modelo clasifica cada mensaje en las cinco categorías y permite derivar a revisión humana solo los candidatos con probabilidad alta, reduciendo la carga de moderación manual.
- Moderación de chats en vivo: con 111 millones de parámetros y ejecución en CPU vía ONNX, puede procesar mensajes con baja latencia en servidores sin GPU dedicada.
- Priorización de colas de revisión: en lugar de eliminar automáticamente, se usa la salida multi-etiqueta para ordenar la cola por gravedad (por ejemplo, self_harm y threat por delante de insult).
- Análisis de tendencias de toxicidad: agregar las probabilidades por categoría a lo largo del tiempo permite medir qué tipo de contenido abusivo predomina en una comunidad.
- Protección de comunidades infantiles o educativas: el modelo puede marcar contenido de autolesión o acoso sexual no deseado para que un moderador humano intervenga con rapidez.
- Enriquecimiento de datasets de moderación: las etiquetas predichas sirven para preetiquetar grandes volúmenes de texto japonés antes de una revisión humana, acelerando la anotación.
- Despliegue en entornos con restricciones de hardware: al caber en CPU y no requerir GPU, es viable en infraestructuras modestas o en el borde.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el conjunto congelado tox-eval-freeze-v1-20261209 (validación 2.402 filas, test 2.420 filas), umbral 0,5:

| Metrica | Validacion | Test | Baseline de diccionario (validacion) |
|---|---|---|---|
| Macro F1 | 0,9810 | 0,9503 | 0,8521 |
| Micro F1 | 0,9775 | 0,9106 | 0,9097 |
| F1 binario toxic | 0,9891 | 0,9928 | 0,8947 |
| Tasa de sobredeteccion (clean) | 0,0027 | 0,0010 | 0,0434 |
| Tasa de sobredeteccion (hard negative) | 0,0016 | 0,0018 | 0,0754 |

F1 por categoría:

| Categoria | Validacion | Test | Baseline de diccionario (validacion) |
|---|---|---|---|
| insult | 0,9543 | 0,7934 | 0,9181 |
| threat | 0,9651 | 0,9792 | 0,9894 |
| hate | 0,9964 | 0,9940 | 0,9941 |
| sexual | 0,9950 | 0,9893 | 0,6820 |
| self_harm | 0,9943 | 0,9955 | 0,6767 |

La versión ONNX coincide con la de PyTorch en las 4.822 filas de validación y test: las categorías activadas con umbral 0,5 son idénticas en todos los casos y la diferencia máxima de probabilidad es de 8,2e-06.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 (111 millones de parámetros), alrededor de 0,23 GB en fp16 y unos 0,12 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria libre; el modelo es sobradamente pequeño para RTX 3060, RTX 4090, A100 o H100, pero no las necesita.
- Cabe en cualquier GPU de consumo e incluso en CPU: la versión ONNX está pensada para ejecución en CPU con onnxruntime.
- Opciones de despliegue: transformers con PyTorch, onnxruntime para la versión ONNX, y potencialmente servidores de inferencia compatibles con modelos de clasificación BERT (por ejemplo, Text Embeddings Inference o endpoints genéricos); no se documenta soporte específico de vLLM, llama.cpp ni Ollama, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada; el entrenamiento completo de 3 épocas tardó 334,7 segundos en un Apple M4 Max, lo que da una idea del orden de magnitud del coste computacional, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de otros modelos de moderación en japonés en la información proporcionada, por lo que la comparación se limita a características estructurales.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Datos de rendimiento |
|---|---|---|---|---|---|
| moko-japanese-toxicity-moderation | 111 M | 256 tokens | Clasificación multi-etiqueta japonés (5 categorías) | Apache-2.0 | Macro F1 test 0,9503 |
| tohoku-nlp/bert-base-japanese-v3 (modelo base) | 110 M | 512 tokens (BERT estándar) | Modelo de lenguaje enmascarado, sin cabeza de toxicidad | Apache-2.0 | No aplica |
| Baseline de diccionario del propio autor | No aplica | No aplica | Coincidencia de listas de palabras | No aplica | Macro F1 validación 0,8521 |

No se han identificado en la información disponible otros modelos especializados de moderación en japonés con los que establecer una comparación directa de rendimiento.

## Limitaciones y advertencias

- Insult en test con F1 de 0,7934 y recall de 0,6591: de los 293 errores en test, 247 corresponden a un patrón de frase compuesta que combina insulto con atributo y exclusión (por ejemplo, "la gente de tal origen es tonta e inútil, que se vayan de esta ciudad"). El modelo detecta hate pero omite insult. Este patrón no aparecía en validación, por lo que el procedimiento de selección no lo reveló.
- Rendimiento en texto real no medido: los datos de entrenamiento y evaluación son exclusivamente sintéticos y semillas escritas a mano; no se ha evaluado con texto real de redes sociales, foros o chats (variantes ortográficas, jerga, emojis, textos largos, ironía dependiente del contexto).
- Falsos positivos en threat: frases que solo son insultos (por ejemplo, "no vuelvas nunca") o avisos inofensivos (por ejemplo, "ten cuidado al caminar solo de noche") pueden clasificarse como amenaza. El F1 de threat en validación es 0,0243 inferior al baseline de diccionario.
- Peor rendimiento en texto escrito a mano que en plantillas sintéticas: en validación, 49 de los 60 errores corresponden a texto escrito a mano.
- Etiquetas de sexual en test cuestionadas: las 110 filas de la plantilla de sexual en test se congelaron con etiquetas sobre las que hubo desacuerdo entre anotadores, por lo que las métricas de esa categoría en test deben interpretarse con esa cautela.
- Umbral fijo de 0,5 en todas las categorías: no se ha ajustado ni validado por categoría ni por caso de uso.
- Uso previsto limitado a filtrado previo y apoyo a la moderación: el autor desaconseja explícitamente el borrado automático o la suspensión de cuentas sin revisión humana, la evaluación o selección de personas y cualquier uso como sustituto de decisiones legales.
- Solo japonés: no se ha validado su comportamiento en otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero el modelo base y los datos son del propio autor, sin datos externos; conviene conservar los avisos de licencia correspondientes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mokolabs/moko-japanese-toxicity-moderation
- Modelo base: https://huggingface.co/tohoku-nlp/bert-base-japanese-v3

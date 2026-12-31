# horllaifee/naija-review-afroxlmr

## Resumen

Naija Review AfroXLMR es un modelo de clasificación de texto especializado en análisis de sentimiento de reseñas de productos nigerianas, en inglés y en pidgin nigeriano. Lo desarrolla el usuario horllaifee (equipo de 10 personas) como proyecto capstone de TechCrush AI y Machine Learning, y se publica en Hugging Face bajo el identificador `horllaifee/naija-review-afroxlmr`. Clasifica cada texto en tres clases: positivo, neutro o negativo.

El modelo parte de `Davlan/afro-xlmr-base`, un checkpoint basado en XLM-RoBERTa preentrenado sobre lenguas africanas, incluido el pidgin nigeriano, y se afina con 13.110 textos depurados procedentes de reseñas de Jumia, del conjunto AfriSenti de pidgin nigeriano y de reseñas de aplicaciones de Jumia y Jiji recogidas en Google Play. Con 278 millones de parámetros y una ventana de contexto escasa (la típica de XLM-R base, no documentada en la ficha), es relevante para equipos que necesitan moderación o análisis de opiniones en pidgin nigeriano, un idioma con muy pocos modelos afinados disponibles.

Su utilidad práctica es acotada: es un clasificador pequeño, desplegable en CPU o en GPU de consumo, con métricas publicadas sobre un conjunto de prueba de 2.622 textos (exactitud 0,765 global y 0,878 sobre reseñas de producto), pero con un rendimiento débil en la clase neutra (F1 de 0,47) y sin licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa), base `Davlan/afro-xlmr-base`, con cabeza de clasificación de secuencia |
| Parametros totales | 278.045.955 (según metadatos del Hub) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite cuantización estándar de transformers, no documentada por el autor) |
| Idiomas soportados | Inglés (`en`) y pidgin nigeriano (`pcm`) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería transformers; repo de 1,1 GB) |

## Arquitectura y entrenamiento

La arquitectura es un encoder de tipo XLM-RoBERTa (`xlm-roberta`) con una cabeza de clasificación de texto para tres clases (positivo, neutro, negativo). El checkpoint base, `Davlan/afro-xlmr-base`, es un modelo multilingüe preentrenado específicamente sobre lenguas africanas, lo que aporta cobertura del pidgin nigeriano antes del afinado. El afinado se realizó con Hugging Face Transformers y PyTorch.

Los datos de entrenamiento suman 13.110 textos tras la limpieza, procedentes de tres fuentes: reseñas de productos de Jumia Nigeria (`Yungnas18/jumia-sentiment` en GitHub), el conjunto AfriSenti de pidgin nigeriano (Muhammad et al., 2023) y reseñas de aplicaciones de Jumia y Jiji recopiladas por el equipo desde Google Play. El equipo corrigió 816 etiquetas en las reseñas de Jumia y de aplicaciones donde la puntuación por estrellas no coincidía con el texto. No se documenta el número de tokens, la composición exacta por clase ni si se empleó alguna técnica de optimización como RLHF o DPO (no aplicable habitualmente en clasificación).

## Capacidades

- Clasificación de sentimiento en tres clases (positivo, neutro, negativo) sobre reseñas de productos y textos breves.
- Comprensión de texto en inglés y en pidgin nigeriano.
- Inferencia de embeddings de texto vía text-embeddings-inference (compatible con endpoints del Hub, según las etiquetas del modelo).
- Procesamiento de entradas cortas de tipo reseña o tuit; no se documenta soporte de documentos largos.
- No dispone de generación de texto, tool calling, capacidades de agente, visión ni audio: es un modelo exclusivamente de clasificación.

## Casos de uso

- Moderación y análisis de opiniones en un marketplace nigeriano: clasificar automáticamente reseñas de productos en Jumia o Jiji en positivo, neutro y negativo para calcular puntuaciones de satisfacción por vendedor o categoría, aprovechando que el modelo está afinado directamente sobre ese dominio (exactitud de 0,878 en reseñas de producto).
- Monitorización de reseñas de aplicaciones en Google Play: agrupar el sentimiento de comentarios de apps de comercio electrónico en inglés y pidgin para detectar regresiones tras un lanzamiento; el modelo se entrenó con reseñas de apps de Jumia y Jiji.
- Enrutado de tickets de atención al cliente: usar la etiqueta negativa como señal para escalar quejas a un agente humano y priorizar colas, con inferencia barata en CPU dado el tamaño de 278 millones de parámetros.
- Investigación en procesamiento de lenguas africanas: servir como línea base afinada para pidgin nigeriano en tareas de análisis de sentimiento, comparando contra modelos multilingües genéricos.
- Análisis de percepción de marca en redes sociales: clasificar tuits y comentarios en pidgin nigeriano para estudios de opinión, teniendo en cuenta que el autor advierte de un rendimiento inferior en tuits frente a reseñas de producto (F1 ponderado de 0,709 en pidgin).
- Etiquetado asistido para construcción de datasets: preetiquetar grandes volúmenes de reseñas y revisar manualmente las clases de baja confianza, especialmente la clase neutra, que es la más difícil.
- Integración en pipelines de análisis de datos: embebido vía text-embeddings-inference o endpoints compatibles para puntuar lotes de reseñas de forma programática.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre un conjunto de prueba de 2.622 textos:

| Conjunto de prueba | Exactitud (Accuracy) | F1 |
|---|---|---|
| Reseñas de producto | 0,878 | 0,819 |
| Todos los textos | 0,765 | 0,688 |

F1 ponderado sobre los textos en pidgin nigeriano: 0,709.

No se han publicado resultados de benchmarks en la información disponible (no hay datos de MMLU, HumanEval, GSM8K ni comparaciones con otros modelos).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB de pesos (278 millones de parámetros), más overhead de activaciones para lotes pequeños; en fp16 aproximadamente 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; no requiere A100 ni H100. Modelos como RTX 3060, RTX 4090 o T4 son más que suficientes.
- Cabe holgadamente en GPU de consumo e incluso en CPU para lotes pequeños y moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (etiqueta `text-embeddings-inference` presente) y endpoints compatibles del Hub; la exportación a ONNX o llama.cpp no está documentada por el autor.
- Latencia y throughput estimados: no disponibles (no publicados); por el tamaño del modelo, la inferencia en CPU es viable para volúmenes moderados y en GPU para lotes grandes.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| horllaifee/naija-review-afroxlmr | 278 M | No disponible | en, pcm | No disponible | Afinado para sentimiento de reseñas nigerianas |
| Davlan/afro-xlmr-base | 278 M | No disponible | Lenguas africanas (incl. pcm) | No disponible en la información | Modelo base sin cabeza de clasificación de sentimiento |
| XLM-RoBERTa base | ~278 M | No disponible | Multilingüe (100 idiomas) | No disponible en la información | Multilingüe genérico, sin afinado específico en pidgin |
| AfriSenti (modelos de sentimiento en pidgin) | No disponible | No disponible | pcm | No disponible en la información | Conjunto de datos y modelos de referencia para sentimiento en lenguas africanas |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, cobertura idiomática y propósito.

## Limitaciones y advertencias

- La clase neutra es la más difícil: F1 de 0,47, y representa solo alrededor del 9 % de los datos de entrenamiento.
- El rendimiento baja en tuits en pidgin nigeriano frente a reseñas de producto; el F1 global (0,688) es notablemente inferior al de reseñas de producto (0,819).
- Licencia no declarada en la información disponible: antes de usar el modelo en producción o con fines comerciales hay que verificar los términos en el repositorio y los del modelo base `Davlan/afro-xlmr-base`.
- Sesgos conocidos no documentados por el autor; el modelo se entrenó con datos de comercio electrónico nigeriano, por lo que puede generalizar mal fuera de ese dominio.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador), pero sí de etiquetas erróneas en textos ambiguos o sarcásticos.
- La longitud máxima de contexto no está documentada en la ficha; conviene asumir la ventana estándar de XLM-R base y truncar reseñas largas.
- Solo cubre inglés y pidgin nigeriano; no se garantiza funcionamiento en otras lenguas africanas ni en variantes regionales no representadas.
- Proyecto capstone de un equipo de 10 personas con 39 descargas y 0 likes en el Hub: no hay evidencia de mantenimiento continuado ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/horllaifee/naija-review-afroxlmr
- Modelo base: https://huggingface.co/Davlan/afro-xlmr-base
- Aplicación de demostración: https://naija-review-analyser.streamlit.app/
- Código del proyecto: https://github.com/Horllaifee/tc9-group-ecommerce-project
- Conjunto de datos de referencia (Jumia): `Yungnas18/jumia-sentiment` en GitHub (sin URL directa en la información proporcionada)
- AfriSenti (Muhammad et al., 2023): sin URL directa en la información proporcionada

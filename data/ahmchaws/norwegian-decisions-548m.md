# ahmchaws/norwegian-decisions-548m

## Resumen

Norwegian Decisions 548M es un modelo de clasificación zero-shot especializado en noruego, desarrollado por el autor independiente ahmchaws bajo la librería propia `norwegian-decisions`. Resuelve un problema concreto: dado un texto en noruego (bokmål, nynorsk o dialectos) y un conjunto de opciones definidas por el usuario, devuelve una respuesta, una puntuación de confianza y una señal de derivación a revisión humana cuando la certeza es insuficiente. Está pensado para atención al cliente, consultas del sector público y secciones de comentarios.

Técnicamente es un ensemble de dos codificadores: un Borealis Embed (212M, encoder noruego bidireccional con contexto de 8.192 tokens) al que se le añadió una cabeza de decisión, y un laya-multilingual afinado con datos noruegos. Ambos leen el texto y el modelo promedia sus respuestas, reduciendo la confianza cuando discrepan. El total de parámetros es de 548.070.914.

Su relevancia radica en combinar tres modos de consulta (elección entre opciones, sí/no y puntuación) en un único modelo rápido (unos 37 ms para 10 preguntas en una GPU), con abstención calibrada y soporte nativo de noruego, un idioma con pocos recursos frente al inglés. La licencia es propietaria (nb-license-1.0), lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de dos encoders transformer (Borealis Embed 212M con cabeza de decisión + laya-multilingual afinado) |
| Parametros totales | 548.070.914 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | nb (bokmål), nn (nynorsk), no, en |
| Licencia | nb-license-1.0 (propietaria, license: other) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Borealis Embed, un encoder noruego bidireccional de 212M parámetros que lee hasta 8.192 tokens (frente a los 512 de modelos anteriores como NB-BERT) y cubre bokmål, nynorsk, sueco, danés e inglés. Sobre él se añadió una cabeza de decisión inspirada en la de Laya, entrenada con preguntas en noruego. En paralelo, se afinó laya-multilingual con el mismo conjunto de preguntas noruegas. En inferencia, ambos componentes leen el texto y el modelo promedia sus respuestas; cuando discrepan, la confianza baja.

El entrenamiento se realizó sobre un conjunto de 2.944 preguntas de práctica generadas con IA, que se usaron también para calibrar la confianza. El autor advierte que esas preguntas solo sirven para comparar los componentes entre sí, no como evaluación independiente. No se detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo RLHF o DPO. La innovación principal es el mecanismo de ensemble con abstención: el campo `route` pasa a `review` cuando la confianza cae por debajo del umbral configurable (0,80 por defecto), y `route_reason` indica `low_confidence` o `truncated` si el texto excedió la ventana.

## Capacidades

- Clasificación zero-shot por elección entre opciones definidas por el usuario, con descripciones en lenguaje natural para cada opción.
- Clasificación binaria sí/no, con mejora si se especifica el significado de cada valor.
- Puntuación ordinal sobre una lista de niveles (por ejemplo, gravedad de una incidencia).
- Salida de confianza calibrada y conjunto de predicción (`prediction_set`) con las respuestas aún posibles.
- Abstención y enrutamiento a revisión humana mediante umbral configurable (`model.threshold`).
- Procesamiento por lotes (`decide_batch`) para múltiples textos y preguntas.
- Multilingüe limitado: noruego en sus variantes bokmål y nynorsk, más inglés.
- No es un modelo generativo: no produce texto libre, solo etiquetas, puntuaciones y metadatos de decisión.

## Casos de uso

- Enrutamiento de tickets de atención al cliente: clasificar mensajes entrantes en equipos (por ejemplo, Svindel, Kort, Lån) con una sola llamada y derivar a revisión humana los casos con confianza baja, gracias al campo `route`.
- Moderación de secciones de comentarios: filtrar y etiquetar comentarios con preguntas sí/no y puntuaciones de gravedad, aprovechando la ventana de 8.192 tokens para hilos largos.
- Triaje de consultas del sector público: ordenar solicitudes por urgencia mediante el modo de puntuación ordinal y priorizar las más críticas.
- Filtrado y etiquetado en pipelines de datos: procesar lotes de textos noruegos con `decide_batch` para asignar categorías sin entrenamiento adicional.
- Detección de intención de reembolso o cancelación: usar preguntas booleanas con definición explícita de sí y no para marcar casos que requieren acción inmediata.
- Análisis de encuestas y feedback: puntuar el grado de insatisfacción de clientes sobre una escala y agregar resultados para informes.
- Clasificación en entornos con restricciones de latencia: con unos 37 ms para 10 preguntas en una GPU, encaja en servicios de respuesta casi en tiempo real.

## Benchmarks y rendimiento

Los resultados publicados se presentan en gráficas en la model card; los datos numéricos concretos disponibles son los siguientes.

| Prueba | Resultado |
|---|---|
| Preguntas de práctica (2.944), Borealis con cabeza de decisión | 83,3 % correctas; 3,5 % de errores con al menos 90 % de confianza |
| Preguntas de práctica (2.944), Laya con más noruego | 83,2 % correctas; 3,0 % de errores con al menos 90 % de confianza |
| Preguntas de práctica (2.944), ensemble | 85,0 % correctas; 1,3 % de errores con al menos 90 % de confianza |
| 1.000 mensajes bancarios en inglés, 10 opciones | 82,6 % correctas (frente a 74,1 % de laya-multilingual) |

El autor indica que bge-m3-zeroshot-v2.0, de tamaño similar, obtiene mejores resultados en varias de las pruebas independientes, mientras que frente a su versión de licencia comercial el modelo es mejor en 7 de 11 pruebas. No se proporcionan cifras detalladas de MMLU, HumanEval ni GSM8K, que no aplican a este tipo de modelo.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 548M parámetros en safetensors, el repo ocupa 1,1 GB, por lo que la inferencia en fp32 rondaría los 2,2 GB y en fp16 unos 1,1 GB, sin contar overhead.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el autor mide unos 37 ms para 10 preguntas en una GPU sin especificar el modelo.
- Cabe en GPU de consumo: sí, previsiblemente en GTX 1660, RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: la librería propia `norwegian-decisions` (instalable desde el wheel del repo); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 37 ms para un lote de 10 preguntas en una GPU; el throughput por segundo no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Norwegian Decisions 548M | 548M | 8.192 | Ensemble zero-shot con abstención, noruego | nb-license-1.0 (propietaria) | Hugging Face |
| bge-m3-zeroshot-v2.0 | Tamaño similar (no especificado) | no disponible | Clasificación zero-shot multilingüe | no disponible | Hugging Face (MoritzLaurer) |
| laya-multilingual | no disponible | no disponible | Clasificación zero-shot multilingüe | no disponible | Hugging Face |
| NB-BERT | no disponible | 512 | Encoder noruego (no clasificador zero-shot directo) | no disponible | Hugging Face |

El autor reconoce que bge-m3-zeroshot-v2.0 supera a este modelo en varias pruebas independientes, pero argumenta que Norwegian Decisions es preferible cuando se necesitan muchas preguntas rápidas, puntuaciones y sí/no en un solo modelo, y señal de derivación a humano.

## Limitaciones y advertencias

- El modelo juzga lo que el texto dice de forma explícita; a menudo falla ante significados implícitos como amenazas veladas o fraude no nombrado, y puede estar seguro y equivocado.
- No debe usarse por sí solo para detectar amenazas, fraude o riesgo: el autor lo desaconseja explícitamente.
- Licencia propietaria nb-license-1.0 (license: other), con condiciones comerciales que deben revisarse en el archivo LICENSE antes de cualquier uso en producción.
- Riesgo de truncamiento en textos de más de 8.192 tokens, señalizado mediante `route_reason: truncated`.
- Cobertura lingüística limitada a noruego (bokmål, nynorsk) e inglés; no se declaran otros idiomas.
- El conjunto de calibración fue generado con IA y no constituye una evaluación independiente; los resultados de las pruebas independientes se publican solo como gráficas en la model card.
- El autor señala que no comparó otros encoders entrenados de la misma forma, por lo que un lector distinto o mayor podría dar mejores resultados.
- Modelo con 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria conocida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ahmchaws/norwegian-decisions-548m
- Cuaderno de prueba en Google Colab: https://colab.research.google.com/#fileId=https%3A//huggingface.co/ahmchaws/norwegian-decisions-548m/blob/main/try_it.ipynb
- Resultados completos de evaluación: https://huggingface.co/ahmchaws/norwegian-decisions-548m/blob/main/evaluation/RESULTS.md
- Modelo comparable bge-m3-zeroshot-v2.0: https://huggingface.co/MoritzLaurer/bge-m3-zeroshot-v2.0

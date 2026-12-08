# Aro231/emotion-in-dialogue

## Resumen

DistilRoBERTa for emotion in dialogue es un modelo de clasificación de texto desarrollado por Aro231, un ajuste fino del checkpoint `distilbert/distilroberta-base` orientado a la detección de emociones en intervenciones conversacionales. Resuelve un problema concreto: asignar una de siete etiquetas emocionales (neutral, anger, disgust, fear, joy, sadness, surprise) a cada turno de un diálogo, con la opción de incorporar los dos turnos previos como contexto. Es relevante para aplicaciones de interacción humano-robot y análisis conversacional donde la emoción del interlocutor condiciona la respuesta del sistema.

El modelo se entrenó sobre el corpus DailyDialog (Li et al., 2017), un conjunto de diálogos escritos en inglés, y se distribuye con licencia MIT, lo que facilita su integración en productos comerciales. Con 82,1 millones de parámetros y un repositorio de 0,7 GB, es un modelo compacto que puede ejecutarse en CPU o en GPU de gama baja, lo que lo hace adecuado para despliegues con requisitos de latencia estrictos o entornos con recursos limitados.

La arquitectura subyacente es RoBERTa destilada, un transformer encoder-only con 6 capas y atención bidireccional, adaptado aquí como clasificador de secuencias. La ventana de contexto efectiva está limitada por la longitud máxima del tokenizador de RoBERTa (512 tokens), aunque en la práctica el modelo se usa con intervenciones cortas más dos turnos de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (DistilRoBERTa, 6 capas) |
| Parametros totales | 82.123.783 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite del tokenizador RoBERTa); uso práctico con 2 turnos previos |
| Tipos de cuantizacion | no disponible (repo con safetensors y ONNX; cuantización no documentada) |
| Idiomas soportados | en (inglés) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de `distilbert/distilroberta-base`, una versión destilada de RoBERTa con 6 capas, 12 cabezas de atención y dimensión oculta de 768. Sobre ese encoder se añade una cabeza de clasificación lineal para 7 clases. La innovación principal no está en la arquitectura, sino en el tratamiento del contexto: los turnos previos se concatenan con el separador `</s>` y se pasan como primer segmento, mientras que la intervención objetivo ocupa el segundo segmento. Así, el modelo aprende a condicionar la etiqueta emocional del turno actual sobre el histórico inmediato.

El entrenamiento se realizó durante 3 épocas con learning rate 3e-5, batch size 32, 10% de warm-up, entropía cruzada ponderada por clase y semilla 42, seleccionando el mejor checkpoint por pérdida de validación. El corpus es DailyDialog, con 7.740 intervenciones en el conjunto de test. No se documenta el número total de tokens de entrenamiento ni si hubo una fase de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, no se aplican técnicas de alineación por preferencias.

## Capacidades

- Clasificación de emociones en 7 clases: neutral, anger, disgust, fear, joy, sadness, surprise.
- Uso opcional de los dos turnos previos como contexto conversacional.
- Procesamiento de texto en inglés escrito.
- Integración con la pipeline `text-classification` de Transformers, incluyendo `top_k=None` para obtener la distribución completa sobre las 7 clases.
- Exportación a ONNX para inferencia optimizada.
- Compatibilidad con Text Embeddings Inference (TEI) y endpoints compatibles, según los tags del repositorio.
- No soporta tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Análisis de conversaciones de atención al cliente: clasificar la emoción de cada turno del usuario para enrutar casos de frustración o anger a agentes humanos, usando el contexto de los dos turnos previos para desambiguar intervenciones cortas como "ya" o "vale".
- Interacción humano-robot: dotar a un robot social de una señal emocional por turno que module la respuesta (tono, ritmo, elección de plantilla), aprovechando el bajo coste computacional del modelo para inferencia en tiempo real.
- Moderación de comunidades: detectar anger o disgust en hilos de foro y priorizar la revisión humana, con la ventaja de que el modelo es lo bastante pequeño para procesar grandes volúmenes en CPU.
- Etiquetado de corpus conversacionales: preanotar diálogos con emociones para su posterior revisión manual, reduciendo el coste de anotación en proyectos de investigación lingüística.
- Análisis de satisfacción en encuestas abiertas: clasificar respuestas de texto libre en encuestas de producto o servicio, agregando la distribución de emociones por segmento.
- Investigación en psicología computacional: estudiar la dinámica emocional en diálogos con una herramienta reproducible y de licencia permisiva, integrable en pipelines de análisis estadístico.
- Sistemas de diálogo con memoria emocional: mantener un estado afectivo del usuario a lo largo de la conversación combinando las predicciones por turno, útil en asistentes de salud mental o acompañamiento.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto de test de DailyDialog (7.740 intervenciones):

| Metrica | Valor |
|---|---|
| Accuracy | 0,778 |
| Macro-F1 (7 clases) | 0,422 |
| Macro-F1 (6 emociones, sin neutral) | 0,348 |

F1 por clase: neutral 0,87; joy 0,59; anger 0,34; surprise 0,33; disgust 0,30; sadness 0,30; fear 0,23.

No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,35 GB en FP32 (82 M de parámetros) y alrededor de 0,2 GB en FP16; el repositorio completo ocupa 0,7 GB por incluir safetensors y ONNX.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; funciona correctamente en RTX 3060, RTX 4090, A100 y H100, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en cualquier GPU de consumo e incluso en CPU: la inferencia en CPU es viable para lotes pequeños y despliegues de bajo throughput.
- Opciones de despliegue: Transformers (pipeline `text-classification`), ONNX Runtime, Text Embeddings Inference (TEI) y endpoints compatibles.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos en GPU y de decenas de milisegundos en CPU para secuencias cortas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aro231/emotion-in-dialogue | 82,1 M | 512 tokens | Clasificación de emociones en diálogo (7 clases) | MIT | Hugging Face |
| distilbert-base-uncased-finetuned-emotion | ~66 M | 512 tokens | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación de emociones (7 clases) | MIT | Hugging Face |

La comparación con estos modelos es orientativa: no se dispone de resultados de benchmarks comparativos en la información proporcionada, por lo que no es posible afirmar superioridad en rendimiento. La diferencia principal del modelo de Aro231 es el uso explícito de contexto conversacional (dos turnos previos), ausente en los otros dos.

## Limitaciones y advertencias

- El corpus de entrenamiento es inglés escrito (DailyDialog), no habla espontánea; el rendimiento en interacción humano-robot o en transcripciones de voz puede ser inferior.
- Las emociones fear y disgust son raras en los datos de entrenamiento y se reconocen con F1 bajo (0,23 y 0,30 respectivamente).
- El macro-F1 de 0,422 sobre 7 clases indica un desequilibrio notable: el modelo es fiable en neutral y joy, pero débil en el resto.
- Los resultados provienen de una única semilla (42), sin intervalos de confianza ni validación cruzada.
- Riesgo de alucinación no aplicable en sentido estricto (es un clasificador, no un generador), pero sí de falsos positivos y negativos en la etiqueta asignada.
- Limitación idiomática: solo inglés; no se ha evaluado en castellano ni en otros idiomas.
- La licencia MIT permite uso comercial sin restricciones adicionales, pero el autor advierte explícitamente que el reconocimiento de emociones no debe usarse para tomar decisiones sobre personas sin su conocimiento y consentimiento.
- Para producción, conviene calibrar los umbrales por clase y monitorizar el sesgo en subgrupos demográficos, ya que no se documenta ninguna evaluación de equidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Aro231/emotion-in-dialogue
- Repositorio de código y experimentos: https://github.com/dioarooj/emotion-in-dialogue
- Modelo base: https://huggingface.co/distilbert/distilroberta-base
- Dataset DailyDialog: https://huggingface.co/datasets/li2017dailydialog/daily_dialog

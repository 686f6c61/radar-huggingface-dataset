# davebulaval/MeaningBERT-polarity

## Resumen

MeaningBERT-polarity es la cabeza de polaridad de la escala con signo propuesta en el artículo *Unrelated Is Not Opposed: A Signed Scale for Meaning Preservation*, desarrollado por davebulaval en el marco del proyecto MeaningBERT. Se trata de un clasificador de pares de frases en tres clases (`entailment`, `neutral`, `contradiction`) construido sobre DeBERTa-v3-large con `DebertaV2ForSequenceClassification`, entrenado bajo la condición AUG+LEX, que el artículo identifica como la cabeza recomendada.

El modelo no produce por sí solo una puntuación de preservación de significado: se combina con un checkpoint de MeaningBERT v2 que aporta la magnitud (0-100) y esta cabeza aporta la polaridad mediante `magnitude × (1 − 2·p_contra)`, donde `p_contra` es la probabilidad softmax de la clase `contradiction`. Resuelve el problema de distinguir entre una paráfrasis que preserva el significado y una que lo invierte, algo que una escala de magnitud sola no puede capturar.

Es relevante para tareas de evaluación de resúmenes y paráfrasis donde la contradicción debe penalizarse de forma explícita. El repositorio contiene únicamente la semilla 42 de los 10 entrenamientos del artículo, con 435 millones de parámetros y un tamaño de repositorio de 0,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3-large (`DebertaV2ForSequenceClassification`) |
| Parametros totales | 435.064.835 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Tarea | Clasificacion de pares de frases en 3 clases (entailment, neutral, contradiction) |
| Etiquetas | 0 = entailment, 1 = neutral, 2 = contradiction |
| Libreria | transformers |
| Tamano del repositorio | 0,9 GB |

## Arquitectura y entrenamiento

El modelo es un encoder transformer DeBERTa-v3-large adaptado como clasificador de secuencias para pares de frases (NLI). La cabeza de clasificacion produce tres logits correspondientes a `entailment`, `neutral` y `contradiction`. La puntuacion final de polaridad se obtiene como `magnitude × (1 − 2·p_contra)`, combinando la magnitud de un checkpoint MeaningBERT v2 con la probabilidad de contradiccion de esta cabeza.

El entrenamiento se realizo bajo la condicion AUG+LEX, descrita en el articulo como la configuracion recomendada para la cabeza de polaridad. El repositorio publica unicamente la semilla 42, que segun la model card es la primera semilla y no fue seleccionada en funcion de los resultados. Las cifras reportadas en el articulo corresponden a la media y desviacion tipica sobre 10 semillas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Clasificacion de pares de frases en tres clases: implicacion, neutralidad y contradiccion.
- Deteccion de contradicciones entre dos textos, incluidas negaciones y cambios de polaridad.
- Calculo de la componente de polaridad de una escala de preservacion de significado con signo, combinada con MeaningBERT v2.
- Soporte de inferencia mediante la libreria `transformers` (`AutoTokenizer`, `AutoModelForSequenceClassification`).
- Compatibilidad con Text Embeddings Inference y endpoints compatibles segun los tags del Hub.
- Idioma: exclusivamente ingles.
- No dispone de generacion de texto, tool calling, capacidades de agente, vision ni audio.

## Casos de uso

- Evaluacion de resumenes automaticos: el modelo detecta cuando un resumen contradice el documento fuente, penalizando con puntuacion negativa los casos en los que el resumen invierte el significado aunque mantenga el tema.
- Validacion de parafrasis en pipelines de aumento de datos: permite filtrar pares generados que no preservan el significado y evitar introducir ejemplos contradictorios en el corpus de entrenamiento.
- Control de calidad en sistemas de respuesta a preguntas: comparar la respuesta generada con la evidencia recuperada y marcar como invalidas aquellas respuestas que contradicen la fuente.
- Deteccion de negaciones en textos clinicos o legales: identificar pares de frases donde un cambio de negacion altera el significado, algo critico en dominios donde "no administrar" frente a "administrar" es determinante.
- Verificacion de consistencia en bases de conocimiento: comprobar si una nueva afirmacion contradice una entrada existente antes de incorporarla.
- Evaluacion de traducciones o reformulaciones: medir la preservacion de significado con signo, distinguiendo entre una reformulacion fiel y una que invierte el sentido.
- Filtrado de datos sinteticos: descartar pares de instruccion-respuesta donde la respuesta contradice la instruccion original.

## Benchmarks y rendimiento

Los resultados publicados en el articulo corresponden a la condicion AUG+LEX, media y desviacion tipica sobre 10 semillas. El repositorio contiene solo la semilla 42.

| Metrica | Valor (media ± std, 10 semillas) |
|---|---|
| macro-F1 | 90,89 ± 0,14 |
| Contradicciones de SICK puntuadas por debajo de cero | 87,82 ± 0,85 % |
| Correlacion r | 0,72 ± 0,02 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos en formato de tabla.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 1,7 GB para los 435 millones de parametros, mas el overhead de activaciones.
- En fp16/bf16: aproximadamente 0,9 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para inferencia en fp16; A100, H100 o RTX 4090 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060 o superiores con 4 GB o mas de VRAM en fp16.
- Opciones de despliegue: `transformers` en Python, Text Embeddings Inference (TEI) y endpoints compatibles con el Hub. No se indica soporte explicito de llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MeaningBERT-polarity | 435 M | No disponible | Clasificacion NLI de 3 clases (polaridad) | MIT | Hugging Face |
| DeBERTa-v3-large NLI | 435 M | No disponible | Clasificacion NLI de 3 clases | MIT | Hugging Face |
| MeaningBERT v2 | No disponible | No disponible | Puntuacion de preservacion de significado (magnitud) | No disponible | Hugging Face / GitHub |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada mas alla de la referencia al checkpoint MeaningBERT v2 con el que se combina.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente en ingles; su uso en otros idiomas no esta respaldado por la informacion disponible.
- El repositorio contiene solo la semilla 42, no seleccionada por resultados; el rendimiento individual puede diferir de las cifras medias del articulo.
- El modelo no produce la puntuacion final por si solo: requiere combinarse con un checkpoint MeaningBERT v2 para obtener la magnitud.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificacion erronea en pares ambiguos o con negaciones complejas.
- La longitud maxima de contexto no esta documentada en la informacion proporcionada; debe respetarse el limite del tokenizador de DeBERTa-v3-large.
- Licencia MIT: permite uso comercial sin restricciones adicionales conocidas, aunque se recomienda conservar el aviso de copyright.
- No se han documentado sesgos especificos en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/davebulaval/MeaningBERT-polarity
- Codigo y scripts de entrenamiento: https://github.com/GRAAL-Research/MeaningBERT
- Articulo de referencia: *Unrelated Is Not Opposed: A Signed Scale for Meaning Preservation* (referenciado en la model card; no se proporciona URL directa en la informacion disponible)

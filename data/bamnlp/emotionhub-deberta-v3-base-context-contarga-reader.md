# bamnlp/emotionhub-deberta-v3-base-context-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-context-contarga-reader` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) como parte del proyecto EmotionHub disponible en emotionanalysis.de. Se trata de un ajuste fino del modelo base `microsoft/deberta-v3-base`, un transformer encoder de 184 millones de parámetros, especializado en predecir las emociones y valoraciones de un receptor de argumentos en un marco textual fijo y controlado.

El modelo resuelve una tarea muy concreta: dado un texto que describe una situación argumentativa (quién presenta el argumento, sobre qué tema, cuál es la postura del receptor y su familiaridad con el tema), predice qué emociones experimenta ese receptor. Emplea una formulación multi-etiqueta con umbrales calibrados por emoción, de modo que un mismo texto puede activar varias emociones simultáneamente. Las etiquetas cubren ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.

Su relevancia es acotada pero específica: forma parte de la infraestructura de investigación del corpus ContArgA (LREC 2026) y está diseñado exclusivamente para textos en el marco fijo definido por los autores. No es un modelo de propósito general; su utilidad reside en pipelines de análisis emocional contextualizado en estudios de argumentación y en la evaluación de la percepción emocional del receptor de un argumento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2, base model: microsoft/deberta-v3-base) |
| Parametros totales | 184.428.296 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenado con max_length=256 en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos en float16) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (repo de 0.4 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de `microsoft/deberta-v3-base`, un transformer encoder con atención desacoplada (disentangled attention) y mecanismo de atención relativa, del que hereda sus 184 millones de parámetros. La cabeza de clasificación es multi-etiqueta: se aplica una sigmoide sobre los logits para obtener una probabilidad independiente por cada una de las ocho emociones, en lugar de una softmax sobre clases mutuamente excluyentes.

El entrenamiento se realizó sobre el corpus Context-ContArgA (reader), descrito en Greschner, Weber y Klinger (2026), "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus" (LREC). Se usó la semilla 13 y los pesos se publican en float16. Los umbrales de decisión por emoción están calibrados y almacenados en el fichero `card.json`: anger 0.25, disgust 0.25, fear 0.40, joy 0.30, sadness 0.45, surprise 0.15, shame_guilt 0.50, trust 0.45. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo etapas de RLHF o DPO (poco probable en un encoder de clasificación).

## Capacidades

- Clasificación multi-etiqueta de emociones (ocho clases) sobre textos en inglés.
- Predicción de emociones y valoraciones del receptor de un argumento en un marco textual fijo.
- Aplicación de umbrales calibrados por emoción para decidir qué etiquetas activar; si ninguna alcanza su umbral, se devuelve la más probable.
- Procesamiento de lotes de textos con tokenización y truncado a una longitud máxima configurable (el ejemplo usa 256).
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento agéntico.
- No soporta visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis emocional en estudios de argumentación: el modelo permite estimar la reacción emocional de un receptor ante un argumento descrito en el marco fijo, útil para investigar cómo la postura previa y la familiaridad con el tema modulan la respuesta afectiva.
- Evaluación de corpus de percepción argumentativa: se puede aplicar sobre el corpus ContArgA u otros conjuntos anotados con el mismo esquema para obtener predicciones automáticas y compararlas con anotaciones humanas.
- Investigación en psicología y comunicación: permite generar hipótesis sobre qué combinaciones de tema, postura y familiaridad producen emociones como trust o shame_guilt en el receptor.
- Filtrado y enriquecimiento de datasets: dado un conjunto de descripciones argumentativas en el marco fijo, el modelo añade etiquetas emocionales multi-etiqueta que pueden usarse como variables en análisis posteriores.
- Prototipado de sistemas de análisis de opinión contextualizada: sirve como componente de un pipeline que, tras estructurar un argumento en el marco requerido, obtiene un vector de probabilidades emocionales.
- Docencia y experimentación con modelos de clasificación emocional: su licencia CC BY 4.0 y su tamaño moderado (0.4 GB) lo hacen adecuado para prácticas y replicaciones académicas.
- Evaluación comparativa de modelos emocionales: puede usarse como baseline especializado en el dominio argumentativo frente a clasificadores emocionales genéricos.

## Benchmarks y rendimiento

El único dato de rendimiento publicado en la información disponible es la macro-F1 de validación: 0,284. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, y no procede inventarlos.

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.284 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un encoder de 184 millones de parámetros en float16, los pesos ocupan aproximadamente 0,37 GB; con activaciones y overhead de tokenización, la inferencia cabe holgadamente en menos de 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia por lotes sin problemas. Para lotes grandes, una A100 o H100 no aporta ventajas significativas dado el tamaño del modelo.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (como en el ejemplo de la model card), text-embeddings-inference (el tag `text-embeddings-inference` está presente), endpoints compatibles, y potencialmente ONNX u otras rutas de exportación no documentadas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-context-contarga-reader | 184 M | no disponible | Clasificación emocional multi-etiqueta en marco argumentativo fijo | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens (estándar del base) | Modelo base, sin cabeza emocional | MIT | Hugging Face |
| Clasificadores emocionales genéricos (p. ej. roberta-base-go_emotions) | ~125 M | 512 tokens | Clasificación emocional general (28 etiquetas en GoEmotions) | MIT / otras | Hugging Face |

La comparación directa con clasificadores emocionales genéricos no es del todo equivalente: este modelo está especializado en un marco textual muy restringido y en ocho emociones concretas, mientras que los clasificadores genéricos operan sobre texto libre. No se dispone de datos de rendimiento comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo debe aplicarse a textos en el marco fijo exacto definido por los autores; usarlo con texto libre produce predicciones no fiables.
- El rendimiento es modesto: macro-F1 de validación de 0,284, lo que indica una capacidad limitada para predecir correctamente las emociones en todas las clases.
- Solo soporta inglés; no hay capacidades multilingües.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de predicciones erróneas o sobreconfiadas en textos fuera de distribución.
- Los umbrales por emoción están calibrados para este corpus y este marco; recalibrarlos para otros dominios requeriría datos anotados adicionales.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los trabajos de los corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- No se documentan sesgos específicos en la información disponible, aunque al entrenarse sobre un corpus académico concreto puede heredar sesgos de ese dataset.
- El número de descargas (2) y likes (0) sugiere un modelo muy reciente y con poca validación externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-context-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Proyecto EmotionHub: https://www.emotionanalysis.de/
- Referencia del corpus: Greschner, Weber, Klinger (2026). "Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus". LREC. (sin URL directa en la información disponible)

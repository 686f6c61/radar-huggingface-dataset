# dvschan/swedish-grammaticality-scorer

## Resumen

El Swedish grammaticality scorer es un modelo de clasificación de texto ajustado a partir de `AI-Sweden-Models/ModernBERT-large`, desarrollado por el usuario dvschan. Su función es puntuar la calidad gramatical de texto en sueco con un valor continuo entre 0 (deficiente) y 1 (correcto), mediante una única salida de regresión. Resuelve el problema de evaluar automáticamente la corrección gramatical de oraciones en sueco, algo útil para filtrar corpus, evaluar sistemas de generación de texto o corregir errores.

El modelo cuenta con 395.832.321 parámetros y una ventana de contexto de 256 tokens, según el ejemplo de uso de la model card. Está publicado bajo licencia Apache 2.0 y solo soporta sueco. Es relevante porque el sueco dispone de pocos recursos específicos para evaluación gramatical automática, y este modelo ofrece una alternativa ligera (1,6 GB en safetensors) que puede ejecutarse con `transformers` y es compatible con Text Embeddings Inference.

La model card advierte de que la calibración es obligatoria: el modelo se entrenó con MSE sobre el logit crudo, por lo que sin aplicar `calibration.json` las puntuaciones se concentran cerca de 0,7. Con la calibración `sigmoid(a * logit + b)`, con a = 5,29 y b = -2,62, se obtiene la escala 0 a 1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), con cabeza de clasificación de regresión |
| Parametros totales | 395.832.321 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (según el ejemplo de uso; no se especifica máximo arquitectónico) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | sueco (sv) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `AI-Sweden-Models/ModernBERT-large`, un encoder transformer de tipo ModernBERT con 395 millones de parámetros, al que se le añade una cabeza de clasificación con una única salida de regresión. Se entrenó con error cuadrático medio (MSE) sobre el logit crudo, lo que motiva la necesidad de calibración posterior mediante los parámetros a y b del fichero `calibration.json`.

Los datos de entrenamiento consisten en 8.325 pares limpio/corrupto construidos a partir de 10.000 oraciones de Wikipedia en sueco, más 478 ejemplos iniciales (starter), sumando 17.128 filas en total. Cada par contiene una oración limpia y una copia con entre 1 y 3 errores generados por reglas. Las reglas de error cubren nueve categorías: género del artículo, definitud, orden verbo-segundo, orden de palabras, deleción, duplicación, `de`/`dem`, forma verbal y ortografía. Los conjuntos de validación y test sintético tienen 922 y 926 filas respectivamente, publicados en el dataset `dvschan/swedish-grammaticality`. Las 478 filas iniciales no se redistribuyen por falta de licencia declarada. No se menciona el uso de RLHF ni DPO; el entrenamiento es supervisado con MSE.

## Capacidades

- Puntuación de gramaticalidad en sueco: devuelve un valor continuo entre 0 y 1 para una oración o fragmento de texto.
- Detección de errores gramaticales cubiertos por las nueve reglas: género del artículo, definitud, orden verbo-segundo, orden de palabras, deleción, duplicación, `de`/`dem`, forma verbal y ortografía.
- Clasificación de texto con una única salida de regresión (pipeline `text-classification`).
- Uso como filtro de calidad de corpus en sueco, ordenando oraciones por puntuación.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multimodales (visión, audio) ni modo de pensamiento.
- Capacidad multilingüe limitada al sueco; no se declaran otros idiomas.

## Casos de uso

- Filtrado de corpus en sueco: puntuar oraciones de un corpus (por ejemplo, web scrapeada o generada sintéticamente) y descartar las que queden por debajo de un umbral, usando el script `predict.py` sobre ficheros JSONL.
- Evaluación de sistemas de generación de texto en sueco: comparar la gramaticalidad media de las salidas de distintos modelos o versiones mediante la puntuación calibrada.
- Control de calidad en traducción automática: detectar traducciones al sueco con errores gramaticales antes de publicarlas, aprovechando la detección de orden de palabras y formas verbales.
- Preprocesado para entrenamiento de modelos de lenguaje en sueco: limpiar datasets de instrucciones o de continuación de texto, eliminando ejemplos mal formados.
- Corrección ortográfica y gramatical asistida: usar la puntuación como señal para priorizar oraciones candidatas a revisión humana en herramientas de edición.
- Investigación en adquisición de segundas lenguas: analizar la evolución de la gramaticalidad en textos de aprendices de sueco, aunque con la cautela de que los errores sintéticos no reflejan del todo los errores reales.
- Monitorización de contenido generado por usuarios: detectar automáticamente textos en sueco con baja calidad gramatical en foros o comentarios.

## Benchmarks y rendimiento

| Conjunto de test | Spearman | ROC-AUC |
|---|---|---|
| Starter, 120 filas | 0,686 | 0,891 |
| Sintético, 926 filas | 0,849 | 0,952 |

Spearman mide la concordancia de ranking entre -1 y 1 e ignora los valores absolutos de las puntuaciones. ROC-AUC es el área bajo la curva ROC. El propio autor advierte de que el resultado sintético es optimista, ya que los errores sintéticos son más limpios que los errores reales de aprendices.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB en fp32 para los pesos (395 M de parámetros); en fp16 o bf16 bajaría a unos 0,8 GB, aunque no se publican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; cabe en tarjetas de consumo como RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- Cabe en GPU de consumo: sí, con holgura.
- Opciones de despliegue: `transformers` con `AutoModelForSequenceClassification`, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), y en general cualquier runtime que soporte safetensors y la arquitectura ModernBERT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| dvschan/swedish-grammaticality-scorer | 395,8 M | 256 tokens (según ejemplo) | Regresión de gramaticalidad en sueco | apache-2.0 | Hugging Face |
| AI-Sweden-Models/ModernBERT-large (base) | 395 M | no disponible | Encoder general en sueco/inglés | no disponible en la información | Hugging Face |
| Otros correctores gramaticales para sueco | no disponible | no disponible | Corrección/gramaticalidad | no disponible | no disponible |

No se dispone de información sobre modelos comparables específicos de gramaticalidad en sueco en la documentación proporcionada.

## Limitaciones y advertencias

- La calibración es obligatoria: sin aplicar `calibration.json`, las puntuaciones se concentran cerca de 0,7 y pierden interpretabilidad absoluta, aunque mantienen el ranking.
- Las nueve reglas de error cubren un espectro limitado; los errores de artículo y de orden verbo-segundo son raros en los datos de entrenamiento, por lo que su detección es menos fiable.
- Los errores sintéticos son más limpios que los errores reales de aprendices, por lo que el rendimiento en texto real será inferior al del test sintético (Spearman 0,849, ROC-AUC 0,952).
- Las entradas muy cortas puntúan bajo: "Hej." obtiene 0,66, porque todas las oraciones de entrenamiento tienen al menos seis palabras.
- Solo soporta sueco; no se declaran otros idiomas.
- Ventana de contexto de 256 tokens en el ejemplo de uso; textos más largos se truncan.
- Riesgo de alucinación no aplicable en sentido estricto (es un modelo de regresión, no generativo), pero sí puede producir puntuaciones poco fiables en dominios alejados de Wikipedia.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base `AI-Sweden-Models/ModernBERT-large`.
- El conjunto de 478 ejemplos iniciales no se redistribuye por falta de licencia declarada, lo que limita la reproducibilidad completa del entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dvschan/swedish-grammaticality-scorer
- Dataset: https://huggingface.co/datasets/dvschan/swedish-grammaticality
- Repositorio con `predict.py`: https://github.com/dvschandraprasad/swedish-grammar-scorer/blob/main/predict.py
- Modelo base: https://huggingface.co/AI-Sweden-Models/ModernBERT-large

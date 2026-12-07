# bamnlp/emotionhub-xlmr-base-full-blogs-aman-writer

## Resumen

`bamnlp/emotionhub-xlmr-base-full-blogs-aman-writer` es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) del modelo base `FacebookAI/xlm-roberta-base` sobre el corpus Blogs de Aman y Szpakowicz (2007), en su variante "writer" y con todas las etiquetas del corpus. El modelo predice una probabilidad independiente por emoción mediante una sigmoide sobre los logits, y aplica umbrales calibrados por etiqueta para decidir qué emociones están presentes en un texto.

El modelo resuelve el problema de detectar emociones expresadas en texto en inglés con un enfoque multi-etiqueta (varias emociones pueden coexistir en un mismo fragmento), algo que los clasificadores de etiqueta única no capturan. Con 278 millones de parámetros y una ventana de 256 tokens en el ejemplo de uso, está pensado para análisis de textos cortos y medianos, como entradas de blog, reseñas o mensajes.

Es relevante por su carácter abierto (pesos en float16, licencia CC BY-SA 4.0) y por formar parte de un ecosistema armonizado de etiquetas de emoción (emotionhub), lo que facilita comparaciones entre corpus y conjuntos de datos. Su macro-F1 de validación es 0.675, un dato que conviene tener en cuenta al evaluar su idoneidad para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (máximo de XLM-RoBERTa); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones adicionales (int8, GGUF) no disponibles oficialmente |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (repo de 0.6 GB) |

## Arquitectura y entrenamiento

El modelo parte de `FacebookAI/xlm-roberta-base`, un transformer encoder multilingüe de 12 capas y 278 millones de parámetros, y añade una cabeza de clasificación con activación sigmoide para producir una probabilidad independiente por cada una de las ocho etiquetas: anger, disgust, fear, joy, sadness, surprise, none y mixed emotion. El ajuste fino se realizó sobre el corpus Blogs de Aman y Szpakowicz (2007), en su variante "writer", con los datos en formato unificado del proyecto emotionanalysis.de.

El entrenamiento se ejecutó con la semilla 13. Los umbrales de decisión por etiqueta están calibrados y publicados en `card.json`: anger 0.80, disgust 0.40, fear 0.65, joy 0.90, sadness 0.75, surprise 0.35, none 0.15 y mixed emotion 0.20. La predicción final aplica la sigmoide sobre los logits y marca una emoción si su probabilidad alcanza su umbral; si ninguna lo hace, se devuelve la más probable. No se documentan en la información disponible detalles sobre el número de tokens de entrenamiento, composición exacta del dataset, ni si se aplicaron técnicas de RLHF o DPO (no aplicables típicamente a un clasificador de este tipo). Los pesos se publican en float16.

## Capacidades

- Clasificación de emociones multi-etiqueta en texto en inglés, con ocho categorías: anger, disgust, fear, joy, sadness, surprise, none y mixed emotion.
- Detección de emociones mixtas (la etiqueta "mixed emotion" permite señalar coexistencia de emociones).
- Predicción con umbrales calibrados por etiqueta, lo que permite ajustar sensibilidad por clase.
- Procesamiento de textos cortos y medianos (hasta 512 tokens, con truncamiento configurable).
- Salida de probabilidades por emoción, útil para umbralización personalizada o análisis de incertidumbre.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo thinking: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada: aunque el modelo base es multilingüe, el ajuste fino y la evaluación se limitan al inglés.

## Casos de uso

- Moderación de contenido y análisis de sentimiento emocional en foros y comentarios: el modelo clasifica cada mensaje en una o varias emociones, lo que permite priorizar revisiones humanas en función de la intensidad emocional detectada.
- Análisis de opiniones de clientes: se puede aplicar a reseñas y tickets para etiquetar emociones (frustración, alegría, sorpresa) y enrutar los casos con emociones negativas a equipos de soporte especializados.
- Monitorización de reputación de marca en redes sociales: procesando publicaciones cortas en inglés, el clasificador detecta la presencia de emociones como anger o disgust y permite construir paneles de evolución temporal.
- Investigación en psicolingüística y análisis de corpus: el modelo sirve para anotar automáticamente textos de blogs y comparar con anotaciones humanas, aprovechando que las etiquetas están armonizadas con emotionanalysis.de.
- Detección de emociones mixtas en narrativa y contenido editorial: la etiqueta "mixed emotion" permite identificar textos con ambivalencia emocional, útil en estudios de recepción o análisis literario.
- Filtrado previo en pipelines de análisis de sentimiento: como clasificador ligero (278 M de parámetros), puede actuar como primera etapa para descartar textos neutros ("none") antes de aplicar modelos más costosos.
- Etiquetado de datos para entrenamiento de modelos generativos: las probabilidades por emoción pueden usarse como señales débiles para construir datasets de instrucciones con carga emocional.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0.675 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: en float16, aproximadamente 0.6 GB de pesos más overhead de activaciones; en la práctica, menos de 2 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4090, A100, H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna (GTX 1660, RTX 2060 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (el repo está marcado como endpoints_compatible), y exportación a ONNX para inferencia optimizada. No se documenta soporte oficial para vLLM, llama.cpp u Ollama en la información disponible.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 278 M de parámetros, se espera un throughput alto en GPU, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-full-blogs-aman-writer | 278 M | 512 | Clasificación multi-etiqueta de emociones (en) | CC BY-SA 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe (no clasificador) | MIT | Hugging Face |
| Otros clasificadores de emoción basados en RoBERTa | no disponible | no disponible | Clasificación de emociones | variable | Hugging Face |

No se dispone de datos de rendimiento comparativos con otros clasificadores de emoción en la información proporcionada. La comparación con el modelo base es estructural (misma arquitectura), no de rendimiento en la tarea.

## Limitaciones y advertencias

- Entrenado y evaluado únicamente en inglés; su uso en otros idiomas no está validado aunque el modelo base sea multilingüe.
- El macro-F1 de validación es 0.675, lo que indica un rendimiento moderado; no es adecuado para aplicaciones donde se requiera alta precisión sin revisión humana.
- Riesgo de sesgo: el corpus Blogs de Aman y Szpakowicz es una muestra limitada y puede no representar la distribución de emociones en otros dominios (redes sociales, atención al cliente, texto técnico).
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos/negativos en la clasificación, especialmente en textos irónicos o con emoción implícita.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a compartir bajo la misma licencia las obras derivadas y a citar los papers del corpus (Aman y Szpakowicz, 2007) y acreditar a los autores de los datos.
- Los umbrales por etiqueta están calibrados para este corpus concreto; en otros dominios puede ser necesario recalibrarlos.
- El truncamiento a 256 tokens en el ejemplo de uso implica que textos más largos pierden información; debe configurarse conscientemente.
- No es un modelo generativo: no puede producir explicaciones, resúmenes ni texto; solo etiquetas y probabilidades.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-full-blogs-aman-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset Blogs (Aman & Szpakowicz) en formato unificado: https://www.emotionanalysis.de/datasets/#blogs-aman@writer
- Paper del corpus: Aman, S. y Szpakowicz, S. (2007). Identifying Expressions of Emotion in Text. Text, Speech and Dialogue (TSD 2007), LNCS 4629, Springer. https://doi.org/10.1007/978-3-540-74628-7_27

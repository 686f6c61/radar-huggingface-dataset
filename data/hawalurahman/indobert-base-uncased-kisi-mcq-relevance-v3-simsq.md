# hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3-simsq

## Resumen

IndoBERT-base-uncased-kisi-mcq-relevance-v3-simsq es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) del checkpoint indolem/indobert-base-uncased, un BERT base entrenado sobre indonesio. Lo desarrolla el usuario hawalurahman y está publicado en Hugging Face con licencia MIT. El modelo resuelve una tarea muy concreta: puntuar la relevancia de pares de preguntas de tipo test (MCQ) y similitud de preguntas, según se deduce de su nombre y de las métricas de evaluación (AUC, accuracy, F1, MAE frente a una etiqueta objetivo).

La arquitectura es la de un transformer encoder BERT base, con aproximadamente 110,6 millones de parámetros (110.558.977 según los metadatos del Hub) y pesos en formato safetensors. El repositorio ocupa 1,8 GB, coherente con un checkpoint base más los pesos ajustados. Al ser un modelo de clasificación y no generativo, no dispone de ventana de contexto en el sentido de los LLM: hereda el límite de tokens de entrada de BERT base (512 posiciones), aunque la model card no lo explicita.

Es relevante ahora como pieza de un pipeline de evaluación o filtrado de bancos de preguntas en indonesio: permite ordenar o descartar ítems MCQ por relevancia y detectar duplicados o preguntas muy similares con un coste de inferencia muy bajo. No obstante, la información publicada es mínima: la model card está generada automáticamente por el Trainer y no documenta el conjunto de datos de entrenamiento ni los usos previstos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder BERT base (indolem/indobert-base-uncased) |
| Parametros totales | 110.558.977 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de BERT base, típicamente 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización no documentada) |
| Idiomas soportados | no disponible (el modelo base es de indonesio; la model card no declara idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de indolem/indobert-base-uncased, un BERT base con vocabulario y corpus en indonesio, y se ajusta como clasificador de texto (pipeline text-classification). La cabeza de clasificación se entrena sobre una tarea de relevancia de MCQ y similitud de preguntas, tal como indica el sufijo del nombre (kisi-mcq-relevance-v3-simsq). Los hiperparámetros documentados son: learning rate 3e-05, batch de entrenamiento 8, batch de evaluación 16, semilla 42, optimizador AdamW fused con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal con 225 pasos de calentamiento, 15 épocas y precisión mixta nativa (AMP). El entrenamiento se realizó con Transformers 5.27.1, PyTorch 2.8.0+cu129, Datasets 4.2.0 y Tokenizers 0.23.3.

No se documenta el volumen de datos de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO (no aplicables a un encoder de clasificación). La model card no describe innovaciones técnicas adicionales. El historial de validación muestra 7 épocas registradas de las 15 configuradas, con una pérdida de validación que toca mínimo en la época 4 (0,5752) y repunta ligeramente después, mientras que las métricas de clasificación mejoran hasta la época 7 (accuracy 0,7407, F1 0,6602, AUC 0,8070).

## Capacidades

- Clasificación de texto binaria o de relevancia: puntúa pares de pregunta-respuesta o pregunta-opción para decidir si son relevantes.
- Detección de similitud entre preguntas: el sufijo simsq sugiere entrenamiento para identificar preguntas semánticamente próximas o duplicadas.
- Puntuación continua frente a una etiqueta objetivo: la métrica MAE frente a target (0,1909) indica que el modelo produce una puntuación numérica además de la clase.
- Procesamiento de texto en indonesio: capacidad heredada del modelo base indolem/indobert-base-uncased.
- No soporta tool calling ni function calling: es un encoder de clasificación, no un modelo generativo.
- No soporta razonamiento multi-paso ni modo thinking.
- No tiene capacidades de visión, audio ni generación de texto.
- Compatible con Text Embeddings Inference y endpoints de Hugging Face según los tags del Hub, aunque su uso principal es clasificación.

## Casos de uso

- Filtrado de bancos de preguntas MCQ: dado un banco de ítems de examen en indonesio, el modelo puntúa cada par pregunta-opción y permite descartar opciones poco relevantes antes de la revisión humana, reduciendo el trabajo manual de curación.
- Detección de preguntas duplicadas: al estar entrenado para similitud de preguntas, se puede usar para agrupar ítems casi idénticos en un banco y evitar redundancias en exámenes o plataformas de práctica.
- Enrutamiento de consultas en un buscador de preguntas frecuentes: clasificar si una consulta del usuario es relevante respecto a una entrada del FAQ y decidir si se muestra directamente o se escala a un agente humano.
- Preetiquetado en anotación de datos: generar una primera etiqueta de relevancia sobre pares pregunta-respuesta para que los anotadores solo revisen los casos de baja confianza, acelerando la construcción de datasets.
- Control de calidad de contenido educativo: evaluar si las opciones de respuesta de un ítem guardan relación con el enunciado y marcar automáticamente los ítems mal formados o con distractores irrelevantes.
- Moderación de similitud en foros o plataformas de preguntas: detectar publicaciones que repiten una pregunta ya existente y redirigir al hilo original, con un coste de inferencia muy bajo por par evaluado.

## Benchmarks y rendimiento

Resultados declarados por el autor en el conjunto de evaluación (última época registrada, época 7):

| Metrica | Valor |
|---|---|
| Loss | 0,5986 |
| AUC | 0,8070 |
| Accuracy | 0,7407 |
| F1 | 0,6602 |
| MAE frente a target | 0,1909 |

El model-index oficial no incluye resultados adicionales (lista vacía). No se han publicado comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 0,45 GB para los pesos (110,6 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe en cualquier GPU consumer con 2 GB o más.
- En fp16 el checkpoint ocupa aproximadamente 0,22 GB, por lo que también es viable en CPU para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna sirve; para alto throughput, A100, H100, L4 o RTX 4090 permiten procesar miles de pares por segundo con batching. Para desarrollo, una RTX 3060 o superior es suficiente.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM, e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers con pipeline de text-classification, Text Embeddings Inference (el Hub lo marca como endpoints_compatible), ONNX Runtime y torch.compile para acelerar. No se documenta soporte GGUF ni llama.cpp, aunque la conversión a ONNX es directa.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera latencia de milisegundos por par en GPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| indobert-base-uncased-kisi-mcq-relevance-v3-simsq | 110,6 M | no disponible (BERT base) | Clasificación de relevancia MCQ y similitud | MIT | Hugging Face |
| indolem/indobert-base-uncased | 110,6 M | 512 tokens (BERT base) | Modelo base de lenguaje indonesio | no disponible en la información | Hugging Face |
| IndoBERT large (indolem) | no disponible en la información | no disponible | Modelo base de lenguaje indonesio | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- La model card está generada automáticamente y no documenta el dataset de entrenamiento, los usos previstos ni las limitaciones; esto dificulta evaluar su robustez fuera del dominio de entrenamiento.
- El rendimiento en evaluación es moderado (accuracy 0,7407, F1 0,6602), lo que sugiere errores frecuentes en la clase positiva o en casos límite; no es adecuado para decisiones automáticas sin revisión humana.
- Riesgo de sobreajuste: la pérdida de validación deja de mejorar tras la época 4 mientras el entrenamiento sigue bajando, y las métricas finales corresponden a la época 7 de 15 configuradas.
- Sesgos desconocidos: al no documentarse la composición del corpus de ajuste, no se pueden evaluar sesgos de dominio, género o registro lingüístico.
- Limitación de idioma: el modelo base es de indonesio; su uso en castellano u otros idiomas no está validado y probablemente dará resultados pobres.
- Restricciones de licencia: MIT permite uso comercial y modificación, pero conviene verificar la licencia del modelo base indolem/indobert-base-uncased, que no se detalla en la información disponible.
- Al ser un clasificador, no genera explicaciones ni texto; cualquier uso que requiera justificar la decisión necesita un componente adicional.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad; tratarlo como un experimento y no como un componente probado en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hawalurahman/indobert-base-uncased-kisi-mcq-relevance-v3-simsq
- Modelo base: https://huggingface.co/indolem/indobert-base-uncased

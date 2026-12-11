# bamnlp/emotionhub-deberta-v3-base-reman-experiencer

## Resumen

REMAN (experiencer) es un clasificador de emociones de tipo multi-etiqueta desarrollado por BamNLP, el grupo de investigación en procesamiento del lenguaje natural de la Universidad de Bamberg. Se construye mediante fine-tuning del modelo `microsoft/deberta-v3-base` sobre el corpus REMAN, un conjunto de anotación de roles semánticos de emociones en textos literarios publicado por Kim y Klinger (2018). El modelo asigna una probabilidad independiente a cada una de ocho categorías (anger, disgust, fear, joy, sadness, surprise, trust y none) mediante una función sigmoide sobre los logits, aplicando umbrales ajustados por etiqueta.

La relevancia de esta ficha es acotada y específica: no se trata de un modelo generativo de propósito general, sino de un cabezal de clasificación de 184 millones de parámetros orientado a la detección de emociones en inglés, con especial atención a la distinción entre el experimentador de la emoción y otros roles semánticos. Resulta útil para pipelines de análisis de opinión y afecto donde se necesita granularidad por emoción en lugar de una única etiqueta de sentimiento.

El modelo es pequeño (0,4 GB en el repositorio), se distribuye en formato safetensors con pesos en float16, tiene licencia CC BY 4.0 y está pensado para inferencia ligera mediante transformers o text-embeddings-inference. Su contexto efectivo de entrada está limitado a 256 tokens por la configuración de tokenización del ejemplo de uso.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2), fine-tuning para clasificación de secuencias |
| Parametros totales | 184.428.296 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación indicada en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (pesos publicados en float16; admite cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `microsoft/deberta-v3-base`, un encoder transformer de la familia DeBERTa-v2 con atención disentada y embeddings de posición relativos, y añade una cabeza de clasificación de secuencias con ocho salidas. La función de activación es sigmoide, lo que convierte el problema en multi-etiqueta: cada emoción recibe una probabilidad independiente en lugar de competir en un softmax. Los umbrales por etiqueta están calibrados y almacenados en `card.json`: anger 0,20; disgust 0,35; fear 0,45; joy 0,25; sadness 0,10; surprise 0,25; trust 0,15; none 0,35. Si ninguna etiqueta supera su umbral, se devuelve la más probable.

El entrenamiento se realizó sobre el corpus REMAN en su variante "experiencer", con semilla 13, según indica la model card. REMAN procede del trabajo de Kim y Klinger (2018) sobre anotación de roles semánticos de emociones en un corpus literario, y los datos se distribuyen en formato unificado por emotionanalysis.de. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de un clasificador, lo habitual sería entrenamiento supervisado con pérdida de entropía cruzada binaria, pero este extremo no se confirma en la documentación.

## Capacidades

- Clasificación multi-etiqueta de emociones en inglés con ocho categorías: anger, disgust, fear, joy, sadness, surprise, trust y none.
- Asignación de una probabilidad independiente por emoción mediante sigmoide, con umbrales ajustados por etiqueta.
- Detección de ausencia de emoción mediante la etiqueta "none".
- Procesamiento por lotes de textos con padding y truncación a 256 tokens.
- Integración con la librería transformers mediante `AutoModelForSequenceClassification` y `AutoTokenizer`.
- Compatibilidad con text-embeddings-inference y endpoints compatibles según los tags del repositorio.
- No soporta generación de texto, tool calling, razonamiento multi-paso, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de afecto en reseñas literarias: el modelo se entrenó sobre un corpus literario, por lo que es adecuado para detectar emociones en críticas de libros, relatos y textos narrativos, devolviendo varias emociones simultáneas por fragmento.
- Moderación de comunidades y foros: clasificar mensajes de usuarios en inglés para identificar anger, disgust o fear y priorizar la revisión humana en función de la intensidad emocional detectada.
- Investigación en psicología y humanidades digitales: etiquetar corpus de texto con roles emocionales para estudios cuantitativos, aprovechando que el modelo distingue el experimentador de la emoción.
- Enriquecimiento de pipelines de análisis de opinión: complementar un clasificador de sentimiento binario con etiquetas emocionales granulares para informes de customer experience.
- Detección de frustración en tickets de soporte: procesar el texto de las incidencias en inglés y enrutar a agentes humanos aquellos casos con alta probabilidad de anger o disgust.
- Análisis de redes sociales y monitorización de marca: clasificar menciones en inglés por emoción para detectar crisis reputacionales asociadas a trust bajo o fear alto.
- Filtrado previo en datasets de entrenamiento: usar las probabilidades del modelo para seleccionar o descartar ejemplos con carga emocional concreta antes de entrenar otros sistemas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,495 |

No se han publicado en la información disponible resultados comparativos con otros modelos en benchmarks estándar como MMLU, HumanEval o GSM8K, que además no aplican a un clasificador de este tipo. El único dato de rendimiento reportado es el macro-F1 de validación de 0,495 sobre el corpus REMAN.

## Requisitos de hardware

- VRAM estimada para inferencia en float16: en torno a 0,4 GB para los pesos, más overhead de activaciones y tokenizador; cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090, T4, A10, A100 y H100. El modelo no requiere GPU de datacenter.
- Cabe en GPU consumer y también en CPU para cargas moderadas.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference, endpoints compatibles y, previsiblemente, ONNX Runtime u otras rutas de exportación estándar de transformers (no confirmado en la documentación).
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en lote sobre GPU moderna, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-reman-experiencer | 184,4 M | 256 tokens | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M (aprox.) | 512 tokens | Modelo base encoder, sin cabeza de clasificación | MIT | Hugging Face |
| Clasificadores GoEmotions basados en BERT/RoBERTa | variable (110-355 M) | 512 tokens | Clasificación multi-etiqueta de emociones (en) | variable según autor | Hugging Face |

La comparación directa con alternativas concretas no está disponible en la información proporcionada. El modelo base DeBERTa-v3-base sirve como referencia de tamaño y arquitectura, mientras que los clasificadores entrenados sobre GoEmotions son la alternativa funcional más habitual para la misma tarea, aunque sus métricas y licencias varían según el autor y no se detallan aquí.

## Limitaciones y advertencias

- El macro-F1 de validación de 0,495 es moderado; el rendimiento por clase puede ser desigual y conviene validar los umbrales en el dominio de destino.
- El modelo solo soporta inglés; su uso con textos en castellano u otros idiomas no está validado y probablemente degrade el rendimiento.
- Entrenado sobre un corpus literario (REMAN), por lo que puede generalizar peor a dominios como redes sociales, soporte técnico o lenguaje coloquial.
- Ventana de contexto limitada a 256 tokens en el ejemplo de uso; textos más largos se truncan y pueden perder información emocional relevante.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de falsos positivos y falsos negativos en la clasificación, especialmente con textos irónicos o ambiguos.
- Sesgos potenciales derivados del corpus de entrenamiento (género literario, época, autores) no documentados en la model card.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers de los corpus de entrenamiento según indica el autor.
- Los umbrales por etiqueta están fijados en `card.json`; modificarlos sin recalibración puede alterar el equilibrio entre precisión y recall.
- No se documentan datos sobre composición del dataset, número de tokens de entrenamiento ni proceso de calibración de umbrales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-reman-experiencer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de REMAN (Kim y Klinger, 2018): https://aclanthology.org/C18-1114/
- Datos REMAN en formato unificado: https://www.emotionanalysis.de/datasets/#reman@experiencer
- Portal de emotionanalysis.de: https://www.emotionanalysis.de/

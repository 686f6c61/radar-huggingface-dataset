# bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer

## Resumen

x-enVENT (writer) es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en el ecosistema EmotionHub de emotionanalysis.de. Se trata de un ajuste fino (fine-tuning) de microsoft/deberta-v3-base sobre el subconjunto "writer" del corpus x-enVENT, un conjunto de descripciones de eventos con anotaciones de emoción y valoración (appraisal) desde la perspectiva del experimentador. El modelo resuelve la tarea de asignar una o varias emociones a un texto corto en inglés, devolviendo una probabilidad independiente por etiqueta mediante activación sigmoide.

Con 184,4 millones de parámetros y un tamaño de repositorio de 0,4 GB, es un modelo compacto y ligero, adecuado para despliegues de bajo coste y clasificación por lotes. Su relevancia radica en la calibración de umbrales por etiqueta (desde 0,15 para surprise hasta 0,70 para fear), un detalle poco habitual que permite ajustar el equilibrio entre precisión y exhaustividad según el caso de uso. La licencia CC BY 4.0 facilita su reutilización comercial con atribución.

El modelo está entrenado exclusivamente en inglés y no dispone de capacidades generativas: es un encoder de clasificación, no un modelo de lenguaje para chat o razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base con atención disentangled) |
| Parametros totales | 184.430.603 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DeBERTa-v3-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; compatible con cuantización posterior a int8/fp16 vía transformers y text-embeddings-inference |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors |
| Pipeline | text-classification |
| Etiquetas | anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, hope, other |
| Umbrales ajustados | anger 0.60, disgust 0.65, fear 0.70, joy 0.65, sadness 0.35, surprise 0.15, shame_guilt 0.50, trust 0.50, none 0.20, hope 0.50, other 0.50 |
| Macro-F1 (validación) | 0.613 |

## Arquitectura y entrenamiento

El modelo parte de microsoft/deberta-v3-base, un transformer encoder con atención disentangled y embeddings de posición relativos, y añade una cabeza de clasificación de secuencia con 11 salidas independientes (una por etiqueta). La activación es sigmoide, no softmax, lo que refleja el carácter multietiqueta del problema: un texto puede expresar simultáneamente varias emociones. Los pesos se publican en float16.

El entrenamiento se realizó sobre el subconjunto "writer" del corpus x-enVENT (Troiano, Oberländer, Wegge y Klinger, LREC 2022), que contiene descripciones de eventos con anotaciones de emoción y appraisal desde la perspectiva del escritor. El modelo card indica la semilla 13 para el entrenamiento, pero no especifica el número de tokens, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables a un clasificador). Los umbrales por etiqueta fueron ajustados (tuned) y se distribuyen en el archivo card.json del repositorio. La validación reporta un macro-F1 de 0,613.

## Capacidades

- Clasificación multietiqueta de emociones en textos cortos en inglés, con una probabilidad independiente por cada una de las 11 etiquetas.
- Detección de emociones básicas (anger, disgust, fear, joy, sadness, surprise) y de etiquetas específicas del corpus (shame_guilt, trust, hope, other, none).
- Aplicación de umbrales calibrados por etiqueta para controlar el equilibrio precisión/exhaustividad.
- Fallback a la etiqueta más probable cuando ninguna alcanza su umbral.
- Procesamiento por lotes con tokenización y truncado configurables.
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, agentes, razonamiento multi-paso, visión, audio ni generación de texto.

## Casos de uso

- Moderación de comunidades: clasificar mensajes de foros o comentarios para detectar emociones negativas (anger, disgust, fear) y priorizar la revisión humana; el modelo es lo bastante ligero para procesar colas de miles de mensajes por minuto.
- Análisis de opiniones de clientes: etiquetar reseñas con emociones como joy, trust o sadness para segmentar el feedback y alimentar paneles de experiencia de cliente.
- Monitorización de redes sociales: procesar publicaciones en inglés y agregar la distribución de emociones por tema o campaña, aprovechando el umbral bajo de surprise (0,15) para captar reacciones inesperadas.
- Investigación en psicología y lingüística: anotar corpus de descripciones de eventos con emociones y appraisal, usando los umbrales calibrados para replicar protocolos de anotación.
- Enrutamiento en atención al cliente: clasificar el tono emocional de un ticket entrante y derivarlo al equipo adecuado (por ejemplo, anger hacia soporte prioritario).
- Detección de contenido sensible: identificar shame_guilt u otras señales emocionales en textos de soporte o salud para activar protocolos de escalado.
- Preetiquetado para anotación humana: generar etiquetas candidatas con el modelo y revisarlas manualmente, reduciendo el coste de anotación de nuevos corpus.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (validación, x-enVENT writer) | 0.613 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 y alrededor de 0,8 GB en float32, incluyendo pesos y overhead de activaciones para lotes pequeños.
- GPU recomendadas: cualquier GPU moderna con al menos 2 GB de VRAM; una RTX 3060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo está sobredimensionado para estas últimas.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints de Hugging Face; también es viable exportarlo a ONNX para inferencia en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer | 184,4 M | 512 | Clasificación multietiqueta de emociones (11 etiquetas) | CC BY 4.0 | Hugging Face |
| bamnlp/emotionhub-deberta-v3-base (variantes del ecosistema EmotionHub) | ~184 M | 512 | Clasificación de emociones sobre otros corpus | no disponible | Hugging Face |
| microsoft/deberta-v3-base | 184,4 M | 512 | Modelo base (encoder) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada. La comparativa se limita a parámetros, contexto y licencia.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; el rendimiento en otros idiomas no está garantizado y probablemente sea deficiente.
- El macro-F1 de validación es 0,613, lo que indica un margen de error considerable; no debe usarse como única fuente en decisiones críticas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en la clasificación, especialmente en textos ambiguos o con emociones mixtas.
- Los umbrales están calibrados para el corpus x-enVENT (writer); su transferencia a otros dominios puede degradar el rendimiento y requerir recalibración.
- La etiqueta "none" con umbral 0,20 puede generar clasificaciones vacías o poco informativas en textos neutros.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento según indica el modelo card.
- El truncado a 256 tokens en el ejemplo de uso implica que textos más largos pierden información; para documentos extensos conviene segmentar.
- No es un modelo generativo: no puede explicar sus predicciones ni mantener conversaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-full-x-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus x-enVENT (LREC 2022): https://aclanthology.org/2022.lrec-1.146/
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#x-envent@writer
- Portal EmotionHub: https://www.emotionanalysis.de/

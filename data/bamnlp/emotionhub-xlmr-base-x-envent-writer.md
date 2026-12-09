# bamnlp/emotionhub-xlmr-base-x-envent-writer

## Resumen

x-enVENT (writer) es un clasificador de emociones multi-etiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado en emotionanalysis.de. Se trata de un ajuste fino del modelo base FacebookAI/xlm-roberta-base sobre el corpus x-enVENT, un conjunto de descripciones de eventos anotadas con emociones específicas del experimentador. El modelo resuelve la tarea de asignar una o varias emociones a un texto corto en inglés, devolviendo una probabilidad independiente por cada una de las nueve etiquetas disponibles.

La relevancia del modelo reside en su enfoque multi-etiqueta con umbrales calibrados por clase: en lugar de forzar una única emoción, permite que un mismo texto active simultáneamente etiquetas como alegría y sorpresa, o miedo y culpa. Los umbrales (por ejemplo, 0.20 para surprise o 0.90 para joy) reflejan el ajuste sobre el conjunto de validación, donde el modelo alcanza un macro-F1 de 0.616.

Con 278 millones de parámetros y pesos en float16, es un modelo compacto orientado a inferencia de bajo coste en pipelines de análisis emocional, moderación de contenido o investigación en psicología computacional. Su licencia CC BY 4.0 facilita el uso comercial con atribución.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multi-etiqueta |
| Parámetros totales | 278.050.569 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base; la model card usa truncamiento a 256) |
| Tipos de cuantización | float16 (pesos publicados); compatible con cuantización dinámica estándar de PyTorch |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, preentrenado de forma multilingüe sobre datos de mC4. Sobre esta base se añade una cabeza de clasificación con nueve salidas, una por emoción (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none), y se entrena con activación sigmoide en lugar de softmax, lo que convierte la tarea en clasificación multi-etiqueta independiente por clase.

El ajuste fino se realizó sobre el corpus x-enVENT (writer), presentado por Troiano, Oberländer, Wegge y Klinger en LREC 2022, que contiene descripciones de eventos con anotaciones de emoción y appraisal específicas del experimentador. La model card indica un entrenamiento con semilla 13 y pesos guardados en float16. No se documentan en la información disponible detalles sobre el número de épocas, la composición exacta del dataset, el uso de RLHF/DPO ni técnicas de aumentación de datos.

## Capacidades

- Clasificación multi-etiqueta de emociones en textos cortos en inglés, con nueve categorías: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Salida de una probabilidad independiente por emoción mediante sigmoide sobre los logits.
- Predicción basada en umbrales calibrados por clase: anger 0.50, disgust 0.70, fear 0.70, joy 0.90, sadness 0.85, surprise 0.20, shame_guilt 0.30, trust 0.50, none 0.15.
- Mecanismo de respaldo: si ninguna emoción supera su umbral, se devuelve la más probable.
- Procesamiento por lotes con padding y truncamiento a una longitud máxima configurable (256 tokens en el ejemplo de la model card).
- Integración con la librería transformers y con text-embeddings-inference y endpoints compatibles.
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un clasificador, no un modelo generativo.

## Casos de uso

- Moderación de contenido y detección de toxicidad emocional: el modelo permite etiquetar comentarios con emociones como anger o disgust para priorizar revisiones humanas en foros y plataformas, usando los umbrales calibrados para reducir falsos positivos en clases con umbral alto.
- Análisis de opiniones de clientes: clasificar reseñas y tickets de soporte en inglés por emoción (joy, sadness, anger) para enrutar casos críticos a equipos especializados y medir la evolución del sentimiento emocional a lo largo del tiempo.
- Investigación en psicología computacional: el corpus x-enVENT está diseñado para estudiar la emoción ligada a descripciones de eventos, por lo que el modelo sirve como línea base reproducible en experimentos sobre appraisal y emoción específica del experimentador.
- Monitorización de redes sociales: procesar grandes volúmenes de publicaciones cortas en inglés con un modelo de 278 M de parámetros que cabe en una sola GPU consumer, detectando picos de miedo o sorpresa ante eventos noticiosos.
- Detección de culpa y vergüenza en textos narrativos: la etiqueta shame_guilt con umbral 0.30 permite identificar narrativas personales con carga de culpabilidad, útil en análisis de testimonios o estudios de contenido.
- Clasificación por lotes en pipelines de datos: al ser un encoder compacto, se puede ejecutar sobre millones de documentos con text-embeddings-inference o transformers en GPU modestas, generando etiquetas emocionales como característica adicional para modelos posteriores.
- Filtrado previo en sistemas de atención al cliente: combinar la salida multi-etiqueta con reglas de negocio para escalar conversaciones donde coexistan anger y trust (por ejemplo, clientes frustrados pero aún leales).

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Macro-F1 en validación | 0.616 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, dado que se trata de un clasificador y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0.6 GB en float16 (pesos de 278 M de parámetros a 2 bytes), más overhead de activaciones y batch; con batch pequeño cabe holgadamente en 2 GB.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son suficientes y en la mayoría de casos sobredimensionadas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU consumer moderna (GTX 1650 en adelante) e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference, endpoints compatibles de Hugging Face; también es viable exportarlo a ONNX o cuantizarlo dinámicamente para CPU.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU (miles de textos cortos por segundo en batch), pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-x-envent-writer | 278 M | 512 tokens | Clasificación multi-etiqueta de emociones (en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (no clasificador) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 tokens | Clasificación multi-etiqueta de emociones (en) | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada; la comparación se limita a parámetros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés: su uso en otros idiomas, aunque XLM-RoBERTa sea multilingüe, no está validado y probablemente degrade el rendimiento.
- Macro-F1 de validación de 0.616: el rendimiento es moderado y puede ser insuficiente para aplicaciones de alta precisión sin revisión humana.
- Los umbrales están calibrados sobre el conjunto de validación del corpus x-enVENT; pueden no transferirse bien a dominios distintos (redes sociales, soporte técnico, literatura).
- Riesgo de sesgo: el corpus x-enVENT procede de descripciones de eventos anotadas por un grupo limitado de anotadores, lo que puede introducir sesgos culturales y de percepción emocional.
- La etiqueta "none" con umbral 0.15 implica que textos neutros pueden activar emociones con facilidad si sus probabilidades superan umbrales bajos como surprise (0.20) o shame_guilt (0.30).
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers del corpus x-enVENT según indica la model card.
- No es un modelo generativo: no debe usarse para generar texto, razonar ni ejecutar herramientas.
- El truncamiento a 256 tokens en el ejemplo de uso descarta información en textos largos; para documentos extensos conviene segmentar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-x-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper x-enVENT (LREC 2022): https://aclanthology.org/2022.lrec-1.146/
- Datos del corpus x-enVENT (writer): https://www.emotionanalysis.de/datasets/#x-envent@writer
- Plataforma emotionanalysis.de: https://www.emotionanalysis.de/

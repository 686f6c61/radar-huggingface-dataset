# bamnlp/emotionhub-xlmr-base-deisear-writer

## Resumen

El modelo `bamnlp/emotionhub-xlmr-base-deisear-writer` es un clasificador de emociones multietiqueta en alemán desarrollado por BamNLP (Universidad de Bamberg) dentro del proyecto emotionanalysis.de. Se trata de un ajuste fino de `FacebookAI/xlm-roberta-base` para predecir una probabilidad independiente por cada una de seis emociones (anger, disgust, fear, joy, sadness y shame_guilt), de modo que un mismo texto puede activar varias a la vez.

El modelo resuelve la tarea de análisis emocional a nivel de evento sobre el corpus deISEAR en su variante "writer", un conjunto de datos en alemán anotado mediante crowdsourcing y validado por Troiano, Padó y Klinger (2019). Frente a clasificadores de emoción de etiqueta única, emplea activación sigmoide con umbrales ajustados por clase, lo que permite capturar textos con emociones mixtas.

Es relevante para investigadores y desarrolladores que necesiten análisis emocional fino en alemán con un modelo compacto (278 millones de parámetros, ~0,6 GB en float16), desplegable en infraestructura modesta y con licencia CC BY 4.0 que permite uso comercial con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabeza de clasificación multietiqueta |
| Parametros totales | 278.048.262 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base); la model card usa truncación a 256 tokens |
| Tipos de cuantizacion | Pesos publicados en float16; cuantización adicional (int8, GGUF) no documentada oficialmente |
| Idiomas soportados | Alemán (de) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder multilingüe de 12 capas y 278 millones de parámetros, sobre el que se añade una cabeza de clasificación lineal con seis salidas. La función de pérdida es multietiqueta (sigmoide por salida en lugar de softmax), lo que permite que varias emociones estén activas simultáneamente en un mismo texto.

El ajuste fino se realizó sobre la variante "writer" del corpus deISEAR en alemán (Troiano, Padó y Klinger, 2019), con semilla 13. La model card reporta un macro-F1 de validación de 0,775. Los umbrales de decisión están ajustados por emoción (anger 0,40; disgust 0,50; fear 0,35; joy 0,50; sadness 0,50; shame_guilt 0,60) y se distribuyen junto con las etiquetas en el fichero `card.json`. No se documentan detalles sobre volumen de tokens de entrenamiento, composición completa del dataset ni uso de RLHF/DPO (no aplicable a una tarea de clasificación supervisada).

## Capacidades

- Clasificación multietiqueta de emociones en alemán: predice simultáneamente probabilidades para anger, disgust, fear, joy, sadness y shame_guilt.
- Umbrales ajustados por clase que permiten decidir qué emociones están presentes y, si ninguna supera su umbral, devolver la más probable.
- Procesamiento de textos de hasta 512 tokens (truncación recomendada a 256 en el ejemplo de la model card).
- Análisis a nivel de evento, orientado a textos que describen situaciones con carga emocional.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es un clasificador, no un modelo generativo.
- No tiene capacidades de visión, audio ni generación de texto.
- Multilingüe limitado: aunque el modelo base es multilingüe, el ajuste fino es específico para alemán.

## Casos de uso

- Análisis de opiniones y reseñas en alemán: clasificar comentarios de clientes para detectar emociones mixtas (por ejemplo, frustración junto con satisfacción) y priorizar casos con anger o disgust elevados.
- Moderación de comunidades: filtrar mensajes en foros o redes con alta probabilidad de shame_guilt, fear o anger para revisión humana, aprovechando la salida multietiqueta y los umbrales ajustados.
- Investigación en psicología y ciencias sociales: anotar automáticamente corpus en alemán a nivel de evento, con un macro-F1 de validación de 0,775, como paso previo a análisis estadísticos.
- Monitorización de atención al cliente: procesar transcripciones o tickets en alemán por lotes y agregar la distribución emocional por canal o producto para detectar tendencias.
- Análisis de redes sociales y prensa: clasificar titulares o publicaciones en alemán para estudios de framing emocional, con despliegue sencillo en CPU dada la baja huella del modelo.
- Enriquecimiento de pipelines NLP: añadir señales emocionales como features adicionales en sistemas de recomendación, búsqueda o resumen que ya operen sobre texto alemán.
- Investigación comparativa de emociones: usar el modelo junto con otros clasificadores del proyecto emotionanalysis.de para contrastar corpus y configuraciones (por ejemplo, variantes reader/writer).

## Benchmarks y rendimiento

| Metrica | Valor | Notas |
|---|---|---|
| Macro-F1 (validación) | 0,775 | Reportado en la model card sobre deISEAR (writer), semilla 13 |
| MMLU, HumanEval, GSM8K | No disponible | No aplica a un clasificador de emociones |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 (tamaño del repo) y en torno a 1,1 GB en float32; con cuantización int8 se reduciría a ~0,3 GB, aunque no se distribuyen pesos cuantizados oficialmente.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona sin problema en GTX 1650, RTX 3060, RTX 4090, A100 o H100.
- Cabe holgadamente en GPU de consumo e incluso en CPU para inferencia por lotes, dado su tamaño.
- Opciones de despliegue: transformers (referencia en la model card), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; también es viable exportarlo a ONNX para servir en CPU.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU y aceptable en CPU por lotes, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-deisear-writer | 278 M | 512 tokens | Clasificación de emociones multietiqueta en alemán | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base multilingüe (sin ajuste de emociones) | MIT | Hugging Face |
| Otras variantes de emotionanalysis.de (p. ej. configuraciones reader) | No disponible | No disponible | Clasificación de emociones en alemán | No disponible | Hugging Face (bamnlp) |

No se dispone de datos de rendimiento comparativo con otros clasificadores de emoción en la información proporcionada.

## Limitaciones y advertencias

- El modelo solo está ajustado para alemán; su uso en otros idiomas, aunque el base sea multilingüe, no está validado.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos o negativos en la clasificación, especialmente en textos ambiguos o irónicos.
- Los umbrales están ajustados sobre el conjunto de validación de deISEAR (writer); pueden requerir recalibración en dominios distintos (redes sociales, prensa, soporte técnico).
- Sesgos potenciales derivados del corpus de crowdsourcing: la anotación puede reflejar sesgos culturales o demográficos de los anotadores.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero la model card solicita citar los papers de los corpus de entrenamiento.
- El truncado a 256 tokens en el ejemplo de uso puede perder información en textos largos; conviene evaluar si se necesita el límite completo de 512.
- No es un modelo generativo: no debe usarse para tareas de razonamiento, código o conversación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-deisear-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Dataset deISEAR (writer): https://www.emotionanalysis.de/datasets/#deisear@writer
- Paper de deISEAR (Troiano, Padó, Klinger, 2019): https://aclanthology.org/P19-1391/
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base

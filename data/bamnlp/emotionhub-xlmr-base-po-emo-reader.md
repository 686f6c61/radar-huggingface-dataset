# bamnlp/emotionhub-xlmr-base-po-emo-reader

## Resumen

PO-EMO (reader) es un clasificador de emociones multietiqueta desarrollado por el grupo BamNLP de la Universidad de Bamberg, publicado en Hugging Face bajo el identificador `bamnlp/emotionhub-xlmr-base-po-emo-reader`. El modelo parte de `FacebookAI/xlm-roberta-base` y se ha afinado para detectar cinco categorías (anger, fear, joy, sadness y none) en textos en alemán e inglés, con especial orientación al dominio de la poesía, ya que el corpus de entrenamiento es PO-EMO (Haider et al., 2020), un conjunto anotado de emociones estéticas en poesía alemana e inglesa.

Con 278 millones de parámetros y pesos en float16, el modelo es ligero y desplegable en hardware modesto. Su relevancia actual reside en que ofrece una cabecera de clasificación multietiqueta con umbrales calibrados por clase, lo que permite integrarlo en pipelines de análisis emocional sin necesidad de ajuste adicional. No obstante, su validación macro-F1 de 0,472 indica un rendimiento moderado, coherente con la dificultad de la tarea y el dominio especializado.

El modelo se distribuye con licencia CC BY 4.0 y formato safetensors, e incluye un fichero `card.json` con las etiquetas y los umbrales sintonizados, lo que facilita su uso reproducible en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabecera de clasificación multietiqueta |
| Parametros totales | 278.047.493 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base); en el ejemplo de uso se trunca a 256 |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones adicionales no disponibles |
| Idiomas soportados | de, en |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (repositorio de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de XLM-RoBERTa base, un transformer encoder multilingüe con 278 millones de parámetros. Sobre la representación del token de clasificación se aplica una cabeza lineal que produce cinco logits, uno por emoción, y la inferencia se realiza con una función sigmoide para obtener una probabilidad independiente por etiqueta (multietiqueta). Los umbrales por clase están sintonizados y se publican en `card.json`: anger 0,10; fear 0,40; joy 0,30; sadness 0,40; none 0,50. Si ninguna emoción supera su umbral, se devuelve la más probable.

El entrenamiento se realizó sobre el corpus PO-EMO en formato unificado, con semilla 13, según indica la model card. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO; al tratarse de una tarea de clasificación, lo habitual sería un ajuste supervisado con entropía cruzada binaria, pero este detalle no se confirma en la documentación. La validación reportada alcanza un macro-F1 de 0,472.

## Capacidades

- Clasificación multietiqueta de emociones en textos en alemán e inglés.
- Detección de cinco categorías: anger, fear, joy, sadness y none.
- Salida de una probabilidad independiente por emoción mediante sigmoide, con umbrales calibrados por clase.
- Capacidad de devolver al menos la emoción más probable cuando ninguna supera su umbral.
- Procesamiento de lotes de textos con truncado configurable (ejemplo a 256 tokens).
- Soporte de textos poéticos y literarios, además de texto general en los idiomas cubiertos.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de sentimiento emocional en reseñas y comentarios: el modelo permite etiquetar con múltiples emociones simultáneas un corpus de opiniones en alemán o inglés, útil para dashboards de reputación de marca.
- Investigación literaria y estilométrica: al estar entrenado en poesía, es adecuado para estudiar la distribución de emociones estéticas en corpus poéticos alemanes e ingleses.
- Moderación de comunidades: detección de tristeza o miedo en publicaciones para activar protocolos de soporte, con la cautela de que el macro-F1 es moderado y requiere revisión humana.
- Enriquecimiento de datasets para entrenamiento: generación de etiquetas emocionales preliminares que luego se validan manualmente, aprovechando el bajo coste computacional del modelo.
- Análisis de encuestas abiertas: clasificación por lotes de respuestas de texto libre en estudios de mercado o académicos en los dos idiomas soportados.
- Filtrado previo en pipelines de NLP: como primera etapa para seleccionar documentos con carga emocional antes de pasar a modelos más grandes o generativos.
- Monitorización de atención al cliente: etiquetado de tickets en alemán e inglés para priorizar casos con anger o sadness, integrándolo como servicio de inferencia de text-classification.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validation macro-F1 | 0,472 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,6 GB en float16 para los pesos; con overhead de activaciones y batch pequeño, menos de 2 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en CPU para lotes pequeños con latencia aceptable.
- Cabe en GPU de consumo: sí, en GTX 1650, RTX 3050, RTX 4060 y superiores.
- Opciones de despliegue: transformers, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), y exportación a ONNX no documentada.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU para lotes de cientos de textos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-po-emo-reader | 278 M | 512 | Clasificación emocional multietiqueta (de, en) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe | MIT | Hugging Face |
| bamnlp/emotionhub-xlmr-base-* (otras variantes del hub) | 278 M | 512 | Clasificación emocional en otros corpus | CC BY 4.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de validación de 0,472, lo que implica errores frecuentes en la clasificación multietiqueta.
- Dominio sesgado: entrenado sobre poesía, por lo que puede generalizar peor en texto conversacional, técnico o de redes sociales.
- Cobertura lingüística limitada a alemán e inglés; el modelo base es multilingüe, pero el fine-tuning solo se validó en esos dos idiomas.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de falsos positivos y negativos en las etiquetas.
- Umbrales calibrados para el corpus de validación; pueden requerir reajuste en otros dominios.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento según indica el autor.
- No apto para decisiones clínicas o de seguridad sin supervisión humana.
- Longitud de contexto limitada a 512 tokens; textos más largos se truncan y pueden perder información emocional relevante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-po-emo-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper PO-EMO (LREC 2020): https://aclanthology.org/2020.lrec-1.205/
- Datasets en formato unificado: https://www.emotionanalysis.de/datasets/#po-emo@reader
- Portal del grupo: https://www.emotionanalysis.de/

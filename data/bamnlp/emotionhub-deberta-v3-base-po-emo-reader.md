# bamnlp/emotionhub-deberta-v3-base-po-emo-reader

## Resumen

PO-EMO (reader) es un clasificador de emociones multietiqueta desarrollado por BamNLP (Universidad de Bamberg) y publicado bajo el paraguas del proyecto emotionanalysis.de. El modelo parte de microsoft/deberta-v3-base y se ha afinado para asignar, de forma independiente, una probabilidad a cada una de cuatro emociones: anger, fear, joy y sadness. Su propósito es el análisis emocional de textos en alemán e inglés, con especial orientación a poesía y texto creativo, aunque es aplicable a otros dominios textuales.

Técnicamente es un transformer encoder DeBERTa-v3-base con 184.425.220 parámetros, pesos almacenados en float16 y una ventana de entrada de 256 tokens según el ejemplo de uso de la model card. La clasificación es multietiqueta: se aplica una sigmoide sobre los logits y cada emoción se activa si supera un umbral ajustado específico (anger 0,50; fear 0,10; joy 0,40; sadness 0,45). Si ninguna etiqueta supera su umbral, se devuelve la más probable.

Su relevancia actual es acotada pero específica: cubre un nicho poco servido por los LLM generalistas, que tienden a sobreinterpretar emociones en texto literario o a colapsarlas en una única polaridad. Al ser un encoder pequeño, es barato de desplegar, rápido en inferencia y compatible con pipelines de transformers y text-embeddings-inference. El rendimiento reportado es modesto (macro-F1 de 0,513 en validación), lo que conviene tener en cuenta antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) |
| Parametros totales | 184.425.220 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación indicada en el ejemplo de uso de la model card; máximo nativo de DeBERTa-v3 no especificado en la información disponible) |
| Tipos de cuantizacion | Pesos publicados en float16; cuantizaciones adicionales (INT8, GGUF) no disponibles |
| Idiomas soportados | Alemán (de), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de microsoft/deberta-v3-base, un encoder transformer con atención desenredada (disentangled attention) que separa el contenido y la posición relativa en representaciones distintas. La cabeza de clasificación es de tipo secuencia-clasificación con cuatro salidas, una por emoción, y se entrena con pérdida binaria independiente por etiqueta (sigmoide), lo que permite activaciones simultáneas de varias emociones en un mismo texto.

El corpus de entrenamiento es PO-EMO (Haider, Eger, Kim, Klinger y Menninghaus, 2020; LREC), un conjunto anotado de poesía en alemán e inglés con emociones estéticas. La model card indica que el entrenamiento se realizó con semilla 13. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron etapas de RLHF o DPO (poco habituales en encoders de clasificación). Los umbrales por emoción están ajustados y se publican en el fichero card.json del repositorio, lo que constituye una decisión de calibración relevante: fear tiene un umbral muy bajo (0,10), lo que favorece su detección a costa de posibles falsos positivos.

## Capacidades

- Clasificación multietiqueta de emociones con cuatro categorías: anger, fear, joy, sadness.
- Salida probabilística por emoción mediante sigmoide, con umbrales calibrados por etiqueta.
- Procesamiento bilingüe alemán e inglés en un mismo modelo.
- Manejo de textos poéticos y literarios, dominio para el que fue específicamente entrenado.
- Fallback a la emoción más probable cuando ninguna supera su umbral.
- Integración con la librería transformers (AutoModelForSequenceClassification y AutoTokenizer).
- Compatible con text-embeddings-inference y endpoints de Hugging Face.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder de clasificación, no un modelo generativo.
- Sin capacidades de visión, audio ni generación de texto.

## Casos de uso

- Análisis de sentimiento emocional en reseñas y redes sociales: el modelo devuelve probabilidades independientes para cuatro emociones, lo que permite detectar textos con emociones mixtas (por ejemplo, joy y sadness simultáneas) que un clasificador de polaridad única perdería.
- Moderación de contenido en foros: la detección de anger y fear con umbrales ajustados permite priorizar mensajes potencialmente conflictivos para revisión humana, usando la probabilidad como señal de ranking.
- Investigación literaria y humanidades digitales: análisis a escala de corpus poéticos en alemán e inglés, cuantificando la distribución de emociones estéticas por autor, época o género, que es exactamente el dominio de entrenamiento.
- Enriquecimiento de metadatos en catálogos editoriales: etiquetado automático de poemas y textos creativos con emociones dominantes para sistemas de recomendación o búsqueda facetada.
- Monitorización de experiencia de cliente: clasificación de transcripciones de soporte en alemán e inglés para detectar frustración (anger) o preocupación (fear) y enrutar casos según la emoción detectada.
- Análisis de opinión en encuestas abiertas: procesamiento por lotes de respuestas textuales para agregar perfiles emocionales por segmento, aprovechando el bajo coste computacional del encoder.
- Señal auxiliar en pipelines de generación: usar las probabilidades emocionales como característica de entrada para un LLM que redacte respuestas con tono controlado.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 en validación | 0,513 |

No se han publicado en la información disponible resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) ni comparativas numéricas con modelos similares. El único dato de rendimiento reportado es el macro-F1 de validación de 0,513, que debe interpretarse en el contexto de una tarea multietiqueta con cuatro clases y umbrales ajustados.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en float16 (184 M de parámetros), más overhead de activaciones y tokenizador; en la práctica, menos de 1 GB para lotes pequeños.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona bien en T4, L4, RTX 3060, RTX 4090, A10, A100 y H100.
- Cabe holgadamente en GPU de consumo (RTX 3060 o superior) e incluso en CPU para inferencia por lotes con latencias aceptables.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference, endpoints de Hugging Face; también es posible exportarlo a ONNX para inferencia optimizada en CPU.
- Latencia y throughput: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera un throughput alto en GPU y adecuado en CPU para lotes moderados, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-po-emo-reader | 184 M | 256 tokens (según ejemplo) | de, en | Clasificación multietiqueta de 4 emociones | CC BY 4.0 |
| microsoft/deberta-v3-base | 184 M | 512 tokens (nativo) | en (principalmente) | Modelo base, sin cabeza de clasificación | MIT |
| Modelos de emoción tipo GoEmotions (p. ej., RoBERTa fine-tuned) | ~125-355 M | 512 tokens | en | Clasificación multietiqueta (27 emociones en GoEmotions) | variable según checkpoint |

No se dispone en la información proporcionada de una comparativa numérica de rendimiento frente a alternativas. La comparación con microsoft/deberta-v3-base es estructural (mismo backbone); frente a clasificadores entrenados en GoEmotions, la diferencia principal es el conjunto de etiquetas (4 emociones estéticas frente a 27) y el dominio de entrenamiento (poesía frente a comentarios de Reddit).

## Limitaciones y advertencias

- Rendimiento moderado: macro-F1 de validación de 0,513, insuficiente para decisiones automatizadas de alto riesgo sin revisión humana.
- Dominio de entrenamiento restringido a poesía en alemán e inglés; el rendimiento en otros géneros (conversación, prensa, técnico) puede degradarse y no está cuantificado.
- Umbrales calibrados para el conjunto de validación de PO-EMO; pueden no transferirse bien a otros dominios y requerirían reajuste.
- El umbral bajo de fear (0,10) favorece falsos positivos en esa etiqueta.
- Solo cuatro emociones; no cubre sorpresa, disgusto, vergüenza ni emociones complejas.
- Ventana de 256 tokens en el ejemplo de uso: textos largos se truncan y pueden perder la emoción principal.
- Riesgo de sesgo derivado del corpus poético, con posibles desequilibrios de género, época y estilo literario.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers de los corpus de entrenamiento según indica la model card.
- Solo dos idiomas; no hay soporte multilingüe más allá de de y en.
- No es un modelo generativo: no debe usarse para tareas de generación, razonamiento o diálogo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-po-emo-reader
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper de PO-EMO: Haider, Eger, Kim, Klinger, Menninghaus (2020). PO-EMO: Conceptualization, Annotation, and Modeling of Aesthetic Emotions in German and English Poetry. LREC.

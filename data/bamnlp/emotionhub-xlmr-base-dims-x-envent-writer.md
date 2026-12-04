# bamnlp/emotionhub-xlmr-base-dims-x-envent-writer

## Resumen

EmotionHub x-enVENT (writer) es un modelo de clasificación de texto derivado de FacebookAI/xlm-roberta-base, desarrollado por el grupo bamnlp y publicado en Hugging Face. Su función es analizar descripciones de eventos y predecir, por un lado, categorías emocionales (ira, asco, miedo, alegría, tristeza, sorpresa, vergüenza/culpa, confianza y ninguna) y, por otro, un conjunto de 22 dimensiones de appraisal (valoración cognitiva) del esquema x-enVENT-22, como la repentinidad, la familiaridad, la relevancia para las metas o el control percibido.

El modelo resuelve el problema del análisis emocional fino: no se limita a etiquetar la emoción, sino que descompone la evaluación subjetiva que un hablante hace de un evento. Esto resulta relevante para investigación en psicología computacional, análisis de narrativas y sistemas que necesitan comprender la perspectiva del experimentador de un evento, no solo su valencia.

Técnicamente es un transformer XLM-RoBERTa base con 278 millones de parámetros y una longitud de contexto de 512 tokens (el estándar de la familia). Sobre la representación del primer token se aplican cabezas lineales específicas por tarea, cargadas por separado desde el fichero `heads.pt`. El modelo está entrenado únicamente con el corpus x-enVENT (Troiano et al., 2022) y solo soporta inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales |
| Parametros totales | 278.050.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (estándar de XLM-RoBERTa; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | no disponible de forma explícita; al ser safetensors FP32/FP16 es convertible a GGUF/ONNX |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo base) y `heads.pt` (cabezas auxiliares) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 12 capas y 768 dimensiones de representación oculta, preentrenado de forma multilingüe con enmascaramiento de tokens. Sobre la última capa oculta, en la posición del primer token, se aplican varias cabezas pequeñas: una para las categorías emocionales (9 salidas con activación sigmoide y umbrales definidos en `card.json`) y otra para las 22 dimensiones de appraisal del esquema x-enVENT-22, cuyas escalas originales de 1 a 5 se reescalan al rango 0..1. Cada cabeza es un `Sequential` con dropout, capa lineal, activación tanh, dropout y capa lineal final.

El entrenamiento se realizó exclusivamente sobre el corpus x-enVENT (Troiano, Oberländer, Wegge y Klinger, 2022), con semilla 13, y el modelo está etiquetado como "writer" (perspectiva del escritor del evento). No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO; al tratarse de una tarea de clasificación supervisada, lo habitual sería un ajuste fino con pérdida de entropía cruzada o binaria, pero este dato no se especifica. La validación reporta un score agregado de 0,595 (Pearson r para dimensiones valoradas y macro-F1 para las de sí/no en el esquema x-envent-22).

## Capacidades

- Clasificación multi-etiqueta de emociones: ira, asco, miedo, alegría, tristeza, sorpresa, vergüenza/culpa, confianza y ninguna, con umbrales calibrados.
- Predicción de 22 dimensiones de appraisal cognitivo: repentinidad, familiaridad, agradabilidad, comprensión, relevancia para metas, responsabilidad propia/ajena/situacional, esfuerzo, atención, consideración, probabilidad de resultado, discrepancia de expectativas, conductividad de metas, urgencia, control propio/ajeno/situacional y comprobaciones de ajuste internas/externas.
- Análisis de descripciones de eventos en inglés con perspectiva del experimentador.
- Salidas continuas en el rango 0..1, aptas para umbralización o para uso como variables en modelos posteriores.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un clasificador, no un modelo generativo.
- Capacidad multilingüe limitada al inglés, pese a que el modelo base es multilingüe.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de narrativas y diarios personales: el modelo permite extraer, de cada descripción de evento, tanto la emoción predominante como las valoraciones cognitivas asociadas, lo que facilita estudios longitudinales sobre cómo cambia la appraisal de una persona a lo largo del tiempo.
- Investigación en psicología computacional: sirve para validar hipótesis sobre la relación entre dimensiones de appraisal (por ejemplo, control percibido y responsabilidad) y emociones concretas en corpus anotados.
- Moderación de contenido sensible: al detectar ira, miedo o vergüenza/culpa en textos de usuarios, puede alimentar sistemas de escalado o revisión humana en foros y comunidades.
- Análisis de opiniones y reseñas: la combinación de emoción y appraisal permite distinguir entre una queja por falta de control (frustración) y una por sorpresa negativa, lo que enriquece la priorización de incidencias.
- Enriquecimiento de datasets para entrenamiento: las salidas del modelo pueden usarse como etiquetas débiles o features adicionales en pipelines de clasificación de emociones de mayor escala.
- Investigación en interacción persona-ordenador: integrar el modelo en un chatbot o sistema de recomendación para adaptar la respuesta según la valoración cognitiva que el usuario hace del evento descrito.
- Estudios de sesgo lingüístico: comparar las predicciones de appraisal entre distintos grupos demográficos o contextos para detectar disparidades en la anotación automática.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Score de validación agregado (esquema x-envent-22) | 0,595 (Pearson r para dimensiones valoradas, macro-F1 para las de sí/no) |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento es el score de validación del propio corpus de entrenamiento, que debe interpretarse con cautela por el posible sobreajuste al tratarse de un único corpus.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes), más overhead de activaciones y tokenizador; en FP16 alrededor de 0,6 GB.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, así como en CPU para lotes pequeños.
- GPU recomendadas para producción: T4, L4, A10G o A100 si se procesan grandes volúmenes; para inferencia de baja latencia, cualquier GPU con al menos 2 GB de VRAM es suficiente.
- Opciones de despliegue: transformers, Text Embeddings Inference (el modelo está marcado como compatible con endpoints), ONNX Runtime, o exportación a GGUF para llama.cpp/Ollama si se convierte.
- Latencia y throughput estimados: no disponibles en la información proporcionada; al ser un encoder de 278 M parámetros, se espera un throughput alto (cientos de textos por segundo en GPU moderna) y latencia de milisegundos por lote, pero no se aportan cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-x-envent-writer | 278 M | 512 | Emoción + appraisal (22 dims) | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificación de emociones (7 clases) | Apache 2.0 | Hugging Face |
| bhadresh-savani/bert-base-uncased-emotion | ~110 M | 512 | Clasificación de emociones (6 clases) | Apache 2.0 | Hugging Face |

La comparativa se basa en modelos de la misma categoría (clasificación de emociones en inglés). El modelo de bamnlp destaca por su granularidad (22 dimensiones de appraisal frente a etiquetas únicas), pero su licencia CC BY 4.0 exige atribución y su entrenamiento con un solo corpus limita la generalización frente a alternativas entrenadas con datasets más amplios. No se dispone de comparaciones directas de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado con un único corpus (x-enVENT), lo que puede provocar un bajo rendimiento fuera de la distribución de ese dataset y sobreajuste a su estilo de anotación.
- Solo soporta inglés; aunque el modelo base es multilingüe, el ajuste fino se realizó únicamente en inglés y las predicciones en otros idiomas no están validadas.
- Riesgo de alucinación moderado: al ser un clasificador, no genera texto libre, pero puede producir etiquetas o valores de appraisal poco fiables en textos ambiguos o muy cortos.
- Los umbrales de las categorías emocionales están fijados en `card.json` y pueden no ser óptimos para dominios distintos al de entrenamiento; se recomienda recalibrarlos.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero obliga a citar los papers del corpus de entrenamiento (Troiano et al., 2022).
- El score de validación de 0,595 es moderado y se calcula sobre el propio corpus; no hay evidencia de rendimiento en producción ni en dominios externos.
- No es un modelo generativo: no puede usarse para diálogo, resumen ni generación de código; su uso está restringido a clasificación y extracción de dimensiones.
- Posibles sesgos heredados del corpus x-enVENT (demografía, tipo de eventos, idioma) que no se documentan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-x-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus x-enVENT: Troiano, Oberländer, Wegge, Klinger (2022). x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations. LREC.
- Web del proyecto: https://emotionanalysis.de (mencionada en la model card)

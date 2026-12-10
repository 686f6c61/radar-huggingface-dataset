# bamnlp/emotionhub-xlmr-base-dims-x-envent-writer

## Resumen

emotionhub-xlmr-base-dims-x-envent-writer es un modelo de clasificación de texto multietiqueta desarrollado por bamnlp (proyecto emotionanalysis.de) para el análisis de emociones y dimensiones de valoración (appraisal) en descripciones de eventos en inglés. Se construye sobre el encoder FacebookAI/xlm-roberta-base, al que se añaden cabezas de salida específicas que predicen, por un lado, nueve categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) y, por otro, veintidós dimensiones de appraisal del esquema x-envent-22 (suddenness, familiarity, pleasantness, goal_relevance, control, urgencia, etc.).

El modelo no es un generador de texto: es un clasificador que devuelve valores continuos en el rango 0..1 para cada dimensión, lo que lo hace útil para pipelines de análisis psicolingüístico, investigación en emociones y sistemas que necesiten señales estructuradas de appraisal en lugar de etiquetas simples. Su relevancia radica en que expone un esquema de anotación académico completo (x-enVENT) en un formato directamente consumible desde transformers.

Con 278 millones de parámetros, un contexto de 512 tokens (límite estándar de XLM-R base) y un tamaño de repositorio de 0,6 GB, es un modelo ligero que se puede ejecutar en CPU o en GPU de consumo. Está entrenado únicamente con el corpus x-enVENT (escritor) y su validación reporta un Pearson r / macro-F1 agregado de 0,595.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales |
| Parámetros totales | 278.050.569 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-R base; el ejemplo de uso trunca a 256) |
| Tipos de cuantización | no disponible (pesos safetensors en fp32; admite cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares, torch) |

## Arquitectura y entrenamiento

El modelo reutiliza el encoder XLM-RoBERTa base (12 capas, hidden size 768, 278 M de parámetros) y añade dos tipos de cabezas sobre el estado oculto del primer token: una cabeza de clasificación de emociones con salida sigmoide (multietiqueta) y varias cabezas auxiliares, una por tarea de appraisal, cada una implementada como un pequeño MLP (Dropout 0.1, Linear 768→768, Tanh, Dropout 0.1, Linear 768→n_dims). Las cabezas se distribuyen en el fichero heads.pt y se cargan por separado del backbone.

El entrenamiento se realizó exclusivamente sobre el corpus x-enVENT en su variante "writer" (Troiano, Oberländer, Wegge, Klinger, LREC 2022), con semilla 13. No se documentan en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas de ajuste fino adicionales más allá del fine-tuning supervisado sobre dicho corpus. Las dimensiones de appraisal con escala original 1–5 se reescalan a 0..1, y las categorías emocionales se binarizan mediante umbrales definidos en card.json. La métrica de validación agregada es 0,595 (Pearson r para dimensiones valoradas, macro-F1 para las de sí/no).

## Capacidades

- Clasificación multietiqueta de emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none, con umbrales configurables.
- Predicción de 22 dimensiones de appraisal del esquema x-envent-22 (suddenness, familiarity, pleasantness, understand, goal_relevance, responsabilidades, esfuerzo, atención, probabilidad de resultado, discrepancia de expectativa, conducencia de meta, urgencia, control, checks internos/externos, etc.) en escala 0..1.
- Procesamiento de descripciones de eventos en inglés con contexto de hasta 512 tokens.
- Salida estructurada y determinista, adecuada para integrarse en pipelines de análisis y no para generación libre.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- Capacidad multilingüe limitada al inglés, pese a partir de un backbone multilingüe.

## Casos de uso

- Investigación en psicología de las emociones: anotar automáticamente corpus de descripciones de eventos con las 22 dimensiones de appraisal para estudios replicables a escala, aprovechando que el esquema procede de un corpus académico publicado.
- Análisis de reseñas y testimonios: extraer no solo la emoción dominante sino también dimensiones como goal_relevance o urgency para priorizar quejas en un sistema de soporte.
- Moderación de contenido sensible: detectar shame_guilt, fear o anger en textos de usuarios y enrutar casos a revisión humana con señales estructuradas en lugar de una única etiqueta.
- Enriquecimiento de datasets para entrenamiento: usar las salidas como etiquetas débiles (weak labels) para preanotar grandes volúmenes de texto en inglés antes de una revisión manual.
- Análisis de narrativas y diarios personales: procesar entradas de journaling o relatos breves para medir dimensiones de control y responsabilidad, útil en aplicaciones de bienestar.
- Investigación en NLP afectivo: servir como baseline reproducible para comparar esquemas de appraisal frente a clasificadores de emoción discretos, dado que el modelo y las cabezas están publicados con licencia CC BY 4.0.
- Integración en pipelines de text-embeddings-inference / endpoints compatibles: el tag endpoints_compatible permite desplegarlo como servicio de clasificación dentro de infraestructura existente.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Validación agregada (Pearson r para dimensiones valoradas, macro-F1 para sí/no) | 0,595 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible. El único dato de rendimiento es la métrica de validación agregada del esquema x-envent-22 reportada en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: en torno a 1,1 GB solo para pesos (278 M × 4 bytes), más activaciones; cómodo en cualquier GPU con 2 GB o más.
- En fp16/bf16: aproximadamente 0,6 GB de pesos, ejecutable en GPUs de consumo muy modestas (GTX 1650, RTX 3050, etc.).
- CPU: viable para lotes pequeños; el modelo es un encoder de 12 capas y el ejemplo de la model card trunca a 256 tokens.
- GPUs recomendadas: no se requieren GPUs de datacenter; A100/H100 solo tendrían sentido para alto throughput por lotes.
- Opciones de despliegue: transformers (nativo), text-embeddings-inference (tag endpoints_compatible), y cualquier servidor compatible con AutoModelForSequenceClassification; no se documenta soporte GGUF/llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| emotionhub-xlmr-base-dims-x-envent-writer | 278 M | 512 | Emociones + appraisal x-envent-22 | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base (masked LM) | MIT | Hugging Face |
| Clasificadores GoEmotions (p. ej. RoBERTa-base fine-tuned) | ~125 M | 512 | Emociones discretas (28 clases) | variable según checkpoint | Hugging Face |

La comparación con alternativas de appraisal es limitada: no se dispone en la información proporcionada de otros modelos que expongan el esquema x-envent-22, por lo que la comparativa directa de rendimiento no está disponible.

## Limitaciones y advertencias

- Entrenado con un único corpus (x-enVENT, variante writer) y semilla 13; la generalización a otros dominios o registros no está validada.
- Solo inglés: aunque el backbone XLM-R es multilingüe, el ajuste fino se limita a textos en inglés.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de calibración: las salidas son probabilidades/valores continuos que pueden ser poco fiables fuera de la distribución de entrenamiento.
- La métrica de validación agregada (0,595) indica un rendimiento moderado; conviene validar umbrales en el dominio concreto antes de producción.
- El uso requiere cargar por separado el backbone y las cabezas (heads.pt), lo que añade complejidad de integración frente a un clasificador estándar.
- Licencia CC BY 4.0: permite uso comercial con atribución; es obligatorio citar los papers del corpus de entrenamiento (Troiano et al., LREC 2022).
- Sesgos: no documentados en la información disponible; al derivarse de un corpus académico concreto, pueden heredarse sesgos de anotación y de composición del corpus.
- No debe usarse como generador de texto ni para tareas fuera de la clasificación de emociones/appraisal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-x-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus x-enVENT (LREC 2022): https://aclanthology.org/2022.lrec-1.146/
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#x-envent@writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/

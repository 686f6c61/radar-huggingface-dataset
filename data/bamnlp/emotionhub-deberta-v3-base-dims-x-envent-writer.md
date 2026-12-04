# bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer

## Resumen

emotionhub-deberta-v3-base-dims-x-envent-writer es un modelo de clasificación de texto multietiqueta especializado en el análisis de emociones y dimensiones de valoración (appraisal) cognitiva. Lo desarrolla el grupo bamnlp y se distribuye a través de Hugging Face. El modelo parte de microsoft/deberta-v3-base, un transformer encoder de DeBERTa-v2 con 184,4 millones de parámetros, y añade cabezas de salida ligeras para predecir categorías emocionales y 22 dimensiones de appraisal definidas en el esquema x-envent-22.

El problema que resuelve es el análisis psicolingüístico fino de descripciones de eventos: no solo detecta si un texto expresa alegría, miedo o ira, sino que estima dimensiones como la relevancia de la meta, la responsabilidad propia o ajena, la urgencia, la probabilidad del resultado o la discrepancia de expectativas. Esto lo hace útil en investigación sobre evaluación emocional y en aplicaciones de análisis de experiencia de usuario o de narrativa.

El modelo se ha entrenado exclusivamente con el corpus x-enVENT (writer), un conjunto de descripciones de eventos con anotaciones de emoción y appraisal a nivel de experimentador. Es un modelo pequeño, de licencia CC BY 4.0, pensado para inglés y con un rendimiento de validación de 0,605 en la métrica combinada del esquema x-envent-22. Su relevancia actual es la de ofrecer una alternativa ligera y reproducible para pipelines de análisis emocional estructurado, con pesos en safetensors y compatibilidad con la librería transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v2) con cabezas de clasificación lineales adicionales |
| Parametros totales | 184.429.065 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite de DeBERTa-v3-base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin versiones GGUF publicadas) |
| Idiomas soportados | en (inglés) |
| Licencia | cc-by-4.0 |
| Formato de pesos | safetensors (modelo principal) y heads.pt (cabezas de appraisal) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v2 de 12 capas y 768 dimensiones ocultas, preentrenado por Microsoft como microsoft/deberta-v3-base y ajustado por bamnlp. Sobre la representación del primer token (último estado oculto, posición 0) se aplican cabezas de salida pequeñas: una para las categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) con activación sigmoide y umbrales definidos en card.json, y otra por cada tarea del esquema x-envent-22 con 22 dimensiones de appraisal. Cada cabeza es un bloque Sequential con dropout 0,1, capa lineal de 768 a 768, activación tanh, segundo dropout y capa lineal final.

El entrenamiento se realizó sobre el corpus x-enVENT (writer) de Troiano, Oberländer, Wegge y Klinger (2022), presentado en LREC, con semilla 13. Las dimensiones de appraisal originales en escala 1 a 5 se reescalan a 0..1. El modelo se ha entrenado con un único corpus, lo que limita su generalización pero facilita su reproducibilidad. La validación reporta un 0,605 combinando la r de Pearson para las dimensiones valoradas y el macro-F1 para las de sí/no.

## Capacidades

- Clasificación multietiqueta de emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none, con umbrales calibrados por categoría.
- Estimación de 22 dimensiones de appraisal: suddenness, familiarity, pleasantness, understand, goal_relevance, self_responsibility, other_responsibility, situational_responsibility, effort, exert, attend, consider, outcome_probability, expectation_discrepancy, goal_conduciveness, urgency, self_control, other_control, situational_control, adjustment_check, internal_check y external_check.
- Salidas continuas en el rango 0..1, adecuadas para análisis cuantitativo y ranking.
- Procesamiento de texto en inglés, con truncamiento configurable (el ejemplo usa 256 tokens).
- No soporta tool calling ni function calling.
- No está diseñado para razonamiento multi-paso ni para uso como agente.
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada al inglés.

## Casos de uso

- Análisis de experiencia de usuario: procesar reseñas o transcripciones de entrevistas para estimar la relevancia de la meta del usuario, la urgencia y la valencia emocional, alimentando dashboards de investigación cualitativa.
- Investigación psicolingüística: anotar automáticamente descripciones de eventos con las 22 dimensiones de appraisal para estudios de evaluación emocional a gran escala, reduciendo el coste de anotación manual.
- Moderación de comunidades: detectar shame_guilt, fear o anger con umbrales calibrados para priorizar revisiones humanas en foros y plataformas de soporte.
- Análisis de narrativa y guiones: evaluar la estructura emocional de relatos o guiones identificando picos de surprise, suddenness o expectation_discrepancy que indiquen giros argumentales.
- Seguimiento de bienestar en textos de diario: estimar la evolución de dimensiones como self_control, goal_conduciveness o pleasantness en entradas de journaling para investigación en salud mental, con supervisión clínica.
- Enriquecimiento de datasets de entrenamiento: generar etiquetas auxiliares de emoción y appraisal para preentrenar o afinar modelos mayores de comprensión emocional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, GLUE, etc.) en la información disponible. El único dato de rendimiento reportado es la validación del propio esquema:

| Metrica | Valor |
|---|---|
| Validacion combinada esquema x-envent-22 (Pearson r para dimensiones valoradas, macro-F1 para sí/no) | 0,605 |

No se han publicado comparaciones con modelos similares en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 para los pesos en safetensors (184 M parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en 2 GB de VRAM.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en CPU con latencias aceptables para lotes pequeños.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers con PyTorch, text-embeddings-inference (el repo incluye la etiqueta text-embeddings-inference), endpoints compatibles de Hugging Face; no se han publicado versiones GGUF para llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer | 184 M | 512 tokens | Emoción + appraisal (22 dims) | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base general | MIT | Hugging Face |
| Modelos de emoción multietiqueta basados en RoBERTa (p. ej., GoEmotions) | ~125 M | 512 tokens | Categorías emocionales | MIT / Apache 2.0 | Hugging Face |

La comparación directa con otros modelos de appraisal no está disponible en la información proporcionada. Frente al modelo base, este añade las cabezas de appraisal y emociones y está ajustado a un corpus específico; frente a clasificadores de emoción tipo GoEmotions, cubre un conjunto más amplio de dimensiones cognitivas pero con menor cobertura lingüística.

## Limitaciones y advertencias

- Entrenado con un único corpus (x-enVENT writer), lo que puede provocar sobreajuste al dominio y estilo de las descripciones de eventos de ese dataset.
- Solo soporta inglés; el rendimiento en otros idiomas no está garantizado.
- Riesgo de alucinación conceptual: las salidas son estimaciones probabilísticas, no juicios psicológicos validados; no deben usarse como diagnóstico.
- Los umbrales de las categorías emocionales están en card.json y deben respetarse; alterarlos cambia el comportamiento de forma no documentada.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (Troiano et al., 2022).
- El modelo requiere cargar dos artefactos (modelo principal y heads.pt) para obtener las dimensiones de appraisal; un uso incorrecto de las cabezas produce salidas inválidas.
- La validación reportada (0,605) es moderada; conviene evaluar en el dominio objetivo antes de desplegar en producción.
- No dispone de versiones cuantizadas publicadas, lo que limita su uso en entornos con restricciones de memoria muy estrictas.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-x-envent-writer
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Paper del corpus x-enVENT: Troiano, Oberländer, Wegge, Klinger (2022). x-enVENT: A Corpus of Event Descriptions with Experiencer-specific Emotion and Appraisal Annotations. LREC.

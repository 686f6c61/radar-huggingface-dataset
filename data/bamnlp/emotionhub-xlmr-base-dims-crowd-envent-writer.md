# bamnlp/emotionhub-xlmr-base-dims-crowd-envent-writer

## Resumen

emotionhub-xlmr-base-dims-crowd-envent-writer es un modelo de clasificación de texto especializado en el análisis dimensional de emociones, desarrollado por el grupo bamnlp y publicado a través de la plataforma emotionanalysis.de. Se trata de un fine-tuning de FacebookAI/xlm-roberta-base (278 millones de parámetros) que, además de predecir categorías emocionales discretas, estima 21 dimensiones de appraisal (valoración cognitiva) según el esquema crowd-envent-21. El modelo está entrenado exclusivamente sobre el corpus crowd-enVent (writer) descrito por Troiano, Oberländer y Klinger en 2023.

La relevancia de este modelo radica en su enfoque: no se limita a etiquetar emociones básicas, sino que modela el proceso de valoración cognitiva que subyace a la emoción, siguiendo las teorías de appraisal. Esto lo hace útil para investigación en psicología computacional, análisis de narrativas y estudios de respuesta emocional a estímulos textuales.

El modelo es de tipo encoder-only (XLM-RoBERTa base), con una longitud de contexto heredada del modelo base (512 tokens), licencia CC BY 4.0 y pesos en formato safetensors. Su validación reporta un score global de 0,463 (Pearson r para dimensiones valoradas, macro-F1 para las binarias), lo que refleja la dificultad intrínseca de la tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) |
| Parametros totales | 278.050.569 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (heredada del modelo base; la model card usa max_length=256 en el ejemplo) |
| Tipos de cuantizacion | no disponible (pesos safetensors en float32; compatible con cuantización estándar de transformers) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (+ heads.pt para las cabezas auxiliares, card.json para umbrales) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un transformer encoder de 12 capas y 768 dimensiones ocultas. Sobre la representación del primer token (hidden state de la última capa) se aplican pequeñas cabezas de salida específicas por tarea: para las categorías emocionales se usa una capa de clasificación multi-label con sigmoid y umbrales definidos en card.json; para las 21 dimensiones de appraisal se emplean cabezas auxiliares (una por tarea) consistentes en Dropout(0.1) → Linear(768, 768) → Tanh → Dropout(0.1) → Linear(768, n_dims), cuyas salidas se mapean a 0..1 mediante sigmoid (la escala original 1–5 se reescala).

El entrenamiento se realizó exclusivamente sobre el corpus crowd-enVent (writer) de Troiano, Oberländer y Klinger (2023), con semilla 13. No se especifican en la información disponible el número de tokens, la composición detallada del dataset ni si hubo RLHF/DPO (no aplicable en un encoder de clasificación). La innovación principal es la separación entre categorías emocionales y dimensiones de appraisal, con cabezas independientes cargadas desde heads.pt.

## Capacidades

- Clasificación multi-label de categorías emocionales: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none, con umbrales configurables.
- Predicción de 21 dimensiones de appraisal (esquema crowd-envent-21): suddenness, familiarity, predict_event, pleasantness, unpleasantness, goal_relevance, chance_responsblt, self_responsblt, other_responsblt, predict_conseq, goal_support, urgency, self_control, other_control, chance_control, accept_conseq, standards, social_norms, attention, not_consider, effort.
- Salidas continuas en el rango 0..1 para todas las dimensiones.
- Procesamiento de texto en inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step (es un modelo de clasificación, no generativo).
- No dispone de modo thinking, visión ni audio.
- Capacidad multilingüe limitada: aunque el modelo base XLM-RoBERTa es multilingüe, este fine-tuning está entrenado y validado solo en inglés.

## Casos de uso

- Análisis de narrativas y sueños: el modelo puede procesar relatos breves (como el ejemplo de la model card sobre un sueño) y devolver tanto la emoción predominante como las dimensiones de appraisal asociadas, útil en estudios psicológicos computacionales.
- Investigación en teorías de appraisal: permite cuantificar dimensiones como goal_relevance, urgency o self_control en corpus textuales, facilitando análisis estadísticos sobre cómo se construye la emoción en el discurso.
- Moderación de contenido sensible: la detección de categorías como anger, fear o shame_guilt junto con dimensiones de appraisal puede ayudar a priorizar revisiones humanas en foros o redes sociales.
- Análisis de experiencia de usuario: evaluar respuestas textuales de usuarios (reseñas, encuestas abiertas) en términos de pleasantness, goal_support o urgency para priorizar mejoras de producto.
- Investigación en salud mental: el modelo puede servir como herramienta de apoyo en estudios que analizan diarios personales o transcripciones, siempre con supervisión clínica y sin uso diagnóstico directo.
- Análisis literario y de guiones: caracterizar la carga emocional y las valoraciones cognitivas de personajes o escenas en textos narrativos, apoyando estudios de humanidades digitales.
- Etiquetado de datasets para entrenamiento: generar etiquetas automáticas de appraisal sobre grandes corpus en inglés para preentrenar o aumentar otros modelos.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación global (Pearson r para dimensiones valoradas, macro-F1 para binarias) | 0,463 |
| Esquema evaluado | crowd-envent-21 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no son aplicables a un modelo de clasificación.

## Requisitos de hardware

- VRAM estimada para inferencia en float32: aproximadamente 1,1 GB (278 M parámetros × 4 bytes) más overhead de activaciones; en float16, unos 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también funciona en CPU para lotes pequeños.
- Cabe en GPU consumer: sí, en todas las GPU con al menos 2 GB de VRAM.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el tag text-embeddings-inference está presente), endpoints compatibles de Hugging Face; no se menciona soporte nativo para vLLM, llama.cpp u Ollama (no disponible).
- Latencia y throughput estimados: no disponibles en la información proporcionada; con 278 M parámetros y contexto de 256 tokens, se espera latencia de milisegundos en GPU moderna, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-crowd-envent-writer | 278 M | 512 | Clasificación emocional + appraisal | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base (modelo base) | 278 M | 512 | Representaciones multilingües (no específico de emoción) | MIT | Hugging Face |
| Modelos de emoción tipo GoEmotions (fine-tunes de RoBERTa) | ~125 M | 512 | Clasificación multi-label de emociones | Varía (MIT/Apache) | Hugging Face |
| Modelos de appraisal (p. ej., variantes de Troiano et al.) | ~125–278 M | 512 | Dimensiones de appraisal | Varía | Hugging Face / repos académicos |

La comparativa detallada con métricas no está disponible en la información proporcionada; los modelos alternativos se citan por categoría y no se dispone de sus resultados de validación en este contexto.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (crowd-enVent writer), lo que limita la generalización a otros dominios o géneros textuales.
- Solo inglés: aunque el modelo base es multilingüe, el fine-tuning no está validado en otros idiomas.
- Score de validación moderado (0,463), lo que indica incertidumbre considerable en las predicciones; no debe usarse como única fuente en decisiones críticas.
- Riesgo de sesgos presentes en el corpus de entrenamiento (anotaciones crowd, posibles sesgos culturales o demográficos).
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de predicciones erróneas o sobreconfiadas en textos fuera de distribución.
- Licencia CC BY 4.0: permite uso comercial con atribución; es necesario citar los papers del corpus de entrenamiento (Troiano, Oberländer, Klinger, 2023).
- La carga del modelo requiere código adicional para las cabezas auxiliares (heads.pt) y los umbrales (card.json); no es un pipeline estándar de transformers sin ese paso.
- No apto para diagnóstico clínico ni para interpretación emocional automática sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-crowd-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Troiano, Oberländer, Klinger (2023). Dimensional Modeling of Emotions in Text with Appraisal Theories. Computational Linguistics 49(1).
- Plataforma emotionanalysis.de (referenciada en la model card; no se dispone de URL exacta en la información proporcionada).

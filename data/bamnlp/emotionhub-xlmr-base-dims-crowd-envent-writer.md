# bamnlp/emotionhub-xlmr-base-dims-crowd-envent-writer

## Resumen

EmotionHub XLM-R Base (crowd-enVent writer) es un modelo de clasificación de texto especializado en el análisis dimensional de emociones, desarrollado por el grupo bamnlp. Se construye mediante fine-tuning de FacebookAI/xlm-roberta-base sobre el corpus crowd-enVent (writer) y predice, para un texto dado, tanto categorías emocionales discretas como un conjunto de 21 dimensiones de appraisal (valoración cognitiva) derivadas de las teorías de evaluación emocional.

El modelo resuelve un problema concreto: pasar de la detección binaria de emociones a una representación dimensional y psicológicamente fundamentada del estado afectivo expresado en un texto. Sus salidas incluyen categorías como anger, joy, fear o trust, junto con dimensiones como suddenness, goal_relevance, urgency o self_control, todas normalizadas al rango 0..1. Es relevante para investigación en psicología computacional, análisis de opiniones matizado y sistemas que necesitan razonamiento afectivo estructurado.

Técnicamente es un transformer encoder basado en XLM-RoBERTa con 278 millones de parámetros, entrenado sobre un único corpus en inglés. Su licencia CC BY 4.0 permite uso comercial con atribución, y su reducido tamaño lo hace desplegable en hardware modesto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas lineales auxiliares |
| Parametros totales | 278.050.569 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (límite estándar de XLM-RoBERTa; el ejemplo de uso trunca a 256) |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; admite cuantización estándar de transformers) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 768 dimensiones ocultas. Sobre la representación del primer token (hidden_states[-1][:, 0]) se montan cabezas de salida independientes: una para las categorías emocionales (9 dimensiones: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust, none) y otra para las 21 dimensiones de appraisal del esquema crowd-envent-21. Cada cabeza consiste en un bloque Sequential con dropout, capa lineal, activación tanh, dropout y capa lineal final.

El entrenamiento se realizó exclusivamente sobre el corpus crowd-enVent (writer), descrito en Troiano, Oberländer y Klinger (2023), con semilla 13. Las etiquetas de appraisal originales en escala 1–5 se reescalaron a 0..1. No se documenta el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO (no aplicables a una tarea de clasificación). Las predicciones de categorías se obtienen aplicando sigmoide sobre los logits y umbrales definidos en card.json, lo que configura un esquema multi-etiqueta.

## Capacidades

- Clasificación multi-etiqueta de emociones discretas: anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust y none.
- Predicción de 21 dimensiones de appraisal (crowd-envent-21): suddenness, familiarity, predict_event, pleasantness, unpleasantness, goal_relevance, chance_responsblt, self_responsblt, other_responsblt, predict_conseq, goal_support, urgency, self_control, other_control, chance_control, accept_conseq, standards, social_norms, attention, not_consider y effort.
- Salidas continuas normalizadas en el rango 0..1 para todas las dimensiones.
- Procesamiento de texto en inglés con truncamiento a 256 tokens en el ejemplo de referencia.
- No soporta tool calling ni function calling.
- No está diseñado para agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de opiniones con matiz emocional: en lugar de etiquetar una reseña solo como positiva o negativa, el modelo permite distinguir si la emoción dominante es trust, anger o sadness y cuantificar dimensiones como urgency o goal_support, útil para priorizar quejas en un sistema de soporte.
- Investigación en psicología computacional: el modelo proporciona directamente las 21 dimensiones de appraisal sobre corpus de texto, lo que facilita réplicas de estudios basados en teorías de evaluación emocional sin reentrenar desde cero.
- Moderación de contenido sensible: la detección combinada de fear, anger y dimensiones como suddenness o unpleasantness puede alimentar un clasificador de segunda etapa que priorice mensajes potencialmente conflictivos.
- Análisis de narrativas y sueños: el ejemplo de la model card (un sueño sobre caer) sugiere su uso en el análisis de relatos oníricos o diarios personales, donde las dimensiones de appraisal capturan la estructura evaluativa del texto.
- Monitorización de salud mental asistida: las dimensiones shame_guilt, self_responsblt y self_control pueden emplearse como señales auxiliares en herramientas de seguimiento del bienestar emocional, siempre con supervisión clínica.
- Enriquecimiento de datasets para entrenamiento: generar etiquetas dimensionales automáticas sobre grandes volúmenes de texto en inglés para preentrenar o aumentar modelos de análisis afectivo de mayor tamaño.
- Investigación de mercado: analizar reacciones de usuarios ante productos o campañas midiendo pleasantness, surprise y goal_relevance de forma granular.

## Benchmarks y rendimiento

| Metrica | Esquema | Valor |
|---|---|---|
| Pearson r (dimensiones valoradas) / macro-F1 (dimensiones sí/no) | crowd-envent-21 | 0.463 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB de pesos más overhead de activaciones, en torno a 2–3 GB en total.
- VRAM estimada en fp16: alrededor de 0,6 GB de pesos, factible en cualquier GPU consumer con 4 GB o más.
- Cabe holgadamente en GPUs consumer: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPUs de datacenter (A100, H100) no necesarias; sobredimensionadas para este modelo.
- Opciones de despliegue: transformers (nativo), text-embeddings-inference (tag endpoints_compatible), vLLM y TGI no verificados para esta tarea de clasificación; llama.cpp y Ollama no aplican directamente por el formato de cabezas auxiliares en heads.pt.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera latencia de milisegundos por texto en GPU moderna.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-crowd-envent-writer | 278 M | 512 | Emociones + 21 dimensiones appraisal | CC BY 4.0 | Hugging Face |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Modelo base multilingüe | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | ~82 M | 512 | Clasificación de emociones (7 clases) | MIT | Hugging Face |
| bhadresh-savani/bert-base-go-emotion | ~110 M | 512 | 28 emociones GoEmotions | Apache 2.0 | Hugging Face |

La diferencia clave frente a los clasificadores de emociones habituales es la salida dimensional de appraisal, que no ofrecen las alternativas comparadas. Frente a xlm-roberta-base, este modelo añade las cabezas especializadas y el corpus de entrenamiento específico.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (crowd-enVent writer), lo que limita la generalización a dominios distintos del material de entrenamiento.
- Rendimiento moderado: la métrica de validación de 0.463 (Pearson r / macro-F1) indica correlaciones modestas, insuficiente para decisiones automatizadas de alta precisión sin revisión humana.
- Solo inglés: no cubre otros idiomas pese a partir de un modelo base multilingüe.
- Riesgo de sesgos heredados del corpus anotado y del modelo base, especialmente en la percepción de emociones según género, cultura o registro.
- Posible alucinación de dimensiones: al ser un clasificador, puede asignar valores altos a dimensiones no presentes en el texto cuando este es ambiguo o muy corto.
- Contexto limitado a 512 tokens; el ejemplo de uso trunca a 256, por lo que textos largos pierden información.
- La licencia CC BY 4.0 permite uso comercial con atribución, pero exige citar los papers del corpus de entrenamiento (Troiano et al., 2023).
- El uso de heads.pt requiere cargar manualmente las cabezas auxiliares; no es un pipeline de transformers estándar y complica el despliegue en servidores de inferencia convencionales.
- No apto para diagnóstico clínico ni para toma de decisiones sensibles sin supervisión experta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-crowd-envent-writer
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus: Troiano, Oberländer, Klinger (2023), Dimensional Modeling of Emotions in Text with Appraisal Theories, Computational Linguistics 49(1): https://doi.org/10.1162/coli_a_00461
- Datasets emotionanalysis.de (crowd-enVent writer): https://www.emotionanalysis.de/datasets/#crowd-envent@writer
- Sitio del proyecto emotionanalysis.de: https://www.emotionanalysis.de/

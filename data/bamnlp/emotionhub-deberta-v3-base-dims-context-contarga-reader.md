# bamnlp/emotionhub-deberta-v3-base-dims-context-contarga-reader

## Resumen

El modelo `emotionhub-deberta-v3-base-dims-context-contarga-reader` es un clasificador de texto especializado en el análisis de emociones y valoraciones cognitivas (appraisals) desarrollado por el grupo bamnlp. Se construye sobre `microsoft/deberta-v3-base` y se ha afinado sobre el corpus Context-ContArgA (reader), presentado por Greschner, Weber y Klinger en LREC 2026. Su función es predecir, para un texto que describe un argumento en un marco fijo, las emociones y dimensiones de valoración del receptor del argumento.

El modelo no es un generador de texto ni un asistente conversacional: es un clasificador multi-etiqueta que emite 8 categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y 15 dimensiones de appraisal del esquema contarga-15, todas normalizadas al rango 0..1. La innovación principal es que condiciona la predicción al contexto del argumento (tema, postura y familiaridad del receptor), algo que los modelos de emoción clásicos no capturan.

Con 184 millones de parámetros y un repositorio de 0,4 GB, es un modelo ligero que puede ejecutarse en CPU o en GPUs de consumo. Está pensado para investigación en análisis de emociones y argumentación, no para despliegues de producción a gran escala. La validación reportada es modesta (Pearson r / macro-F1 agregado de 0,178), lo que refleja la dificultad de la tarea y debe tenerse en cuenta antes de usarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-base) con cabezas de clasificación lineales adicionales |
| Parametros totales | 184.428.296 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (truncación usada en el ejemplo de la model card); no se especifica el máximo nativo |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32; cuantización no documentada) |
| Idiomas soportados | Inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo base) + heads.pt (cabezas auxiliares) + card.json (umbrales y dimensiones) |

## Arquitectura y entrenamiento

La arquitectura es un encoder DeBERTa-v3-base (transformer con atención disentangled y embedding de posición relativa) al que se le añaden cabezas de salida pequeñas. Las cabezas se aplican sobre el estado oculto del primer token de la última capa y consisten en un bloque `Dropout(0.1) → Linear(hidden_size, hidden_size) → Tanh → Dropout(0.1) → Linear(hidden_size, n_dims)`. Las emociones se obtienen con sigmoid sobre los logits y se binarizan con los umbrales definidos en `card.json`; las dimensiones de appraisal se mapean de la escala original 1–5 a 0..1.

El entrenamiento se realizó sobre un único corpus, Context-ContArgA (reader), con semilla 13. La model card no detalla el número de tokens, la composición del dataset ni si hubo RLHF/DPO (no aplica a un clasificador). El modelo está entrenado exclusivamente para textos en un marco fijo: se le pasa una plantilla con hablante, tema, postura y familiaridad del receptor, seguida del argumento entre comillas. Aplicarlo fuera de ese marco invalida las predicciones.

## Capacidades

- Clasificación multi-etiqueta de 8 emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust.
- Predicción de 15 dimensiones de appraisal del esquema contarga-15 (suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check, argument_external_check).
- Condicionamiento al contexto del argumento: tema, postura y familiaridad del receptor.
- Salidas normalizadas en 0..1, con umbrales configurables para las categorías emocionales.
- No soporta tool calling, ni agentes, ni razonamiento multi-paso, ni generación de texto.
- Capacidad multilingüe limitada al inglés.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de argumentación en investigación: dado un argumento y el perfil del receptor, estimar qué emociones y valoraciones cognitivas se activan, útil para estudiar persuasión y retórica.
- Moderación de contenido sensible: detectar argumentos que generan emociones negativas intensas (anger, disgust, fear) en el receptor para priorizar revisión humana.
- Evaluación de campañas de concienciación: simular cómo distintos perfiles de audiencia (familiaridad y postura) reaccionan emocionalmente a un mensaje antes de publicarlo.
- Investigación en psicología social: generar variables dependientes emocionales y de appraisal a partir de estímulos textuales controlados en experimentos.
- Análisis de discurso político: clasificar declaraciones según la carga emocional que provocan en receptores con distintas posturas previas.
- Filtrado de datasets de argumentación: enriquecer corpus con anotaciones automáticas de emoción y appraisal para tareas posteriores de modelado.
- Prototipado de sistemas de feedback: integrar el modelo en herramientas que sugieren al redactor cómo puede percibirse su argumento según el perfil del receptor.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación (Pearson r para dimensiones valoradas, macro-F1 para sí/no), esquema contarga-15 | 0,178 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 0,7–0,8 GB (184 M parámetros × 4 bytes), más overhead de activaciones y tokenización.
- Cabe holgadamente en GPUs de consumo: RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para lotes pequeños.
- GPU recomendadas para mayor throughput: A100, H100 o L4 para servir lotes grandes; para uso individual basta una GPU consumer.
- Opciones de despliegue: transformers (PyTorch), text-embeddings-inference (tag `text-embeddings-inference`), endpoints compatibles de Hugging Face. No se documenta soporte de vLLM, llama.cpp ni Ollama (no aplica a este tipo de modelo).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera inferencia en decenas de milisegundos por muestra en GPU y en cientos de milisegundos en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-deberta-v3-base-dims-context-contarga-reader | 184 M | 256 tokens (truncación del ejemplo) | Emoción + appraisal condicionado a contexto | CC BY 4.0 | Hugging Face |
| microsoft/deberta-v3-base | 184 M | 512 tokens | Modelo base general (no específico de emoción) | MIT | Hugging Face |
| Modelos de emoción clásicos (p. ej. roBERTa-base afinado para emoción) | ~125 M | 512 tokens | Clasificación de emoción sin contexto de argumento | variable | Hugging Face |

No se dispone de comparativas directas de rendimiento con alternativas en la información proporcionada; los datos de la tabla son estructurales, no de benchmarks.

## Limitaciones y advertencias

- Solo funciona correctamente con textos en el marco fijo especificado (hablante, tema, postura, familiaridad, argumento); fuera de él las predicciones no son válidas.
- Solo admite inglés.
- La puntuación de validación es baja (0,178 agregado), lo que indica una capacidad predictiva limitada y alto riesgo de error.
- Entrenado sobre un único corpus, lo que reduce la generalización a otros dominios o estilos.
- No es un modelo generativo: no debe usarse para producir texto, razonar ni mantener conversaciones.
- Riesgo de sesgos heredados del corpus de entrenamiento y del modelo base DeBERTa-v3.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero exige citar los trabajos del corpus de entrenamiento.
- No se documentan cuantizaciones ni optimizaciones para despliegue de alto throughput.
- Los umbrales de las categorías emocionales están en `card.json` y deben respetarse para reproducir el comportamiento esperado.

## Enlaces

- Hugging Face: https://huggingface.co/bamnlp/emotionhub-deberta-v3-base-dims-context-contarga-reader
- Modelo base: https://huggingface.co/microsoft/deberta-v3-base
- Corpus de entrenamiento (referencia): Greschner, Weber, Klinger (2026). Trust Me, I Can Convince You: The Contextualized Argument Appraisal Framework and the ContArgA Corpus. LREC.
- Sitio del proyecto: https://emotionanalysis.de
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.

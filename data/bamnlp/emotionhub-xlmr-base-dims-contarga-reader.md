# bamnlp/emotionhub-xlmr-base-dims-contarga-reader

## Resumen

ContArgA (reader) es un modelo de clasificación de texto derivado de FacebookAI/xlm-roberta-base, publicado por el grupo bamnlp y entrenado sobre el corpus ContArgA (reader). Su función no es generar texto, sino predecir, para un enunciado dado, un conjunto de dimensiones emocionales y de appraisal (valoración cognitiva) definidas en el esquema contarga-15. El modelo devuelve, en el rango 0..1, ocho categorías emocionales (anger, disgust, fear, joy, sadness, surprise, shame_guilt, trust) y quince dimensiones de appraisal como suddenness, pleasantness, response_urgency o cognitive_effort, entre otras.

Técnicamente es un XLM-RoBERTa base (278.049.800 parámetros, 12 capas, hidden size 768) al que se le han añadido pequeñas cabezas de salida lineales que operan sobre el estado oculto del primer token. Es relevante para investigación en análisis emocional fino y en psicología computacional, porque combina categorías discretas con dimensiones de appraisal en un único checkpoint ligero (0,6 GB) y con licencia permisiva CC BY 4.0.

El modelo está entrenado sobre un único corpus y solo declara inglés como idioma, con un rendimiento de validación modesto (0,217 en la métrica combinada del esquema contarga-15). Es, por tanto, una herramienta de investigación experimental más que un clasificador listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales sobre el primer token |
| Parametros totales | 278.049.800 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de uso trunca a 256 tokens; límite nativo de XLM-RoBERTa: 512 tokens) |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; admite cuantización estándar vía transformers/bitsandbytes, no documentada por el autor) |
| Idiomas soportados | en (inglés) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo base) y heads.pt (cabezas auxiliares, PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de FacebookAI/xlm-roberta-base, un encoder transformer de 12 capas y 768 dimensiones de estado oculto. Sobre el estado oculto del primer token (representación CLS) se aplican varias cabezas pequeñas, una por tipo de tarea, con la estructura Dropout(0.1) → Linear(768, 768) → Tanh → Dropout(0.1) → Linear(768, n_dims). Las cabezas se distribuyen en el fichero heads.pt y los umbrales de decisión para las categorías emocionales en card.json.

El entrenamiento se realizó sobre el corpus ContArgA (reader), presentado por Greschner, Weber y Klinger (2026) en LREC, con semilla 13. No se documentan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo ajuste fino adicional más allá del entrenamiento supervisado de las cabezas. Las dimensiones de appraisal se mapean desde una escala original de 1 a 5 al rango 0..1. No se menciona uso de RLHF ni DPO, algo esperable en un clasificador.

## Capacidades

- Clasificación multi-etiqueta de ocho emociones: anger, disgust, fear, joy, sadness, surprise, shame_guilt y trust, con sigmoide sobre los logits y umbrales definidos en card.json.
- Predicción de quince dimensiones de appraisal del esquema contarga-15: suddenness, suppression, familiarity, pleasantness, unpleasantness, consequencial_importance, positive_consequentiality, negative_consequentiality, consequence_manageability, internal_check, external_check, response_urgency, cognitive_effort, argument_internal_check y argument_external_check.
- Salidas continuas en el rango 0..1 para todas las dimensiones.
- Procesamiento por lotes con truncamiento configurable (el ejemplo de la model card usa max_length=256).
- No soporta tool calling, function calling, agentes, visión, audio ni generación de texto: es exclusivamente un clasificador.
- Capacidad multilingüe limitada: solo declara inglés, aunque el backbone XLM-RoBERTa tiene cobertura multilingüe previa no validada para esta tarea.

## Casos de uso

- Análisis de appraisal en investigación psicológica: el modelo permite puntuar textos según el marco ContArgA para estudiar cómo se valoran argumentos y eventos, gracias a sus quince dimensiones continuas.
- Detección de carga emocional en relatos o diarios: clasificar fragmentos como sueños o narraciones personales (el ejemplo de la model card usa un sueño) para medir miedo, sorpresa o urgencia de respuesta.
- Anotación asistida de corpus: preetiquetar grandes volúmenes de texto en inglés con las ocho emociones y las quince dimensiones para revisión humana posterior, reduciendo el coste de anotación manual.
- Estudios de argumentación y persuasión: las dimensiones argument_internal_check y argument_external_check permiten analizar la solidez percibida de argumentos en textos en inglés.
- Monitorización de contenido en investigación de salud mental: medir shame_guilt, sadness o fear en textos de pacientes con fines de estudio, siempre con supervisión clínica y sin uso diagnóstico.
- Experimentos de comparación de arquitecturas: al ser un checkpoint pequeño (0,6 GB) sobre XLM-RoBERTa base, sirve como línea base reproducible para comparar nuevos modelos de appraisal emocional.

## Benchmarks y rendimiento

| Metrica | Esquema | Resultado |
|---|---|---|
| Pearson r (dimensiones puntuadas) y macro-F1 (dimensiones sí/no) | contarga-15 | 0,217 |

No se han publicado resultados de benchmarks adicionales (MMLU, GLUE, etc.) en la información disponible. El único dato de validación es la puntuación combinada de 0,217 para el esquema contarga-15.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M de parámetros), unos 0,6 GB en fp16 y menos de 0,4 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; funciona en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe holgadamente en GPU de consumo, e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (PyTorch), Text Embeddings Inference (el modelo declara endpoints_compatible), y exportación a ONNX o cuantización con bitsandbytes.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-contarga-reader | 278 M | 512 tokens (nativo XLM-R) | Emociones + appraisal (contarga-15) | CC BY 4.0 | Hugging Face |
| bamnlp (otros modelos emotionhub) | no disponible | no disponible | Emociones | no disponible | Hugging Face (mismo autor) |
| FacebookAI/xlm-roberta-base | 278 M | 512 tokens | Modelo base (MLM) | MIT | Hugging Face |
| j-hartmann/emotion-english-distilroberta-base | 82 M | 512 tokens | 7 emociones (Ekman) | MIT | Hugging Face |

La comparativa con alternativas de appraisal es limitada porque no se dispone de datos de otros modelos del mismo esquema en la información proporcionada. Frente a clasificadores de emociones clásicos como el de j-hartmann, este modelo añade las quince dimensiones de appraisal, pero con un rendimiento de validación bajo (0,217) y solo entrenado en un corpus.

## Limitaciones y advertencias

- Rendimiento de validación bajo: 0,217 en la métrica combinada del esquema contarga-15, lo que indica predicciones poco fiables para uso crítico.
- Entrenado sobre un único corpus (ContArgA reader), lo que limita la generalización a otros dominios o registros.
- Solo inglés declarado; el uso en otros idiomas no está validado aunque el backbone sea multilingüe.
- Riesgo de alucinación no aplica como tal (no genera texto), pero sí de clasificaciones erróneas o sobreconfiadas en textos fuera de distribución.
- Sesgos no documentados: no se detallan sesgos demográficos, culturales o de dominio en la información disponible.
- Licencia CC BY 4.0: permite uso comercial con atribución, pero obliga a citar los papers del corpus de entrenamiento (Greschner, Weber y Klinger, 2026).
- Requiere cargar manualmente las cabezas desde heads.pt y los umbrales desde card.json; no es un pipeline de clasificación estándar de un solo paso.
- No apto para diagnóstico clínico ni para decisiones automatizadas de alto riesgo sin validación adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-contarga-reader
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Paper del corpus (LREC 2026): https://aclanthology.org/2026.lrec-main.659/
- Datos del corpus en formato unificado: https://www.emotionanalysis.de/datasets/#contarga@reader
- Portal del proyecto: https://www.emotionanalysis.de/

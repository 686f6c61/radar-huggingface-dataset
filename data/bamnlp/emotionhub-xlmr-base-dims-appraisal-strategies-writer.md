# bamnlp/emotionhub-xlmr-base-dims-appraisal-strategies-writer

## Resumen

Emotionhub-xlmr-base-dims-appraisal-strategies-writer es un modelo de clasificación de texto derivado de FacebookAI/xlm-roberta-base, desarrollado por el grupo bamnlp en el marco del proyecto emotionanalysis.de. Su función es doble: por un lado predice seis categorías emocionales (ira, asco, miedo, alegría, tristeza y vergüenza/culpa) y, por otro, estima siete dimensiones de appraisal según el esquema Smith-Ellsworth-7 (atención, certeza, esfuerzo, agrado, responsabilidad, control y circunstancia), expresadas como probabilidades en el rango 0..1.

El modelo se ha afinado exclusivamente sobre un único corpus: el conjunto de anotaciones de estrategias de appraisal de Hofmann, Troiano y Klinger (WASSA 2021), en su variante "writer". Esto lo convierte en una pieza muy especializada dentro del ecosistema emotionanalysis.de, pensada para investigadores que necesitan descomponer una emoción en sus componentes cognitivos (appraisal) y no solo etiquetar la emoción final.

Con 278 millones de parámetros, arquitectura XLM-RoBERTa base y soporte para alemán e inglés, es un modelo ligero y desplegable en hardware modesto, pero de alcance deliberadamente acotado: una sola fuente de entrenamiento, dos idiomas y una licencia CC BY 4.0 que exige citar los trabajos del corpus.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (XLM-RoBERTa base) con cabezas de clasificación lineales sobre el primer token |
| Parametros totales | 278.048.262 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (límite de XLM-RoBERTa base); el ejemplo de uso trunca a 256 |
| Tipos de cuantizacion | no disponible (pesos safetensors en fp32; cuantización posible vía herramientas estándar) |
| Idiomas soportados | alemán (de), inglés (en) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (modelo) y heads.pt (cabezas auxiliares en PyTorch) |

## Arquitectura y entrenamiento

El modelo parte de XLM-RoBERTa base, un encoder transformer multilingüe preentrenado con enmascaramiento de tokens sobre corpus multilingües. Sobre la representación del primer token (último estado oculto) se aplican cabezas ligeras independientes: una para las categorías emocionales, que se resuelven con sigmoid sobre los logits y umbrales definidos en card.json, y varias para las dimensiones de appraisal. Cada cabeza auxiliar es un pequeño perceptrón (dropout, capa lineal de tamaño hidden_size, tanh, dropout y capa lineal de salida) cuyos pesos se distribuyen en el fichero heads.pt.

El entrenamiento se realizó exclusivamente sobre el corpus de estrategias de anotación de appraisal de Hofmann, Troiano y Klinger (WASSA 2021), en la variante "writer", con semilla 13. No se documentan en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo etapas de RLHF o DPO; al tratarse de un modelo de clasificación, no se emplean técnicas de alineación generativa. La validación reporta un 0.818 agregado (Pearson r para dimensiones continuas, macro-F1 para las binarias) en el esquema Smith-Ellsworth-7.

## Capacidades

- Clasificación multi-etiqueta de emociones: ira, asco, miedo, alegría, tristeza y vergüenza/culpa, con umbrales calibrados en card.json.
- Predicción de siete dimensiones de appraisal Smith-Ellsworth-7: atención, certeza, esfuerzo, agrado, responsabilidad, control y circunstancia, como probabilidades 0..1.
- Procesamiento bilingüe alemán-inglés.
- Análisis a nivel de texto corto (hasta 512 tokens, con truncamiento recomendado a 256 en el ejemplo oficial).
- Integración con la librería transformers y con Text Embeddings Inference / endpoints compatibles.
- No soporta tool calling, agentes, visión, audio ni generación de texto: es un clasificador, no un modelo generativo.

## Casos de uso

- Investigación en psicología computacional: descomponer textos narrativos (por ejemplo, diarios o relatos) en las siete dimensiones de appraisal para estudiar cómo se construye cognitivamente una emoción, aprovechando que el modelo está entrenado sobre un corpus anotado específicamente para ello.
- Análisis de testimonios y entrevistas: clasificar respuestas abiertas en alemán o inglés y obtener, además de la emoción dominante, el grado de control o responsabilidad percibidos, útil en estudios de evaluación cognitiva.
- Moderación de contenido sensible: detectar textos con alta carga de miedo o vergüenza/culpa combinados con baja certeza, señal de posible angustia, en plataformas bilingües.
- Monitorización de experiencia de cliente: analizar reseñas o encuestas en alemán e inglés para separar la emoción (alegría, ira) de su appraisal (agrado, control), lo que permite priorizar casos con baja percepción de control.
- Etiquetado asistido de corpus: preanotar datasets de emociones y appraisal para revisión humana, reduciendo el coste de anotación manual en proyectos de lingüística de corpus.
- Investigación en narrativa y literatura: analizar la evolución de las dimensiones de appraisal a lo largo de un texto fragmentado en pasajes de hasta 256 tokens, por ejemplo en estudios de recepción literaria.
- Filtrado previo en pipelines de análisis de opinión: usar las salidas probabilísticas como features adicionales en un modelo posterior (stacking) para tareas de detección de emociones finas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Validación esquema smith-ellsworth-7 (Pearson r para dimensiones continuas, macro-F1 para binarias) | 0.818 |
| Comparación con otros modelos | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es esperable al tratarse de un clasificador de emociones y no de un modelo generativo.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,1 GB para los pesos (278 M parámetros), más memoria de activaciones según el batch; en fp16 en torno a 0,6 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; funciona en RTX 3060, RTX 4060, RTX 4090, A100 y H100 sin problema.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna e incluso en CPU para lotes pequeños.
- Opciones de despliegue: transformers (con el código de ejemplo de la model card), Text Embeddings Inference, endpoints compatibles con Hugging Face; no se documenta soporte nativo en llama.cpp u Ollama, al no ser un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño y la arquitectura, se espera un throughput alto en GPU y moderado en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Tarea | Licencia |
|---|---|---|---|---|---|
| bamnlp/emotionhub-xlmr-base-dims-appraisal-strategies-writer | 278 M | 512 | de, en | Emociones + appraisal Smith-Ellsworth-7 | CC BY 4.0 |
| FacebookAI/xlm-roberta-base | 278 M | 512 | multilingüe | Modelo base (no clasificador) | MIT |
| Modelos de emoción tipo GoEmotions (RoBERTa) | ~125 M | 512 | en | Emociones (28 categorías) | varía según checkpoint |
| Otros modelos emotionanalysis.de (mismo proyecto) | ~278 M | 512 | de, en | Emociones y/o appraisal según variante | CC BY 4.0 |

La comparación cuantitativa de rendimiento con alternativas no está disponible en la información proporcionada; la principal diferencia frente a clasificadores de emoción convencionales es la salida de dimensiones de appraisal, poco frecuente en modelos públicos.

## Limitaciones y advertencias

- Entrenado sobre un único corpus (variante "writer" de Hofmann et al., 2021): la generalización a otros dominios o géneros textuales no está validada y puede degradarse.
- Solo cubre alemán e inglés; no se garantiza comportamiento en otras lenguas pese a la base multilingüe de XLM-RoBERTa.
- El modelo es un clasificador, no un generador: no produce texto ni razonamiento, y no admite tool calling ni agentes.
- Riesgo de sesgos heredados del corpus de anotación y del preentrenamiento de XLM-RoBERTa; las etiquetas de emoción y appraisal son subjetivas y dependen de los anotadores originales.
- La licencia CC BY 4.0 permite uso comercial, pero exige atribución y citar los papers del corpus de entrenamiento; conviene revisar los términos de la obra de Hofmann, Troiano y Klinger.
- Los umbrales de las categorías emocionales están fijados en card.json; cambiarlos altera la precisión y el recall, por lo que deben calibrarse para cada aplicación.
- El truncamiento a 256 tokens en el ejemplo oficial implica que textos más largos pierden información; para documentos extensos hay que fragmentar.
- No se documentan métricas de calibración probabilística ni evaluación en dominios fuera del corpus de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/bamnlp/emotionhub-xlmr-base-dims-appraisal-strategies-writer
- Proyecto emotionanalysis.de: https://www.emotionanalysis.de/
- Datasets del proyecto (appraisal-strategies@writer): https://www.emotionanalysis.de/datasets/#appraisal-strategies@writer
- Paper del corpus de entrenamiento (WASSA 2021): https://aclanthology.org/2021.wassa-1.17/
- Modelo base XLM-RoBERTa: https://huggingface.co/FacebookAI/xlm-roberta-base

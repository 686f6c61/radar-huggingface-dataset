# AhmedBenel/maghrebi-yt-dialect-id-charsvm

## Resumen

maghrebi-yt-dialect-id-charsvm es un clasificador de texto desarrollado por AhmedBenel (Ahmed Benelkhiraoui) que identifica el dialecto magrebí de un texto entre tres variantes: argelino (DZ), marroquí (MA) y tunecino (TN). A diferencia de los modelos basados en transformers, se trata de un pipeline clásico de aprendizaje automático compuesto por vectorización TF-IDF de n-gramas de caracteres (rango 1 a 5, con límites de palabra y 500 000 características) seguido de una máquina de vectores de soporte (SVM) lineal.

El modelo se entrenó sobre el split de entrenamiento del dataset Maghrebi YouTube Dialects, un corpus de comentarios de YouTube etiquetados por canal y con múltiples sistemas de escritura (árabe y latino). El autor reporta un macro-F1 de 74,07 en el conjunto de test. Su relevancia radica en que aborda un problema de identificación de dialectos con recursos escasos y variación ortográfica alta, donde los enfoques basados en n-gramas de caracteres suelen ser competitivos y mucho más ligeros que los modelos neuronales.

El artefacto se distribuye en formato joblib (serialización de scikit-learn) y está pensado para inferencia local mediante un script `predict.py` incluido en el repositorio. La licencia es CC-BY-4.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TF-IDF de n-gramas de caracteres (1-5, word-bounded, 500 000 características) + SVM lineal |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de bolsa de n-gramas, sin ventana de contexto) |
| Tipos de cuantizacion | no disponible (no aplica; artefacto joblib) |
| Idiomas soportados | no disponible (dialectos magrebíes: argelino, marroquí, tunecino; escritura árabe y latina según el dataset) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | joblib (`model.joblib`) |

## Arquitectura y entrenamiento

El modelo sigue un pipeline clásico de procesamiento de lenguaje natural: primero transforma el texto de entrada en una representación TF-IDF de n-gramas de caracteres de longitud 1 a 5, restringidos a límites de palabra, con un vocabulario de 500 000 características. Sobre esa representación se entrena un clasificador SVM lineal para la tarea de clasificación multiclase (DZ, MA, TN).

El entrenamiento se realizó sobre el split de train del dataset Maghrebi YouTube Dialects, un corpus de comentarios de YouTube etiquetados a nivel de canal y con múltiples sistemas de escritura. No se dispone de información sobre el número de tokens, la composición exacta del dataset, ni sobre técnicas de ajuste fino como RLHF o DPO, que no aplican a este tipo de modelo. La innovación técnica principal es el uso de n-gramas de caracteres para capturar la variación ortográfica y los préstamos lingüísticos presentes en los comentarios de YouTube, evitando la dependencia de tokenizadores y vocabularios cerrados.

## Capacidades

- Clasificación de texto en tres clases de dialecto magrebí: argelino (DZ), marroquí (MA) y tunecino (TN).
- Manejo implícito de múltiples sistemas de escritura (árabe y latino) gracias a la representación por n-gramas de caracteres.
- Inferencia local rápida mediante el script `predict.py` incluido en el repositorio.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües generales más allá de las clases entrenadas.
- No dispone de modo de razonamiento (thinking), visión ni audio.

## Casos de uso

- Moderación y análisis de comentarios en YouTube: el modelo permite etiquetar automáticamente comentarios por dialecto magrebí para segmentar audiencias o enrutar contenido en plataformas con presencia norteafricana.
- Enrutamiento de atención al cliente: en un sistema de soporte multirregión, el clasificador puede dirigir conversaciones hacia agentes o respuestas específicas de cada variante dialectal (DZ, MA, TN).
- Análisis de redes sociales y estudios sociolingüísticos: investigadores pueden cuantificar la distribución de dialectos en corpus de comentarios para estudiar variación lingüística y préstamos entre escrituras.
- Filtrado previo en pipelines de datos: antes de entrenar modelos más grandes, el clasificador puede separar subconjuntos por dialecto para construir datasets especializados.
- Detección de contenido regional en plataformas de streaming o foros: el modelo ayuda a identificar la procedencia dialectal de textos generados por usuarios para personalizar recomendaciones.
- Anonimización o agrupación de corpus: en tareas de gestión documental, permite agrupar textos por variante dialectal antes de aplicar procesos posteriores de traducción o resumen.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Macro-F1 (test) | 74,07 |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el artefacto es un modelo joblib de SVM lineal con 500 000 características, por lo que cabe en CPU y en cualquier GPU con unos pocos cientos de MB de memoria.
- GPU recomendadas: no requiere GPU; funciona en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en consumer GPU: sí, y también en CPU sin aceleración.
- Opciones de despliegue: inferencia local con Python y scikit-learn mediante `predict.py`; no aplica vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos neuronales.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por la naturaleza del modelo (TF-IDF + SVM lineal) se espera baja latencia en CPU, pero no se han publicado cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Clases | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| maghrebi-yt-dialect-id-charsvm | TF-IDF + SVM lineal | DZ / MA / TN | no aplica | CC-BY-4.0 | Hugging Face (joblib) |
| Modelos neuronales de identificación de dialecto árabe | Transformers ajustados | Variable | Variable | Variable | no disponible |
| Clasificadores clásicos de dialecto árabe (n-gramas + SVM) | TF-IDF + SVM | Variable | no aplica | Variable | no disponible |

No se dispone de datos comparativos publicados en la información proporcionada para establecer una comparativa cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- El macro-F1 reportado (74,07) indica un rendimiento moderado; conviene validar el modelo en el dominio concreto de despliegue antes de usarlo en producción.
- El modelo está entrenado específicamente sobre comentarios de YouTube; su rendimiento puede degradarse en otros dominios (noticias, literatura, conversación formal).
- No se dispone de información sobre sesgos del dataset ni sobre su composición demográfica.
- Riesgo de confusión entre dialectos cercanos (especialmente entre variantes magrebíes con solapamiento léxico y ortográfico).
- La licencia CC-BY-4.0 permite uso comercial con atribución, pero exige citar el trabajo correspondiente.
- El modelo no genera texto ni razona; es exclusivamente un clasificador de tres clases.
- La model card indica cargar `model.joblib` únicamente desde este repositorio, por lo que se recomienda verificar la procedencia del artefacto.
- El paper asociado está en revisión, por lo que los detalles metodológicos y de evaluación pueden cambiar tras su publicación.

## Enlaces

- Hugging Face: https://huggingface.co/AhmedBenel/maghrebi-yt-dialect-id-charsvm
- Dataset: https://huggingface.co/datasets/AhmedBenel/maghrebi-yt-dialects
- Cita (BibTeX en la model card): Benelkhiraoui, Ahmed; El Bazi, Ismail; Moussa, Hicham. "A Channel-Labelled Multi-Script Corpus of Algerian, Moroccan and Tunisian YouTube Comments for Dialect Identification", 2026 (manuscrito en revisión).

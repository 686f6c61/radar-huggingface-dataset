# Basir58/mailguard-ai-email-spam-classifier

## Resumen

MailGuard AI es un clasificador binario de correo electrónico (spam frente a legítimo) publicado por el usuario Basir58 en Hugging Face. No es un modelo de lenguaje neuronal: se trata de un pipeline clásico de scikit-learn que combina una vectorización TF-IDF con un clasificador de regresión logística, serializado en un único artefacto `joblib`. El repositorio pesa 0.0 GB según los metadatos de Hugging Face, lo que refleja el tamaño reducido del artefacto.

El sistema se entrenó sobre 38.963 correos depurados y deduplicados procedentes del fichero `CEAS_08.csv` del Phishing Email Dataset de Kaggle. Su interés práctico reside en que ofrece una línea base de filtrado de spam muy ligera, entrenable y desplegable sin GPU, con métricas de validación cruzada estratificada por remitente (F1 de 99,47 % y ROC-AUC de 99,94 %). Es relevante como componente de bajo coste en pipelines de correo, como referencia para comparar con clasificadores basados en transformers o como ejemplo didáctico de ingeniería de características clásica aplicada a texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline scikit-learn: TF-IDF (50.000 features, n-gramas 1-2, sublinear TF, stop words en inglés) + regresión logística (max_iter=1000, class_weight=balanced) |
| Parametros totales | No disponible (el número de coeficientes depende del vocabulario ajustado; el vectorizador admite hasta 50.000 features) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (no es un modelo secuencial; el TF-IDF procesa el texto completo del correo sin ventana fija) |
| Tipos de cuantizacion | No aplica (artefacto joblib de coma flotante; no se documentan variantes cuantizadas) |
| Idiomas soportados | No disponible en metadatos; el preprocesado usa stop words en inglés y el corpus de entrenamiento es en inglés |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | joblib (`mailguard_logreg_pipeline.joblib`) |

## Arquitectura y entrenamiento

La arquitectura es un pipeline lineal de dos etapas. La primera es un `TfidfVectorizer` configurado con un máximo de 50.000 características, rango de n-gramas (1, 2), `min_df=2`, `max_df=0.95`, TF sublineal activado y lista de stop words en inglés. La segunda es una `LogisticRegression` con 1.000 iteraciones máximas, ponderación de clases balanceada y semilla 42. Ambos componentes se encapsulan en un `Pipeline` de scikit-learn y se serializan conjuntamente con joblib.

El entrenamiento se realizó sobre 38.963 registros con la columna `email_text` como entrada y `label` como objetivo (0 = legítimo, 1 = spam). El preprocesado incluyó tratamiento de valores ausentes, combinación de asunto y cuerpo en un único campo de texto, normalización del texto y eliminación de duplicados exactos. La evaluación se hizo mediante validación cruzada estratificada de cinco pliegues agrupada por identidad del remitente, lo que reduce la fuga de información entre particiones. No se documenta uso de RLHF, DPO ni ajuste fino adicional; el modelo no emplea mecanismos de decodificación especulativa ni atención, al no ser un transformer.

## Capacidades

- Clasificación binaria de texto: devuelve la etiqueta SPAM o LEGITIMATE y una puntuación de spam entre 0 y 1.
- Extracción de características TF-IDF con unigramas y bigramas sobre el texto combinado de asunto y cuerpo.
- Función de inferencia reutilizable `classify_email()` incluida en el repositorio.
- Procesamiento en CPU sin dependencias de GPU.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento (thinking mode), visión ni audio.
- Capacidad multilingüe no documentada; el preprocesado está orientado al inglés.

## Casos de uso

- Filtrado previo en pasarelas de correo: el pipeline puede ejecutarse en CPU por cada mensaje entrante antes de entregarlo al usuario, con un coste de milisegundos y sin GPU.
- Enrutado de bandeja de entrada: clasificar correos como spam o legítimos para decidir si van a la carpeta de spam o a la bandeja principal, usando la puntuación de spam como umbral configurable.
- Línea base en proyectos de moderación de contenido: sirve como referencia para medir la mejora de un transformer frente a un enfoque clásico antes de invertir en infraestructura.
- Detección de campañas masivas: al agrupar por remitente en la validación, el modelo está pensado para generalizar entre remitentes, lo que ayuda a identificar envíos masivos no vistos durante el entrenamiento.
- Prototipado rápido en entornos educativos: el repositorio incluye `inference.py` y `requirements.txt`, lo que permite integrar el clasificador en un cuaderno o script en pocos minutos.
- Prefiltrado en sistemas de seguridad de correo: como primera capa que descarta spam evidente antes de aplicar análisis más costosos como comprobación de URL o modelos de phishing.
- Clasificación por lotes de archivos de correo: al ser un pipeline determinista y ligero, puede procesar grandes volúmenes de correos históricos para etiquetarlos y construir estadísticas.

## Benchmarks y rendimiento

Resultados de validación cruzada estratificada de cinco pliegues agrupada por remitente, según la model card:

| Metrica | Valor medio |
|---|---|
| Accuracy | 99,42 % |
| Precision | 99,56 % |
| Recall | 99,38 % |
| F1-score | 99,47 % |
| ROC-AUC | 99,94 % |

Estos valores corresponden a validación interna sobre el mismo conjunto de datos; no se ha realizado evaluación en un conjunto externo independiente.

## Requisitos de hardware

- VRAM: no requiere GPU; el pipeline se ejecuta en CPU.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer: el artefacto joblib y el vocabulario TF-IDF ocupan del orden de decenas de megabytes en memoria.
- Opciones de despliegue: Python con scikit-learn y joblib; integrable en servicios web (Flask, FastAPI), funciones serverless o scripts de línea de comandos. No aplica vLLM, llama.cpp, Ollama ni TGI, que son para modelos de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada; por la naturaleza del pipeline, la inferencia es de milisegundos por correo en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MailGuard AI | TF-IDF + regresión logística | No disponible (hasta 50.000 features TF-IDF) | No aplica | CC BY-SA 4.0 | Hugging Face (joblib) |
| Clasificadores de spam con transformers (p. ej. fine-tuning de BERT) | Transformer encoder | Cientos de millones | 512 tokens típicos | Variable según modelo base | Hugging Face |
| Filtros bayesianos clásicos (Naive Bayes) | Modelo probabilístico | No disponible | No aplica | Variable | Implementaciones abiertas |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Diseñado para clasificación de spam, no para detección verificada de phishing.
- El rendimiento en conjuntos de datos no vistos puede diferir de las métricas de validación interna.
- Las puntuaciones de spam son probabilidades estimadas y no necesariamente calibradas.
- No debe considerarse una solución de seguridad de correo autónoma.
- Los patrones de spam y el lenguaje de los correos evolucionan con el tiempo, lo que puede degradar el rendimiento.
- La licencia CC BY-SA 4.0 impone obligaciones de atribución y ShareAlike para obras derivadas; conviene revisar su aplicabilidad en uso comercial.
- El preprocesado usa stop words en inglés, por lo que el comportamiento en otros idiomas no está garantizado.
- No se redistribuye el dataset original ni el procesado en el repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Basir58/mailguard-ai-email-spam-classifier
- Dataset de origen en Kaggle: https://www.kaggle.com/datasets/naserabdullahalam/phishing-email-dataset
- Publicación asociada al dataset: Champa, A. I., Rabbi, M. F., & Zibran, M. F. (2023). *Phishing Email Curated Datasets*. Zenodo. https://doi.org/10.5281/zenodo.8339691
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

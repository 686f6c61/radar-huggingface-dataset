# Aishaaaaaahdiei3u/arabic-sentiment-professional-v2

## Resumen
`arabic-sentiment-professional-v2` es un proyecto de clasificación de sentimiento en árabe publicado por el usuario Aishaaaaaahdiei3u en Hugging Face. Consiste en un clasificador lineal de tres clases (positivo, mixto y negativo) implementado con `LinearSVC` sobre características TF-IDF de palabras y n-gramas de caracteres, no en una red neuronal profunda. El modelo se distribuye dentro de un repositorio completo de 0,2 GB que incluye código fuente, datos, artefactos de entrenamiento, notebook y una aplicación de demostración con Gradio.

Se entrenó con la variante árabe de 99 999 reseñas denominada `ar_reviews_100k.tsv`, con divisiones fijas mediante semilla 42. El interés actual del proyecto radica en que es un ejemplo reproducible y ligero de un pipeline de clasificación de sentimiento en árabe con una clase "mixta" explícita, útil como línea base frente a modelos basados en transformadores como MARBERT o AraBERT. El autor también publica un modelo BERT relacionado en otro repositorio.

La licencia es MIT y el modelo únicamente soporta árabe. El pipeline declarado es `text-classification`, con etiquetas `accuracy` y `f1` como métricas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador lineal `LinearSVC` (scikit-learn) sobre características TF-IDF de palabras y n-gramas de caracteres |
| Parámetros totales | No disponible (no es un modelo neuronal con parámetros declarados) |
| Parámetros activos | No aplica |
| Longitud de contexto | No disponible (no es un modelo de contexto secuencial; trabaja sobre bolsas de n-gramas) |
| Tipos de cuantización | No disponible (pesos serializados con `joblib`) |
| Idiomas soportados | Árabe (`ar`) |
| Licencia | MIT |
| Formato de pesos | `joblib` (artefacto de scikit-learn) |

## Arquitectura y entrenamiento
El modelo es un clasificador lineal `LinearSVC` de scikit-learn aplicado sobre una representación TF-IDF que combina características a nivel de palabra y n-gramas de caracteres. Este diseño es habitual en líneas base de clasificación de texto: separa bien las clases con un coste computacional mínimo y ofrece inferencia en milisegundos por muestra. El pipeline de preprocesamiento está documentado en `src/cleaning.py` e incluye normalización Unicode, eliminación de signos de tashkil y de alargamiento tipográfico, normalización de hamzas y limpieza de enlaces.

Los datos proceden de `ar_reviews_100k.tsv`, con 99 999 reseñas etiquetadas en tres clases: positiva, mixta y negativa. La división se realizó con semilla 42 en `src/prepare_data.py` y los conjuntos incluidos son entrenamiento, validación y prueba (14 997 ejemplos de test). El entrenamiento se ejecuta mediante `models/train_ml.py`. El repositorio incluye también `models/train_transformer.py` para entrenar MARBERT o AraBERT sobre las mismas divisiones, aunque el modelo publicado aquí no corresponde a ese entrenamiento neuronal.

## Capacidades
- Clasificación de texto en tres categorías: positiva, mixta y negativa.
- Manejo explícito de sentimiento mixto, con etiqueta propia distinta a las dos polaridades puras.
- Preprocesamiento de árabe: normalización de formas del alif/hamza, eliminación de tashkil y de alargamiento, limpieza de enlaces.
- Inferencia por línea de comandos mediante `deployment/inference.py` y a través de la aplicación Gradio incluida en el repositorio y en el Space `arabic-linear-demo`.
- Evaluación automática y análisis de errores mediante `evaluation/` y pruebas con `pytest`.
- No dispone de tool calling, modo agente, capacidades de visión, audio ni razonamiento multi-paso.

## Casos de uso
- Clasificación de reseñas de comercio electrónico en árabe: el modelo asigna a cada reseña una etiqueta positiva, mixta o negativa; la clase mixta permite detectar opiniones con méritos y quejas simultáneos, tal como el ejemplo del propio autor con comida y servicio.
- Monitorización de opiniones en tiendas de aplicaciones: procesar en lote reseñas en árabe para obtener conteos por categoría en un pipeline de análisis posterior con Elasticsearch o BigQuery.
- Filtro previo para sistemas de atención al cliente: usar la etiqueta negativa o mixta para enrutar las quejas hacia un equipo humano con mayor prioridad.
- Análisis de reviews en plataformas de reserva (restaurantes, hoteles, alquileres) para segmentar feedback positivo y negativo por establecimiento.
- Creación de conjuntos etiquetados de referencia en proyectos de NLP árabe: el repositorio contiene divisiones estables con semilla fija y métricas por clase, útil para validar modelos más grandes.
- Pruebas de concepto en entornos sin GPU: por su tamaño ligero y formato `joblib`, el modelo puede desplegarse en un contenedor Docker pequeño en servicios de baja latencia.
- Evaluación de preprocesamiento: el propio autor propone experimentar con variantes de limpieza manteniendo fijado el conjunto de test y observando el F1 de la clase mixta.

## Benchmarks y rendimiento
Los resultados declarados por el autor en la model card sobre el conjunto de test (14 997 ejemplos) son los siguientes:

| Métrica | Valor |
|---|---|
| Accuracy | 0,6644 |
| Macro-F1 | 0,6633 |
| F1 clase `Mixed` | ≈ 0,5647 |
| F1 clases `Positive` y `Negative` | ≈ 0,71 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) ni comparativas numéricas detalladas frente a los modelos MARBERT o AraBERT en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no requiere GPU; al ser un clasificador lineal con TF-IDF serializado con `joblib`, funciona en CPU.
- GPU recomendadas: no procede; no hay aceleración GPU en el pipeline publicado.
- Compatibilidad con GPU de consumo: sí, irrelevante en este caso porque la inferencia es en CPU.
- Opciones de despliegue: Python con `scikit-learn` y `joblib`; inferencia directa con `deployment/inference.py`; aplicación Gradio (`app.py`) y el Space `arabic-linear-demo`.
- Latencia y throughput: no disponibles; los clasificadores lineales sobre TF-IDF suelen estar en el rango de milisegundos por muestra en CPU, pero no se documentan cifras exactas.
- Tamaño del repositorio: 0,2 GB, que incluye código, datos y artefactos del proyecto completo.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `arabic-sentiment-professional-v2` | LinearSVC sobre TF-IDF (palabra + char) | No disponible | No aplica | MIT | Hugging Face, repo completo con datos |
| `Aishaaaaaahdiei3u/arabic-sentiment-bert` | BERT (según descripción del autor) | No disponible | No disponible | No disponible | Hugging Face (repositorio separado) |
| MARBERT / AraBERT (mencionados por el autor) | Transformers BERT para árabe | No disponible | No disponible | No disponible | Hugging Face (repositorios de terceros) |

No se ha encontrado en la información disponible un modelo comparable en tamaño o tarea con parámetros y resultados públicos directamente contrastables.

## Limitaciones y advertencias
- Precisión limitada: accuracy ≈ 0,6644 y macro-F1 ≈ 0,6633 en test indican un rendimiento modesto para uso en producción sin supervisión humana.
- La clase `Mixed` obtiene el peor resultado (F1 ≈ 0,5647), por lo que el modelo confundirá con frecuencia ejemplos mixtos como positivos o negativos.
- Riesgo de sesgo derivado del corpus `ar_reviews_100k.tsv`: el dominio de entrenamiento son reseñas, y el rendimiento fuera de ese dominio no está documentado.
- Variabilidad dialectal: el autor advierte explícitamente que deben evaluarse la negación, el sarcasmo y las diferencias entre dialectos árabes antes de usarlo fuera de los datos de entrenamiento.
- Es un modelo de clasificación con vocabulario cerrado a la TF-IDF; no maneja bien contextos largos ni relaciones de largo alcance.
- La licencia MIT permite uso comercial, pero la evaluación de producción corre a cargo del usuario.
- El autor señala que ChatGPT ayudó a revisar la model card, lo que conviene tener en cuenta al valorar la documentación.

## Enlaces
- [Hugging Face — arabic-sentiment-professional-v2](https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2)
- [Demo Gradio en Hugging Face Spaces — arabic-linear-demo](https://huggingface.co/spaces/Aishaaaaaahdiei3u/arabic-linear-demo)
- [Repositorio del modelo BERT relacionado — arabic-sentiment-bert](https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-bert)
- [Árbol de datos — split Arabic 100K](https://huggingface.co/Aishaaaaaahdiei3u/arabic-sentiment-professional-v2/tree/main/data)

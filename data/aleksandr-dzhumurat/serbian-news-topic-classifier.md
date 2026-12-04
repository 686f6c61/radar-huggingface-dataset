# aleksandr-dzhumurat/serbian-news-topic-classifier

## Resumen

El Serbian News Topic Classifier es un modelo de clasificación de texto en serbio desarrollado por aleksandr-dzhumurat, obtenido mediante fine-tuning del modelo base Jerteh-81 (obra de Mihailo Škorić y la Society for Language Resources and Technologies). Su función es asignar a cada noticia un único tema principal entre nueve categorías posibles (política, sociedad y educación, economía y negocios, crimen y justicia, incidentes y emergencias, deportes, cultura y entretenimiento, salud y estilo de vida, y ciencia, tecnología y medio ambiente), a partir del titular y el cuerpo del artículo.

El modelo resuelve el problema del enrutamiento temático y el triaje automático de noticias en serbio, un idioma con recursos limitados en el ecosistema de PLN. Se trata de un transformer tipo RoBERTa de aproximadamente 81 millones de parámetros, con una ventana de contexto de 512 tokens, y se distribuye en formato safetensors bajo licencia CC BY-SA 4.0.

Su relevancia radica en que cubre nueve temas frente a clasificadores previos del mismo autor centrados en una sola categoría, y en que ofrece métricas de evaluación desglosadas por tema, lo que permite calibrar su uso en producción con expectativas realistas sobre su fiabilidad por categoría.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo RoBERTa (encoder), con cabeza de clasificación de secuencia de 9 salidas |
| Parametros totales | 81.270.537 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (truncación en el uso de referencia; titular hasta 500 caracteres y cuerpo hasta 2400 caracteres) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Serbio (sr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte del checkpoint base Jerteh-81, un encoder transformer de la familia RoBERTa adaptado al serbio, al que se le añade una cabeza de clasificación de secuencia con nueve salidas. El ajuste fino se realizó durante cuatro épocas con una tasa de aprendizaje de 2e-5 y semilla 42, sobre un conjunto de entrenamiento de 2.548 artículos periodísticos. Los splits mantienen juntos los grupos de artículos duplicados y excluyen las noticias cuyo tema principal no estaba claro. El checkpoint final se seleccionó por precisión media (AP) macro en validación.

Una particularidad técnica destacable es que el entrenamiento empleó salidas sigmoides independientes, aunque la anotación solo asigna un tema principal por artículo. Por ello, las puntuaciones no son probabilidades calibradas y no se evaluaron predicciones de temas secundarios ni umbrales de decisión. La evaluación se realizó sobre 636 artículos de validación y 787 de test.

## Capacidades

- Clasificación de texto en serbio: asigna un tema principal entre nueve categorías a partir de titular y cuerpo de la noticia.
- Cobertura temática amplia: política, sociedad y educación, economía y negocios, crimen y justicia, incidentes y emergencias, deportes, cultura y entretenimiento, salud y estilo de vida, y ciencia, tecnología y medio ambiente.
- Manejo de texto en alfabeto cirílico y latino, según los ejemplos de la model card (se incluyen muestras en ambos alfabetos).
- Compatible con la librería transformers y con text-embeddings-inference y endpoints compatibles.
- No dispone de tool calling, capacidades de agente, generación de texto libre, visión, audio ni modo de razonamiento: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento temático en redacciones digitales: clasificar automáticamente los artículos entrantes para asignarlos a la sección o al editor correspondiente, aprovechando la alta fiabilidad observada en deportes (AP de test 0,9928) y política (0,9514).
- Triaje de agencias de noticias: priorizar y agrupar contenidos por tema antes de la revisión humana, usando el modelo como primer filtro sobre titulares y cuerpos de hasta 512 tokens.
- Moderación y organización de archivos periodísticos: etiquetar corpus históricos de noticias en serbio para facilitar búsquedas y análisis por categoría.
- Monitorización de medios: detectar el volumen de cobertura sobre economía, crimen y justicia o incidentes, útil para observatorios de medios y equipos de comunicación.
- Sistemas de recomendación de noticias: asignar temas a los artículos para personalizar la selección de contenidos por parte del lector.
- Investigación en PLN para lenguas eslavas del sur: servir como línea base reproducible para experimentos de clasificación temática en serbio, con métricas desglosadas por categoría ya publicadas.
- Filtrado previo en pipelines de análisis de sentimiento o resumen: separar previamente los artículos por tema para aplicar modelos especializados por dominio.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre los splits de validación y test:

| Split | Articulos | Top-1 accuracy | Top-1 macro F1 | Macro AP |
|---|---:|---:|---:|---:|
| Validación | 636 | 0,8239 | 0,7224 | 0,7843 |
| Test | 787 | 0,7954 | 0,6852 | 0,7667 |

AP por tema (uno contra el resto, sobre el tema principal anotado):

| Tema | AP validación | AP test |
|---|---:|---:|
| politics | 0,9525 | 0,9514 |
| society_education | 0,1799 | 0,1483 |
| economy_business | 0,8037 | 0,8010 |
| crime_justice | 0,9395 | 0,9037 |
| incidents_emergencies | 0,7220 | 0,7995 |
| sports | 0,9659 | 0,9928 |
| culture_entertainment | 0,9005 | 0,9452 |
| health_lifestyle | 0,8320 | 0,7281 |
| science_technology_environment | 0,7630 | 0,6302 |

## Requisitos de hardware

- VRAM estimada para inferencia: en torno a 330 MB en fp32 (81,27 M de parámetros), aproximadamente 165 MB en fp16 y menos de 100 MB en cuantización de 8 bits; el repositorio ocupa 0,3 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; A100, H100 o RTX 4090 no son necesarias y resultan sobredimensionadas para este modelo.
- Cabe holgadamente en GPU de consumo: GTX 1650, RTX 3050, RTX 4060 o superiores, e incluso puede ejecutarse en CPU con latencias aceptables para lotes pequeños.
- Opciones de despliegue: transformers (con AutoModelForSequenceClassification), text-embeddings-inference y endpoints compatibles; el formato safetensors es compatible con pipelines estándar de Hugging Face. No se indica soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Serbian News Topic Classifier | 81,27 M | 512 tokens | Clasificación temática en serbio (9 clases) | CC BY-SA 4.0 | Hugging Face |
| Serbian Crime News Classifier (mismo autor) | No disponible | No disponible | Clasificación de noticias de crimen en serbio | No disponible | Hugging Face |
| Jerteh-81 (modelo base) | 81,27 M (aproximado) | No disponible | Modelo base de lenguaje en serbio | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros clasificadores temáticos en serbio en la información proporcionada.

## Limitaciones y advertencias

- El modelo siempre selecciona una etiqueta: no existe una regla de abstención evaluada, por lo que no puede indicar cuándo no está seguro.
- Rendimiento muy desigual por tema: society_education presenta una AP de test de 0,1483, lo que desaconseja el enrutamiento automático en esa categoría y exige revisión humana.
- Las puntuaciones no son probabilidades calibradas (entrenamiento con sigmoides independientes y una sola etiqueta anotada); no deben usarse umbrales como si fueran fiabilidad.
- Las métricas se refieren únicamente a los artículos de test de este experimento y pueden no generalizar a otros medios, periodos temporales o formatos de texto.
- Una predicción temática no verifica ninguna acusación ni establece la culpabilidad de nadie; el modelo no debe usarse con fines de verificación factual.
- Limitación idiomática: solo serbio; no se ha evaluado su comportamiento en otros idiomas ni en variantes dialectales.
- Licencia CC BY-SA 4.0: permite uso comercial, pero obliga a atribuir y a compartir las obras derivadas bajo la misma licencia, lo que puede condicionar su integración en productos propietarios.
- No se han publicado datos sobre sesgos, robustez ante texto adversarial ni comportamiento con entradas muy cortas o mal formadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/aleksandr-dzhumurat/serbian-news-topic-classifier
- Modelo base Jerteh-81: https://huggingface.co/jerteh/Jerteh-81
- Revisión del checkpoint base: https://huggingface.co/jerteh/Jerteh-81/tree/28be70e9327eaecb5604e8b5795601f5f3549920
- Clasificador de noticias de crimen del mismo autor: https://huggingface.co/aleksandr-dzhumurat/serbian-crime-news-classifier
- Paper de referencia (Škorić, 2024): https://arxiv.org/abs/2402.14379
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/

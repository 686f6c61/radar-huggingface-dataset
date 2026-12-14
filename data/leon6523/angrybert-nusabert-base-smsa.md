# leon6523/angrybert-nusabert-base-smsa

## Resumen

angrybert-nusabert-base-smsa es un modelo de clasificación de texto basado en la arquitectura BERT, publicado por el usuario leon6523 en Hugging Face. Según la model card, se trata de un ajuste fino realizado con la librería TextAttack sobre un modelo base BERT, con 10 épocas de entrenamiento, batch size de 16, longitud máxima de secuencia de 128 tokens y una tasa de aprendizaje inicial de 2e-05. El nombre del checkpoint sugiere que el modelo base es NuSaBERT (un BERT preentrenado para bahasa Indonesia y lenguas nusantaras) y que la tarea de ajuste es SMSA (sentiment analysis, análisis de sentimiento).

El modelo cuenta con 110.644.227 parámetros según los metadatos del Hub, lo que corresponde a la configuración estándar de BERT-base (12 capas, 768 dimensiones ocultas, 12 cabezas de atención). El repositorio ocupa 2,7 GB, un tamaño coherente con pesos en formato safetensors más posibles artefactos de entrenamiento. Se trata de un checkpoint de clasificación, no de un modelo generativo, por lo que su uso está orientado a etiquetar textos en categorías predefinidas.

La información pública disponible es muy limitada: no se especifican la licencia, los idiomas soportados, el pipeline declarado ni los conjuntos de datos concretos empleados en el ajuste. El único dato de rendimiento reportado es una accuracy de 0,9429 en el conjunto de evaluación, alcanzada tras 3 épocas. A pesar de la escasez de metadatos, el modelo es relevante para quienes necesiten un clasificador de sentimiento ligero sobre textos cortos en lenguas del sudeste asiático, siempre que se verifiquen sus capacidades empíricamente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder, ajustado con TextAttack) |
| Parámetros totales | 110.644.227 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (longitud máxima de secuencia durante el ajuste) |
| Tipos de cuantización | no disponible (pesos safetensors; cuantización no declarada por el autor) |
| Idiomas soportados | no disponible (el nombre sugiere bahasa Indonesia vía NuSaBERT) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder tipo BERT-base con 12 capas, 768 dimensiones ocultas y 12 cabezas de atención, lo que justifica los 110,6 millones de parámetros. El modelo parte de un checkpoint denominado NuSaBERT, un BERT preentrenado orientado a bahasa Indonesia y lenguas nusantaras, y se ajusta para una tarea de clasificación de secuencias con una cabeza lineal sobre el token [CLS]. La función de pérdida empleada fue entropía cruzada, propia de tareas de clasificación multiclase.

El proceso de ajuste fino se realizó con TextAttack: 10 épocas, batch size de 16, longitud máxima de secuencia de 128 y learning rate inicial de 2e-05. El mejor resultado en el conjunto de evaluación (accuracy de 0,9429) se obtuvo tras 3 épocas, lo que sugiere un posible sobreajuste en las épocas posteriores. No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de regularización adicionales, aumento de datos o decodificación especulativa (no aplicable en clasificación).

## Capacidades

- Clasificación de texto: el modelo está diseñado para asignar una etiqueta a una secuencia de entrada, presumiblemente análisis de sentimiento (SMSA) sobre textos cortos.
- Análisis de sentimiento: por el nombre del checkpoint, la tarea objetivo es la clasificación de polaridad en mensajes cortos, aunque el número y las etiquetas exactas de las clases no se detallan.
- Procesamiento de secuencias cortas: la ventana de 128 tokens lo limita a frases, tuits, SMS o reseñas breves.
- Multilingüismo: potencialmente orientado a bahasa Indonesia y lenguas nusantaras por el modelo base NuSaBERT, si bien los idiomas no están declarados oficialmente.
- Tool calling / function calling: no soportado (modelo de clasificación, no generativo).
- Agentes y razonamiento multi-paso: no soportado.
- Generación de texto, código o matemáticas: no soportado.
- Modo thinking, visión o audio: no soportado.

## Casos de uso

- Análisis de sentimiento en redes sociales: clasificación de tuits y publicaciones cortas en bahasa Indonesia para monitorizar la percepción de marca, aprovechando la ventana de 128 tokens y el ajuste específico sobre textos breves.
- Moderación de comentarios: etiquetado automático de reseñas o comentarios de usuarios en plataformas de comercio electrónico para detectar opiniones negativas y priorizar la atención al cliente.
- Encuestas de satisfacción: procesamiento por lotes de respuestas abiertas cortas (NPS, CSAT) para agregar la polaridad de los comentarios y generar métricas automáticas.
- Enrutamiento de tickets de soporte: clasificación de mensajes entrantes según su tono para derivar casos negativos a agentes senior o a colas prioritarias.
- Investigación en procesamiento del lenguaje natural: uso como baseline de clasificación en indonesio dentro de experimentos académicos, dado su tamaño compacto y su entrenamiento reproducible con TextAttack.
- Filtrado de reseñas en marketplaces: detección de reseñas negativas o potencialmente problemáticas en catálogos de productos, integrable en pipelines de preprocesamiento por su bajo coste computacional.
- Anotación asistida de datasets: preetiquetado de grandes volúmenes de texto corto para acelerar el etiquetado humano en proyectos de datos.

## Benchmarks y rendimiento

| Métrica | Valor | Conjunto | Notas |
|---|---|---|---|
| Accuracy | 0,9429 | Conjunto de evaluación del autor | Mejor resultado, tras 3 épocas |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El único dato reportado es la accuracy de evaluación del propio autor, sin que se especifiquen el dataset, el número de ejemplos ni la distribución de clases.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,5 GB en fp32 (110,6 M de parámetros × 4 bytes), alrededor de 0,25 GB en fp16 y menos de 0,15 GB en int8.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; una NVIDIA T4, RTX 3060 o superior ofrece un rendimiento holgado.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 4090, etc.), e incluso en CPU para volúmenes moderados.
- Opciones de despliegue: Hugging Face Transformers (pipeline de text-classification), TextAttack para evaluación adversarial, ONNX Runtime para inferencia optimizada, y FastAPI o Flask para servir el modelo como microservicio.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput de cientos a miles de secuencias por segundo en GPU y de decenas a cientos en CPU, dependiendo del batch y la longitud.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| angrybert-nusabert-base-smsa | 110,6 M | 128 tokens | Clasificación (sentimiento) | no disponible | Hugging Face |
| indobert-base-p1 | ~124 M | 512 tokens | Modelo base (encoder) | MIT (según su model card pública) | Hugging Face |
| bert-base-multilingual-cased | ~178 M | 512 tokens | Modelo base (encoder) | Apache 2.0 | Hugging Face |

La comparación es aproximada: los dos alternativos son modelos base sin ajuste específico para sentimiento, mientras que angrybert-nusabert-base-smsa está ajustado para clasificación. No se dispone de datos de rendimiento comparables entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Información de licencia ausente: no se declara licencia, lo que impide confirmar si el uso comercial está permitido; es imprescindible contactar con el autor antes de usarlo en producción.
- Idiomas no declarados: aunque el nombre sugiere bahasa Indonesia, no se confirma oficialmente; el rendimiento en otros idiomas es desconocido.
- Ventana de contexto muy corta (128 tokens): textos más largos se truncan, lo que puede degradar la clasificación de documentos extensos.
- Riesgo de sobreajuste: el mejor resultado se obtuvo tras 3 épocas de 10, lo que sugiere que las épocas posteriores no mejoraron la generalización.
- Sesgos desconocidos: no se documenta la composición del dataset de ajuste, por lo que no se pueden evaluar sesgos de género, etnia o dominio.
- Riesgo de alucinación: no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas o poco calibradas en dominios distintos al de entrenamiento.
- Escasa validación externa: con 43 descargas y 0 likes, no hay evidencia de uso comunitario ni de evaluaciones independientes.
- Sin pipeline declarado: la ausencia de pipeline en el Hub obliga a cargar el modelo manualmente con AutoModelForSequenceClassification y a inferir el mapeo de etiquetas.
- Fecha de creación futura en los metadatos (2026): conviene verificar la integridad del repositorio antes de confiar en él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/leon6523/angrybert-nusabert-base-smsa
- TextAttack en GitHub: https://github.com/QData/TextAttack
- Documentación de TextAttack: https://textattack.readthedocs.io/

# arbi-restandi/indohotel-absa-indobert

## Resumen

IndoHotelABSA — IndoBERT aspect sentiment es un modelo de clasificación de texto en indonesio especializado en análisis de sentimiento basado en aspectos (ABSA) sobre reseñas de hoteles. Lo desarrolla el usuario arbi-restandi como parte del proyecto IndoHotelABSA, y se apoya en el encoder `indobenchmark/indobert-base-p1` afinado para una tarea de clasificación multitarea: para cada una de siete categorías de aspecto (ubicación, limpieza, servicio, habitación y facilidades, precio, comida y bebida, e instalaciones de apoyo) predice si el aspecto se menciona y, en caso afirmativo, su polaridad (positivo, negativo o neutro).

El modelo resuelve un problema clásico de extracción de opinión estructurada: convertir texto libre de reseñas en señales por aspecto, algo útil para reputación hotelera, paneles de calidad y análisis de opiniones a escala. Frente a un baseline TF-IDF + regresión logística (0,715 de macro-F1 de polaridad), el encoder afinado alcanza 0,780 de media en tres semillas, con una mejora modesta pero consistente.

Es relevante por su enfoque metodológico riguroso: separación estricta de train/validación/test, evaluación por semillas con intervalos de confianza bootstrap y una métrica principal bien definida. El repositorio ocupa 0,5 GB y la licencia es MIT, aunque el texto de las reseñas no se redistribuye.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (IndoBERT base, `indobenchmark/indobert-base-p1`) con una cabeza lineal de 28 logits |
| Parametros totales | no disponible (base IndoBERT, orden de 110-125 M; no confirmado en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitada por IndoBERT base, no especificada) |
| Tipos de cuantizacion | no disponible (pesos safetensors en precision original) |
| Idiomas soportados | indonesio (`id`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de IndoBERT base, un transformer encoder de tipo BERT preentrenado en indonesio, y le añade una única cabeza lineal que produce 28 logits: siete aspectos por cuatro clases (positivo, negativo, neutro y "no mencionado"). Cada grupo de cuatro logits se normaliza con softmax de forma independiente, de modo que el modelo resuelve simultáneamente la detección de mención y la polaridad por aspecto. Un aspecto se considera mencionado cuando `1 - p(no mencionado)` supera un umbral ajustado sobre el split de validación.

El entrenamiento usa el split `train_silver` de IndoHotelABSA v2 con 2.478 reseñas tras eliminar un duplicado exacto y una reseña cuyo texto aparecía en test. La validación consta de 100 reseñas gold, empleadas para early stopping y selección de umbral, y el test de 400 reseñas gold se evaluó una sola vez por semilla (42, 43, 44), sin usarse para selección de modelo ni ajuste de prompt. No se documenta en la información disponible el uso de RLHF, DPO ni datos adicionales más allá del corpus de reseñas.

## Capacidades

- Clasificación de sentimiento por aspecto en reseñas de hoteles en indonesio, con siete categorías canónicas.
- Detección de mención por aspecto: distingue entre aspecto discutido y no discutido.
- Predicción de polaridad por aspecto: positivo, negativo o neutro.
- Salida estructurada con confianza por predicción, apta para umbralizar precisión frente a recall.
- Procesamiento de texto de reseña de longitud corta a media (una reseña por inferencia).
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento; es un clasificador puro.
- Multilingüismo limitado al indonesio; el propio autor declara fuera de alcance el code-mixing y el argot.

## Casos de uso

- Monitorización de reputación hotelera: procesar lotes de reseñas y agregar la polaridad por aspecto para detectar caídas en limpieza o servicio antes de que afecten a la puntuación global.
- Paneles de calidad operativa: alimentar un cuadro de mando que muestre, por hotel y por periodo, la proporción de menciones negativas en habitación, comida o instalaciones.
- Enrutado de quejas: usar la polaridad negativa por aspecto para dirigir automáticamente reseñas con quejas de limpieza al equipo de housekeeping y las de comida al de restauración.
- Análisis competitivo: comparar la distribución de sentimiento por aspecto entre hoteles de una misma zona usando el mismo esquema de etiquetas.
- Priorización de reseñas para revisión humana: el umbral de mención configurable permite seleccionar solo las reseñas con mayor confianza para revisión manual, reduciendo el volumen de trabajo.
- Investigación en ABSA: servir como brazo afinado de referencia frente a baselines clásicos (TF-IDF + regresión logística) en experimentos con los mismos splits y métrica.
- Extracción de señales para modelos de ranking: convertir reseñas en vectores de polaridad por aspecto que alimenten sistemas de recomendación o búsqueda hotelera.

## Benchmarks y rendimiento

Métrica principal: macro-F1 sobre positivo y negativo en todos los pares (reseña, aspecto), con intervalos de confianza bootstrap sobre reseñas. El conjunto neutro se reporta aparte por su escasez (69 ejemplos gold).

| Metrica | Media | Desv. tip. | Por semilla |
|---|---:|---:|---|
| Polaridad macro-F1 (principal) | 0,780 | 0,016 | 0,793 / 0,762 / 0,784 |
| Macro-F1 de aspecto | 0,719 | 0,015 | 0,732 / 0,702 / 0,722 |
| F1 de mención | 0,885 | 0,009 | 0,891 / 0,875 / 0,889 |
| F1 de neutro | 0,073 | 0,013 | 0,066 / 0,067 / 0,088 |
| Umbral de mención | 0,38 | — | 0,40 / 0,40 / 0,35 |

Punto de referencia del baseline TF-IDF + regresión logística: 0,715 de macro-F1 de polaridad (IC 95 %: 0,689-0,739) y 0,813 de F1 de mención en su umbral ajustado. Semillas empleadas: 42, 43 y 44.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para un encoder base de esta familia; en la práctica cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 son más que suficientes. También funciona en CPU para volúmenes moderados.
- Cabe en GPU consumer: sí, en todas las GPU modernas e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PyTorch, pipeline de `text-classification`, exportación a ONNX o TorchScript, y servidores de inferencia estándar (TGI, vLLM) aunque el beneficio de batching es limitado por el tamaño del modelo.
- Latencia y throughput: no disponibles en la información proporcionada; al ser un encoder base, se espera latencia de milisegundos por reseña en GPU y decenas de milisegundos en CPU, sin cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| IndoHotelABSA — IndoBERT aspect sentiment | no disponible (base IndoBERT) | no disponible | ABSA en reseñas de hoteles (indonesio) | MIT | Hugging Face |
| Baseline TF-IDF + regresión logística (mismo proyecto) | no aplica | no aplica | ABSA en el mismo corpus | no disponible | Referencia interna del proyecto |
| IndoBERT base (`indobenchmark/indobert-base-p1`) | no disponible | no disponible | Modelo base de lenguaje indonesio | no disponible | Hugging Face |
| Otros modelos ABSA en indonesio | no disponible | no disponible | ABSA genérico | no disponible | no disponible |

No se dispone de comparativas publicadas frente a otros modelos ABSA en indonesio en la información proporcionada. La única comparación documentada es con el baseline TF-IDF del propio proyecto, donde el encoder afinado supera al baseline en polaridad (0,780 frente a 0,715) y en mención (0,885 frente a 0,813).

## Limitaciones y advertencias

- Dominio restringido a reseñas de hoteles en indonesio; el argot, el code-mixing y otros dominios de reseña quedan fuera de alcance.
- La clase neutra está infrarepresentada (69 ejemplos gold) y su F1 es de 0,073: debe tratarse como una pista, no como una clase fiable.
- El aspecto `Lokasi` tiene muy pocos ejemplos negativos gold, por lo que su F1 negativo es la cifra menos estable de la evaluación.
- El umbral de mención está calibrado para la distribución de validación de IndoHotelABSA; es necesario reajustarlo con datos propios antes de desplegar.
- El modelo emite etiquetas, no explicaciones: una etiqueta de sentimiento fluida no demuestra que se haya comprendido la razón.
- Riesgo de alucinación bajo en sentido generativo (no genera texto), pero puede asignar polaridad con alta confianza a aspectos no mencionados si el umbral no se ajusta.
- Licencia MIT para los pesos, pero el texto de las reseñas no se redistribuye y sigue sujeto a los términos del dataset IndoHotelABSA v2.
- No debe usarse para tomar decisiones sobre personas u hoteles sin revisión humana.
- Solo soporta indonesio; no hay capacidades multilingües declaradas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/arbi-restandi/indohotel-absa-indobert
- Dataset IndoHotelABSA v2 (DOI): https://doi.org/10.17632/9vhzg5wkf9.2
- Modelo base IndoBERT: https://huggingface.co/indobenchmark/indobert-base-p1

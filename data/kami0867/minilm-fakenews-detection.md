# Kami0867/MiniLM-FakeNEWS-Detection

## Resumen

MiniLM-FakeNEWS-Detection es un modelo de clasificación de texto obtenido por ajuste fino (fine-tuning) de `microsoft/MiniLM-L12-H384-uncased`, un transformer encoder de tipo BERT con 12 capas y dimensión oculta de 384, sobre una tarea binaria de detección de noticias falsas. Lo publica el usuario Kami0867 en Hugging Face bajo licencia MIT, aunque el repositorio está marcado como de acceso restringido (gated), por lo que es necesario aceptar condiciones antes de descargar los pesos. Con 33,36 millones de parámetros y un tamaño de repositorio de 0,1 GB, está pensado para inferencia ligera y despliegue en CPU o GPU de gama baja.

El modelo parte de una arquitectura encoder-only preentrenada con enmascaramiento de lenguaje y destilada por Microsoft, y se ha especializado mediante ajuste supervisado en una única etiqueta de clasificación (probablemente "fake" frente a "real", aunque la model card no detalla el mapeo exacto de etiquetas en la información disponible). Su relevancia práctica radica en que ofrece un clasificador compacto y rápido para filtrar contenido periodístico dudoso en pipelines de moderación, verificación o análisis de medios, sin requerir infraestructura de GPU de gran tamaño.

No se dispone de información sobre el dataset de entrenamiento, el número de ejemplos, la composición lingüística ni los resultados de evaluación. El modelo declara el tag `en`, lo que sugiere un entrenamiento orientado a inglés, pero la ficha de idiomas no está completada en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-only (BERT, MiniLM-L12) |
| Parametros totales | 33.360.770 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base MiniLM-L12-H384 admite hasta 512 tokens, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas como ONNX/INT8) |
| Idiomas soportados | no disponible (tag `en` en el Hub) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un encoder transformer de 12 capas con dimensión oculta de 384 y 12 cabezas de atención, correspondiente a la variante L12 de MiniLM. MiniLM emplea destilación de conocimiento profunda (deep self-attention distillation) desde un modelo profesor BERT-base, lo que permite reducir el número de parámetros manteniendo buena parte de la capacidad representacional. Sobre esta base se ha añadido una cabeza de clasificación de secuencia (`text-classification`) para la tarea binaria de detección de noticias falsas.

No se dispone de información sobre el corpus de ajuste fino, el número de tokens de entrenamiento, la proporción de clases ni si se aplicaron técnicas de regularización o aumento de datos. Tampoco se documenta si hubo validación cruzada, métricas de evaluación o calibración de umbrales. La model card no incluye hiperparámetros de entrenamiento ni detalles sobre el proceso de destilación adicional.

## Capacidades

- Clasificación binaria de texto orientada a detección de noticias falsas (etiqueta positiva/negativa no documentada explícitamente).
- Procesamiento de secuencias de texto en inglés (tag `en`), con tokenizador WordPiece sin distinción de mayúsculas (`uncased`).
- Inferencia ligera en CPU y GPU de gama baja gracias a sus 33 M de parámetros.
- Compatible con `transformers` y con el endpoint de Hugging Face (`endpoints_compatible`).
- Compatible con Text Embeddings Inference (tag `text-embeddings-inference`), aunque la tarea principal es clasificación.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito.
- No es un modelo generativo: no produce texto libre, solo una etiqueta y una puntuación de confianza.

## Casos de uso

- Moderación de contenido en foros y redes sociales: el modelo puede clasificar titulares o fragmentos de noticias como sospechosos de ser falsos antes de su publicación, con latencia baja en CPU y coste mínimo por inferencia.
- Verificación previa en agregadores de noticias: integrado como primer filtro en un pipeline que marque artículos para revisión humana, reduciendo el volumen de candidatos a analizar por editores.
- Análisis de medios y estudios de desinformación: clasificación por lotes de grandes corpus de titulares para cuantificar la prevalencia de contenido dudoso en un periodo o fuente concreta.
- Enrutamiento en asistentes de noticias: etiquetar entradas de un feed RSS o API antes de mostrarlas al usuario, aplicando avisos o bloqueos según la puntuación del clasificador.
- Filtrado en bases de datos de investigación: preetiquetar conjuntos de datos periodísticos para entrenar modelos posteriores o construir datasets balanceados de noticias reales y falsas.
- Prototipado rápido y experimentación académica: al ser un modelo pequeño y con licencia MIT, sirve como línea base reproducible en trabajos sobre detección de desinformación, con posibilidad de ajuste adicional sobre dominios específicos.
- Despliegue en entornos con recursos limitados: servicio de clasificación en contenedores pequeños, dispositivos edge o funciones serverless, donde un modelo de 33 M de parámetros cabe en memoria sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (33 M de parámetros ≈ 133 MB de pesos); en FP16 ≈ 67 MB; en INT8 ≈ 33 MB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; funciona correctamente en GTX 1650, RTX 3060, RTX 4090, A100 o H100 sin aprovechar su capacidad completa.
- Cabe en cualquier GPU de consumo e incluso en CPU moderna (inferencia en decenas de milisegundos por secuencia corta).
- Opciones de despliegue: `transformers` (PyTorch), Hugging Face Inference Endpoints, Text Embeddings Inference (tag oficial), ONNX Runtime, y exportación a llama.cpp no aplica (no es un modelo generativo).
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño, se espera un throughput alto en CPU (cientos de secuencias por segundo en lotes pequeños), pero no se confirma con datos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kami0867/MiniLM-FakeNEWS-Detection | 33,4 M | no disponible | Clasificación binaria de noticias falsas | MIT | Gated en Hugging Face |
| microsoft/MiniLM-L12-H384-uncased | 33,4 M | 512 tokens | Modelo base (encoder, sin cabeza de clasificación) | MIT | Público |
| distilbert-base-uncased | 66 M | 512 tokens | Modelo base destilado de BERT | Apache 2.0 | Público |
| roberta-base | 125 M | 512 tokens | Modelo base encoder | MIT | Público |

La comparación con alternativas específicas de detección de noticias falsas no está disponible en la información proporcionada.

## Limitaciones y advertencias

- No se documenta el dataset de entrenamiento ni la distribución de clases, por lo que se desconoce el sesgo potencial hacia una de las dos etiquetas.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos y falsos negativos en la clasificación; sin métricas publicadas no es posible estimar su fiabilidad.
- El modelo está orientado a inglés según el tag del Hub; su rendimiento en castellano u otros idiomas no está validado.
- La licencia MIT permite uso comercial, pero el acceso está restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- No se especifica la longitud máxima de secuencia soportada en la model card; el límite práctico del modelo base es 512 tokens, pero conviene verificarlo con el tokenizador.
- Al ser un clasificador binario, no proporciona explicaciones ni evidencias; su salida debe tratarse como una señal orientativa, no como veredicto definitivo.
- No hay información sobre calibración de probabilidades, por lo que los scores no deben interpretarse directamente como probabilidades fiables sin validación adicional.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Kami0867/MiniLM-FakeNEWS-Detection
- Modelo base: https://huggingface.co/microsoft/MiniLM-L12-H384-uncased
- Paper de MiniLM (destilación): https://arxiv.org/abs/2002.10957
- Documentación de Transformers para text-classification: https://huggingface.co/docs/transformers/tasks/sequence_classification
- Text Embeddings Inference: https://github.com/huggingface/text-embeddings-inference

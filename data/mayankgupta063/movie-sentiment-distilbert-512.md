# MayankGupta063/movie-sentiment-distilbert-512

## Resumen

`MayankGupta063/movie-sentiment-distilbert-512` es un modelo de clasificación de texto basado en la arquitectura DistilBERT, publicado en Hugging Face por el usuario MayankGupta063. Por su nombre y su pipeline (`text-classification`), está orientado a análisis de sentimiento sobre reseñas de películas, presumiblemente con una ventana de entrada de 512 tokens. El repositorio tiene 0 descargas y 0 likes, y la model card es la plantilla automática de Hugging Face sin rellenar, por lo que la mayor parte de los metadatos (datos de entrenamiento, licencia, idiomas, evaluación) no están disponibles.

El modelo se distribuye en formato `safetensors` y es compatible con `transformers` y con `text-embeddings-inference` (el tag `endpoints_compatible` sugiere que puede desplegarse en los endpoints gestionados de Hugging Face). Los metadatos del Hub indican 66.955.010 parámetros de pesos completos, un valor notablemente superior al de un DistilBERT estándar (unos 66,9 millones en su versión base sin cabezal de clasificación), lo que es coherente con la arquitectura declarada.

Su relevancia es limitada en el estado actual: se trata de un checkpoint de uso personal o experimental, sin documentación técnica ni resultados publicados, útil únicamente como punto de partida para quien quiera reproducir o inspeccionar un clasificador de sentimiento pequeño y desplegable en CPU.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DistilBERT (transformer encoder destilado) |
| Parámetros totales | 66.955.010 (según metadatos del Hub) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (inferido del sufijo del nombre del modelo; no confirmado en la model card) |
| Tipos de cuantización | no disponible (pesos en safetensors; cuantización dinámica posible vía `transformers`/ONNX, no documentada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura declarada en los tags es `distilbert`, un transformer encoder de 6 capas obtenido mediante destilación del conocimiento de BERT-base (12 capas). El paper de referencia asociado al tag es el de DistilBERT (Sanh et al., 2019, arXiv:1910.09700), que describe un modelo de aproximadamente 66 millones de parámetros entrenado con triple pérdida de destilación (soft targets, destilación de representaciones ocultas y pérdida de lenguaje enmascarado).

No hay información disponible sobre el procedimiento de ajuste fino realizado por el autor: ni el dataset utilizado, ni el número de épocas, ni hiperparámetros, ni si se aplicó algún esquema de validación. La model card es la plantilla por defecto sin contenido técnico. Tampoco consta si se congelaron capas, si se añadió un cabezal de clasificación binaria o multiclase, ni el número de etiquetas del clasificador.

## Capacidades

- Clasificación de texto (pipeline `text-classification`), presumiblemente orientada a análisis de sentimiento en reseñas de películas.
- Entrada de hasta 512 tokens si se confirma la configuración estándar de DistilBERT.
- Inferencia rápida y ligera, apta para CPU.
- No consta soporte de tool calling, agentes, razonamiento multi-paso ni generación de texto: es un modelo encoder de clasificación, no un modelo generativo.
- Capacidades multilingües: no disponibles (probablemente entrenado solo en inglés, dado el dominio "movie sentiment", pero no confirmado).
- No consta modo de razonamiento, visión ni audio.

## Casos de uso

- Análisis de sentimiento en reseñas de películas: clasificar críticas de usuarios en positivas/negativas para agregar puntuaciones en plataformas de contenido audiovisual; el modelo es lo bastante pequeño para procesar lotes grandes en CPU.
- Moderación de comentarios en foros de cine: filtrar automáticamente comentarios con tono negativo o tóxico como primera capa de triaje antes de revisión humana.
- Monitorización de reputación de estrenos: procesar menciones en redes sociales y prensa especializada para detectar cambios de percepción tras el lanzamiento de una película.
- Enriquecimiento de datasets de investigación: etiquetar automáticamente corpus de reseñas para estudios de opinión o para construir datasets de entrenamiento de modelos mayores.
- Clasificación de feedback de usuarios en productos de streaming: analizar comentarios sobre series y películas para priorizar incidencias o detectar quejas recurrentes.
- Prototipado rápido de pipelines NLP: servir como baseline en experimentos de clasificación de texto antes de escalar a modelos mayores, gracias a su tamaño reducido y a la compatibilidad con `text-embeddings-inference`.
- Despliegue en entornos con recursos limitados: al caber en unos pocos cientos de MB de RAM en fp32, puede ejecutarse en contenedores pequeños o dispositivos edge para clasificación en tiempo real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: unos 270 MB en fp32 (66,9 M de parámetros × 4 bytes); alrededor de 135 MB en fp16; en torno a 70-100 MB con cuantización int8 dinámica.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) es sobrada. En entornos de servidor, A100/H100 no aportan ventaja significativa frente a CPU para este tamaño.
- Cabe en cualquier GPU consumer, incluso en iGPU y en CPU de forma cómoda.
- Opciones de despliegue: `transformers` (PyTorch), `text-embeddings-inference` (según el tag `endpoints_compatible`), exportación a ONNX Runtime, y potencialmente `llama.cpp` no aplica (no es un modelo generativo GGUF).
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño, se espera del orden de milisegundos por lote pequeño en CPU moderna, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MayankGupta063/movie-sentiment-distilbert-512 | 66,9 M | 512 (inferido) | Clasificación de sentimiento | no disponible | Hugging Face (0 descargas) |
| distilbert-base-uncased-finetuned-sst-2-english | 66,9 M | 512 | Clasificación de sentimiento (inglés) | Apache 2.0 | Hugging Face (muy usado) |
| nlptown/bert-base-multilingual-uncased-sentiment | 177 M | 512 | Sentimiento multilingüe (1-5 estrellas) | MIT | Hugging Face |
| cardiffnlp/twitter-roberta-base-sentiment-latest | 125 M | 512 | Sentimiento en redes sociales | MIT | Hugging Face |

El modelo aquí descrito comparte arquitectura y tamaño con `distilbert-base-uncased-finetuned-sst-2-english`, pero carece de la documentación, licencia explícita y validación pública de este último, por lo que en producción sería preferible usar el checkpoint oficial salvo que se haya verificado el comportamiento del presente.

## Limitaciones y advertencias

- La model card está sin rellenar: no hay información sobre datos de entrenamiento, etiquetas, métricas ni evaluación, lo que impide conocer su calidad real.
- Licencia no disponible: no se puede asumir uso comercial sin contactar con el autor.
- Sesgos desconocidos: al no documentarse el dataset, no es posible evaluar sesgos de género, raza o dominio.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de clasificaciones erróneas fuera de la distribución de entrenamiento (dominio "movie").
- Longitud de contexto de 512 tokens inferida del nombre, no confirmada; entradas más largas se truncarán.
- Idiomas no confirmados; probablemente solo inglés.
- 0 descargas y 0 likes: no hay evidencia de uso ni de validación por la comunidad.
- No apto para tareas generativas, de razonamiento ni de agentes.

## Enlaces

- Hugging Face: https://huggingface.co/MayankGupta063/movie-sentiment-distilbert-512
- Paper de DistilBERT (Sanh et al., 2019): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental (Lacoste et al., 2019): https://mlco2.github.io/impact#compute

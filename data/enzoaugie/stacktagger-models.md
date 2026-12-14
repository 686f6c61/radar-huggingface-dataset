# EnzoAUGIE/stacktagger-models

## Resumen

StackTagger es un conjunto de artefactos de clasificación multi-etiqueta publicado en el repositorio `EnzoAUGIE/stacktagger-models`, desarrollado por el autor EnzoAUGIE en el contexto de un proof of concept del curso EPF «From PoC to Prod». El sistema recomienda etiquetas de Stack Overflow a partir del título de una pregunta en inglés, restringiendo la salida a las 30 etiquetas más frecuentes del corpus. No es un modelo de lenguaje generativo, sino una combinación de embeddings de frases preentrenados y una cabeza de regresión logística one-vs-rest.

El modelo recomendado en producción, denominado `minilm_linear` (M3), combina el encoder `sentence-transformers/all-MiniLM-L6-v2` con embeddings normalizados L2 y una regresión logística entrenada sobre ellos. El encoder permanece congelado y solo se ajusta la cabeza lineal, lo que reduce el coste de entrenamiento a 0,5 segundos en dispositivo `mps:0`. El repositorio ocupa 0,1 GB e incluye los pesos en formato safetensors y joblib.

El modelo es relevante como referencia de sistema ligero de etiquetado automático para plataformas de preguntas y respuestas, con métricas publicadas sobre un conjunto de test de 539 preguntas y un rendimiento de ranking (P@1 de 0,698, R@3 de 0,807) superior al de las alternativas TF-IDF y naive evaluadas en el mismo proyecto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Embeddings de frases congelados (all-MiniLM-L6-v2, normalizados L2) + regresión logística one-vs-rest |
| Parámetros totales | no disponible (el encoder MiniLM-L6 tiene aproximadamente 22,7 M de parámetros; la cabeza logística no se detalla) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo trabaja sobre títulos de pregunta, no sobre secuencias largas) |
| Tipos de cuantización | no disponible (artefactos en safetensors y joblib; no se documentan cuantizaciones) |
| Idiomas soportados | inglés (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors y joblib (scikit-learn); encoder embebido en `models/minilm_linear/encoder/` |

## Arquitectura y entrenamiento

La arquitectura es un pipeline en dos etapas. Primero, un encoder de frases preentrenado (`all-MiniLM-L6-v2`) transforma el título de la pregunta en un vector denso normalizado L2, con `batch_size: 64` y `normalize_embeddings: true`. Después, una regresión logística one-vs-rest con `class_weight: balanced` y `max_iter: 2000` produce una probabilidad independiente por cada una de las 30 etiquetas. El encoder no se ajusta: solo aprende la cabeza lineal, que se entrena en 0,5 segundos sobre caché de embeddings en `mps:0`.

Los datos provienen de preguntas de Stack Overflow de 2009, usando únicamente los títulos en inglés. El espacio de etiquetas son las 30 etiquetas más frecuentes, con 3.573 preguntas etiquetadas y un split estratificado multi-etiqueta a nivel de `post_id`: 2.504 de entrenamiento, 530 de validación y 539 de test. Se exploraron 4 valores del hiperparámetro C sobre validación y se seleccionó C = 0,3 para la configuración `logreg`. El umbral por etiqueta se ajustó en validación. No se documenta uso de RLHF, DPO ni fine-tuning del encoder.

## Capacidades

- Clasificación multi-etiqueta de títulos de preguntas en inglés sobre un vocabulario cerrado de 30 etiquetas de Stack Overflow.
- Ranking de etiquetas candidatas, con métricas de precisión en los primeros puestos (P@1, P@3) y recall en los tres primeros (R@3).
- Búsqueda de preguntas similares mediante el mismo encoder, con un índice de 4.609 títulos y un `tag-overlap@5` de 0,596 en test.
- Salida de probabilidades por etiqueta, lo que permite umbrales ajustables por etiqueta.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No soporta visión, audio ni modo de razonamiento extendido.
- Capacidad multilingüe limitada al inglés; el resto de idiomas queda fuera de alcance.

## Casos de uso

- Sugerencia automática de etiquetas en el formulario de publicación de una plataforma de preguntas y respuestas: el modelo recibe el título y devuelve las etiquetas ordenadas por probabilidad, usando P@1 y R@3 para decidir cuántas mostrar al usuario.
- Moderación y organización de un archivo histórico de preguntas: se puede aplicar por lotes con una latencia de 34,1 ms para lotes de 32 títulos, reclasificando preguntas antiguas con el vocabulario de 30 etiquetas.
- Enrutamiento de tickets hacia equipos técnicos: las etiquetas predichas permiten asignar la consulta a un área concreta (por ejemplo, `php`, `sql`, `regex`) antes de la revisión humana.
- Búsqueda de preguntas duplicadas o relacionadas: el encoder permite indexar títulos y recuperar los más próximos, con un `tag-overlap@5` de 0,596 en test, como paso previo a la fusión de hilos.
- Generación de metadatos para un corpus de entrenamiento: las etiquetas predichas pueden usarse como señal débil para filtrar o agrupar preguntas antes de entrenar otros modelos.
- Sistema de recomendación de contenido relacionado: a partir del título de una pregunta, recuperar preguntas cercanas del índice de 4.609 títulos para mostrar enlaces internos.
- Prototipado rápido en entornos con pocos recursos: el modelo completo ocupa 91,9 MB y se ejecuta en CPU, lo que permite desplegarlo en un contenedor pequeño sin GPU.

## Benchmarks y rendimiento

Resultados sobre el conjunto de test (539 preguntas), tal como los publica la model card:

| Modelo | micro-F1 [IC95] | macro-F1 | samples-F1 | Hamming | P@1 | P@3 | R@3 | LRAP | Latencia 1 título p50 / p95 (ms) | Latencia lote 32 p50 (ms) | Tamaño (MB) | Entrenamiento (s, dispositivo) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| minilm_linear (M3, recomendado) | 0,616 [0,589, 0,644] | 0,601 | 0,570 | 0,037 | 0,698 | 0,353 | 0,807 | 0,768 | 5,55 / 6,13 | 34,1 | 91,9 | 0,5 (mps:0) |
| tfidf_linear | 0,621 | 0,613 | no disponible | no disponible | 0,662 | no disponible | 0,725 | no disponible | no disponible | no disponible | no disponible | no disponible |
| naive | 0,548 | 0,517 | no disponible | no disponible | 0,547 | no disponible | 0,594 | no disponible | no disponible | no disponible | no disponible | no disponible |

Métricas de validación de `minilm_linear` (530 preguntas, usadas para el ajuste): micro-F1 0,654, macro-F1 0,662, samples-F1 0,608, Hamming 0,032, P@1 0,691, P@3 0,351, R@3 0,810 y LRAP 0,762. La diferencia de micro-F1 entre validación y test es de +0,038, superior a la variación de muestreo estimada, lo que la model card atribuye a la maldición del ganador en la selección de hiperparámetros.

Por etiqueta en test, la mejor es `regex` (F1 0,875) y la peor `ajax` (F1 0,273). La confusión correlacionada más frecuente es `php` tomado por `sql` en 6 preguntas (8,5 % del soporte de `php`). La correlación de Spearman entre frecuencia de etiqueta en entrenamiento y F1 en test es como máximo 0,21 en valor absoluto.

## Requisitos de hardware

- Inferencia en CPU: el modelo completo ocupa 91,9 MB, de los cuales 91,8 MB corresponden al encoder preentrenado embebido, y se recarga fuera de línea en CPU.
- VRAM estimada: no requiere GPU; no se documenta una estimación de VRAM para inferencia.
- GPU recomendadas: no disponible; el entrenamiento se realizó en `mps:0` (Apple Silicon) y la inferencia se describe en CPU.
- Cabe en cualquier GPU de consumo e incluso en entornos sin GPU; el requisito es memoria RAM suficiente para cargar los 91,9 MB.
- Opciones de despliegue: scikit-learn con joblib y safetensors; la model card menciona que los artefactos son servidos por la API del proyecto StackTagger, con endpoints de sugerencia y de búsqueda de similares.
- Latencia: 5,55 ms p50 y 6,13 ms p95 para un título; 34,1 ms p50 para un lote de 32 títulos.
- Throughput: no disponible de forma explícita, aunque la latencia por lote permite estimar el procesamiento por lotes.

## Comparativa con modelos similares

| Modelo | Familia | Parámetros | Contexto | micro-F1 (test) | P@1 (test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|
| minilm_linear (M3) | Embeddings MiniLM + logística | no disponible (encoder MiniLM-L6) | no aplica | 0,616 | 0,698 | no disponible | Hugging Face (`EnzoAUGIE/stacktagger-models`) |
| tfidf_linear | TF-IDF + logística | no disponible | no aplica | 0,621 | 0,662 | no disponible | Mismo repositorio |
| naive | Línea base | no disponible | no aplica | 0,548 | 0,547 | no disponible | Mismo repositorio |

Las tres alternativas pertenecen al mismo proyecto y comparten split de datos. `tfidf_linear` obtiene un micro-F1 ligeramente superior (0,621 frente a 0,616), pero con intervalos de confianza solapados ([0,590, 0,655] frente a [0,589, 0,644]), mientras que `minilm_linear` lidera en las métricas de ranking (P@1, P@3, R@3 y LRAP). No se dispone de comparación con modelos externos al proyecto.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos; el corpus se limita a preguntas de 2009, por lo que el vocabulario y las tecnologías representadas quedan anclados a esa fecha.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar etiquetas incorrectas con alta confianza; la peor etiqueta en test es `ajax` con F1 0,273.
- Predicciones vacías: el 15,8 % de las preguntas de test no recibe ninguna etiqueta, aunque todas tienen al menos una; la API muestra igualmente la cabeza del ranking.
- Limitación de alcance: solo cubre las 30 etiquetas más frecuentes, únicamente títulos de pregunta, solo inglés y no el cuerpo de la pregunta.
- Tamaño: 91,9 MB, de los cuales 91,8 MB son el encoder embebido, 2,2 veces el tamaño de `tfidf_linear`; es un compromiso asumido en la decisión de arquitectura del proyecto.
- Encoder congelado: no está ajustado al vocabulario de Stack Overflow, lo que provoca confusiones entre etiquetas próximas como `php` y `sql`.
- Licencia no disponible: no se puede confirmar el uso comercial sin consultar al autor.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, y la fecha de creación indicada es 2026-12-14, lo que conviene verificar antes de usarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/EnzoAUGIE/stacktagger-models
- Encoder base: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.

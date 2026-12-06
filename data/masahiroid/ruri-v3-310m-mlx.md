# masahiroid/ruri-v3-310m-mlx

## Resumen

ruri-v3-310m-mlx es la conversión no oficial al framework MLX de cl-nagoya/ruri-v3-310m, un modelo de embeddings de frases para japonés desarrollado por el proyecto Ruri (Universidad de Nagoya / cl-nagoya). El modelo original está pensado para similitud semántica y extracción de características, y esta variante permite ejecutarlo de forma nativa en Apple Silicon a través del paquete mlx-embeddings, sin depender de PyTorch ni de sentence-transformers.

La arquitectura subyacente es ModernBERT, con 314.611.968 parámetros totales y pesos en bfloat16 sin cuantización. El repositorio ocupa 0,6 GB y se distribuye bajo licencia Apache 2.0. La conversión la firma el usuario masahiroid como trabajo comunitario, no como lanzamiento oficial del equipo Ruri.

Su relevancia actual es práctica: cubre el hueco de inferencia eficiente de embeddings japoneses en hardware Apple, un escenario habitual en prototipado local de búsqueda semántica y RAG. Incluye además una auditoría de seguridad frente al modelo upstream con model-audit-lite (formato de pesos, código empaquetado y linaje legible por máquina).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT |
| Parámetros totales | 314.611.968 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos en bfloat16, sin cuantización) |
| Idiomas soportados | japonés (ja); la model card declara también inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo se basa en ModernBERT, una arquitectura transformer encoder moderna que incorpora atención con rotatory positional embeddings y capas de atención alternas con ventanas locales, orientada a eficiencia en secuencias largas. Al tratarse de un modelo de embeddings, su salida es un vector de representación de frase, no texto generado.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo fases de ajuste con datos sintéticos o preferencias en la información proporcionada. El modelo base cl-nagoya/ruri-v3-310m es el resultado del trabajo del proyecto Ruri; esta versión MLX es una conversión de pesos sin reentrenamiento, por lo que hereda las características del original. La model card indica que se ha auditado el linaje frente al upstream con model-audit-lite, incluyendo checksums reproducibles.

## Capacidades

- Generación de embeddings de frases para similitud semántica (cosine similarity) y extracción de características.
- Recuperación de información y búsqueda semántica en japonés, con soporte declarado también para inglés.
- Codificación de pares consulta-documento, como muestra el ejemplo de uso de la model card con prefijos "クエリ:" y "文章:".
- Ejecución nativa en Apple Silicon mediante MLX y mlx-embeddings.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda semántica en japonés: indexar un corpus de documentos japoneses y recuperar los más relevantes ante una consulta, calculando similitud coseno entre embeddings. Adecuado por su especialización en japonés y su tamaño contenido.
- RAG local en Mac: construir un pipeline de recuperación aumentada sobre Apple Silicon sin GPU dedicada, usando mlx-embeddings para generar embeddings en el dispositivo y evitar enviar datos a servidores externos.
- Deduplicación y agrupamiento de textos: agrupar noticias, tickets o reseñas japonesas por similitud semántica para detectar duplicados o temas recurrentes.
- Clasificación zero-shot por similitud: asignar categorías comparando el embedding de un texto con embeddings de descripciones de categoría, útil cuando no hay datos etiquetados.
- Prototipado de sistemas de recomendación: representar ítems y preferencias de usuario como vectores y ordenar candidatos por cercanía semántica.
- Detección de inyección de prompts en demos: la model card menciona una demo (Ruri Atlas) que visualiza dónde aterriza un prompt-injection en un mapa 3D de embeddings, útil para explorar la separación semántica de entradas maliciosas.
- Evaluación comparativa de embeddings: la demo permite cambiar de modelo de embeddings y activar o desactivar un reranker, lo que facilita comparar representaciones sobre el mismo corpus.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: con 314,6 M de parámetros en bfloat16, los pesos ocupan aproximadamente 0,6 GB; el consumo real añade overhead del runtime y del tokenizador.
- Hardware objetivo: Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) mediante MLX.
- GPU NVIDIA: no es el objetivo de esta conversión; para CUDA conviene usar el modelo original en PyTorch.
- Cabe holgadamente en cualquier Mac con memoria unificada de 8 GB o superior.
- Despliegue: mlx-embeddings (pip install -U mlx-embeddings); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta conversión.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Framework |
|---|---|---|---|---|---|
| masahiroid/ruri-v3-310m-mlx | 314,6 M | no disponible | ja, en | Apache 2.0 | MLX |
| cl-nagoya/ruri-v3-310m | 314,6 M | no disponible | ja, en | Apache 2.0 | PyTorch / sentence-transformers |
| Otros modelos de embeddings japoneses | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa más relevante es con el modelo upstream: misma arquitectura, mismos pesos y misma licencia, con la diferencia del runtime (MLX frente a PyTorch) y del soporte de hardware (Apple Silicon frente a CUDA/CPU).

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial; no cuenta con el respaldo del equipo Ruri / cl-nagoya.
- Modelo especializado en japonés: el rendimiento en otros idiomas, incluido el inglés declarado, no está cuantificado en la información disponible.
- No es un modelo generativo: no debe usarse para chat, resumen ni generación de código.
- Riesgo de sesgos heredados del corpus de entrenamiento del modelo original, no documentado en esta ficha.
- No se documentan límites de longitud de contexto ni comportamiento con secuencias muy largas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo upstream y de las dependencias (MLX, mlx-embeddings).
- Dependencia de hardware Apple: no apto para despliegues en servidores NVIDIA sin recurrir al modelo original.
- Solo 70 descargas y 2 likes en el momento de la consulta: adopción muy limitada, sin validación comunitaria amplia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-310m-mlx
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Demo Ruri Atlas: https://huggingface.co/spaces/masahiroid/ruri-atlas
- MLX: https://github.com/ml-explore/mlx
- mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- model-audit-lite: https://github.com/masahiroid/model-audit-lite
- README en japonés: README.ja.md (en el repositorio del modelo)
- Auditoría de seguridad: SECURITY.md (en el repositorio del modelo)

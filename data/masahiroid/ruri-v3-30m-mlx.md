# masahiroid/ruri-v3-30m-mlx

## Resumen

ruri-v3-30m-mlx es una conversión no oficial del modelo de embeddings de texto en japonés `cl-nagoya/ruri-v3-30m`, desarrollado originalmente por el proyecto Ruri (Universidad de Nagoya / cl-nagoya). La conversión, publicada por el usuario masahiroid, traslada los pesos a formato MLX para ejecutar el modelo de forma nativa en Apple Silicon a través del paquete `mlx-embeddings`, en lugar de depender de PyTorch o sentence-transformers.

El modelo resuelve tareas de similitud semántica y extracción de características (feature extraction) sobre textos en japonés e inglés. Su arquitectura es ModernBERT, una evolución del transformer encoder que incorpora atención con rotdary positional embeddings y alternancia entre atención global y local, lo que permite ventanas de contexto más largas que BERT clásico con un coste computacional contenido.

Con 36.705.536 parámetros (aproximadamente 36,7 millones) y un tamaño de repositorio de 0,1 GB, es un modelo muy ligero pensado para búsqueda semántica, recuperación de información y clustering de documentos en entornos con recursos limitados. Su relevancia actual radica en que permite ejecutar embeddings japoneses de calidad en portátiles Mac sin GPU dedicada, manteniendo la licencia Apache 2.0 del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parametros totales | 36.705.536 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; los pesos se distribuyen en bfloat16 sin cuantizar |
| Idiomas soportados | japonés (ja) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |
| Framework de inferencia | MLX mediante mlx-embeddings |
| Modelo base | cl-nagoya/ruri-v3-30m |
| Precisión | bfloat16 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

La arquitectura es ModernBERT, un encoder transformer que moderniza el diseño de BERT con mejoras como rotary positional embeddings (RoPE), atención local y global alternada, y capas sin sesgo. El modelo original fue entrenado por el equipo de cl-nagoya como modelo de embeddings para japonés, con objetivos de similitud de frases y recuperación. La model card de esta conversión no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aquí.

La innovación de esta publicación concreta no está en el entrenamiento, sino en la conversión a MLX: los pesos se han transformado para ejecutarse nativamente en Apple Silicon con `mlx-embeddings`, preservando la precisión bfloat16 sin cuantización. El autor indica que la conversión ha sido auditada frente al modelo upstream con la herramienta model-audit-lite, verificando formato de pesos, código incluido y linaje machine-readable (ML-BOM).

## Capacidades

- Generación de embeddings de frases para similitud semántica y búsqueda.
- Extracción de características (feature extraction) a nivel de secuencia.
- Recuperación de información (retrieval) sobre corpus en japonés e inglés.
- Soporte de prefijos de tarea en las entradas, como "クエリ:" (consulta) y "文章:" (documento), tal como muestra la model card.
- Cálculo de similitud coseno entre embeddings mediante operaciones MLX.
- Capacidades multilingües limitadas a japonés e inglés.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Búsqueda semántica en japonés: indexar un corpus de documentos y recuperar los más relevantes para una consulta usando similitud coseno entre embeddings, aprovechando el prefijo de consulta y documento que el modelo espera.
- Motor de recuperación para RAG: generar embeddings de fragmentos de documentación japonesa para alimentar un sistema de generación aumentada por recuperación, ejecutándose localmente en un Mac sin GPU dedicada.
- Deduplicación y clustering de textos: agrupar noticias, tickets o reseñas en japonés por similitud de embeddings para detectar duplicados o temas recurrentes.
- Clasificación de textos por proximidad: usar los embeddings como características de entrada para un clasificador ligero en tareas de moderación o etiquetado de contenido japonés.
- Aplicaciones de escritorio en Apple Silicon: integrar el modelo en herramientas nativas de macOS mediante MLX, sin depender de servicios en la nube ni de PyTorch.
- Exploración interactiva de embeddings: el autor publica la demo Ruri Atlas, que proyecta embeddings japonés e inglés en un mapa 3D en el navegador con WebGPU y permite cambiar de modelo y probar inyección de prompts sin enviar datos a un servidor.
- Prototipado rápido de sistemas de recomendación basados en contenido: comparar la similitud entre descripciones de productos o artículos para sugerir elementos relacionados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 36,7 millones de parámetros en bfloat16, los pesos ocupan aproximadamente 73 MB; la memoria total necesaria es muy reducida y depende del tamaño de lote y de la longitud de las secuencias.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para Apple Silicon (series M1, M2, M3, M4) mediante MLX.
- Cabe en cualquier Mac con Apple Silicon y en GPUs consumer con memoria suficiente para el lote de inferencia.
- Opciones de despliegue: MLX con el paquete `mlx-embeddings`; el modelo base puede ejecutarse con sentence-transformers o PyTorch, pero esta conversión concreta está orientada a MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| masahiroid/ruri-v3-30m-mlx | 36,7 M | no disponible | ja, en | Apache 2.0 | safetensors MLX |
| cl-nagoya/ruri-v3-30m (base) | 36,7 M | no disponible | ja, en | Apache 2.0 | safetensors PyTorch |
| Otros modelos de embeddings japoneses de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el framework de ejecución (MLX frente a PyTorch) y la precisión bfloat16 sin cuantización.

## Limitaciones y advertencias

- Es una conversión no oficial de la comunidad; el equipo de Ruri / cl-nagoya no la respalda.
- El modelo está especializado en japonés e inglés; su rendimiento en otros idiomas no está documentado.
- Al ser un modelo de embeddings, no genera texto y puede producir representaciones poco fiables en dominios muy alejados de sus datos de entrenamiento.
- La longitud máxima de contexto no se especifica en la model card; conviene verificar el límite del tokenizador del modelo base antes de usarlo con documentos largos.
- Los pesos se distribuyen en bfloat16 sin cuantización; no se documentan variantes cuantizadas.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base y citar adecuadamente al proyecto original.
- El autor indica que la conversión ha sido auditada, pero los usuarios en producción deberían verificar los checksums y el linaje documentados en SECURITY.md.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-30m-mlx
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-30m
- Demo Ruri Atlas: https://huggingface.co/spaces/masahiroid/ruri-atlas
- Repositorio MLX: https://github.com/ml-explore/mlx
- Paquete mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Herramienta de auditoría model-audit-lite: https://github.com/masahiroid/model-audit-lite
- README en japonés: https://huggingface.co/masahiroid/ruri-v3-30m-mlx/blob/main/README.ja.md
- Informe de seguridad: https://huggingface.co/masahiroid/ruri-v3-30m-mlx/blob/main/SECURITY.md

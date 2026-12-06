# masahiroid/ruri-v3-130m-mlx

## Resumen

ruri-v3-130m-mlx es una conversión comunitaria del modelo de embeddings de texto en japonés `cl-nagoya/ruri-v3-130m`, desarrollado por el equipo del proyecto Ruri (Universidad de Nagoya / cl-nagoya). La conversión, publicada por el usuario masahiroid, adapta los pesos originales de PyTorch/sentence-transformers al framework MLX de Apple para ejecución nativa en Apple Silicon, sin necesidad de capas de compatibilidad. El modelo resuelve tareas de similitud semántica y extracción de características (feature extraction) sobre texto japonés, con soporte declarado también para inglés.

Arquitectónicamente se basa en ModernBERT, un transformer encoder moderno con atención optimizada, y cuenta con 132.140.544 parámetros en precisión bfloat16 sin cuantización. Su tamaño reducido (repo de 0,3 GB) lo hace adecuado para despliegue en hardware de consumo, especialmente en equipos Mac con chip de la serie M. La licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

Es relevante ahora porque cubre un nicho específico: embeddings de alta calidad para japonés ejecutables localmente en Apple Silicon mediante MLX, un ecosistema en crecimiento. No es una release oficial del equipo Ruri, sino una conversión verificada contra el modelo upstream mediante auditoría de linaje (ML-BOM).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) |
| Parámetros totales | 132.140.544 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | bfloat16 sin cuantización (única precisión publicada) |
| Idiomas soportados | japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo es una conversión de pesos del original `cl-nagoya/ruri-v3-130m`, que emplea la arquitectura ModernBERT: un transformer encoder con mejoras de eficiencia respecto a BERT clásico, orientado a tareas de representación de frases. La conversión mantiene la precisión bfloat16 del modelo base y no aplica cuantización, de modo que el comportamiento numérico debería ser equivalente al del original en PyTorch dentro de los márgenes de tolerancia del framework.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas del entrenamiento original. Tampoco se documentan técnicas de decodificación especulativa ni atención lineal más allá de lo que implica ModernBERT. La conversión incluye una auditoría de seguridad (model-audit-lite) que verifica formato de pesos, código incluido y linaje reproducible mediante ML-BOM.

## Capacidades

- Generación de embeddings de frases para similitud semántica (cosine similarity) entre consultas y documentos.
- Extracción de características (feature extraction) para pipelines de recuperación de información.
- Soporte de prefijos de tarea en las entradas: el ejemplo de uso emplea prefijos como "クエリ:" (consulta) y "文章:" (documento), lo que indica un diseño para retrieval asimétrico.
- Búsqueda semántica y recuperación aumentada (RAG) sobre corpus en japonés.
- Capacidad multilingüe limitada a japonés e inglés según los metadatos.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; es un modelo de embeddings, no generativo.
- No dispone de visión ni audio.

## Casos de uso

- Búsqueda semántica en japonés: indexar un corpus de documentos japoneses y recuperar los más relevantes ante una consulta, usando los prefijos de consulta y documento que el modelo espera. Su tamaño de 130M permite indexar grandes volúmenes con coste computacional bajo.
- RAG sobre bases de conocimiento japonesas: generar embeddings de fragmentos de documentación y recuperarlos para alimentar un LLM generativo, ejecutando todo el pipeline localmente en un Mac con MLX.
- Deduplicación y clustering de textos: calcular similitudes entre pares de frases para agrupar documentos redundantes o detectar contenido duplicado en japonés.
- Clasificación zero-shot por similitud: comparar embeddings de textos con descripciones de categorías para asignar etiquetas sin entrenamiento supervisado.
- Filtrado de prompt injection: el demo Ruri Atlas permite visualizar dónde cae un intento de inyección en el espacio de embeddings, útil para construir detectores basados en similitud con patrones maliciosos conocidos.
- Aplicaciones de escritorio y móviles en Apple Silicon: al ejecutarse nativamente con MLX y ocupar 0,3 GB, puede integrarse en apps locales de búsqueda o asistentes sin depender de servidores externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 0,3 GB para los pesos en bfloat16, más overhead del tokenizador y del runtime de MLX; en la práctica, menos de 1 GB.
- GPU recomendadas: chips de Apple Silicon (series M1, M2, M3, M4) con soporte de MLX; el modelo está pensado para memoria unificada, no para GPUs discretas NVIDIA.
- Cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos de gama baja con 8 GB de memoria unificada.
- Opciones de despliegue: paquete `mlx-embeddings` (instalación vía `pip install -U mlx-embeddings`); el modelo original puede ejecutarse con sentence-transformers en PyTorch si se prefiere otra plataforma.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Framework |
|---|---|---|---|---|---|
| ruri-v3-130m-mlx | 132,1M | no disponible | ja, en | Apache 2.0 | MLX |
| cl-nagoya/ruri-v3-130m | no disponible | no disponible | ja, en | Apache 2.0 | PyTorch / sentence-transformers |
| Otros modelos de embeddings japoneses de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación directa con alternativas de la misma categoría (por ejemplo, otros modelos de embeddings japoneses de la familia Ruri o de otros proyectos) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el framework de ejecución: MLX nativo en Apple Silicon frente a PyTorch.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial; el equipo de Ruri / cl-nagoya no la respalda. Para producción crítica conviene validar contra el modelo upstream.
- Solo se distribuye en bfloat16 sin cuantización; no hay versiones GGUF ni cuantizadas publicadas en este repo.
- El soporte de idiomas se limita a japonés e inglés; el rendimiento en otros idiomas no está documentado y probablemente sea deficiente.
- La longitud máxima de contexto no está documentada en la información disponible; textos largos pueden truncarse sin aviso según la configuración del tokenizador.
- Como modelo de embeddings, no genera texto ni razona; no es adecuado para tareas generativas, tool calling o agentes.
- Riesgo de sesgos inherentes a los datos de entrenamiento del modelo original, no documentados en esta conversión.
- El uso de prefijos específicos ("クエリ:", "文章:") es necesario para un rendimiento óptimo en retrieval; omitirlos puede degradar la calidad de los embeddings.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene revisar la licencia y condiciones del modelo base original antes de desplegar en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/masahiroid/ruri-v3-130m-mlx
- Modelo base original: https://huggingface.co/cl-nagoya/ruri-v3-130m
- Demo interactivo (Ruri Atlas): https://huggingface.co/spaces/masahiroid/ruri-atlas
- Repositorio MLX: https://github.com/ml-explore/mlx
- Paquete mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
- Herramienta de auditoría model-audit-lite: https://github.com/masahiroid/model-audit-lite

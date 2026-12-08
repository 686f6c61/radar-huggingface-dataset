# BidirLM/BidirLM-Omni-2.5B-Embedding-MLX-8bit

## Resumen

BidirLM-Omni-2.5B-Embedding-MLX-8bit es una conversión cuantizada a 8 bits para Apple Silicon del modelo de embeddings multimodales BidirLM-Omni-2.5B-Embedding, desarrollado por BidirLM. Se trata de un modelo de embeddings (no generativo) que proyecta texto, imágenes y audio en un espacio vectorial compartido de 2048 dimensiones, lo que permite búsquedas y comparaciones cruzadas entre modalidades dentro de una misma aplicación. La versión que nos ocupa está empaquetada en formato MLX y pensada para ejecutarse sobre la GPU de los chips Apple (serie M), con carga directa mediante `mmap` en aproximadamente un segundo, sin pasos de compilación a Core ML ni uso del Neural Engine.

El modelo cuenta con 2.445.009.536 parámetros totales y un repositorio de 2,6 GB, coherente con una cuantización de 8 bits affine con `group_size=64` aplicada a las proyecciones del transformer y a los embeddings de tokens, mientras que las convoluciones, la proyección de parches, los embeddings posicionales y las normalizaciones se mantienen en precisión completa. Su licencia es Apache 2.0 y está orientado a casos de recuperación de información y búsqueda semántica multimodal, en particular como motor de embeddings del proyecto DocuFind.

La relevancia actual del modelo radica en su enfoque "omnimodal": un único encoder con un espacio de 2048 dimensiones para texto, imagen y audio, lo que simplifica arquitecturas de búsqueda que de otro modo requerirían varios modelos especializados. Su conversión a MLX lo hace atractivo para prototipado local en portátiles y equipos de sobremesa de Apple sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BidirLM Omni (bidireccional, multimodal texto/imagen/audio); detalles internos no disponibles |
| Parametros totales | 2.445.009.536 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit affine con group_size=64 en proyecciones del transformer y embeddings de tokens; convoluciones, proyeccion de parches, embeddings posicionales y normalizaciones en precision completa |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de su naturaleza bidireccional y multimodal. El nombre "BidirLM" sugiere un transformer con atención bidireccional (al estilo de los encoders tipo BERT), adecuado para tareas de representación y recuperación en lugar de generación autorregresiva. El modelo base BidirLM-Omni-2.5B-Embedding se describe como "omnimodal", capaz de procesar y proyectar texto, imágenes y audio en un espacio compartido de 2048 dimensiones. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica más destacable de esta versión concreta es la conversión a MLX con cuantización de 8 bits: se cuantizan las proyecciones del transformer y los embeddings de tokens con cuantización affine de grupo 64, dejando en precisión completa los componentes sensibles (convoluciones, proyección de parches, embeddings posicionales y capas de normalización). El resultado se carga mediante `mmap` directamente en la GPU de Apple Silicon en aproximadamente un segundo, sin compilación previa a Core ML ni uso del Neural Engine. Esta decisión de diseño prioriza la portabilidad y el arranque rápido frente a una compilación optimizada específicamente para el hardware.

## Capacidades

- Generación de embeddings multimodales: proyecta texto, imágenes y audio en un espacio vectorial compartido de 2048 dimensiones.
- Búsqueda y recuperación cruzada entre modalidades (texto a imagen, imagen a texto, audio a texto, etc.).
- Similitud semántica y clustering sobre representaciones de 2048 dimensiones.
- Integración nativa con el ecosistema MLX mediante `mlx.core` y `mlx.nn`.
- Carga rápida en Apple Silicon (aproximadamente 1 segundo vía `mmap`).
- No es un modelo generativo: no produce texto, código ni respuestas conversacionales.
- Soporte de tool calling / function calling: no disponible (no aplica a un modelo de embeddings).
- Soporte de agentes y razonamiento multi-paso: no disponible (no aplica).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking, visión generativa o audio generativo: no disponibles (solo embeddings).

## Casos de uso

- Motor de búsqueda documental multimodal en DocuFind: el modelo actúa como backend de embeddings para indexar y recuperar documentos que combinan texto, imágenes y audio dentro de una misma colección, gracias a su espacio compartido de 2048 dimensiones.
- Búsqueda semántica en aplicaciones de escritorio para macOS: al cargarse en MLX sobre la GPU de Apple Silicon en aproximadamente un segundo, puede integrarse en apps nativas que necesitan indexación y consulta local sin conexión.
- Recuperación aumentada (RAG) con fuentes heterogéneas: permite construir un índice único donde fragmentos de texto, capturas de pantalla y transcripciones de audio se comparan directamente, simplificando el pipeline frente a soluciones con varios encoders especializados.
- Deduplicación y clustering de contenido multimedia: los embeddings de 2048 dimensiones permiten agrupar imágenes, audios y textos similares en tareas de curación de datasets o gestión de archivos personales.
- Prototipado rápido en portátiles Apple: investigadores que necesitan validar una hipótesis de búsqueda multimodal pueden desplegar el modelo en un MacBook con chip M sin GPU dedicada ni pasos de compilación.
- Clasificación y filtrado zero-shot sobre modalidades mixtas: usando similitud coseno entre los embeddings del contenido y embeddings de etiquetas textuales, se pueden construir clasificadores ligeros sin entrenamiento adicional.
- Búsqueda por similitud en bases de datos vectoriales: los vectores de 2048 dimensiones son compatibles con motores como FAISS, Qdrant o Milvus para despliegues de recuperación a mayor escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 2,6 GB en disco; en memoria unificada de Apple Silicon se espera un consumo del mismo orden (aproximadamente 2,6-3 GB) al cargar los pesos en 8 bits.
- GPU recomendadas: chips Apple Silicon (series M1, M2, M3, M4 y variantes Pro/Max/Ultra) por ser el único backend soportado (MLX).
- GPU NVIDIA (A100, H100, RTX 4090): no soportadas de forma nativa por esta conversión MLX; requerirían el modelo base en otro formato.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon y memoria unificada suficiente (8 GB o más recomendable).
- Opciones de despliegue: MLX (`mlx.core` / `mlx.nn`) es el único runtime indicado; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- Latencia y throughput: no disponibles; solo se indica que la carga inicial es de aproximadamente 1 segundo.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, el modelo base BidirLM/BidirLM-Omni-2.5B-Embedding (sin cuantizar, en safetensors) sería la alternativa directa para entornos no Apple, pero no se dispone de sus especificaciones detalladas ni de benchmarks para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| BidirLM-Omni-2.5B-Embedding-MLX-8bit | 2,445 M | no disponible | Apache 2.0 | safetensors MLX 8-bit |
| BidirLM-Omni-2.5B-Embedding (base) | no disponible | no disponible | Apache 2.0 | safetensors |
| Alternativas multimodales | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no puede producir texto, código ni respuestas; solo representaciones vectoriales.
- La cuantización a 8 bits puede introducir una pérdida de calidad en los embeddings respecto al modelo base en precisión completa; no se han publicado evaluaciones que cuantifiquen esa degradación.
- Solo funciona en Apple Silicon mediante MLX; no es desplegable en GPUs NVIDIA ni en CPU convencional sin conversión adicional.
- No se especifican los idiomas soportados, por lo que no se puede garantizar un rendimiento multilingüe equilibrado.
- No se detalla la longitud de contexto ni el tamaño máximo de entrada para texto, imagen o audio.
- Riesgo de sesgos: no se documentan las características del dataset de entrenamiento ni posibles sesgos demográficos, culturales o de dominio.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes espurias si el contenido está fuera de la distribución de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribución y las posibles patentes asociadas a componentes del modelo base.
- El proyecto está orientado a DocuFind; su madurez y soporte comunitario son limitados (0 descargas y 2 likes en el momento de la consulta).
- Para producción a gran escala conviene validar empíricamente la calidad de recuperación frente al modelo base sin cuantizar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding-MLX-8bit
- Modelo base: https://huggingface.co/BidirLM/BidirLM-Omni-2.5B-Embedding
- Proyecto DocuFind: https://github.com/Theodb/DocuFind
- Repositorio de MLX: https://github.com/ml-explore/mlx
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

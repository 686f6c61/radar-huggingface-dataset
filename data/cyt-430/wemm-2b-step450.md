# cyt-430/WeMM-2B-step450

## Resumen

ReasonBind WeMM-2B Cosine Step 450 es un modelo de recuperación multimodal (feature-extraction) derivado de tencent/WeMM-Embedding-2B, publicado por el usuario cyt-430 en Hugging Face. Su propósito es la recuperación de moda a partir de consultas de doble imagen: el modelo recibe dos imágenes (por ejemplo, una que aporta el color y otra que aporta el tipo de prenda) junto con una instrucción textual opcional, y devuelve un vector de embedding normalizado que se compara por similitud coseno contra candidatos indexados.

Técnicamente es un ajuste fino del checkpoint base de 2.720.813.888 parámetros (2,72 B) mediante 132 proyecciones LoRA de rango 16 fusionadas en los pesos y dos tokens de consulta aprendidos. El entrenamiento combinó pérdida InfoNCE con destilación coseno (peso 0,3). El repositorio ocupa 5,5 GB y contiene un único archivo safetensors con todos los pesos, sin adaptadores externos ni profesor necesario en inferencia.

Su relevancia es acotada pero específica: demuestra un patrón de especialización de un modelo de embedding multimodal genérico hacia una tarea de recuperación compuesta (atributos cruzados entre dos imágenes), con un método de inferencia propio que no se implementa con pooling o generación genéricos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal basada en Qwen (tag `qwen3_5`), con 132 proyecciones LoRA de rango 16 fusionadas y dos tokens de consulta aprendidos |
| Parametros totales | 2.720.813.888 (2,72 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; la model card menciona BF16) |
| Idiomas soportados | no disponible |
| Licencia | `wemm-base-license` (licencia "other" heredada del modelo base) |
| Formato de pesos | safetensors (archivo único) |

## Arquitectura y entrenamiento

El modelo parte de tencent/WeMM-Embedding-2B, un modelo de embedding multimodal con backbone de la familia Qwen (el tag del repositorio es `qwen3_5`). Sobre ese checkpoint se aplicaron 132 proyecciones LoRA de rango 16 que posteriormente se fusionaron en los pesos, de modo que el archivo final no requiere cargar adaptadores. Además se añadieron dos tokens de consulta aprendidos ("query-only tokens") que participan en la construcción del embedding de la consulta.

El entrenamiento utilizó una pérdida InfoNCE (contrastiva) combinada con destilación coseno con peso 0,3. La model card advierte de que la fusión en BF16 puede alterar ligeramente las puntuaciones. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni detalles del proceso de destilación (profesor, datos, número de pasos), más allá de que el checkpoint corresponde al paso 450.

La inferencia no es estándar: hay que usar el método `embedding` del modelo con padding a la derecha, procesar consulta y candidatos en lotes separados, y aplicar `apply_chat_template` con `add_generation_prompt=False`. Para consultas de doble imagen, `return_attributes=True` devuelve además los dos estados ocultos normalizados en orden color/estilo junto al vector global.

## Capacidades

- Recuperación multimodal de moda a partir de consultas de doble imagen (combinación de atributos como color de una imagen y tipo de prenda de otra).
- Generación de embeddings normalizados para similitud coseno, con método de inferencia específico (`embedding`).
- Soporte de instrucción textual opcional en la consulta, integrada en el prompt de chat del procesador.
- Exportación de atributos separados (`return_attributes=True`) con estados ocultos normalizados en orden color y estilo.
- Procesamiento de imágenes con control de resolución (`min_pixels=65536`, `max_pixels=262144`, `image_patch_size=16`).
- No se documentan capacidades de generación de texto, razonamiento, código, tool calling ni agentes; el pipeline declarado es exclusivamente `feature-extraction`.

## Casos de uso

- Búsqueda visual de moda con atributos cruzados: el usuario sube una foto de una prenda para fijar el color y otra para fijar el tipo; el modelo genera un embedding de consulta que se compara por coseno contra un índice de candidatos del catálogo. Es el caso de uso principal para el que se entrenó.
- Motor de recomendación por similitud en e-commerce: indexar el catálogo con `embed([candidate.jpg])` y servir recuperación top-k con un índice vectorial (FAISS, Milvus, pgvector) usando el vector de consulta.
- Filtrado de duplicados y agrupación de catálogo: usar los embeddings de candidatos individuales para detectar prendas casi idénticas o construir clústeres de estilos.
- Búsqueda con instrucción textual combinada: añadir un texto del tipo "Retrieve the garment with the color of the first image and the garment type of the second image" para guiar la recuperación cuando las dos imágenes aportan señales ambiguas.
- Descomposición de atributos para re-ranking: con `return_attributes=True`, obtener los estados ocultos de color y estilo por separado y aplicar puntuaciones parciales o pesos distintos por atributo en la fase de re-ranking.
- Evaluación offline de pipelines de recuperación: generar embeddings de pares consulta-candidato y medir métricas de recuperación (recall@k, MRR) antes de desplegar el índice en producción.
- Prototipado de asistentes de estilismo: combinar la consulta de doble imagen con un catálogo indexado para sugerir prendas que cumplan restricciones de color y categoría simultáneamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,72 B parámetros en BF16, aproximadamente 5,5 GB solo de pesos, más overhead de activaciones y del procesador de visión; se estima un rango de 8-12 GB en BF16 según el tamaño del lote y la resolución de imagen (65536-262144 píxeles por imagen).
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en BF16 con lotes moderados.
- Cabe en GPU de consumo: sí, en tarjetas de 12-16 GB o superiores en BF16; en tarjetas de 8 GB requeriría cuantización, que no está documentada en la información disponible.
- Opciones de despliegue: la model card exige `transformers==5.2.0`, `torch==2.8.0`, `torchvision==0.23.0` y `qwen-vl-utils==0.0.14`, con `trust_remote_code=True` y `attn_implementation="sdpa"`. No se documentan recetas para vLLM, TGI, llama.cpp ni Ollama; el método `embedding` es propio del código personalizado del repositorio.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ReasonBind WeMM-2B Cosine Step 450 | 2,72 B | no disponible | Recuperación multimodal de moda (doble imagen) | `wemm-base-license` | Hugging Face, repo de 5,5 GB, 0 descargas |
| tencent/WeMM-Embedding-2B (modelo base) | no disponible en la información | no disponible | Embedding multimodal genérico | no disponible | Hugging Face |
| Alternativas de recuperación multimodal de moda | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable identificable en la información proporcionada es el checkpoint base tencent/WeMM-Embedding-2B, del que este modelo es un ajuste fino especializado. No se dispone de datos de benchmarks ni de otros modelos comparables en la información disponible.

## Limitaciones y advertencias

- El modelo es un ajuste fino especializado en recuperación de moda con consultas de doble imagen; no debe esperarse un comportamiento de embedding generalista fuera de ese dominio.
- La inferencia requiere el método `embedding` del código personalizado; usar pooling genérico o generación no implementa el método de recuperación y produce resultados incorrectos.
- Es obligatorio `trust_remote_code=True`, lo que implica ejecutar código del repositorio; la propia model card recomienda revisar ese código antes de habilitarlo.
- El padding debe ser a la derecha (`padding_side = "right"`) y las consultas y los candidatos deben procesarse en lotes separados.
- La fusión de los LoRA en BF16 puede alterar ligeramente las puntuaciones respecto al modelo entrenado; no se documenta una versión en precisión original.
- La licencia es `wemm-base-license` ("other"), heredada del modelo base; no se detallan en la información disponible las restricciones concretas para uso comercial, por lo que deben revisarse en el archivo LICENSE del repositorio.
- No se documentan idiomas soportados ni longitud de contexto; el uso multilingüe no está garantizado.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026; no hay evidencia pública de validación externa ni de benchmarks.
- Riesgo de alucinación en el sentido de recuperaciones irrelevantes: al ser un modelo de similitud coseno sin umbral calibrado documentado, las puntuaciones bajas pueden devolver candidatos espurios si no se aplica un corte.
- No se incluyen datos de entrenamiento ni estado del optimizador; es una exportación de inferencia y no permite continuar el entrenamiento tal cual.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cyt-430/WeMM-2B-step450
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-2B
- Licencia (referenciada en la model card como `LICENSE` del repositorio): https://huggingface.co/cyt-430/WeMM-2B-step450/blob/main/LICENSE

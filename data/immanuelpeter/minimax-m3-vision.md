# immanuelpeter/MiniMax-M3-Vision

## Resumen

MiniMax-M3-Vision es un repositorio derivado del modelo multimodal MiniMax-M3, publicado por el usuario immanuelpeter, que extrae y empaqueta únicamente el componente de visión del modelo original: la torre visual (vision tower) y el proyector multimodal. No se trata de un modelo generativo completo, sino de un módulo de extracción de características visuales que transforma imágenes en representaciones vectoriales de 6144 dimensiones compatibles con el espacio latente del MiniMax-M3 completo.

La relevancia de este paquete es práctica: permite reutilizar la torre visual de MiniMax-M3 de forma aislada, sin cargar los pesos del modelo de lenguaje completo, lo que reduce drásticamente los requisitos de memoria y facilita tareas de recuperación multimodal, búsqueda por imagen o pipelines de visión previos a un LLM. El repositorio incluye una validación de paridad que compara los 523 tensores (515 de la torre y 8 del proyector) con el checkpoint original mediante `torch.equal`, lo que garantiza que las representaciones son idénticas a las del modelo padre.

El modelo tiene 631 millones de parámetros, un tamaño de repositorio de 3 GB (pesos en BF16) y se distribuye bajo la MiniMax Community License, la misma del modelo fuente. Está pensado para integrarse con la librería Transformers mediante la clase `MiniMaxM3VLVisionModel`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT estilo CLIP con Conv3d patch embed, 3D RoPE y GELU; proyector MLP con fusión espacial 2x2 |
| Parametros totales | 631.185.920 (515 tensores de torre + 8 de proyector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; procesa imágenes de hasta 2016 px) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | MiniMax Community License (license: other) |
| Formato de pesos | safetensors (`model.safetensors`, `projector.safetensors`) |

Especificaciones adicionales de la torre: 32 capas, 1280 de dimensión oculta, 16 cabezas de atención, 5120 de dimensión intermedia, patch size 14, tamaño de imagen 2016, compresión temporal de patch 2. Proyector: `Linear(1280, 6144)` → GELU → `Linear(6144, 6144)` → aplanado de cuatro parches de 6144 → `Linear(24576, 6144)` → GELU → `Linear(6144, 6144)`.

## Arquitectura y entrenamiento

La torre es un Vision Transformer de estilo CLIP con 32 capas y 1280 dimensiones ocultas. A diferencia de un ViT 2D convencional, emplea una incrustación de parches mediante Conv3d con tamaño de parche temporal 2, lo que le permite procesar secuencias de vídeo además de imágenes estáticas, y utiliza RoPE 3D para codificar posiciones espaciales y temporales. La activación es GELU y la dimensión intermedia del MLP es 5120. La compresión de tokens se realiza con un merge espacial 2x2, que reduce a la cuarta parte el número de tokens antes de proyectarlos.

El proyector mapea las características de 1280 dimensiones a 6144, el espacio de embedding del modelo de lenguaje de MiniMax-M3. Para ello aplana cuatro parches consecutivos de 6144 dimensiones (24576 en total) y los proyecta de nuevo a 6144 mediante una capa lineal, lo que alinea la información visual con el formato que espera el LLM. No hay información sobre el dataset de entrenamiento, el número de tokens vistos ni si se aplicaron técnicas de alineación como RLHF o DPO; el repositorio es una extracción de pesos, no un entrenamiento nuevo. La innovación técnica destacable es precisamente el proceso de exportación: se leen los tensores `vision_tower.vision_model.*` del shard 59 del checkpoint original, se remapean `encoder.layers` a `layers` y `embeddings.patch_embedding` a `embeddings.proj`, y se preservan los pesos BF16 originales sin modificarlos.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen de 6144 dimensiones (y tokens intermedios de 1280 y 5120 dimensiones) listos para alinearse con el espacio del LLM de MiniMax-M3.
- Procesamiento de imágenes de hasta 2016 píxeles de lado, con parches de 14 píxeles.
- Soporte de entrada de vídeo o secuencias temporales gracias al patch embed Conv3d y a la RoPE 3D (tamaño de parche temporal 2).
- Compresión de tokens mediante merge espacial 2x2, que reduce el coste computacional en la etapa de proyección.
- Integración nativa con Transformers mediante `MiniMaxM3VLVisionModel` y `AutoModel` (pipeline `image-feature-extraction`).
- Compatibilidad con endpoints de Hugging Face (tag `endpoints_compatible`).
- No incluye generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: esas funciones residen en el modelo de lenguaje de MiniMax-M3, que no forma parte de este repositorio.

## Casos de uso

- Búsqueda multimodal por imagen: extraer embeddings de 6144 dimensiones con la torre y el proyector, indexarlos en una base vectorial (FAISS, Qdrant, Milvus) y recuperar imágenes similares o cruzar consultas texto-imagen usando el mismo espacio latente que el LLM de MiniMax-M3.
- Preprocesado para pipelines VLM: usar el módulo como extractor de características previo a un LLM que consuma los tokens proyectados, evitando cargar los pesos completos del modelo multimodal en memoria.
- Moderación de contenido visual: clasificar imágenes mediante similitud de embeddings contra un conjunto de referencia de contenido permitido o prohibido, aprovechando la compresión 2x2 para reducir el coste por imagen.
- Indexación de vídeo: gracias al patch embed Conv3d y la RoPE 3D, generar representaciones de fotogramas o clips cortos para búsqueda temporal dentro de archivos audiovisuales.
- Sistemas de recomendación visual: calcular similitud entre imágenes de producto y preferencias del usuario a partir de los vectores de 6144 dimensiones, con un coste de memoria de unos 3 GB en BF16.
- Investigación en alineación viso-lingüística: estudiar cómo se comporta el proyector de MiniMax-M3 de forma aislada, comparando la distribución de embeddings visuales con la del modelo completo para analizar sesgos o pérdidas de información.
- Prototipado de asistentes con imagen: montar un pipeline ligero de captioning o VQA combinando esta torre con un LLM local de menor tamaño, sustituyendo la parte visual del modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio únicamente documenta una comprobación de paridad tensor a tensor (`torch.equal`) frente al checkpoint original de MiniMax-M3, que confirma la fidelidad de los pesos extraídos pero no aporta métricas de calidad (MMLU, HumanEval, GSM8K ni métricas de visión como VQAv2 o COCO retrieval).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,3 GB en BF16 (631 M de parámetros × 2 bytes), más el overhead de activaciones, que depende del número de parches y del tamaño de imagen; con imágenes de 2016 px y compresión 2x2 el coste de activaciones puede ser notable.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para imágenes pequeñas; para lotes grandes o imágenes de 2016 px se recomienda una RTX 3090/4090 (24 GB) o una A100/H100 en entornos de producción.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4070, RTX 4090 o incluso GPUs de 8 GB con lotes reducidos.
- Opciones de despliegue: Transformers con `AutoModel` y `MiniMaxM3VLVisionModel`; también es posible exportar a ONNX o TensorRT para inferencia optimizada. No hay soporte documentado para llama.cpp u Ollama, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| MiniMax-M3-Vision (este) | 631 M | Imagen hasta 2016 px, parches de 14, vídeo con patch temporal 2 | MiniMax Community | Hugging Face, 83 descargas |
| SigLIP (ViT-SO400M) | ~400 M | Imagen 384-512 px | Apache 2.0 | Hugging Face, ampliamente usado |
| CLIP ViT-L/14 | ~428 M | Imagen 224-336 px | MIT | Hugging Face, OpenAI |
| Qwen2.5-VL vision tower | ~675 M | Imagen dinámica, vídeo | Apache 2.0 (según variante) | Hugging Face |

Frente a SigLIP o CLIP, la torre de MiniMax-M3 ofrece mayor resolución de entrada (2016 px), soporte temporal nativo y un proyector alineado con un LLM de 6144 dimensiones, pero su licencia comunitaria es más restrictiva que Apache 2.0 o MIT y su ecosistema de herramientas es mucho menor. No se dispone de métricas comparativas de rendimiento para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no responde preguntas ni ejecuta tool calling; solo extrae características visuales.
- No se han publicado datos sobre sesgos del dataset de entrenamiento de la torre; es probable que herede los sesgos visuales del modelo MiniMax-M3 original.
- Riesgo de alucinación no aplicable directamente al no generar texto, pero los embeddings pueden no representar fielmente conceptos ausentes en los datos de entrenamiento.
- La licencia MiniMax Community puede imponer restricciones al uso comercial; es necesario revisar el archivo `LICENSE` antes de desplegar en producción.
- El repositorio tiene muy poca adopción (83 descargas, 0 likes) y un único mantenedor, lo que implica bajo soporte comunitario y riesgo de abandono.
- No hay información sobre idiomas ni sobre el rendimiento en dominios específicos (médico, satelital, documentos escaneados).
- El tamaño de imagen de 2016 px y el patch de 14 generan un número elevado de tokens; sin compresión adicional, la memoria de activaciones puede crecer rápido en lotes grandes.
- La integración con el LLM de MiniMax-M3 requiere respetar el formato exacto de tokens proyectados; cualquier cambio en el proyector rompe la compatibilidad con el modelo padre.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/immanuelpeter/MiniMax-M3-Vision
- Modelo base MiniMax-M3: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Script de paridad: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/parity/minimax_m3.py
- Script de exportación: https://github.com/immanuel-peter/vision-tower-bench/blob/main/vtb/adapters/minimax_m3.py
- Ejemplo de inferencia: `examples/inference.py` dentro del repositorio
- Licencia: archivo `LICENSE` en el repositorio (MiniMax Community License)

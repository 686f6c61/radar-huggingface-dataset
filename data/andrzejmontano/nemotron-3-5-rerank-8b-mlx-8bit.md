# andrzejmontano/Nemotron-3.5-Rerank-8B-mlx-8bit

## Resumen

Nemotron-3.5-Rerank-8B-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo NVIDIA Nemotron-3.5-Rerank-8B-BF16, un reranker multimodal (texto e imagen) de tipo cross-encoder con 8.381.159.424 parámetros. Lo publica el usuario andrzejmontano (no es un checkpoint oficial de NVIDIA) para ejecución en Apple Silicon mediante MLX. Su función no es generar texto ni producir embeddings: recibe un par (consulta, documento) y emite un único logit de relevancia, donde un valor mayor indica mayor pertinencia.

El modelo resuelve la segunda etapa del pipeline de recuperación aumentada (RAG): reordenar los candidatos devueltos por un retriever de primera etapa. Al ser un cross-encoder, procesa consulta y documento de forma conjunta y bidireccional, por lo que es agnóstico al modelo de embeddings que haya generado la lista de candidatos: no hay acoplamiento por dimensión de vector ni migración de corpus. Admite documentos en texto, imagen de página o imagen más texto, lo que lo hace útil para recuperación visual de documentos.

La relevancia actual es doble: por un lado, la cuantización reduce el peso en disco de aproximadamente 15,6 GB en BF16 a 8,76 GB, lo que permite ejecutarlo en equipos con memoria unificada de Apple; por otro, según la model card, reordenar el top-50 de Nemotron-3.5-Embed-1B eleva el NDCG@10 de ViDoRe v3 de 57,80 a 66,89 en texto y de 58,02 a 67,22 en imagen, y el de MIRACL-VISION de 68,93 a 78,69.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder multimodal Mistral3ForSequenceClassification: torre de visión Pixtral (ViT) + backbone de texto Ministral3 (34 capas, hidden 4096) + cabeza de puntuación Linear(4096 → 1) sin sesgo |
| Parametros totales | 8.381.159.424 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma numérica; usa posiciones escaladas con YaRN (llama_4 attention scaling) sobre la secuencia conjunta completa de consulta y documento |
| Tipos de cuantizacion | 8 bits afín con grupo 64 en todas las capas nn.Linear (409 capas); embed_tokens, RMSNorms, patch_conv y la cabeza de puntuación se mantienen en BF16 |
| Idiomas soportados | Inglés según la model card del checkpoint; la model card base lo describe como multilingüe |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MLX), 8,76 GB en disco |

## Arquitectura y entrenamiento

El checkpoint es un Mistral3ForSequenceClassification que replica la pila multimodal de los modelos Nemotron-3.5-Embed: una torre de visión estilo Pixtral y un backbone de texto Ministral3 de 34 capas con dimensión oculta 4096, más una cabeza de puntuación lineal de 4096 a 1 sin sesgo. El flujo de cómputo embebe los tokens, sustituye los marcadores de imagen por las características proyectadas, pasa por capas bidireccionales (no causales), aplica la normalización final y realiza un masked mean pooling sin normalización L2; el producto escalar de la puntuación se calcula en float32. La cabeza de puntuación se conserva en BF16 por su alta sensibilidad, ya que constituye la propia salida del modelo.

No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO en la información proporcionada. La model card del checkpoint cuantizado no detalla el proceso de entrenamiento del modelo base; únicamente describe la política de cuantización y la validación frente al checkpoint oficial en torch con transformers 5.14.1, donde el puerto MLX en BF16 presenta una diferencia máxima de logit de 0,0066 y la versión de 8 bits de 0,0111, ambos con coincidencia exacta en el ranking de seis pares de prueba.

## Capacidades

- Puntuación de relevancia de pares (consulta, documento) mediante un único logit; valores mayores indican mayor relevancia.
- Procesamiento multimodal: documentos en texto, imagen de página o imagen más texto.
- Reordenación de candidatos (reranking) independiente del modelo de embeddings de primera etapa.
- Manejo de secuencias conjuntas de consulta y documento con posiciones escaladas mediante YaRN.
- Contrato de entrada basado en plantilla de chat con dos roles (query y document) y marcadores de imagen.
- No es un modelo generativo: no produce texto ni funciona como modelo de embeddings.
- No soporta tool calling ni razonamiento multi-paso por sí mismo; su rol es puntuar dentro de un pipeline.
- Capacidad multilingüe según la model card base, aunque el checkpoint declara únicamente inglés.

## Casos de uso

- RAG sobre documentación técnica: se usa como segunda etapa tras un retriever bi-encoder; se recuperan los 50 candidatos más próximos y el cross-encoder los reordena por relevancia, lo que mejora la precisión del contexto entregado al LLM generador.
- Recuperación visual de documentos: para corpus de páginas escaneadas o PDF con maquetación compleja, el modelo puntúa directamente la imagen de página junto con la consulta, sin necesidad de OCR previo.
- Búsqueda empresarial interna: reordenación de resultados sobre cualquier índice vectorial existente sin migrar el corpus, ya que el cross-encoder no depende de la dimensión de los embeddings.
- Asistentes de atención al cliente con base de conocimiento: filtrado fino de artículos candidatos antes de la generación de respuestas, reduciendo respuestas basadas en pasajes poco relevantes.
- Evaluación de calidad de pipelines de recuperación: uso del logit como señal cuantitativa para comparar retrievers de primera etapa sobre un conjunto fijo de pares.
- Despliegue local en Apple Silicon: prototipado y pruebas de pipelines RAG en portátiles o equipos de sobremesa con memoria unificada, gracias a los 8,76 GB del checkpoint cuantizado.
- Búsqueda multimodal en catálogos: consultas textuales sobre fichas con imagen y texto combinados, donde el modelo puntúa la combinación completa.

## Benchmarks y rendimiento

Los datos disponibles proceden de la model card y miden el efecto del reranking sobre el retriever Nemotron-3.5-Embed-1B, no el rendimiento aislado del cross-encoder.

| Benchmark | Sin reranking | Con reranking (top-50) |
|---|---|---|
| ViDoRe v3 NDCG@10 (texto) | 57,80 | 66,89 |
| ViDoRe v3 NDCG@10 (imagen) | 58,02 | 67,22 |
| MIRACL-VISION | 68,93 | 78,69 |

Validación de la cuantización frente al checkpoint oficial en torch:

| Variante | Máx. diferencia de logit | Coincidencia de ranking (6 pares) |
|---|---|---|
| MLX BF16 | 0,0066 | Exacta |
| MLX 8 bits (este repo) | 0,0111 | Exacta |

Latencia en caliente por par (equipo clase M3, 8 bits): texto aproximadamente 66-144 ms; imagen de página aproximadamente 490-740 ms.

## Requisitos de hardware

- VRAM o memoria unificada estimada: alrededor de 8,76 GB de pesos en 8 bits, más overhead de activaciones y del procesador de imágenes.
- Hardware objetivo: Apple Silicon con MLX; no está pensado para GPU NVIDIA ni CUDA.
- GPU recomendadas: no aplica en el sentido habitual; requiere chips Apple (M1, M2, M3, M4 o superiores) con memoria unificada suficiente, preferiblemente 16 GB o más.
- No es compatible con mlx_lm ni con el modo generativo de mlx_vlm; necesita un cargador MLX específico para rerankers.
- Opciones de despliegue: MLX con un loader de reranker dedicado; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: latencias por par indicadas en la sección anterior; el throughput agregado no está disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Modalidad | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Rerank-8B-mlx-8bit | 8,38 B | Texto e imagen | No disponible (YaRN) | openmdw-1.1 | Hugging Face, MLX |
| Nemotron-3.5-Rerank-8B-BF16 (base) | 8,38 B | Texto e imagen | No disponible (YaRN) | openmdw-1.1 | Hugging Face, torch |
| Nemotron-3.5-Embed-1B | No disponible | Texto e imagen | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros rerankers de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo generativo ni un modelo de embeddings; usarlo fuera de la tarea de reranking produce resultados sin sentido.
- Requiere un cargador MLX específico para rerankers; no funciona con las herramientas estándar de MLX para LLM o VLM generativos.
- La model card del checkpoint declara únicamente inglés, aunque la base se describe como multilingüe; el rendimiento fuera del inglés no está verificado.
- La cuantización introduce una desviación máxima de logit de 0,0111 frente a torch; aunque el ranking se mantiene exacto en la validación, puede haber degradación en casos límite no cubiertos.
- El coste por par con imagen de página (490-740 ms) limita el throughput en reordenaciones de listas largas.
- Licencia openmdw-1.1: es necesario revisar sus términos antes de un uso comercial; no es una licencia permisiva estándar como Apache 2.0 o MIT.
- Checkpoint no oficial, publicado por un tercero; no hay garantía de mantenimiento ni de paridad futura con el modelo base de NVIDIA.
- Riesgo de sesgos heredados del modelo base y de los datos de entrenamiento, no documentados en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/andrzejmontano/Nemotron-3.5-Rerank-8B-mlx-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Rerank-8B-BF16
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Repositorio MLX: https://github.com/ml-explore/mlx

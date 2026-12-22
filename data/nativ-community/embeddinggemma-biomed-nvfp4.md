# nativ-community/embeddinggemma-biomed-nvfp4

## Resumen

`nativ-community/embeddinggemma-biomed-nvfp4` es una conversión cuantizada en NVFP4 del modelo de embeddings multimodales `google/embeddinggemma-biomed` de Google DeepMind, publicada por la comunidad Nativ. El modelo genera un vector normalizado de 768 dimensiones por entrada y está orientado a recuperación de información biomédica: búsqueda de pasajes de investigación, emparejamiento de figuras con pies de foto y representación conjunta de texto, imagen, audio y vídeo en un mismo espacio vectorial.

La conversión está pensada para ejecutarse localmente en Apple silicon mediante MLX-VLM (librería `mlx`, MLX 0.33.0, transformers 5.22.1). El formato NVFP4 reduce los pesos a 4 bits con tamaño de grupo 16 en las 219 matrices del codificador de texto, mientras que los 1.157 tensores restantes (codificadores de visión y audio y sus proyecciones) se mantienen en BF16. El repositorio ocupa 1,1 GB en disco.

Su relevancia radica en que permite desplegar un modelo de embeddings biomédicos multimodal en un portátil Mac sin GPU dedicada, a costa de una mayor deriva de embeddings respecto a la versión BF16, que el propio autor recomienda validar sobre datos de recuperación propios antes de adoptarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma 2 (encoder multimodal con codificadores de texto, visión y audio) |
| Parametros totales | Aproximadamente 740M |
| Parametros activos | 440M con imágenes; 270M solo texto (según la model card) |
| Longitud de contexto | 8.192 tokens de presupuesto de entrada (según Google) |
| Tipos de cuantizacion | NVFP4 (4 bits, group size 16) en el codificador de texto; BF16 en visión, audio y proyecciones |
| Idiomas soportados | Multilingüe |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo base es `google/embeddinggemma-biomed`, un encoder de embeddings multimodales derivado de EmbeddingGemma 2 que combina un codificador de texto con codificadores de visión y audio y proyecciones de entrada compartidas. La salida es un único vector normalizado de 768 dimensiones por entrada, lo que permite indexar texto, imágenes, audio y vídeo en el mismo espacio vectorial.

Esta versión concreta es una cuantización post-entrenamiento realizada por Nativ Community con MLX-VLM y MLX 0.33.0 a partir de los pesos originales de Google. El codificador de texto tiene 219 matrices cuantizadas a NVFP4 (4 bits, grupo de 16) y los 1.157 tensores restantes conservan BF16. No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo base. El codificador de audio heredado no tiene adaptación biomédica según la model card.

## Capacidades

- Generación de embeddings de texto con tarea y prompt opcionales (por ejemplo, `task: search result | query: ...`).
- Extracción de características de imagen y emparejamiento figura-pie de foto.
- Representación multimodal conjunta: texto, imagen, imagen con texto, dos imágenes, audio y vídeo en un mismo espacio de 768 dimensiones.
- Similitud semántica entre frases y recuperación de pasajes (sentence-similarity, feature-extraction).
- Soporte multilingüe.
- Reducción de dimensionalidad del índice: truncar a 512 o 256 componentes y renormalizar en float32.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar resúmenes y pasajes de artículos con vectores de 768 dimensiones y recuperar los más relevantes para una consulta clínica o de investigación, aprovechando el presupuesto de 8.192 tokens por entrada.
- Emparejamiento de figuras con pies de foto: codificar imágenes de publicaciones y sus leyendas en el mismo espacio vectorial para localizar la descripción correspondiente a cada figura.
- Búsqueda multimodal de material clínico: indexar conjuntamente texto, imágenes y clips de vídeo para consultas que mezclan modalidades (por ejemplo, una imagen de referencia más una descripción textual).
- Recuperación aumentada en asistentes de investigación: usar el modelo como recuperador en un pipeline RAG biomédico, almacenando los vectores de documentos una sola vez y codificando cada consulta nueva con el mismo modelo y dimensiones.
- Clasificación y deduplicación de registros clínicos: calcular similitud coseno entre historiales o notas para agrupar casos parecidos o detectar duplicados.
- Prototipado local en Apple silicon: ejecutar búsqueda semántica sobre corpus biomédicos en un Mac (validado en un M5 Max) sin GPU dedicada, útil para desarrolladores que evalúan modelos antes de desplegarlos en producción.
- Índices compactos en dispositivos con poca memoria: truncar los vectores a 512 o 256 componentes y renormalizar para reducir el tamaño del índice.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, Recall@k, etc.) en la información disponible. La model card solo incluye una validación de acuerdo numérico frente al checkpoint original en Transformers 5.22.1 (CPU, float32), medida como similitud coseno mínima sobre 13 vectores normalizados:

| Entrada | Coseno mínimo vs. FP32 |
|---|---:|
| Texto (incluido el ejemplo de recuperación) | 0,967762 |
| Imagen | 0,993001 |
| Imagen con texto | 0,987978 |
| Dos imágenes juntas | 0,991000 |
| Audio | 0,983743 |
| Vídeo | 0,992444 |

Estas cifras miden acuerdo numérico en ejemplos pequeños, no calidad de recuperación ni comportamiento clínico, que requieren evaluación separada.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 1,1 GB en disco en NVFP4; la memoria de inferencia será del orden de unos pocos GB incluyendo activaciones y el codificador de visión/audio en BF16, aunque no se publica una cifra exacta.
- GPU recomendadas: el formato está orientado a Apple silicon con MLX (validado en un Apple M5 Max). No hay datos de ejecución en GPU NVIDIA o AMD.
- Cabe en hardware consumer: sí, en Mac con Apple silicon; no se indica compatibilidad con GPUs consumer NVIDIA.
- Opciones de despliegue: MLX-VLM 0.8.6 con MLX 0.33.0 y transformers 5.22.1 (runtime probado por el autor). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. Se recomienda mantener el cálculo en BF16 o float32, ya que float16 puede desbordar.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-biomed-nvfp4 (este) | ~740M totales (440M activos con imagen, 270M solo texto) | 8.192 tokens | NVFP4 + BF16 (MLX) | Health AI Developer Foundations | Hugging Face, 35 descargas |
| google/embeddinggemma-biomed | ~740M (según la model card del derivado) | 8.192 tokens | Pesos originales (BF16) | Health AI Developer Foundations | Hugging Face (modelo base oficial) |
| nativ-community/embeddinggemma-biomed-bf16 | ~740M | 8.192 tokens | BF16 (MLX) | Health AI Developer Foundations | Hugging Face (conversión BF16 de la misma comunidad) |

La diferencia principal entre las tres variantes es el formato y la fidelidad numérica: la versión NVFP4 reduce el tamaño en disco a 1,1 GB pero presenta mayor deriva de embeddings (coseno mínimo de 0,968 en texto frente a FP32), mientras que la BF16 de la misma comunidad sirve de referencia de comparación. No se dispone de datos de benchmarks para comparar la calidad de recuperación entre variantes.

## Limitaciones y advertencias

- Mayor deriva de embeddings que la versión BF16: el propio autor recomienda comparar contra BF16 sobre datos de recuperación propios antes de elegir este formato.
- Uso previsto exclusivamente de investigación y desarrollo: no debe usarse para diagnóstico, tratamiento ni gestión de pacientes.
- El codificador de audio heredado no tiene adaptación biomédica.
- Licencia restrictiva: Health AI Developer Foundations Terms of Use, con restricciones vinculantes en la sección 3.2 y una política de usos prohibidos; es obligatorio incluir el aviso requerido (NOTICE).
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero al ser un modelo de embeddings no genera texto; el riesgo se traslada a errores de recuperación (pasajes irrelevantes devueltos con puntuación alta).
- Precisión numérica: usar BF16 o float32; float16 puede desbordar.
- La validación publicada se limita a 13 vectores en ejemplos pequeños; no cubre calidad de recuperación, rendimiento clínico ni comportamiento con el contexto completo de 8.192 tokens.
- Compatibilidad limitada al ecosistema MLX/Apple silicon; no hay soporte documentado para otros runtimes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-nvfp4
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Mejores prácticas de entrada del modelo base: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso y limitaciones del modelo base: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Conversión BF16 de la misma comunidad: https://huggingface.co/nativ-community/embeddinggemma-biomed-bf16
- Pesos originales usados en la conversión: https://huggingface.co/google/embeddinggemma-biomed/tree/a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Commit de MLX-VLM usado: https://github.com/Neywa-Labs/mlx-vlm/tree/3786ac2fe3112c4e424bcfde8126ab1b061a898f
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Sitio de Nativ: https://runnativ.ai/

# nativ-community/embeddinggemma-biomed-mxfp8

## Resumen

EmbeddingGemma Biomed MXFP8 es una conversión cuantizada del modelo de embeddings multimodales EmbeddingGemma for Biomedicine de Google DeepMind, publicada por la comunidad Nativ y optimizada para ejecutarse en Apple silicon mediante MLX-VLM. El modelo genera un vector normalizado de 768 dimensiones por entrada y acepta texto, imágenes, audio y vídeo, lo que permite construir índices de búsqueda semántica sobre material biomédico heterogéneo (pasajes de investigación, figuras con pies de foto, múltiples vistas de un mismo estudio).

La variante MXFP8 reduce el peso en disco a 1,226 GB cuantizando únicamente el codificador de texto (219 matrices en formato MXFP8 de 8 bits con grupo de 32), mientras que el resto de los 1.157 tensores —incluidos los codificadores de visión y audio— permanecen en BF16. Esta combinación busca un equilibrio entre huella de memoria reducida y fidelidad numérica, validada frente al checkpoint original en Transformers con cosenos mínimos superiores a 0,996 en todos los modalidades probadas.

Su relevancia actual radica en que permite desplegar búsqueda multimodal biomédica localmente en un Mac con chip de la serie M, sin depender de API externas, con una ventana de 8.192 tokens y una licencia específica de salud que restringe usos clínicos directos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma 2 (encoder multimodal con codificadores de texto, visión y audio) |
| Parametros totales | Aproximadamente 740M (según model card; recuento sin verificar) |
| Parametros activos | 440M para texto con imágenes, 270M solo texto (según model card) |
| Longitud de contexto | 8.192 tokens en la entrada (según Google) |
| Tipos de cuantizacion | MXFP8 (8 bits, grupo 32) en el codificador de texto; BF16 en el resto de tensores |
| Idiomas soportados | Multilingüe |
| Licencia | Health AI Developer Foundations (otra, con restricciones de uso) |
| Formato de pesos | safetensors (formato MLX) |
| Dimension de salida | Vector normalizado de 768 dimensiones |
| Tamano en disco | 1,226 GB (repo: 1,3 GB) |
| Libreria | mlx, mlx-vlm |

## Arquitectura y entrenamiento

El modelo subyacente es EmbeddingGemma for Biomedicine de Google DeepMind, un encoder multimodal de la familia EmbeddingGemma 2 orientado a generación de embeddings y similitud semántica. La arquitectura combina un codificador de texto con codificadores de visión y audio, de modo que varias vistas (imágenes, audio, vídeo) y su texto acompañante pueden representarse como un único vector. La model card no detalla el corpus de entrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO.

La conversión de Nativ aplica cuantización MXFP8 exclusivamente al codificador de texto: 219 matrices de pesos pasan a 8 bits con grupo de 32, mientras que 1.157 tensores —incluidos visión, audio y sus proyecciones de entrada— mantienen BF16. La validación numérica frente al checkpoint original en Transformers 5.22.1 (CPU, float32) reporta cosenos mínimos de 0,996920 en texto, 0,999528 en imagen, 0,999153 en imagen con texto, 0,999445 con dos imágenes, 0,998601 en audio y 0,999255 en vídeo. La model card advierte que el codificador de audio heredado no tiene adaptación biomédica y recomienda mantener los cálculos en BF16 o float32, ya que float16 puede desbordar.

## Capacidades

- Generación de embeddings de texto para búsqueda semántica y similitud de frases.
- Extracción de características de imagen (image-feature-extraction) y representación de figuras sin prefijo de texto.
- Representación conjunta de imagen y texto, y de múltiples imágenes en un mismo vector.
- Procesamiento de audio y vídeo (dos fotogramas en la validación), con la advertencia de que el codificador de audio no está adaptado al dominio biomédico.
- Soporte multilingüe.
- Salida de un vector normalizado de 768 dimensiones por entrada, apto para índices vectoriales.
- Reducción opcional de dimensionalidad: conservar los primeros 512 o 256 componentes y renormalizar en float32 para índices más pequeños.
- Convenciones de prompt de tarea (`task: search result | query: ...`, `title: ... | text: ...`) para consultas y pasajes.
- No dispone de tool calling, modo de razonamiento ni generación de texto: es un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica de pasajes de investigación biomédica: se indexan resúmenes y fragmentos de artículos con el prefijo de título y texto, y cada consulta se codifica con el prefijo de tarea; la ventana de 8.192 tokens permite incluir pasajes largos sin truncar.
- Emparejamiento de figuras con pies de foto: el codificador de visión genera un vector para una figura suelta y otro para el pie de foto, y la similitud coseno ordena los candidatos; útil para reconstruir la relación figura-texto en repositorios de artículos.
- Representación de múltiples vistas de un mismo estudio como un único vector: la model card cita explícitamente la combinación de varias vistas y su texto acompañante, lo que sirve para agrupar imágenes, audio y notas de un mismo caso.
- Búsqueda multimodal en archivos clínicos y de laboratorio: al aceptar imagen, audio y vídeo además de texto, permite consultar un archivo heterogéneo con una sola consulta en lenguaje natural.
- Recuperación aumentada para asistentes de literatura científica: los vectores de 768 dimensiones se almacenan una vez y se consultan en local en un Mac con chip M, sin enviar datos a servicios externos.
- Indexación de material docente y protocolos: se codifican apuntes, figuras y grabaciones de audio en un mismo espacio vectorial para recomendar material relacionado.
- Filtrado y deduplicación de conjuntos de datos biomédicos: la similitud entre embeddings permite detectar pasajes o imágenes casi duplicados antes de entrenar otros modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única evaluación reportada es la validación numérica de la conversión frente al checkpoint original en float32, con cosenos mínimos de 0,996920 (texto), 0,999528 (imagen), 0,999153 (imagen con texto), 0,999445 (dos imágenes), 0,998601 (audio) y 0,999255 (vídeo). La model card indica que la calidad de recuperación, el rendimiento clínico y el comportamiento con contexto completo requieren evaluación separada.

## Requisitos de hardware

- Huella en disco de los pesos: 1,226 GB en MXFP8.
- Inferencia orientada a Apple silicon mediante MLX-VLM; la validación se realizó en un Apple M5 Max.
- Entorno probado: `mlx-vlm==0.8.6`, `mlx==0.33.0`, `transformers==5.22.1`.
- Al mantener visión, audio y proyecciones en BF16, la memoria de trabajo supera la de los pesos cuantizados; se recomienda ejecutar en BF16 o float32, no en float16.
- No se proporcionan requisitos de VRAM para GPU NVIDIA ni datos de latencia o throughput.
- Opciones de despliegue: MLX-VLM sobre Apple silicon; no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversión.
- El modelo base puede ejecutarse con Transformers en CPU en float32, según la validación descrita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/embeddinggemma-biomed-mxfp8 | ~740M totales (440M/270M activos según model card) | 8.192 tokens | Texto, imagen, audio, vídeo | Health AI Developer Foundations | Hugging Face, formato MLX |
| google/embeddinggemma-biomed | No disponible en la información | 8.192 tokens | Texto, imagen, audio, vídeo | Health AI Developer Foundations | Hugging Face, checkpoint original |
| Otros modelos de embeddings biomédicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparación directa con el checkpoint original de Google es la más relevante: misma arquitectura y licencia, pero la conversión MXFP8 reduce el peso en disco a 1,226 GB y está optimizada para MLX en Apple silicon, a cambio de una pérdida numérica mínima medida por similitud coseno.

## Limitaciones y advertencias

- Herramienta de investigación y desarrollo: no debe usarse su salida directamente para diagnóstico, tratamiento ni gestión de pacientes.
- Licencia Health AI Developer Foundations con restricciones vinculantes en la sección 3.2 y una política de usos prohibidos; es obligatorio revisar los términos antes de uso comercial o redistribución.
- El codificador de audio heredado no tiene adaptación biomédica, por lo que las representaciones de audio no deben interpretarse como específicas del dominio.
- Float16 puede desbordar; hay que mantener los cálculos en BF16 o float32.
- La validación numérica se hizo sobre ejemplos pequeños y sintéticos; no mide calidad de recuperación ni comportamiento con contexto completo.
- El recuento de parámetros de la model card está marcado como no verificado y no debe usarse para inferir tamaño de pesos ni VRAM.
- Riesgo de sesgo y alucinación no cuantificado en la información disponible; al ser un modelo de embeddings, el riesgo se traslada a la recuperación de pasajes irrelevantes o sesgados.
- La reducción de dimensionalidad a 512 o 256 componentes exige renormalizar en float32 y puede degradar la calidad de recuperación.
- El modelo no genera texto ni admite tool calling; su uso está limitado a representación vectorial.

## Enlaces

- Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-mxfp8
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Convenciones de entrada y mejores prácticas: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso y limitaciones: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Repositorio MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Página de Nativ: https://runnativ.ai/
- Comunidad Nativ en Hugging Face: https://huggingface.co/nativ-community

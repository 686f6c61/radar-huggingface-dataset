# nativ-community/embeddinggemma-biomed-6bit

## Resumen

EmbeddingGemma Biomed 6-bit es una conversión comunitaria del modelo de embeddings multimodales EmbeddingGemma para biomedicina de Google DeepMind, publicada por nativ-community y optimizada para ejecutarse en Apple Silicon mediante MLX y MLX-VLM. El modelo transforma texto, imágenes, audio y vídeo en un único vector normalizado de 768 dimensiones, lo que permite búsqueda semántica, recuperación de pasajes científicos y alineamiento entre figuras y sus pies de foto.

La conversión cuantiza únicamente el codificador de texto a 6 bits afines (grupo de 64) y mantiene en BF16 el resto de tensores, incluidos los codificadores de visión y audio. El resultado ocupa 1,167 GB en disco y reduce el requisito de memoria frente al checkpoint original, manteniendo una alta fidelidad numérica respecto a la versión FP32 (coseno mínimo de 0,998 en las pruebas de validación del autor).

Es relevante ahora porque permite desplegar un modelo de embeddings biomédicos multimodal en portátiles Apple Silicon sin GPU dedicada, algo útil para prototipado de sistemas RAG clínicos, búsqueda de literatura y recuperación multimodal en entornos de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (embedding_gemma2) con codificadores de texto, visión y audio |
| Parametros totales | Aproximadamente 740M (según model card) |
| Parametros activos | No es MoE; 440M activos con imágenes, 270M solo texto (según model card) |
| Longitud de contexto | 8.192 tokens en la entrada (según Google) |
| Tipos de cuantizacion | 6 bits afines, group size 64 (solo codificador de texto); resto en BF16 |
| Idiomas soportados | Multilingüe |
| Licencia | Health AI Developer Foundations Terms of Use (licencia "other") |
| Formato de pesos | safetensors (MLX) |
| Dimension de salida | Vector normalizado de 768 dimensiones por entrada |
| Tamano en disco | 1,167 GB |
| Libreria | mlx (compatible con mlx-vlm 0.8.6, mlx 0.33.0, transformers 5.22.1) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura EmbeddingGemma de Google, un transformer multimodal diseñado para generar representaciones densas de entradas heterogéneas. Incluye un codificador de texto, un codificador de visión y un codificador de audio, con proyecciones de entrada que fusionan las distintas modalidades en un espacio vectorial común de 768 dimensiones. La conversión de nativ-community aplica cuantización afín de 6 bits con grupo de 64 a las 219 matrices del codificador de texto, mientras que los 1.157 tensores restantes (visión, audio y proyecciones) permanecen en BF16.

No se dispone de información detallada sobre el dataset de entrenamiento, el número de tokens utilizados ni si hubo fases de RLHF o DPO. La model card indica que el codificador de audio heredado no tiene adaptación biomédica específica. La validación del autor compara 13 vectores normalizados frente al checkpoint original en Transformers 5.22.1 en FP32, con cosenos mínimos entre 0,998026 y 0,999398 según la modalidad.

## Capacidades

- Generación de embeddings de texto multilingües para búsqueda semántica y similitud entre frases.
- Extracción de características de imagen (image-feature-extraction) y alineamiento imagen-texto.
- Codificación de audio y vídeo en el mismo espacio vectorial de 768 dimensiones.
- Soporte de múltiples vistas (varias imágenes y texto asociado) fusionadas en un único vector.
- Recuperación de pasajes científicos y búsqueda de similitud entre consultas y documentos.
- Reducción de dimensionalidad del vector (por ejemplo, conservar las primeras 512 o 256 componentes y renormalizar en float32) para índices más pequeños.
- No dispone de tool calling, function calling ni modo de razonamiento multi-paso: es un modelo de embeddings, no generativo.

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar pasajes de artículos y recuperar los más relevantes para una consulta en lenguaje natural, aprovechando el contexto de 8.192 tokens y la salida de 768 dimensiones.
- Recuperación aumentada (RAG) en entornos clínicos de investigación: almacenar los vectores de documentos una vez y codificar cada consulta nueva con el mismo modelo para mantener consistencia en el índice.
- Alineamiento de figuras con pies de foto: pasar una imagen directamente sin prefijo de texto y comparar su vector con los de los pies de foto candidatos.
- Búsqueda multimodal en repositorios de casos: representar varias vistas de un estudio (imágenes, texto asociado, audio) como un único vector para recuperación conjunta.
- Prototipado en Apple Silicon: ejecutar el modelo en un Mac con MLX-VLM sin GPU dedicada, útil para experimentación con datasets biomédicos pequeños.
- Clasificación y agrupamiento de documentos científicos: usar los embeddings para clustering de artículos o detección de duplicados temáticos.
- Filtrado de contenido en pipelines de datos clínicos: comparar similitud entre consultas y fragmentos para descartar o priorizar pasajes antes de un modelo generativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una validación numérica de fidelidad frente al checkpoint original en FP32:

| Entrada | Coseno mínimo vs. FP32 |
|---|---|
| Texto (incluido el ejemplo de recuperación) | 0,998026 |
| Imagen | 0,999398 |
| Imagen con texto | 0,999033 |
| Dos imágenes juntas | 0,999234 |
| Audio | 0,998353 |
| Vídeo | 0,999323 |

El autor advierte que estas comprobaciones miden acuerdo numérico en ejemplos pequeños y que la calidad de recuperación, el rendimiento clínico y el comportamiento con contexto completo requieren evaluación separada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 1,2 GB de pesos en disco; en Apple Silicon se carga en memoria unificada, con margen adicional para el procesador y los tensores de activación.
- GPU recomendadas: Apple Silicon (la validación se realizó en un Apple M5 Max); no está pensado para GPU NVIDIA porque usa MLX.
- Cabe en equipos consumer Apple Silicon (Mac con chip M-series), siempre que haya al menos 2-4 GB de memoria unificada libre.
- Opciones de despliegue: MLX-VLM 0.8.6, MLX 0.33.0 y Transformers 5.22.1 (para el checkpoint original). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.
- Precisión de cómputo: mantener en BF16 o float32; float16 puede desbordar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nativ-community/embeddinggemma-biomed-6bit | ~740M (440M activos con imagen, 270M solo texto) | 8.192 tokens | Texto, imagen, audio, vídeo | Health AI Developer Foundations | Hugging Face (MLX) |
| google/embeddinggemma-biomed | No disponible en la información | 8.192 tokens (según referencia) | Texto, imagen, audio, vídeo | Health AI Developer Foundations | Hugging Face (checkpoint original) |
| Otros modelos de embeddings biomédicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La única comparación directa disponible es con el checkpoint original de Google, del que esta versión es una conversión cuantizada para MLX. No se han identificado en la información proporcionada alternativas comparables de otros autores.

## Limitaciones y advertencias

- Es una herramienta de investigación y desarrollo: no debe usarse directamente para diagnóstico, tratamiento ni gestión de pacientes.
- El codificador de audio heredado no tiene adaptación biomédica, por lo que su calidad en audio clínico es incierta.
- La cuantización a 6 bits introduce una pequeña pérdida de fidelidad numérica (coseno mínimo 0,998 frente a FP32); la calidad de recuperación no se ha evaluado.
- El uso y la redistribución están sujetos a los Health AI Developer Foundations Terms of Use, con restricciones vinculantes en la Sección 3.2 y una política de usos prohibidos; es necesario revisar ambos documentos antes de uso comercial.
- Contexto limitado a 8.192 tokens: entradas más largas deben dividirse o truncarse.
- No se han publicado benchmarks de rendimiento clínico ni de recuperación; no hay evidencia pública de sesgos específicos en la información disponible.
- El cómputo en float16 puede desbordar; usar BF16 o float32.
- La validación se hizo con ejemplos sintéticos pequeños, no con datos clínicos reales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nativ-community/embeddinggemma-biomed-6bit
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Mejores prácticas e instrucciones de entrada: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Uso y limitaciones: https://huggingface.co/google/embeddinggemma-biomed#usage-and-limitations
- Términos de licencia: https://developers.google.com/health-ai-developer-foundations/terms
- MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm
- Commit de conversión MLX-VLM: https://github.com/Neywa-Labs/mlx-vlm/tree/3786ac2fe3112c4e424bcfde8126ab1b061a898f
- Checkpoint original (commit): https://huggingface.co/google/embeddinggemma-biomed/tree/a25d1dc4e8aa30d1c18f0dec5562e8fdeb08ef56
- Nativ (plataforma): https://runnativ.ai/
- Comunidad Nativ: https://huggingface.co/nativ-community

# Amirhouieh/embeddinggemma-2-8bit-text-vision

## Resumen

EmbeddingGemma 2 8-bit MLX (solo texto y visión) es una conversión cuantizada a 8 bits en formato MLX del modelo de embeddings multimodales EmbeddingGemma 2 de Google, publicada por el usuario Amirhouieh. El modelo original ha sido modificado para eliminar por completo el componente de audio: se han borrado los tensores bajo `audio_tower.` y `embed_audio.` del fichero `model.safetensors` y se ha actualizado el índice `model.safetensors.index.json` en consecuencia. El resto de los 1.062 tensores restantes son idénticos byte a byte al original.

El modelo genera embeddings normalizados de 768 dimensiones para texto, imagen y vídeo, y está pensado para tareas de similitud semántica, recuperación de información y extracción de características. La reducción de tamaño es notable: el repositorio pasa de 1,23 GB a 0,62 GB (tamaño del repo reportado: 0,7 GB), lo que facilita su despliegue en entornos con memoria limitada, especialmente en el ecosistema Apple Silicon a través de MLX.

Es relevante ahora porque ofrece una alternativa ligera y cuantizada de un modelo de embeddings multimodal de Google, manteniendo la fidelidad numérica respecto al original (verificada con 145 textos y 27 imágenes, con diferencia máxima de 0,0 entre vectores) mientras elimina una modalidad que muchos pipelines de recuperación texto-imagen no necesitan.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodal basado en EmbeddingGemma 2 de Google) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 8-bit (MLX) |
| Idiomas soportados | multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento en la información proporcionada. El modelo es una conversión MLX cuantizada a 8 bits de `mlx-community/embeddinggemma-2-8bit`, que a su vez deriva de Google EmbeddingGemma 2. La única modificación respecto al modelo base es la eliminación de los tensores de audio (`audio_tower.` y `embed_audio.`), reduciendo el número de tensores a 1.062 y el tamaño de 1,23 GB a 0,62 GB.

La verificación realizada por el autor confirma que los embeddings de texto e imagen son idénticos a los del modelo fuente: se embebieron 145 textos y 27 imágenes con ambas copias usando mlx-swift-lm con el audio excluido, obteniendo una diferencia máxima entre elementos de 0,0 y un pico de memoria de aproximadamente 1,0 GB. Para más detalles sobre entrenamiento y evaluación, la model card remite a la documentación del modelo original de Google.

## Capacidades

- Generación de embeddings de texto con vectores normalizados de 768 dimensiones.
- Extracción de características de imagen (image-feature-extraction).
- Extracción de características de vídeo (video-feature-extraction).
- Similitud semántica entre frases (sentence-similarity).
- Soporte multilingüe.
- Capacidad de recuperación de información y búsqueda semántica.
- No soporta entrada de audio (componente eliminado en esta conversión).
- No se menciona soporte de tool calling, agentes ni modo de razonamiento en la información disponible.

## Casos de uso

- Búsqueda semántica multilingüe: el modelo genera embeddings normalizados de 768 dimensiones que permiten indexar y recuperar documentos en varios idiomas mediante similitud coseno, con un tamaño de modelo reducido (0,62 GB) adecuado para despliegues en servidores modestos.
- Recuperación texto-imagen: al soportar embeddings de imagen además de texto, puede usarse para construir índices de búsqueda visual donde las consultas en lenguaje natural recuperan imágenes relevantes.
- Clasificación y agrupamiento de contenidos: los vectores de 768 dimensiones permiten clustering de documentos o imágenes y clasificación zero-shot mediante comparación con prototipos.
- Sistemas de recomendación basados en contenido: calcular similitud entre ítems (texto, imagen o vídeo) para sugerir contenidos relacionados sin necesidad de un modelo generativo.
- Deduplicación y detección de near-duplicates: comparar embeddings de grandes colecciones de textos o imágenes para identificar contenido casi idéntico.
- Procesamiento de vídeo para indexación: la extracción de características de vídeo permite catalogar y buscar fragmentos de vídeo por contenido semántico.
- Despliegue en Apple Silicon: al estar en formato MLX y cuantizado a 8 bits, es adecuado para aplicaciones locales en equipos con chip Apple (M1/M2/M3/M4) con memoria unificada, donde el pico de memoria ronda 1,0 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: aproximadamente 1,0 GB de pico de memoria según la verificación del autor (con mlx-swift-lm y audio excluido).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4) con soporte MLX; no se especifican GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada; el tamaño del repositorio es de 0,62 GB (0,7 GB reportado).
- Opciones de despliegue: MLX, mlx-swift-lm (con `loadAudio: false` o `excludedComponents: [.audio]`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.
- Advertencia de carga: `config.json` sigue describiendo el componente de audio, por lo que un loader que construya todos los componentes buscará los pesos ausentes y fallará si no se excluye el audio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Amirhouieh/embeddinggemma-2-8bit-text-vision | no disponible | no disponible | texto, imagen, vídeo | Apache-2.0 | Hugging Face (MLX, 8-bit) |
| mlx-community/embeddinggemma-2-8bit | no disponible | no disponible | texto, imagen, vídeo, audio | Apache-2.0 | Hugging Face (MLX, 8-bit) |
| google/embeddinggemma-2 | no disponible | no disponible | texto, imagen, vídeo, audio | Apache-2.0 | Hugging Face |

La diferencia principal frente a los dos modelos anteriores es la eliminación del componente de audio y la consiguiente reducción de tamaño (de 1,23 GB a 0,62 GB), manteniendo embeddings idénticos para texto e imagen.

## Limitaciones y advertencias

- No procesa audio: el componente de audio ha sido eliminado, por lo que cualquier entrada de audio fallará.
- Problema de carga con loaders genéricos: `config.json` sigue describiendo el componente de audio; es necesario excluirlo explícitamente al cargar el modelo (`loadAudio: false` o `excludedComponents: [.audio]`).
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los vectores pueden producir similitudes engañosas en dominios fuera de distribución.
- Sesgos: no se dispone de información sobre sesgos conocidos; se remite a la model card original de Google.
- Limitaciones de contexto e idioma: no se especifican longitudes máximas de contexto ni lista detallada de idiomas; solo se indica "multilingüe".
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero al ser una copia modificada conviene conservar el aviso de licencia y la atribución al modelo original.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: es una conversión reciente y poco validada por la comunidad, por lo que conviene verificar su comportamiento en producción.
- Es una conversión MLX: no es directamente utilizable en entornos CUDA/PyTorch sin conversión adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Amirhouieh/embeddinggemma-2-8bit-text-vision
- Modelo base MLX: https://huggingface.co/mlx-community/embeddinggemma-2-8bit
- Modelo original de Google: https://huggingface.co/google/embeddinggemma-2

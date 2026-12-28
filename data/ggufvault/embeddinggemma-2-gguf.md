# ggufvault/embeddinggemma-2-GGUF

## Resumen
`ggufvault/embeddinggemma-2-GGUF` es una recopilación de cuantizaciones GGUF del modelo `google/embeddinggemma-2`, publicado por tercera parte por ggufvault. Se trata de un **modelo de embeddings** (pipeline `feature-extraction`) destinado a tareas de recuperación de información, búsqueda semántica y RAG, no un modelo de generación de texto, cuya salida es un vector por entrada.

La ficha del Hub indica 271.002.648 parámetros en los metadatos de pesos, mientras que la portada de la model card declara 744 M (arquitectura `EmbeddingGemma2Model` / `embedding_gemma2`). La discrepancia no se resuelve en la información disponible.

Su relevancia está en que el repositorio ofrece cinco cuantizaciones K-Quants (F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M) listas para ejecutarse en local con llama.cpp, Ollama, LM Studio, Jan u Open WebUI, con tamaño de repositorio de 1,5 GB y la cuantización más ligera de 0,25 GB. Los tags del repositorio también mencionan dos capacidades multimodales (visión, audio y vídeo), aunque la model card no detalla cómo se implementa la codificación de esas modalidades ni qué pesos adicionales requiere.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `EmbeddingGemma2Model` (`embedding_gemma2`) |
| Parametros totales | 271.002.648 según metadatos del Hub; 744 M según la model card (dato discrepante) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Multilingüe (sin listado de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (también compatible con `transformers` y `sentence-transformers`) |

## Arquitectura y entrenamiento
El repositorio es una cuantización del modelo base `google/embeddinggemma-2`, al que etiqueta con `base_model_relation: quantized`. La arquitectura de salida se identifica como `EmbeddingGemma2Model` con nombre interno `embedding_gemma2`, propia de la familia Gemma. El repositorio incluye la plantilla de chat de Gemma copiada del modelo original (1.016 caracteres, compatible con `--jinja`) y define `<end_of_turn>` como token de parada.

No se aporta información sobre el número de tokens de entrenamiento, la composición del dataset, ni sobre si el modelo original pasó por fases de RLHF/DPO o ajuste contrastivo. Tampoco se indican innovaciones técnicas del modelo base. Sobre las cuantizaciones, el autor declara que son cuantizaciones directas de precisión (F16/Q8_0/Q6_K) "ajustadas para similitud coseno en RAG", y que Q4_K_M opera a unas 4,85 bits por peso aproximadamente.

## Capacidades
- Generación de embeddings de **frase y documento** para búsqueda semántica y `feature-extraction`.
- Etiquetado explícito como modelo para **RAG** y compatible con `sentence-transformers`.
- Capacidades **multimodales** según los tags: `vision`, `audio`, `video`, `multimodal-embedding`. La plantilla Jinja soporta los marcadores `<|image|>`, `<|video|>` y `<|audio|>` en el contenido estructurado de los mensajes.
- Soporte **multilingüe** (idiomas concretos no especificados).
- NO es un modelo generativo: no tiene capacidad documentada de razonamiento, generación de texto, código, matemáticas, tool calling ni uso como agente.
- El repositorio está taggeado como `endpoints_compatible`.

## Casos de uso
- **Recuperación aumentada por generación (RAG) local**: se usa el modelo con `--embeddings --pooling mean` en llama-server u Ollama para indexar y recuperar fragmentos de documentación. La cuantización Q4_K_M (0,25 GB) cabe en prácticamente cualquier equipo.
- **Búsqueda semántica en catálogos internos**: vectores del modelo para buscar documentos, tickets o registros por significado en lugar de palabras clave, integrándolo con bibliotecas como FAISS o Qdrant.
- **Deduplicación y clustering de contenidos**: agrupar noticias, reseñas o incidencias empleando las similitudes coseno del espacio de embeddings.
- **Clasificación de texto sin entrenamiento**: usar los embeddings como entrada de un clasificador ligero (regresión logística, kNN) en tareas de moderación o enrutado de soporte.
- **Recomendación simple de contenido**: comparar vectores de distintos turnos o elementos para localizar los más similares, con latencia reducida dado el tamaño del modelo.
- **Prototipos multimodales**: la plantilla Jinja con marcadores de imagen, vídeo y audio permite explorar pipelines experimentales de búsqueda entre modalidades, aunque la model card no documenta el procedimiento de extracción de esos vectores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM/RAM mínima según el autor: F16 ~1,0 GB, Q8_0 ~0,9 GB, Q6_K ~0,9 GB, Q5_K_M ~0,9 GB, Q4_K_M ~0,8 GB.
- Cabe en **cualquier GPU de consumo** (GTX 1650, RTX 3060, RTX 4090, etc.) y también funciona en CPU; el tamaño de archivo (entre 0,25 y 0,43 GB) lo permite incluso en portátiles sin GPU.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM libre para el modelo, además del margen del runtime; para lotes grandes se recomienda GPU con 8 GB o más para amortizar el procesamiento por lotes.
- Opciones de despliegue soportadas: **llama.cpp** (`llama-server --embeddings --pooling mean -ngl 99`), **Ollama**, **LM Studio**, **Jan**, **Open WebUI**; también es `transformers` y `sentence-transformers` compatible en el formato original.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
No se dispone de benchmarks ni de datos de alternativas comparables en la información proporcionada, por lo que no se ofrece comparativa cuantitativa.

| Modelo | Parametros | Contexto | Benchmark | Licencia |
|---|---|---|---|---|
| `ggufvault/embeddinggemma-2-GGUF` | 271 M / 744 M (según fuente) | no disponible | no disponible | apache-2.0 |
| `google/embeddinggemma-2` (base) | 744 M según la card del repositorio | no disponible | no disponible | apache-2.0 |
| Otras alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- **Discrepancia en el número de parámetros**: los metadatos del Hub (271 M) y la model card (744 M) no coinciden; conviene verificarlo antes de dimensionar infraestructura.
- **No es un LLM**: no genera texto; cualquier uso como chat o asistente está fuera de su objetivo.
- **Idiomas sin enumerar**: se anuncia "multilingual" pero no hay lista de idiomas ni evaluación por idioma; la calidad en lenguas minoritarias no está garantizada.
- **Multimodalidad sin documentar**: los tags y la plantilla Jinja mencionan imagen, audio y vídeo, pero no se indica cómo se codifican ni si las cuantizaciones GGUF conservan esa capacidad en llama.cpp.
- **Licencia**: apache-2.0 en este repositorio de cuantizaciones; conviene revisar también los términos del modelo base `google/embeddinggemma-2`.
- **Cuantización de terceros**: el repositorio es obra de ggufvault, no de Google; no hay publicación de métricas de degradación comparando cada cuantización respecto al original.
- **Riesgo de alucinación no aplicable en sentido estricto** al ser un extractor de features, pero sí puede producir recuperaciones erróneas en RAG si los embeddings no se calibraron con el idioma y dominio correctos.
- El `chat_template` copiado es de Gemma y se puede ignorar en un pipeline de embeddings puro; su uso en tareas de chat no está justificado.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Organización ggufvault: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-Q4_K_M.gguf
- Archivo F16: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-F16.gguf

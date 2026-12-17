# ggml-org/embeddinggemma-biomed-GGUF

## Resumen

`ggml-org/embeddinggemma-biomed-GGUF` es la versión cuantizada en formato GGUF del modelo `google/embeddinggemma-biomed`, un modelo de embeddings multimodales orientado al ámbito biomédico. Lo publica la organización ggml-org, responsable de la herramienta de conversión automática que genera los ficheros GGUF a partir del modelo original de Google, y está pensado para su uso con el ecosistema llama.cpp (por ejemplo, `llama serve`).

El modelo base es un encoder bidireccional de 740 millones de parámetros construido sobre la arquitectura Gemma 4 / EmbeddingGemma 2, con codificadores separados para texto, visión y audio. Su función es transformar entradas multimodales en representaciones vectoriales densas para tareas de recuperación, búsqueda semántica y clasificación en dominios clínicos y científicos.

La relevancia de esta versión GGUF radica en que permite ejecutar un modelo de embeddings biomédicos multimodal en hardware de consumo mediante cuantización Q8_0 (310 MB) o BF16 (558 MB), con una pérdida de calidad prácticamente nula en el caso de Q8_0 (similitud coseno superior a 0,9996 frente a BF16).

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional (Gemma 4 / EmbeddingGemma 2) con codificadores de texto, visión y audio |
| Parámetros totales | 271.002.648 (metadatos del Hub); la model card del modelo base indica 740M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | BF16, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | `health-ai-developer-foundations` (other) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de encoder bidireccional derivada de Gemma 4 / EmbeddingGemma 2, con encoders independientes para texto, imagen y audio que producen embeddings en un espacio compartido. El repositorio GGUF incluye ficheros `mmproj` (BF16 de 982 MB y Q8_0 de 555 MB) que contienen los codificadores de visión y audio necesarios para el procesamiento multimodal.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card remite a la documentación del modelo original de Google para las prácticas recomendadas, incluyendo prefijos de instrucción por tarea y truncamiento Matryoshka. La conversión a GGUF se realiza de forma automática mediante la herramienta `ggml-org/convert`.

## Capacidades

- Generación de embeddings de texto para recuperación y búsqueda semántica.
- Embeddings multimodales: codificadores de visión y audio incluidos vía ficheros `mmproj`.
- Soporte de truncamiento Matryoshka para reducir la dimensión del vector de embedding.
- Prefijos de instrucción por tarea para orientar el embedding a recuperación, clasificación o similitud.
- Extracción de características (`feature-extraction`) como pipeline principal.
- Capacidades multilingües: no disponible en la información proporcionada.
- Tool calling, agentes y razonamiento multi-paso: no aplica (es un modelo de embeddings, no generativo).

## Casos de uso

- Búsqueda semántica en literatura biomédica: indexar artículos y notas clínicas con embeddings de texto y recuperar los fragmentos más relevantes mediante similitud coseno, aprovechando el dominio biomédico del modelo.
- Recuperación aumentada (RAG) en asistentes clínicos: generar embeddings de documentos y consultas para alimentar un pipeline RAG sobre guías de práctica clínica, con la ventaja de ejecutarse en local en hardware de consumo gracias a la cuantización Q8_0.
- Búsqueda multimodal de imágenes médicas: usar el codificador de visión (`mmproj`) para indexar radiografías o imágenes de patología y recuperar casos similares a partir de una consulta en texto o imagen.
- Clasificación y agrupamiento de registros clínicos: generar embeddings de informes y aplicar clustering o clasificación supervisada para segmentar cohortes de pacientes o detectar duplicados.
- Procesamiento de audio clínico: transcribir o representar notas de voz médicas mediante el codificador de audio incluido en `mmproj` para búsqueda posterior.
- Deduplicación de datasets científicos: calcular embeddings de abstracts y detectar publicaciones duplicadas o casi duplicadas mediante umbrales de similitud.
- Despliegue local en entornos sanitarios con requisitos de privacidad: servir el modelo con `llama serve -hf ggml-org/embeddinggemma-biomed-GGUF` sin enviar datos a la nube, manteniendo el cumplimiento de la licencia `health-ai-developer-foundations`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica reportada es la similitud coseno de la cuantización Q8_0 frente a BF16, superior a 0,9996.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,6 GB para BF16 (558 MB de pesos) y 0,35 GB para Q8_0 (310 MB), más el `mmproj` correspondiente (982 MB en BF16 o 555 MB en Q8_0) si se usa multimodalidad.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para el modo texto; para multimodalidad, al menos 2-3 GB.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso GPUs integradas con suficiente memoria compartida.
- Opciones de despliegue: llama.cpp, `llama serve`, llama.app, y cualquier runtime compatible con GGUF (Ollama, entre otros).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| embeddinggemma-biomed-GGUF | 271M (metadatos) / 740M (model card) | No disponible | Texto, visión, audio | health-ai-developer-foundations | GGUF en Hugging Face |
| google/embeddinggemma-biomed | 740M | No disponible | Texto, visión, audio | health-ai-developer-foundations | Pesos originales en Hugging Face |
| Otros modelos de embeddings biomédicos | No disponible | No disponible | No disponible | No disponible | No disponible |

La información disponible no permite comparar con alternativas concretas de la misma categoría; los datos de rendimiento y contexto de modelos comparables no están disponibles.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada; al ser un modelo entrenado en dominio biomédico, puede presentar sesgos propios de los datos clínicos de origen.
- Riesgo de alucinación: no aplica directamente al ser un modelo de embeddings, pero los vectores generados pueden reflejar asociaciones erróneas en dominios fuera de su entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no están documentados en la información disponible.
- Restricciones de licencia: la licencia `health-ai-developer-foundations` (other) impone términos específicos de uso para aplicaciones sanitarias; es obligatorio revisar el enlace de la licencia antes de un uso comercial o clínico.
- Caveat de producción: el modelo está pensado para extracción de características, no para generación de texto; no debe usarse como LLM generativo.
- La cuantización Q8_0 introduce una pérdida mínima (similitud coseno superior a 0,9996 frente a BF16), pero conviene validar la calidad en el caso de uso concreto.
- Los parámetros reportados difieren entre los metadatos del Hub (271M) y la model card (740M); conviene verificar el modelo base antes de dimensionar el despliegue.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggml-org/embeddinggemma-biomed-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-biomed
- Prácticas recomendadas del modelo base: https://huggingface.co/google/embeddinggemma-biomed#best-practices
- Licencia: https://developers.google.com/health-ai-developer-foundations/terms
- Herramienta de conversión: https://github.com/ggml-org/convert
- Runtime llama.app: https://llama.app

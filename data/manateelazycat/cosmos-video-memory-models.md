# manateelazycat/cosmos-video-memory-models

## Resumen

Cosmos video memory models es un bundle de modelos empaquetados por el desarrollador manateelazycat para dar soporte al plugin de memoria de vídeo Camera y a su AI Pod independiente. No se trata de un modelo entrenado desde cero, sino de una recopilación de tres modelos upstream de terceros fijados a revisiones concretas: Cosmos-Embed1-336p de NVIDIA para embeddings, Qwen3-VL-Reranker-2B de Qwen para reordenación y Cosmos3-Edge de NVIDIA para razonamiento. El paquete incluye pesos, dependencias de configuración offline y materiales de licencia.

El propósito declarado es servir como memoria de vídeo: recuperación (retrieval) de fragmentos de vídeo mediante embeddings, reordenación de candidatos y razonamiento sobre el contenido recuperado. La información disponible es la de un preview bundle: el propio autor advierte que la validación de negocio de extremo a extremo está en curso y que la publicación del modelo no implica que la aplicación esté lista ni que el modelo esté validado.

El repositorio ocupa 55,8 GB e incluye tres pesos independientes más una dependencia BERT de solo configuración para el cargador de Embed. La licencia es un agregado de licencias por componente (NVIDIA Open Model License, Apache 2.0 y OpenMDW 1.1), no una licencia única. No hay datos publicados de benchmarks, arquitecturas detalladas ni recuentos de parámetros en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | bundle de tres modelos: Cosmos-Embed1-336p (embedding de vídeo), Qwen3-VL-Reranker-2B (reranking visión-lenguaje), Cosmos3-Edge (razonamiento) |
| Parametros totales | no disponible (el reranker declara 2B en su nombre; el resto no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors sin cuantización declarada) |
| Idiomas soportados | en, zh |
| Licencia | multiple-model-licenses: NVIDIA Open Model License (6 de enero de 2025) para Embed1, Apache 2.0 para Qwen3-VL-Reranker-2B, OpenMDW 1.1 para Cosmos3-Edge |
| Formato de pesos | safetensors (librería diffusers); manifiesto `model-files.manifest.json` con tamaños y SHA-256 por fichero |

## Arquitectura y entrenamiento

No se dispone de información sobre el entrenamiento de los componentes en la documentación proporcionada, ya que el bundle reempaqueta modelos upstream sin modificarlos. Según la model card, los pesos y el código ejecutable no se han alterado; solo se han excluido metadatos de Git y un `__init__.py` de Embed que contenía únicamente comentarios de copyright. Cada snapshot upstream conserva su README y avisos de copyright fijados a una revisión concreta.

Los tres roles declarados son: embedding de vídeo con Cosmos-Embed1-336p (revisión 0e8a28f), reordenación con Qwen3-VL-Reranker-2B (revisión 4bd860a) y razonamiento con Cosmos3-Edge (revisión 344d602). El bundle incluye además una dependencia BERT de solo configuración y una caché de alias offline con espacio de nombres por huella (fingerprint) para el cargador de Embed. Los modelos se montan como ficheros individuales de solo lectura, preservando las rutas anidadas de origen. No se documentan innovaciones técnicas propias ni detalles de dataset, tokens de entrenamiento o ajuste por RLHF/DPO.

## Capacidades

- Extracción de características de vídeo (feature extraction) mediante Cosmos-Embed1-336p, orientada a recuperación de vídeo.
- Recuperación de vídeo (video-retrieval): búsqueda de fragmentos relevantes a partir de representaciones vectoriales.
- Reordenación de candidatos con Qwen3-VL-Reranker-2B, que incorpora capacidad visión-lenguaje para puntuar resultados.
- Razonamiento sobre contenido recuperado con Cosmos3-Edge.
- Soporte multilingüe limitado a inglés y chino según los metadatos del repositorio.
- Empaquetado como model-bundle con manifiesto de integridad (SHA-256 por fichero) y materiales de licencia por componente.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras capacidades especiales en la información disponible.

## Casos de uso

- Búsqueda semántica en archivos de vídeo: indexar fragmentos con Cosmos-Embed1-336p y recuperar los más relevantes ante una consulta, aprovechando la orientación específica del modelo a video-retrieval.
- Reordenación de resultados de búsqueda de vídeo: aplicar Qwen3-VL-Reranker-2B sobre los candidatos devueltos por el embedding para mejorar la precisión del top-k en un pipeline de dos etapas.
- Memoria de vídeo para asistentes: usar el bundle como capa de memoria que recuerde contenido de vídeo previamente procesado y lo recupere en conversaciones posteriores, tal como plantea el plugin Camera.
- Análisis y razonamiento sobre clips recuperados: pasar los fragmentos seleccionados a Cosmos3-Edge para generar descripciones o responder preguntas sobre el contenido.
- Moderación y auditoría de contenido audiovisual: recuperar fragmentos similares a un patrón dado y reordenarlos para revisión humana, con trazabilidad gracias al manifiesto SHA-256.
- Despliegue offline en dispositivos o pods aislados: el bundle incluye configuración offline y caché de alias, lo que facilita su uso en entornos sin acceso a red.
- Integración en aplicaciones de edición o archivo de vídeo: indexación local de bibliotecas y recuperación por similitud sin depender de servicios externos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que la validación de negocio de extremo a extremo está en curso y que no se declara completada la validación de rendimiento nativo, calidad factual en chino, modos triple ni ejecuciones prolongadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio pesa 55,8 GB en total, pero no se desglosa el tamaño por componente ni se indica cuantización.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el tamaño agregado del bundle sugiere que no cabe completo en GPUs de consumo habituales, pero no hay datos que lo confirmen.
- Opciones de despliegue: la librería declarada es diffusers; el bundle está pensado para montarse como ficheros de solo lectura y para usarse con imágenes de runtime específicas que el plugin selecciona por separado. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Cosmos video memory models (este bundle) | embedding + reranking + razonamiento de vídeo | no disponible | no disponible | múltiple (NVIDIA Open Model License, Apache 2.0, OpenMDW 1.1) | Hugging Face, 0 descargas |
| nvidia/Cosmos-Embed1-336p | embedding de vídeo | no disponible | no disponible | NVIDIA Open Model License | upstream en Hugging Face |
| Qwen/Qwen3-VL-Reranker-2B | reranking visión-lenguaje | 2B | no disponible | Apache 2.0 | upstream en Hugging Face |
| nvidia/Cosmos3-Edge | razonamiento | no disponible | no disponible | OpenMDW 1.1 | upstream en Hugging Face |

La comparativa directa con alternativas de la misma categoría no está disponible: este bundle agrupa tres modelos con roles distintos y no se ofrecen métricas que permitan situarlo frente a otros sistemas de memoria de vídeo.

## Limitaciones y advertencias

- El autor advierte que se trata de un preview bundle: la validación de extremo a extremo está en curso y la publicación no implica que la aplicación esté lista ni que el modelo esté validado.
- No se declara completada la validación de rendimiento nativo, calidad factual en chino, modos triple ni ejecuciones prolongadas.
- Licencia agregada: cada componente tiene su propia licencia (NVIDIA Open Model License, Apache 2.0, OpenMDW 1.1); es necesario revisar los materiales en `weights/license-materials/` antes de un uso comercial.
- Idiomas limitados a inglés y chino según los metadatos; no se documenta soporte de castellano.
- No hay información sobre sesgos, riesgo de alucinación ni límites de contexto de los componentes.
- El repositorio no declara instalación ordinaria ni instrucciones de uso estándar; depende de imágenes de runtime seleccionadas por el plugin.
- El bundle no modifica los pesos upstream, por lo que hereda las limitaciones de cada modelo de origen.
- Repositorio con 0 descargas y 0 likes: sin validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/manateelazycat/cosmos-video-memory-models
- Materiales de licencia: https://huggingface.co/manateelazycat/cosmos-video-memory-models/blob/main/weights/license-materials/README.md
- Upstream embedding: https://huggingface.co/nvidia/Cosmos-Embed1-336p
- Upstream reranking: https://huggingface.co/Qwen/Qwen3-VL-Reranker-2B
- Upstream razonamiento: https://huggingface.co/nvidia/Cosmos3-Edge

# DELIQuant/komonita-models

## Resumen

Komonita-models es un repositorio de archivos de runtime (no un modelo entrenado por el autor) publicado por DELIQuant bajo licencia Apache 2.0. Contiene dos paquetes tar descargados en el dispositivo por la aplicacion Android Komonita (`com.komonita.ai`): un pack multimodal basado en Gemma 4 E2B que cubre texto, vision y audio nativo, y un pack de recuperacion para busqueda web on-device compuesto por Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B.

El interes del repositorio es practico: empaqueta modelos de terceros en formato listo para ejecucion en Android, orientado a inferencia local sin depender de la nube. El tamano del repo es de 19,9 GB, coherente con pesos multimodales y dos modelos de embeddings/reranking empaquetados. No se especifican parametros totales, longitud de contexto ni composicion de datos en la informacion disponible.

La relevancia actual reside en la tendencia hacia asistentes moviles que combinan un modelo generativo multimodal con un pipeline RAG local (embedding + reranking) para responder con informacion actualizada. Al no haber model card tecnica detallada, esta ficha se limita a lo verificable y marca explicitamente los datos no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (Gemma 4 E2B para el pack multimodal; Qwen3-Embedding y Qwen3-Reranker para el pack de busqueda) |
| Parametros totales | no disponible (Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B: 0,6 mil millones cada uno; Gemma 4 E2B: no disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | archivos `.tar` de runtime (no se especifican safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la informacion proporcionada. El repositorio es un contenedor de artefactos de despliegue, no una publicacion de entrenamiento: no hay datos sobre tokens de entrenamiento, composicion del dataset, RLHF/DPO ni innovaciones tecnicas del autor. Por los nombres de los archivos, el pack multimodal corresponde a un modelo Gemma 4 E2B con soporte de texto, vision y audio nativo, y el pack de busqueda integra dos modelos Qwen3 de 0,6B (embedding y reranking) para recuperacion web local.

## Capacidades

- Generacion de texto multimodal mediante el pack Gemma 4 E2B (texto, vision y audio nativo segun la model card).
- Recuperacion de informacion on-device: embeddings con Qwen3-Embedding-0.6B y reranking con Qwen3-Reranker-0.6B.
- Ejecucion local en Android dentro de la app Komonita, sin depender de servidores externos.
- Soporte de tool calling, agentes, thinking mode o capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente movil offline: la app Komonita descarga el pack Gemma 4 E2B y ejecuta generacion de texto y comprension de imagenes en el propio dispositivo, util en escenarios sin conectividad o con requisitos de privacidad.
- Busqueda web con RAG local: el pack Qwen3-Embedding + Qwen3-Reranker permite indexar y reordenar resultados de busqueda en el telefono antes de pasarlos al modelo generativo, reduciendo latencia y coste de servidor.
- Descripcion de imagenes en el dispositivo: el soporte de vision del pack Gemma 4 E2B habilita tareas de captioning o lectura de documentos fotografiados sin subir datos a la nube.
- Interaccion por voz: el audio nativo del pack multimodal permite transcribir o responder a entradas de voz en local, adecuado para asistentes de accesibilidad.
- Distribucion de modelos para desarrolladores Android: el repositorio sirve como fuente de artefactos versionados que una app puede descargar y verificar por hash.
- Prototipado de pipelines RAG moviles: los modelos de 0,6B de embedding y reranking son ligeros y permiten experimentar con recuperacion semantica en dispositivos de gama media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: no disponible con precision; el repo ocupa 19,9 GB en total, aunque el espacio en ejecucion depende de los pesos efectivamente cargados.
- GPU recomendadas: no disponible; el objetivo declarado es ejecucion on-device en Android, no en GPU de servidor.
- Compatibilidad con GPU de consumo: no confirmada.
- Opciones de despliegue: la app Android Komonita (`com.komonita.ai`) como consumidor previsto de los archivos `.tar`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| Komonita-models (este repo) | no disponible | no disponible | Apache 2.0 | Pack de runtime Android (Gemma 4 E2B + Qwen3 0.6B) |
| Gemma 3n (Google) | no disponible | no disponible | Gemma license | Multimodal on-device |
| Qwen3-Embedding-0.6B (Alibaba) | 0,6B | no disponible | Apache 2.0 | Embeddings |
| Qwen3-Reranker-0.6B (Alibaba) | 0,6B | no disponible | Apache 2.0 | Reranking |

Comparativa detallada de rendimiento: no disponible.

## Limitaciones y advertencias

- El repositorio no es un modelo propio: agrega artefactos de terceros (Gemma 4 E2B, Qwen3-Embedding, Qwen3-Reranker) y su licencia Apache 2.0 no sustituye necesariamente las condiciones de los modelos originales, en particular las de Gemma.
- Ausencia de model card tecnica: no hay datos de contexto, cuantizacion, idiomas ni benchmarks, lo que dificulta evaluar su idoneidad en produccion.
- Riesgo de alucinacion inherente a los modelos generativos; el pipeline de reranking mitiga pero no elimina errores de recuperacion.
- Sin informacion sobre sesgos, cobertura idiomatica ni rendimiento en dispositivos de gama baja.
- Cero descargas y cero likes en el momento de la consulta: no hay validacion de la comunidad.
- Los archivos `.tar` requieren verificacion de integridad y gestion de versiones en la app cliente.

## Enlaces

- Hugging Face: https://huggingface.co/DELIQuant/komonita-models
- Aplicacion Android Komonita: paquete `com.komonita.ai` (sin URL directa en la informacion disponible)
- Papers, blogs, repos y demos adicionales: no disponibles en la informacion proporcionada.

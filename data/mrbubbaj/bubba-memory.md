# MrBubbaJ/Bubba-Memory

## Resumen
Bubba-Memory es el repositorio de Hugging Face que aloja los dos archivos GGUF de memoria del proyecto BubbaAI: Bubba Embed 0.6B (Qwen3-Embedding-0.6B en cuantización Q8_0) y Bubba Rerank 0.6B (Qwen3-Reranker-0.6B en cuantización q8_0), cada uno de 639 MB. El proyecto BubbaAI es un asistente de IA local que se ejecuta en un único PC con Windows, y renombra los modelos originales con nombres propios sin modificar pesos, arquitectura ni tokenizador.

El repositorio corre a cargo de MrBubbaJ y forma parte de un conjunto de cuatro repositorios (Bubba-4B, Bubba-9B, Bubba-Drafters y Bubba-Memory) que suman ocho archivos GGUF con 12.707.151.680 bytes (aprox. 12,71 GB). Los modelos subyacentes son Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B de Alibaba Cloud, ambos publicados bajo licencia Apache-2.0.

Es relevante porque demuestra un patrón de despliegue local completo (modelo principal, drafter, sidecar de código y memoria de recuperación) empaquetado para hardware de consumo, pero el propio autor advierte de que no existen resultados de benchmarks de calidad y de que las mediciones de velocidad provienen de una única máquina de pruebas (RTX 3060 de 12 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos de embedding y reranking basados en Qwen3-0.6B-Base) |
| Parametros totales | 595.776.512 (metadatos del Hub; agrega ambos modelos de 0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (Bubba Embed 0.6B) y q8_0 (Bubba Rerank 0.6B) |
| Idiomas soportados | no disponibles |
| Licencia | Apache-2.0 (modelos upstream Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B); no hay campo de licencia declarado en el repo |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento
No se ha publicado información detallada sobre la arquitectura en la documentación disponible. La model card indica que los archivos GGUF son los publicados por los autores upstream y se usan tal cual, sin modificar pesos, arquitectura ni tokenizador. Los modelos corresponden a Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B, ambos derivados de Qwen/Qwen3-0.6B-Base según el aviso de licencias.

La model card no aporta datos sobre volumen de tokens de entrenamiento, composición del dataset ni fases de RLHF o DPO. Tampoco se describe ninguna innovación técnica específica del proyecto, más allá del renombrado y la configuración local (prompts, archivos de configuración y servicios locales) que gestiona el repositorio principal Bubba-Ultra-Hybrid.

## Capacidades
- Generación de embeddings para recuperación semántica (Bubba Embed 0.6B), etiquetado en el Hub con la tarea `feature-extraction`.
- Reranking de pasajes candidatos para ordenar resultados de búsqueda (Bubba Rerank 0.6B).
- Integración en una memoria local del asistente BubbaAI, junto a los modelos generativos Bubba 4B, 9B y los drafters.
- Compatible con endpoints del Hub (etiqueta `endpoints_compatible`).
- No se documentan capacidades de generación de texto, visión, tool calling ni agentes para este repositorio concreto.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Recuperación aumentada en un asistente local: Bubba Embed 0.6B convierte documentos y consultas en vectores y Bubba Rerank 0.6B reordena los fragmentos recuperados; encaja en el flujo del ecosistema BubbaAI con llama-swap en localhost.
- Búsqueda semántica sobre documentación técnica: indexar el corpus con Qwen3-Embedding-0.6B en Q8_0 (639 MB) y consultar por similitud coseno en un equipo con GPU de consumo.
- Filtrado de resultados en un pipeline RAG: usar Bubba Rerank 0.6B como segunda etapa para reducir el contexto pasado al modelo generativo Bubba 4B y ahorrar tokens de ventana.
- Memoria persistente de chat: almacenar historial y preferencias del usuario como embeddings para recuperar conversaciones previas en una sesión local sin servicios en la nube.
- Deduplicación y clustering de contenido: agrupar artículos o tickets por proximidad de embeddings en un flujo offline de análisis de datos.
- Asistente de escritorio en Windows: el conjunto de ocho GGUF está pensado para ejecutarse en un solo PC; el autor lo probó en un Intel i5-6600K con 32 GB de RAM y RTX 3060 de 12 GB.
- Evaluación interna de calidad de recuperación: aunque no hay benchmarks públicos, estos modelos permiten montar conjuntos de prueba propios sobre un corpus local.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no existe ninguna puntuación de calidad medida para los modelos Bubba y que las cifras de las tarjetas de los modelos base son valores de los autores originales, no resultados del proyecto.

Como única referencia de rendimiento, el autor publica mediciones de velocidad del modelo principal Bubba 4B en su PC de pruebas (Intel i5-6600K, 32 GB de RAM, NVIDIA RTX 3060 de 12 GB, llama.cpp b13435, Q4_K_M, caché KV q8_0, media de 3 ejecuciones, registro de máquina del 2026-12-17):

| Longitud de contexto | Velocidad de salida (tokens/s) |
|---|---|
| 4k | 74,73 |
| 32k | 57,90 |
| 128k | 32,18 |
| 256k (sin MTP) | 19,95 |
| 256k (con MTP) | 24,22 |

Estos datos corresponden a Bubba 4B, no a los modelos de memoria de este repositorio, y provienen de una única máquina.

## Requisitos de hardware
- VRAM estimada para los modelos de memoria: 639 MB por archivo en Q8_0/q8_0, es decir, alrededor de 1,3 GB si ambos residen a la vez en memoria.
- Cabe con holgura en GPUs de consumo, incluidas tarjetas de 4-8 GB; el autor probó el conjunto completo en una RTX 3060 de 12 GB.
- RAM del sistema: 32 GB en la máquina de referencia del proyecto, aunque el requisito real para solo estos dos modelos es mucho menor.
- Opciones de despliegue: llama.cpp y llama-swap (puerto 8080), más la interfaz web del proyecto en `http://127.0.0.1:8089`; los archivos son GGUF estándar.
- Latencia y throughput de los modelos de memoria: no disponibles. Las cifras publicadas pertenecen al modelo generativo Bubba 4B.
- Plataforma probada: Windows únicamente. Los scripts para Linux y macOS existen pero no fueron probados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Observaciones |
|---|---|---|---|---|
| Bubba Embed 0.6B (este repo) | 0,6B | no disponible | Apache-2.0 | GGUF Q8_0, 639 MB; reetiquetado de Qwen3-Embedding-0.6B |
| Qwen3-Embedding-0.6B | 0,6B | no disponible en la informacion | Apache-2.0 | Modelo upstream, sin modificar |
| Bubba Rerank 0.6B (este repo) | 0,6B | no disponible | Apache-2.0 | GGUF q8_0, 639 MB; reetiquetado de Qwen3-Reranker-0.6B |
| Qwen3-Reranker-0.6B | 0,6B | no disponible en la informacion | Apache-2.0 | Modelo upstream, sin modificar |

Los archivos de este repositorio son idénticos a los modelos upstream de Qwen; la única diferencia documentada es el nombre de visualización y la integración en el proyecto BubbaAI. No se dispone de datos comparativos de rendimiento.

## Limitaciones y advertencias
- Ausencia total de benchmarks de calidad: el autor declara que no existe ninguna puntuación y que no hay comparación directa contra Qwen3.5-4B.
- Licencias sin confirmar: los repositorios de Qwen3-Embedding-0.6B y Qwen3-Reranker-0.6B no tienen archivo LICENSE y el texto almacenado es la licencia Apache-2.0 del modelo base Qwen3-0.6B-Base; el responsable debe confirmar con los autores de Qwen si aplica alguna atribución adicional.
- El repositorio de Hugging Face no declara campo de licencia, idiomas ni pipeline; cualquier uso en producción debe apoyarse en `MODEL-LICENCES.md` y `NOTICE` del proyecto principal.
- Plataforma: solo se ha probado en Windows; Linux y macOS no están verificados.
- Contexto y límites de idioma: no documentados en la información disponible, por lo que no pueden dimensionarse para producción.
- Rendimiento medido en una sola máquina; las cifras de tokens/s no son extrapolables.
- Es un modelo de recuperación y reordenación: no genera texto por sí mismo, por lo que su utilidad depende de los modelos generativos del proyecto.
- Riesgo de alucinación y sesgos: no cuantificados ni documentados por el autor.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/MrBubbaJ/Bubba-Memory
- Proyecto BubbaAI (GitHub): https://github.com/RNGBubba/Bubba-Ultra-Hybrid
- Modelo upstream Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo upstream Qwen3-Reranker-0.6B: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Modelo base Qwen3-0.6B-Base: https://huggingface.co/Qwen/Qwen3-0.6B-Base
- Repositorios del conjunto Bubba: MrBubbaJ/Bubba-4B, MrBubbaJ/Bubba-9B y MrBubbaJ/Bubba-Drafters (rutas relativas al usuario MrBubbaJ en Hugging Face)

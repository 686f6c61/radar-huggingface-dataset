# goodmai/Qwen3-Embedding-0.6B

## Resumen

`goodmai/Qwen3-Embedding-0.6B` es una conversion a formato MLX del modelo de embeddings `Qwen/Qwen3-Embedding-0.6B`, publicada por el usuario goodmai para su ejecucion en Apple Silicon mediante la herramienta Basalt (Swift 6.4 / MLX, sin Python). Se trata de un modelo de extraccion de caracteristicas (feature-extraction) de unos 595,8 millones de parametros, pensado para generar representaciones vectoriales de texto que se usan en busqueda semantica, recuperacion de informacion (RAG) y sistemas de recomendacion.

El repositorio no es un entrenamiento nuevo, sino una redistribucion empaquetada para el stack de Basalt, que expone una API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP. Su relevancia practica es acotada: permite desplegar un modelo de embeddings de tamano medio en macOS con chip de Apple de forma local, sin dependencias de Python, integrándolo en un servidor unificado junto a modelos generativos.

La model card es muy escasa y no documenta detalles de arquitectura, datos de entrenamiento, benchmarks ni licencia; toda la informacion disponible proviene de los metadatos del Hub y de la propia model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles de capas no disponibles) |
| Parametros totales | 595.776.512 (segun metadatos del Hub) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el repo pesa 1,2 GB) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (formato MLX) |
| Libreria | mlx |
| Pipeline | feature-extraction |
| Tamano del repositorio | 1,2 GB |
| Descargas / likes | 44 / 0 |

## Arquitectura y entrenamiento

La informacion disponible no describe la arquitectura interna mas alla del tag `qwen3` y del pipeline `feature-extraction`. El modelo se distribuye como pesos MLX en safetensors, lo que implica que ha sido convertido desde el checkpoint original de Qwen para ejecutarse con el framework MLX de Apple.

No se documentan datos de entrenamiento, numero de tokens, composicion del dataset ni procesos de alineacion (RLHF, DPO). Tampoco se describen innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. La unica innovacion asociada al repositorio es el empaquetado para Basalt, un servidor local en Swift que sirve el modelo con interfaces compatibles con OpenAI, Anthropic y MCP.

## Capacidades

- Generacion de embeddings de texto (feature-extraction) para tareas de similitud y recuperacion.
- Uso como modelo de embeddings en pipelines de RAG y busqueda semantica.
- Servicio local mediante Basalt con API compatible con OpenAI (`/v1/*`), Anthropic (`/v1/messages`) y MCP (`basalt serve --mcp`).
- Ejecucion nativa en Apple Silicon con MLX, sin Python.
- Capacidad de tool calling / function calling: no disponible (el modelo es de embeddings, no generativo).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible (no se documentan idiomas).
- Capacidades especiales (vision, audio, modo thinking): no disponible.

## Casos de uso

- Busqueda semantica local en macOS: el modelo genera embeddings de documentos y consultas para un indice vectorial ejecutado en el propio equipo, aprovechando MLX y la ausencia de dependencias de Python.
- RAG en aplicaciones de escritorio: integrar el modelo como `--embedding-model` en Basalt permite vectorizar fragmentos de documentos y recuperar contexto para un LLM generativo servido por el mismo proceso.
- Clasificacion y agrupamiento de textos: los embeddings sirven para clustering de tickets, correos o noticias en flujos locales sin enviar datos a la nube.
- Deduplicacion de contenido: calcular similitud coseno entre embeddings para detectar documentos duplicados o casi duplicados en un corpus interno.
- Prototipado de sistemas de recomendacion: representar items y usuarios como vectores para recuperar candidatos por similitud en un entorno de desarrollo en Apple Silicon.
- Servidor unificado de desarrollo: exponer el modelo via `/v1/*` o MCP para que agentes y herramientas locales consuman embeddings junto a modelos generativos en una sola instancia de Basalt.
- Evaluacion de recuperacion en investigacion: generar embeddings de forma reproducible en un portatil Apple para experimentos de IR sin infraestructura GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: los pesos ocupan aproximadamente 1,2 GB en el repositorio; en inferencia en FP16 se estiman en torno a 1,2-1,5 GB de memoria unificada, mas overhead de activaciones y del servidor.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con MLX; no se documenta soporte para GPU NVIDIA.
- Cabe en consumer GPU: si, en cualquier Mac con Apple Silicon con al menos 4-8 GB de memoria unificada disponible.
- Opciones de despliegue: Basalt (`basalt serve --model goodmai/Qwen3-Embedding-0.6B --rest`), con API OpenAI, Anthropic y MCP; no se documentan opciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| `goodmai/Qwen3-Embedding-0.6B` | 595,8 M | No disponible | No disponible | Hugging Face (MLX, Basalt) |
| `Qwen/Qwen3-Embedding-0.6B` (upstream) | 595,8 M | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Otros modelos de embeddings de ~0,6 B | No disponible | No disponible | No disponible | No disponible |

La unica comparacion documentada en la model card es con el modelo original `Qwen/Qwen3-Embedding-0.6B`, del que este repositorio es una conversion a MLX para Basalt. No se dispone de datos de rendimiento para comparar.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni riesgos de alucinacion; al ser un modelo de embeddings, el riesgo principal es la calidad de la recuperacion y no la generacion de texto.
- No se especifican idiomas soportados ni longitud de contexto, lo que impide garantizar su comportamiento en textos largos o en castellano.
- La licencia no esta disponible en la informacion proporcionada; la propia model card advierte de que cada repositorio de modelo lleva su propia licencia de pesos, por lo que debe verificarse antes de un uso comercial.
- El repositorio tiene solo 44 descargas y 0 likes, y esta orientado exclusivamente a Apple Silicon con MLX; no es portable a entornos Linux/GPU sin conversion adicional.
- El despliegue depende de Basalt (Swift 6.4, macOS 27+, Apple Silicon), una herramienta de terceros con versiones en evolucion (v0.11.0 a v0.23.0 en la documentacion), lo que introduce riesgo de cambios de API.
- No hay benchmarks publicados que permitan validar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/goodmai/Qwen3-Embedding-0.6B
- Modelo upstream: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Basalt (GitHub, release v0.23.0): https://github.com/goodmai/basalt/releases/tag/v0.23.0
- Basalt (GitHub, release v0.11.0): https://github.com/goodmai/basalt/releases/tag/v0.11.0
- Web de Basalt: https://bas-alt.vercel.app
- Agent Index (llms.txt): https://bas-alt.vercel.app/llms.txt
- Lanzador 1-click: https://goodmai-run-with-basalt.static.hf.space/
- Indice en ModelScope: https://www.modelscope.ai/models/goodmai/Basalt

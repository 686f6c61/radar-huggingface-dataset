# flyingfishinwater/embeddingmodels

## Resumen

`flyingfishinwater/embeddingmodels` no es un modelo entrenado, sino un repositorio espejo (mirror) que agrupa copias sin modificar de varios modelos de embeddings de texto abiertos, con el objetivo de que una aplicacion pueda descargarlos todos desde un unico punto. El autor, flyingfishinwater, mantiene cada carpeta con la model card original de su repositorio de origen y respeta la licencia de cada modelo subyacente. El repositorio se creo el 11 de diciembre de 2026 y ocupa 2,9 GB.

Los modelos incluidos cubren dos familias de pesos: GGUF (para llama.cpp y derivados) y MLX (para Apple Silicon). En concreto, contiene EmbeddingGemma 300M en GGUF y MLX, Qwen3-Embedding 0.6B en GGUF y MLX, y BGE-M3 en GGUF. El dato de parametros reportado por safetensors (566.703.104) corresponde al modelo Qwen3-Embedding 0.6B, que es el mayor de la coleccion en terminos de parametros.

La relevancia de este repositorio es practica: simplifica la distribucion de modelos de embeddings para aplicaciones de recuperacion aumentada (RAG), busqueda semantica o clasificacion, evitando que el desarrollador tenga que rastrear multiples repositorios upstream con formatos y licencias distintas. No aporta innovacion tecnica propia ni pesos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (repositorio espejo; cada modelo subyacente tiene su propia arquitectura) |
| Parametros totales | 566.703.104 (dato de safetensors, corresponde a Qwen3-Embedding 0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (cuantizaciones de los repos upstream) y MLX (bf16 en EmbeddingGemma, 8-bit en Qwen3-Embedding) |
| Idiomas soportados | no disponible |
| Licencia | mixta: Gemma Terms of Use (EmbeddingGemma), Apache 2.0 (Qwen3-Embedding), MIT (BGE-M3) |
| Formato de pesos | safetensors, GGUF, MLX |

## Arquitectura y entrenamiento

Este repositorio no entrena ningun modelo. Es una coleccion de copias no modificadas de modelos de embeddings abiertos, cada uno con su propia arquitectura y proceso de entrenamiento descritos en su model card upstream. El autor conserva el `README.md` original de cada carpeta, de modo que la informacion tecnica detallada debe consultarse en los repositorios de origen enlazados en la tabla del README.

Las carpetas incluidas son: `embeddinggemma-300m-gguf` y `embeddinggemma-300m-mlx` (derivadas de google/embeddinggemma-300m), `qwen3-embedding-0.6b-gguf` y `qwen3-embedding-0.6b-mlx` (derivadas de Qwen/Qwen3-Embedding-0.6B) y `bge-m3-gguf` (derivada de BAAI/bge-m3). No se documenta en la informacion disponible ningun proceso de entrenamiento, dataset o tecnica de alineacion propio del repositorio espejo.

## Capacidades

- Generacion de embeddings de texto (feature-extraction) para similitud semantica y recuperacion.
- Formatos GGUF compatibles con llama.cpp y ecosistemas derivados (Ollama, servidores compatibles).
- Formatos MLX optimizados para Apple Silicon (bf16 y 8-bit segun el modelo).
- Cobertura de tres familias de embeddings con caracteristicas propias: EmbeddingGemma (300M), Qwen3-Embedding (0.6B) y BGE-M3.
- BGE-M3 soporta embeddings multilingues y multimodales de recuperacion (densa, dispersa y multi-vector) segun su model card upstream.
- No incluye generacion de texto, tool calling, agentes ni vision por si mismo; son modelos de embeddings.

## Casos de uso

- Busqueda semantica en aplicaciones RAG: usar Qwen3-Embedding 0.6B o EmbeddingGemma para indexar documentos y recuperar fragmentos relevantes antes de pasarlos a un LLM generador.
- Despliegue en Apple Silicon: las variantes MLX permiten ejecutar los embeddings en local en Macs con GPU unificada, util para prototipos y aplicaciones de escritorio.
- Inferencia en CPU o entornos ligeros: las variantes GGUF de EmbeddingGemma 300M y BGE-M3 permiten generar embeddings sin GPU dedicada mediante llama.cpp.
- Recuperacion multilingue: BGE-M3 cubre escenarios de busqueda en varios idiomas y recuperacion hibrida (densa y dispersa).
- Clasificacion y clustering de textos: usar los embeddings como representacion vectorial para agrupar tickets, correos o resenas.
- Deduplicacion y similitud documental: comparar embeddings para detectar contenido duplicado o casi duplicado en corpus grandes.
- Distribucion unificada en pipelines internos: centralizar la descarga de varios modelos de embeddings desde un solo repositorio para simplificar el aprovisionamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio es un espejo y no incluye evaluaciones propias; los datos de rendimiento, si existen, estarian en las model cards upstream de cada modelo.

## Requisitos de hardware

- EmbeddingGemma 300M: cabe en GPU consumer y en CPU; en MLX bf16 ocupa aproximadamente 0,6 GB de pesos, y las variantes GGUF cuantizadas reducen aun mas el uso de memoria.
- Qwen3-Embedding 0.6B: 566,7 M de parametros; en bf16 requiere del orden de 1,1 GB de pesos, y la variante MLX 8-bit alrededor de 0,6 GB. Cabe en GPUs consumer (RTX 3060 en adelante) y en Apple Silicon.
- BGE-M3 (GGUF): tamano no disponible en la informacion proporcionada; las cuantizaciones GGUF permiten ejecucion en CPU.
- Opciones de despliegue: llama.cpp y derivados (Ollama, servidores compatibles) para GGUF; MLX para Apple Silicon; los repos upstream pueden ofrecer tambien integracion con vLLM o TGI, pero no se detalla aqui.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| EmbeddingGemma 300M | 300M | no disponible | Gemma Terms of Use | GGUF y MLX en este repo; upstream en google/embeddinggemma-300m |
| Qwen3-Embedding 0.6B | 566,7M | no disponible | Apache 2.0 | GGUF y MLX en este repo; upstream en Qwen/Qwen3-Embedding-0.6B |
| BGE-M3 | no disponible | no disponible | MIT | GGUF en este repo; upstream en BAAI/bge-m3 |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Es un repositorio espejo: no hay garantia de mantenimiento, actualizacion ni soporte por parte del autor.
- Licencia mixta: cada modelo subyacente conserva su propia licencia; EmbeddingGemma esta sujeto a los Gemma Terms of Use, con restricciones de uso comercial que deben revisarse antes de produccion.
- Los idiomas soportados no estan documentados en la informacion disponible para el conjunto; deben consultarse por modelo upstream.
- Al ser copias sin modificar, cualquier sesgo o riesgo de alucinacion depende del modelo subyacente y no esta evaluado aqui.
- Sin descargas ni likes registrados: no hay evidencia de uso en produccion ni validacion comunitaria.
- No se debe tratar como un modelo unico: las capacidades y requisitos varian segun la carpeta seleccionada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/flyingfishinwater/embeddingmodels
- Upstream EmbeddingGemma GGUF: https://huggingface.co/ggml-org/embeddinggemma-300M-GGUF
- Upstream EmbeddingGemma MLX: https://huggingface.co/mlx-community/embeddinggemma-300m-bf16
- Modelo base EmbeddingGemma: https://huggingface.co/google/embeddinggemma-300m
- Upstream Qwen3-Embedding GGUF: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B-GGUF
- Upstream Qwen3-Embedding MLX: https://huggingface.co/mlx-community/Qwen3-Embedding-0.6B-8bit
- Modelo base Qwen3-Embedding: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Upstream BGE-M3 GGUF: https://huggingface.co/gpustack/bge-m3-GGUF
- Modelo base BGE-M3: https://huggingface.co/BAAI/bge-m3
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0

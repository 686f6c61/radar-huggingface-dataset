# ggufvault/embeddinggemma-2-GGUF

## Resumen

embeddinggemma-2-GGUF es la version cuantizada en formato GGUF del modelo de embeddings google/embeddinggemma-2, distribuida por el usuario ggufvault. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) especializado en generar representaciones vectoriales para tareas de recuperacion y RAG, con soporte multimodal que incluye vision, audio y video, y cobertura multilingue. La cuantizacion permite ejecutarlo en local mediante llama.cpp, Ollama, LM Studio, Jan u Open WebUI sin necesidad de GPU de gran capacidad.

El repositorio ofrece cinco variantes de precision: F16, Q8_0, Q6_K, Q5_K_M y Q4_K_M, con tamanos que van de 0,43 GB a 0,25 GB. La arquitectura declarada es EmbeddingGemma2Model (embedding_gemma2) y la licencia Apache 2.0, lo que facilita su uso comercial. Con 2.288 descargas y actualizacion reciente, es una opcion practica para desplegar pipelines de RAG y busqueda semantica en entornos locales o de borde.

La relevancia actual reside en la combinacion de embeddings multimodales (texto, imagen, audio y video) en un modelo de menos de 1 GB y bajo licencia permisiva, lo que reduce la barrera para construir sistemas de recuperacion multimodal sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EmbeddingGemma2Model (embedding_gemma2), transformer |
| Parametros totales | 744M (segun model card); 271.002.648 segun metadatos del Hub (dato no coincidente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | F16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | Multilingue (lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien transformers segun la libreria declarada) |

## Arquitectura y entrenamiento

El modelo base es google/embeddinggemma-2, de arquitectura EmbeddingGemma2Model, un transformer orientado a la generacion de embeddings en lugar de a la generacion autoregresiva de texto. La cuantizacion GGUF se ha realizado con llama.cpp mediante metodos de precision directa (F16, Q8_0, Q6_K) y cuantizacion K-quant (Q5_K_M, Q4_K_M), optimizada para similitud coseno en RAG. El repositorio incluye la plantilla de chat Gemma copiada del modelo original, con tokens de parada ``, y admite marcadores multimodales ``, `` y `` en la plantilla Jinja2.

No se han publicado en la informacion disponible detalles sobre el numero de tokens de entrenamiento, composicion del dataset, tecnicas de RLHF/DPO ni innovaciones tecnicas especificas del modelo base. La model card de la version GGUF no describe el proceso de entrenamiento de google/embeddinggemma-2.

## Capacidades

- Generacion de embeddings de texto para busqueda semantica, similitud y recuperacion.
- Embeddings multimodales: soporte declarado de vision, audio y video mediante marcadores en la plantilla de chat.
- Procesamiento multilingue (idiomas concretos no especificados en la informacion disponible).
- Compatibilidad con sentence-transformers y con el pipeline feature-extraction de transformers.
- Pensado para RAG: las cuantizaciones estan ajustadas para preservar la similitud coseno.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo de pensamiento, porque el modelo es de extraccion de caracteristicas y no de generacion de texto.

## Casos de uso

- RAG for local: indexar documentos y generar embeddings con Q4_K_M o Q5_K_M en llama.cpp u Ollama, manteniendo todo el pipeline en local sin llamadas a APIs externas.
- Busqueda semantica multilingue: usar el modelo para recuperar pasajes en varios idiomas, aprovechando su soporte multilingue declarado.
- Recuperacion multimodal en aplicaciones de archivo: generar embeddings de imagenes, audio y video junto con texto para buscar contenido dentro de una biblioteca mixta.
- Sistemas de recomendacion basados en similitud: calcular vectores de articulos o contenidos y usar la similitud coseno para sugerencias en tiempo real.
- Deduplicacion y clustering de documentos: agrupar noticias, tickets o registros por similitud semantica en pipelines batch.
- Despliegue en dispositivo: ejecutar el modelo cuantizado en portatiles o equipos de borde con menos de 1 GB de RAM/VRAM para asistentes locales o herramientas de escritorio.
- Integracion con Open WebUI o LM Studio: aportar la capa de embeddings a interfaces de chat local que ya gestionan documentos mediante RAG.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM minima segun archivo: F16 ~1,0 GB; Q8_0 ~0,9 GB; Q6_K ~0,9 GB; Q5_K_M ~0,9 GB; Q4_K_M ~0,8 GB.
- Tamano de archivo: F16 0,43 GB; Q8_0 0,31 GB; Q6_K 0,28 GB; Q5_K_M 0,26 GB; Q4_K_M 0,25 GB.
- Cabe en cualquier GPU consumer actual (por ejemplo, RTX 3060, RTX 4090) y en CPU con suficiente RAM; el modelo es lo bastante pequeno para ejecutarse en portatiles.
- Opciones de despliegue: llama.cpp (llama-server con `--embeddings --pooling mean`), Ollama, LM Studio, Jan y Open WebUI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni de modelos comparables de la misma categoria.

## Limitaciones y advertencias

- El modelo esta disenado para extraccion de caracteristicas; no debe usarse para generacion de texto conversacional.
- Los datos de parametros no coinciden entre la model card (744M) y los metadatos del Hub (271.002.648); conviene verificar la configuracion real antes de planificar recursos.
- La longitud de contexto no esta documentada, lo que limita el dimensionamiento de chunks en RAG.
- Los idiomas concretos soportados no se detallan; el tag "multilingual" es generico.
- No se han publicado benchmarks, por lo que el impacto de la cuantizacion en la calidad de los embeddings (especialmente Q4_K_M) no esta cuantificado.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/embeddinggemma-2.
- La plantilla de chat es la de Gemma y usa tokens especiales multimodales; una integracion incorrecta puede degradar la calidad de los embeddings.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF
- Modelo base: https://huggingface.co/google/embeddinggemma-2
- Perfil del autor: https://huggingface.co/ggufvault
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo recomendado Q4_K_M: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/resolve/main/embeddinggemma-2-Q4_K_M.gguf
- Archivo F16: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/blob/main/embeddinggemma-2-F16.gguf
- Archivo Q8_0: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/blob/main/embeddinggemma-2-Q8_0.gguf
- Archivo Q6_K: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/blob/main/embeddinggemma-2-Q6_K.gguf
- Archivo Q5_K_M: https://huggingface.co/ggufvault/embeddinggemma-2-GGUF/blob/main/embeddinggemma-2-Q5_K_M.gguf

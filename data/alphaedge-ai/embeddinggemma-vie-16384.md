# alphaedge-ai/embeddinggemma-vie-16384

## Resumen

embeddinggemma-vie-16384 es un modelo de embeddings de frases derivado de google/embeddinggemma-300m, especializado en vietnamita mediante una reduccion de vocabulario de 262.144 a 16.384 tokens (un 93,75% menos). Lo publica el usuario alphaedge-ai en Hugging Face y reduce el tamano del modelo de 307.581.696 a 118.838.016 parametros (un 61,36% menos), lo que facilita su despliegue en entornos con recursos limitados.

El modelo mantiene la arquitectura gemma3_text del original y se distribuye en formato safetensors bajo la libreria sentence-transformers, con pipeline sentence-similarity. Su relevancia actual radica en que demuestra como la tecnica de trimming permite adaptar un modelo de embeddings multilingue a un idioma concreto reduciendo drasticamente el coste de almacenamiento e inferencia, sin necesidad de reentrenar desde cero.

El contexto de uso es la generacion de representaciones vectoriales para busqueda semantica, recuperacion de informacion y clustering de textos en vietnamita. El repositorio ocupa 0,5 GB y el modelo esta etiquetado como compatible con text-embeddings-inference y endpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | gemma3_text (transformer) |
| Parametros totales | 118.838.016 (metadatos Hub: 114.119.424) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | vietnamita (vi) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/embeddinggemma-300m, un modelo de embeddings basado en la arquitectura gemma3_text, y aplica la tecnica de trimming descrita en el blog de Hugging Face "Introduction to Trimming". Esta tecnica reduce el vocabulario del tokenizador de 262.144 a 16.384 tokens, conservando los tokens mas relevantes para el vietnamita y eliminando el resto. Como consecuencia, las matrices de embedding de entrada y de salida se reducen, lo que explica la caida de 307,5 millones a 118,8 millones de parametros.

El proceso de minado de vocabulario utilizo 200.000 textos del dataset lbourdois/fineweb-2-trimming. No se dispone de informacion sobre el numero total de tokens de entrenamiento, la composicion del dataset de preentrenamiento del modelo base ni si se aplicaron tecnicas de RLHF o DPO. El modelo base esta etiquetado como relacion cuantizada (base_model_relation: quantized) respecto a google/embeddinggemma-300m.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion en vietnamita.
- Codificacion diferenciada de consultas y documentos mediante encode_query y encode_document.
- Calculo de similitudes y ranking entre consultas y documentos.
- Integracion con la libreria sentence-transformers.
- Compatibilidad con text-embeddings-inference y despliegue como endpoint.
- Capacidades multilingues: limitadas al vietnamita segun la etiqueta de idioma del modelo.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes.

## Casos de uso

- Busqueda semantica en vietnamita: el modelo genera embeddings de consultas y documentos para recuperar pasajes relevantes en un indice vectorial, aprovechando la reduccion de vocabulario para abaratar el almacenamiento de vectores.
- Sistemas de preguntas y respuestas sobre documentacion: se indexan fragmentos de texto en vietnamita y se recuperan los mas similares a la pregunta del usuario antes de pasarlos a un modelo generativo.
- Clustering y deduplicacion de textos: los embeddings permiten agrupar noticias, resenas o tickets de soporte en vietnamita por similitud semantica.
- Recomendacion de contenido: se calculan similitudes entre articulos o productos descritos en vietnamita para sugerir elementos relacionados.
- Moderacion y clasificacion de contenido: los vectores se usan como entrada para clasificadores que detectan categorias o temas en textos vietnamitas.
- Despliegue en entornos con recursos limitados: al ocupar 0,5 GB y tener 118,8 millones de parametros, el modelo puede servirse en contenedores pequenos o instancias CPU mediante text-embeddings-inference.
- Filtrado de candidatos en pipelines RAG: se usa como primera etapa de recuperacion rapida antes de un reranker mas costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 118,8 millones de parametros en safetensors, la inferencia en precision completa requiere del orden de 0,5 GB de memoria, y menos con cuantizacion.
- GPU recomendadas: no disponible; por tamano, el modelo cabe en GPU consumer como RTX 3060, RTX 4070 o RTX 4090.
- Cabe en GPU consumer: si, dado su tamano de 0,5 GB en disco y 118,8 millones de parametros.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference y endpoints compatibles; no se documentan otras opciones como llama.cpp, Ollama, vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alphaedge-ai/embeddinggemma-vie-16384 | 118.838.016 | no disponible | vietnamita | gemma | Hugging Face |
| google/embeddinggemma-300m | 307.581.696 | no disponible | multilingue | gemma | Hugging Face |
| Otros modelos de embeddings para vietnamita | no disponible | no disponible | no disponible | no disponible | no disponible |

El modelo comparado directamente es google/embeddinggemma-300m, del que deriva: este tiene 307,5 millones de parametros y vocabulario de 262.144 tokens, frente a los 118,8 millones y 16.384 tokens del modelo recortado, una reduccion del 61,36% en parametros y del 93,75% en vocabulario. No se dispone de datos de rendimiento comparativo entre ambos.

## Limitaciones y advertencias

- El modelo esta especializado en vietnamita; su rendimiento en otros idiomas no esta documentado y probablemente sea degradado tras el recorte de vocabulario.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de la perdida de calidad frente al modelo base.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero la calidad de recuperacion puede verse afectada por el recorte de vocabulario.
- La licencia gemma (Gemma Terms of Use) impone restricciones de uso comercial que deben revisarse antes de desplegar en produccion.
- El modelo no esta afiliado ni respaldado por Google, segun indica la model card.
- No se documenta la longitud de contexto soportada, lo que limita la planificacion de tamanos de fragmento.
- El repositorio tiene muy pocas descargas (31) y ningun like, por lo que la validacion comunitaria es escasa.
- No se documentan tipos de cuantizacion ni formatos alternativos a safetensors.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/alphaedge-ai/embeddinggemma-vie-16384
- Modelo base: https://huggingface.co/google/embeddinggemma-300m
- Dataset de minado: https://huggingface.co/datasets/lbourdois/fineweb-2-trimming
- Blog sobre trimming: https://huggingface.co/blog/lbourdois/introduction-to-trimming
- Paper EmbeddingGemma: https://arxiv.org/abs/2509.20354
- Terminos de uso de Gemma: https://ai.google.dev/gemma/terms

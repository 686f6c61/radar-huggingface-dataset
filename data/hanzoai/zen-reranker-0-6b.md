# hanzoai/zen-reranker-0.6B

## Resumen

Zen Reranker 0.6B es un modelo cross-encoder de reranking para puntuación de relevancia en pipelines de recuperación y RAG. Lo publica Zen LM (zenlm.io), proyecto co-desarrollado por Hanzo AI, Inc. (San Francisco) y Zoo Labs Foundation, y esta ficha corresponde a la edición de distribución de Hanzo AI derivada por fine-tuning del maestro canonico `zenlm/zen-reranker-0.6B`, orientada a Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`.

El modelo cuenta con 595.776.512 parametros de pesos y un repositorio de 1,2 GB en formato safetensors, con arquitectura basada en Qwen3 segun los metadatos del Hub. Su funcion es recibir un par consulta-documento y emitir una puntuacion de relevancia que permita reordenar los candidatos devueltos por un recuperador inicial (BM25, embeddings, etc.), una etapa clave para mejorar la precision de sistemas de busqueda y generacion aumentada por recuperacion.

Su relevancia practica radica en que se distribuye con licencia Apache-2.0, esta etiquetado para `text-embeddings-inference` y con soporte de `endpoints_compatible`, y se ofrece en un tamano de 0,6B parametros que permite desplegarlo en GPU de consumo. La informacion disponible no incluye detalles de entrenamiento, datos de benchmarks ni longitudes de contexto declaradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3 (cross-encoder para clasificacion de texto), segun tags del Hub |
| Parametros totales | 595.776.512 |
| Parametros activos | No disponible (no es MoE segun los metadatos disponibles) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo publica safetensors; no se listan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de reranking: procesa conjuntamente la consulta y el documento candidato y produce una puntuacion de relevancia mediante la cabeza de clasificacion (`pipeline_tag: text-classification`). Los metadatos del Hub lo etiquetan como `qwen3` y `transformers`, con 595.776.512 parametros, lo que lo situa en la categoria de modelos de 0,6B parametros. La relacion con el maestro es de fine-tuning (`base_model: zenlm/zen-reranker-0.6B`, `base_model_relation: finetune`), y esta edicion se describe como distribucion empresarial y agentica para Hanzo Cloud.

No se han publicado en la informacion disponible datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni innovaciones tecnicas especificas del entrenamiento. Tampoco se detalla la longitud de contexto maxima ni si se aplican tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Reranking de pares consulta-documento: puntuacion de relevancia para reordenar resultados de recuperacion.
- Integracion en pipelines RAG: refinamiento de candidatos devueltos por un retriever inicial.
- Clasificacion de texto: el pipeline declarado es `text-classification`.
- Soporte multilingue limitado a ingles y chino.
- Compatibilidad con `text-embeddings-inference` y con endpoints compatibles (`endpoints_compatible`).
- Generacion de texto: el tag `text-generation` aparece en los metadatos del Hub, aunque la funcion principal documentada es el reranking.
- Soporte de tool calling, function calling y agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision, audio o modo de razonamiento (etiquetas think): no disponible.

## Casos de uso

- Reranking en pipelines RAG: tras recuperar los N documentos mas relevantes con un retriever vectorial o BM25, el modelo puntua cada par consulta-documento y reordena para enviar solo los mejores al LLM generador, reduciendo ruido en el contexto.
- Busqueda empresarial interna: integrado como etapa de segunda fase en un buscador de documentacion corporativa, mejora la precision en queries ambiguas donde la similitud vectorial devuelve falsos positivos.
- Atencion al cliente con base de conocimiento: selecciona los articulos mas relevantes para cada consulta de usuario antes de construir la respuesta, lo que ayuda a evitar alucinaciones por contexto irrelevante.
- Filtrado de resultados en motores de busqueda de sitios: reordena los resultados recuperados para mostrar primero los mas pertinentes, con latencia baja al ser un modelo de 0,6B.
- Sistemas de recomendacion de documentos: puntuacion de relevancia para ordenar articulos, papers o registros internos frente a un perfil o consulta dada.
- Evaluacion de calidad de recuperacion: uso offline para puntuar pares consulta-documento en conjuntos de validacion y medir la calidad de un retriever antes de desplegarlo.
- Despliegue via text-embeddings-inference: al estar etiquetado para TEI y endpoints compatibles, puede servir como servicio HTTP en infraestructura de inferencia existente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16): aproximadamente 1,2-1,5 GB solo para pesos, mas memoria de activaciones y KV cache segun la longitud de secuencia, no especificada.
- Cabe en GPU de consumo: si, en tarjetas con 4-8 GB de VRAM como RTX 3060, RTX 4060 o superiores; el tamano de 0,6B parametros lo hace apto para equipos de escritorio.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para despliegue dedicado; A100, H100 o RTX 4090 son sobredimensionadas para inferencia pero validas para alto throughput en produccion.
- Opciones de despliegue: `transformers` (biblioteca declarada) y `text-embeddings-inference` (tag del Hub). No se confirma soporte nativo de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| hanzoai/zen-reranker-0.6B | 595.776.512 | No disponible | Apache-2.0 | No disponible | Hugging Face |
| zenlm/zen-reranker-0.6B (maestro) | No disponible | No disponible | Apache-2.0 | No disponible | Hugging Face |
| Otras alternativas de la categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

La informacion proporcionada no incluye otros modelos comparables con datos verificables, por lo que no se ofrece una comparativa numerica.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan; un modelo entrenado principalmente en ingles y chino puede presentar sesgos derivados de sus datos, no disponibles.
- Riesgo de alucinacion: al ser un clasificador/reranker, no genera texto libre en su uso esperado, pero las puntuaciones pueden ser poco fiables en dominios fuera de su distribucion de entrenamiento.
- Limitaciones de contexto e idioma: solo se declaran ingles y chino; no se conoce la longitud de contexto maxima, lo que impide estimar el maximo tamano de documento procesable.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion y notificaciones de cambio; revisar `LICENSE` y `NOTICE` del repositorio.
- Caveat de despliegue: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que su validacion en produccion por terceros es limitada.
- El tag `text-generation` coexiste con `text-classification` en los metadatos del Hub; conviene verificar en la configuracion del modelo que la cabeza de clasificacion es la esperada para reranking.
- No se proporcionan datos de entrenamiento ni de evaluacion, lo que dificulta estimar su rendimiento frente a alternativas establecidas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen-reranker-0.6B
- Modelo maestro: https://huggingface.co/zenlm/zen-reranker-0.6B
- Archivos del repositorio: https://huggingface.co/zenlm/zen-reranker-0.6B/tree/main
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- CEO (Antje Worring): https://www.linkedin.com/in/antje-worring/
- Founding CTO (Zach Kelling): https://www.linkedin.com/in/zeekay/

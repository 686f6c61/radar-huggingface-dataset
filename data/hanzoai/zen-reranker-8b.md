# hanzoai/zen-reranker-8B

## Resumen

Zen Reranker 8B es un modelo de reranking tipo cross-encoder publicado bajo el paraguas de Zen LM y co-desarrollado por Hanzo AI, Inc. y Zoo Labs Foundation. Su funcion principal es puntuar pares consulta-documento para reordenar resultados de recuperacion en pipelines RAG y motores de busqueda, donde un recuperador inicial (BM25 o embeddings densos) devuelve un conjunto amplio de candidatos y el reranker aplica una puntuacion de relevancia mas precisa.

La variante `hanzoai/zen-reranker-8B` es una edicion empresarial derivada por finetuning del modelo canonico `zenlm/zen-reranker-8B`, orientada a su despliegue en Hanzo Cloud, `api.hanzo.ai` y `hanzo-engine`. Cuenta con aproximadamente 8.188 millones de parametros en pesos safetensors (16,4 GB en el repositorio), se expone mediante la libreria `transformers` con pipeline `text-classification` y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en infraestructura de recuperacion de informacion.

Su relevancia actual radica en que los rerankers cross-encoder de gran tamano mejoran de forma consistente la precision de los pipelines RAG frente a la recuperacion puramente vectorial, y este modelo ofrece pesos abiertos con licencia permisiva para equipos que necesitan controlar el despliegue en su propia infraestructura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (etiqueta `qwen3` en los metadatos del Hub) |
| Parametros totales | 8.188.548.096 (aproximadamente 8,19 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors en el repositorio) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (`transformers`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de reordenamiento: recibe conjuntamente una consulta y un documento candidato y produce una puntuacion de relevancia mediante la tarea de clasificacion de texto (`pipeline_tag: text-classification`). Los metadatos del Hub lo etiquetan como `qwen3`, lo que apunta a una arquitectura transformer derivada de la familia Qwen 3, con 8.188.548.096 parametros en pesos safetensors.

La variante `hanzoai/zen-reranker-8B` se presenta como un finetune del modelo canonico `zenlm/zen-reranker-8B` (`base_model_relation: finetune`), adaptada para la distribucion empresarial y agentica de Hanzo AI. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO; tampoco describe innovaciones tecnicas especificas como decodificacion especulativa o atencion lineal. Toda esa informacion figura como no disponible en la documentacion publicada.

## Capacidades

- Puntuacion de relevancia consulta-documento para reordenamiento de resultados de busqueda y RAG.
- Clasificacion de texto mediante la tarea `text-classification` de `transformers`.
- Integracion compatible con `text-embeddings-inference` (etiqueta `text-embeddings-inference`) y con endpoints compatibles (`endpoints_compatible`).
- Soporte multilingue limitado a ingles y chino.
- Capacidad de generacion de texto y tool calling: no confirmada; aunque los metadatos incluyen la etiqueta `text-generation`, la funcion declarada del modelo es el reranking.
- Modo de razonamiento o pensamiento extendido: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Reordenamiento en pipelines RAG: tras una recuperacion inicial con embeddings densos o BM25, el modelo puntua cada par consulta-fragmento para colocar en primer lugar los pasajes mas relevantes antes de pasarlos al modelo generador.
- Busqueda empresarial sobre documentacion interna: integrado en un motor de busqueda corporativo, reordena los resultados de indices Elasticsearch u OpenSearch para mejorar la precision en consultas tecnicas y legales.
- Atencion al cliente con base de conocimiento: selecciona los articulos de ayuda mas pertinentes para una consulta del usuario antes de que un modelo generativo redacte la respuesta, reduciendo respuestas basadas en contexto irrelevante.
- Sistemas de preguntas y respuestas sobre corpus cientifico o tecnico: prioriza fragmentos de papers o manuales con mayor probabilidad de contener la respuesta, mejorando la fidelidad del resultado final.
- Filtrado de candidatos en recomendacion de contenido: puntua titulos o descripciones frente a la intencion de busqueda del usuario para ordenar resultados en portales de noticias o catalogos.
- Evaluacion de relevancia en pipelines de anotacion: como clasificador de similitud consulta-documento en procesos de control de calidad de datasets de recuperacion.
- Despliegue en infraestructura propia con licencia permisiva: al estar bajo Apache 2.0 y distribuirse en safetensors, puede servirse en clusters internos mediante `text-embeddings-inference` o `transformers` sin restricciones de uso comercial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 16-18 GB, coherente con los 8.188 millones de parametros y el tamano de repositorio de 16,4 GB.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 8-10 GB; con cuantizacion de 4 bits: alrededor de 5-6 GB (estimaciones basadas en el numero de parametros; no hay cuantizaciones publicadas en el repositorio).
- GPU recomendadas para FP16: NVIDIA A100 40/80 GB, H100 o L40S para despliegues con alto throughput; una RTX 4090 (24 GB) es suficiente para inferencia en FP16 con lotes moderados.
- GPU de consumo: cabe en tarjetas con 16 GB o mas en FP16 (RTX 4080, RTX 4090, RTX A4000); con cuantizacion de 8 bits o 4 bits podria ejecutarse en tarjetas de 8-12 GB, aunque no se distribuyen pesos cuantizados oficiales.
- Opciones de despliegue: `transformers` (libreria declarada), `text-embeddings-inference` (etiqueta oficial) y endpoints compatibles; el soporte de vLLM, llama.cpp u Ollama no esta confirmado por la documentacion.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| hanzoai/zen-reranker-8B | 8,19 mil millones | No disponible | en, zh | Apache 2.0 | Finetune empresarial de zenlm/zen-reranker-8B |
| zenlm/zen-reranker-8B | No disponible en la informacion | No disponible | en, zh | Apache 2.0 (segun el modelo derivado) | Modelo canonico del que deriva esta variante |

No se dispone de datos de benchmarks ni de especificaciones detalladas de otros rerankers comparables en la informacion proporcionada, por lo que la comparativa con alternativas de la misma categoria queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentacion; al ser un cross-encoder entrenado con datos en ingles y chino, su comportamiento en otros idiomas no esta garantizado.
- Riesgo de alucinacion: el modelo no genera texto, pero como clasificador de relevancia puede asignar puntuaciones altas a documentos superficialmente similares a la consulta sin ser semanticamente correctos.
- Limitaciones de idioma: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta documentado.
- Limitacion de contexto: la longitud maxima de contexto no se especifica en la model card, por lo que los pares consulta-documento largos pueden truncarse.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos de licencia y NOTICE.
- Caveat de produccion: el modelo tiene 0 descargas y 0 likes en el Hub en el momento de la ficha, y la documentacion publicada es escasa (sin detalles de entrenamiento ni benchmarks); se recomienda validar su rendimiento en el dominio concreto antes de adoptarlo en produccion.
- Al ser un finetune empresarial derivado de un modelo canonico, conviene verificar si futuras actualizaciones del modelo base se trasladaran a esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hanzoai/zen-reranker-8B
- Modelo canonico base: https://huggingface.co/zenlm/zen-reranker-8B
- Archivos del repositorio canonico: https://huggingface.co/zenlm/zen-reranker-8B/tree/main
- Coleccion Zen Reranker: https://huggingface.co/collections/zenlm/zen-reranker-search-relevance
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Perfil del CEO: https://www.linkedin.com/in/antje-worring/
- Perfil del CTO fundador: https://www.linkedin.com/in/zeekay/

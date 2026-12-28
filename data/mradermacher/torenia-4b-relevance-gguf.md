# mradermacher/torenia-4B-relevance-GGUF

## Resumen

Torenia-4B-relevance es un modelo de decision especializado en tareas de busqueda, recuperacion y reranking, etiquetado en Hugging Face como decision-model y orientado al idioma japones (etiqueta `ja`). El modelo original lo desarrolla el usuario tkhshtsh0917 y esta disponible bajo licencia Apache 2.0; esta ficha describe la version cuantizada en GGUF publicada por mradermacher el 25 de diciembre de 2026.

El modelo cuenta con aproximadamente 4.841 millones de parametros (pesos completos segun metadatos del Hub) y esta pensado para puntuar o decidir la relevancia de documentos candidatos en pipelines de recuperacion. Su utilidad practica radica en que las versiones GGUF permiten ejecutar un modelo de 4B en CPU o GPU de consumo con un rango amplio de cuantizaciones (de Q2_K a f16), lo que facilita integrar un re-ranker local sin depender de API externas.

La relevancia actual del lanzamiento es la disponibilidad inmediata de 12 cuantizaciones estaticas listas para usar con llama.cpp, Ollama y frameworks compatibles, con tamanos desde 2,3 GB hasta 9,8 GB. No se dispone de informacion sobre arquitectura interna, contexto o entrenamiento en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 4.841.450.496 (aprox. 4,84B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | japones (etiqueta `ja`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (cuantizaciones estaticas); el modelo base usa transformers |
| Tamano del repositorio | 44,6 GB (todas las cuantizaciones) |
| Modelo base | tkhshtsh0917/torenia-4B-relevance |
| Fecha de creacion | 2026-12-25 |
| Descargas | 1091 |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo (tipo de transformer, atencion, capas, dimensiones) en la informacion disponible. Los metadatos indican que el modelo base se distribuye en formato transformers y que esta version es una conversion/cuantizacion a GGUF realizada con quantize_version 2, output_tensor_quantised=1 y convert_type=hf.

Tampoco hay datos sobre volumen de entrenamiento, composicion del dataset, tecnicas de alineacion (RLHF, DPO) ni innovaciones tecnicas. El autor original lo etiqueta como decision-model orientado a search, retrieval y reranking en japones, lo que sugiere un entrenamiento especifico para puntuar relevancia, pero no se detalla el metodo.

## Capacidades

- Puntuacion de relevancia de documentos: el modelo esta etiquetado como relevance y decision-model, por lo que su funcion principal es decidir si un pasaje es relevante para una consulta.
- Re-ranking de resultados de busqueda: aplicable sobre listas candidatas generadas por un retriever previo (BM25, embeddings).
- Tareas de recuperacion de informacion (retrieval) en japones.
- Interfaz conversacional: el modelo aparece con tag `conversational` y `endpoints_compatible`, por lo que puede invocarse como chat completions.
- Multi-turno: al estar marcado como conversacional, puede formatearse con plantilla de chat, aunque no se confirma soporte de contexto largo.
- Idiomas: orientado al japones; no hay confirmacion de soporte multilingue.
- Tool calling, agentes, vision, audio y modo thinking: no disponibles segun la informacion proporcionada.

## Casos de uso

- Re-ranking dentro de un pipeline RAG en japones: tras recuperar los 50-100 documentos mas probables con un modelo de embeddings, se invoca la version Q4_K_M en llama.cpp para puntuar cada pasaje y reordenar los top-k antes de pasar el contexto al LLM generador. Es adecuado porque el modelo esta etiquetado como reranker y un 4B cabe en una sola GPU de consumo.
- Busqueda empresarial sobre documentacion interna japonesa: desplegado en local junto a un indice de embeddings, decide la relevancia de parrafos para consultas del personal, evitando enviar datos sensibles a APIs externas gracias a la licencia Apache 2.0 y ejecucion on-premise.
- Filtrado de corpus para entrenamiento: aplicar la cuantizacion Q8_0 o f16 para puntuar pares (consulta, documento) de un dataset japones y descartar muestras irrelevantes antes de un fine-tuning posterior.
- Moderacion de resultados en e-commerce japones: determinar si productos o fichas devueltas por un buscador interno satisfacen la intencion de consulta, con cuantizaciones Q4_K_S en CPU para alto throughput.
- Componente de un sistema de preguntas y respuestas con contexto: usar el modelo como clasificador binario de relevancia antes de invocar al LLM de generacion, reduciendo tokens consumidos y alucinaciones derivadas de contexto irrelevante.
- Servicio de busqueda con endpoints compatibles con OpenAI: al estar marcado endpoints_compatible, puede integrarse via servidor local (llama.cpp server o similar) y consumirse desde aplicaciones existentes con la API de chat completions.
- Evaluacion comparativa en investigacion: emplear distintas cuantizaciones (Q2_K a Q8_0) para medir degradacion de calidad en tareas de relevancia en japones con un tamano de modelo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (segun cuantizacion):
  - Q2_K: ~2,3 GB de pesos; ~3 GB con overhead de contexto.
  - Q4_K_S / Q4_K_M: ~3,0-3,2 GB de pesos; ~4 GB en total.
  - Q6_K: ~4,1 GB de pesos.
  - Q8_0: ~5,3 GB de pesos.
  - f16: ~9,8 GB de pesos.
- GPU recomendadas: cualquier GPU con 6-8 GB de VRAM para Q4_K_M o Q5; RTX 4090, A100 u H100 para Q8_0/f16 y contextos grandes.
- Cabe en GPU de consumo: si, en GTX 1660 6GB, RTX 2060/3060 8GB, RTX 4070 12GB o superiores con Q4_K_M; en integradas no recomendado.
- Despliegue: llama.cpp (nativo o server), Ollama (via Modelfile importando el GGUF), LM Studio u otros runtimes compatibles GGUF. Para el modelo base en transformers, vLLM o TGI siempre que la arquitectura lo soporte (no confirmado).
- Latencia y throughput: no disponibles; con 4B y Q4_K_M en RTX 4090 es razonable esperar cientos de tokens/s, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos suficientes para construir una comparativa rigurosa, ya que no se han publicado benchmarks ni especificaciones detalladas de contexto y arquitectura. A modo orientativo:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mradermacher/torenia-4B-relevance-GGUF | 4,84B | no disponible | Apache 2.0 | GGUF, 12 quants |
| tkhshtsh0917/torenia-4B-relevance (base) | 4,84B | no disponible | Apache 2.0 | transformers |
| BGE-reranker / Jina reranker (japones) | no disponible en esta fuente | no disponible | no disponible | no disponible |

La eleccion de alternativas concretas dependera de benchmarks publicos que no estan incluidos en la informacion consultada.

## Limitaciones y advertencias

- Orientado al idioma japones: no hay confirmacion de calidad en castellano u otros idiomas.
- Alucinacion: aunque es un modelo de decision, puede producir falsos positivos de relevancia; conviene calibrar umbrales y validar con un conjunto propio.
- Contexto: se desconoce la longitud maxima de contexto; asumir valores reducidos (2K-4K) salvo verificacion con el modelo base.
- Cuantizaciones agresivas (Q2_K, Q3_K_M, IQ4_XS) pueden degradar la precision en la tarea de decisión; se recomienda Q4_K_M o superior en produccion, y Q8_0 para evaluacion.
- Licencia Apache 2.0 permite uso comercial sin restricciones significativas, pero se recomienda revisar el aviso de licencia del modelo base y sus derivados.
- El repositorio tiene 44,6 GB; descargar solo el GGUF necesario para no saturar almacenamiento.
- No hay informacion sobre sesgos conocidos ni sobre el dataset de entrenamiento; auditar antes de uso en produccion con datos sensibles.
- No se han publicado resultados de benchmarks; cualquier decision de integracion deberia basarse en una evaluacion propia.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/mradermacher/torenia-4B-relevance-GGUF
- Modelo base: https://huggingface.co/tkhshtsh0917/torenia-4B-relevance
- Pagina de conveniencia del cuantizador: https://hf.tst.eu/model#torenia-4B-relevance-GGUF
- Referencia sobre uso y union de partes GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas de Artefact2 sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Foro de solicitudes del cuantizador: https://huggingface.co/mradermacher/model_requests
- Web del patrocinador de la cuantizacion: https://www.nethype.de/

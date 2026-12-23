# mradermacher/Total-Recall-8B-GGUF

## Resumen

Total-Recall-8B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings Total-Recall-8B, desarrollado por minimodels-ai y convertido a GGUF por mradermacher. Se trata de un modelo de recuperacion de informacion (retrieval) y busqueda semantica orientado a pipelines de RAG (Retrieval-Augmented Generation), con un total de 7.952.683.008 parametros.

El modelo esta disenado para generar representaciones vectoriales de texto (text-embeddings) que permiten recuperar documentos relevantes en busquedas semanticas multilingues, cubriendo mas de 30 idiomas. Su relevancia actual radica en que ofrece una alternativa cuantizada y ligera (desde 3,3 GB en Q2_K) para desplegar recuperacion semantica en entornos con recursos limitados, incluyendo soporte para cuantizacion binaria segun las etiquetas del repositorio.

La ficha se centra en la version GGUF distribuida por mradermacher, que facilita la ejecucion del modelo con herramientas como llama.cpp u Ollama, aunque el modelo base esta disponible en formato transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 7.952.683.008 (~8B) |
| Parametros activos | no disponible (no indicado como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | Multilingue: en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | openmdw-1.1 (other) |
| Formato de pesos | GGUF (version cuantizada); el modelo base en transformers |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo en la informacion proporcionada. Los metadatos indican que se trata de un modelo de tipo text-embeddings orientado a retrieval y semantic-search, compatible con sentence-transformers y transformers, con soporte para cuantizacion binaria y evaluacion en MTEB (Massive Text Embedding Benchmark) segun las etiquetas del repositorio.

No se han proporcionado datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se detallan innovaciones tecnicas especificas mas alla de la mencion a la cuantizacion binaria como caracteristica del modelo base.

## Capacidades

- Generacion de embeddings de texto para recuperacion de informacion y busqueda semantica.
- Soporte para pipelines RAG (Retrieval-Augmented Generation).
- Capacidades multilingues en mas de 30 idiomas, incluyendo espanol, ingles, arabe, chino, hindi, japones, coreano y varios idiomas indios.
- Compatibilidad con sentence-transformers y transformers.
- Soporte para cuantizacion binaria (segun etiquetas del repositorio).
- Evaluacion en MTEB (segun etiquetas del repositorio).
- Compatibilidad con endpoints (etiqueta endpoints_compatible).
- No se indica soporte de tool calling, agentes, vision, audio ni modo de razonamiento en la informacion disponible.

## Casos de uso

- Busqueda semantica en bases documentales multilingues: el modelo genera embeddings que permiten recuperar documentos relevantes por similitud semantica en mas de 30 idiomas, adecuado para organizaciones con corpus en varios idiomas.
- Pipelines RAG para asistentes conversacionales: integrado como componente de recuperacion, permite alimentar a un LLM generativo con fragmentos relevantes extraidos de una base de conocimiento, reduciendo alucinaciones.
- Sistemas de recomendacion basados en contenido: los embeddings permiten calcular similitud entre documentos, articulos o productos para sugerir elementos relacionados.
- Clasificacion y agrupamiento de documentos: los vectores generados sirven para clustering y categorizacion automatica de grandes volumenes de texto.
- Deduplicacion y deteccion de contenido similar: comparar embeddings permite identificar documentos duplicados o near-duplicates en repositorios extensos.
- Busqueda interna empresarial: desplegado en formato GGUF con cuantizaciones ligeras (Q4_K_M de 5,0 GB), puede ejecutarse en infraestructura modesta para busqueda semantica sobre documentacion interna.
- Moderacion y filtrado de contenido por similitud: comparar embeddings de textos entrantes contra vectores de referencia para detectar contenido no deseado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Las etiquetas del repositorio mencionan MTEB, pero no se proporcionan puntuaciones concretas.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: aproximadamente 3,3 GB (Q2_K), 4,8-5,0 GB (Q4_K_S/Q4_K_M), 5,8 GB (Q5_K_M), 6,6 GB (Q6_K), 8,6 GB (Q8_0) y 16,0 GB (f16).
- GPU recomendadas: no disponible de forma especifica; por tamano, cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 en cuantizaciones Q4-Q8, y en GPUs de datacenter como A100 o H100 para f16 o mayor throughput.
- Cabe en GPU consumer: si, en cuantizaciones Q2_K a Q8_0 segun la VRAM disponible.
- Opciones de despliegue: llama.cpp y Ollama (por formato GGUF); el modelo base admite transformers y sentence-transformers; no se confirma soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones detalladas de modelos comparables en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Total-Recall-8B-GGUF | ~8B | no disponible | openmdw-1.1 | GGUF |
| Modelo base Total-Recall-8B | ~8B | no disponible | openmdw-1.1 | transformers |
| Alternativas de embeddings ~8B | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de embeddings, no un modelo generativo: no produce texto ni responde preguntas directamente; su funcion es generar representaciones vectoriales.
- No se dispone de informacion sobre sesgos conocidos del modelo.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero los resultados de recuperacion pueden ser imprecisos si los embeddings no capturan bien la semantica de dominios especializados.
- Limitaciones de contexto e idioma: se desconocen la longitud maxima de contexto y el rendimiento relativo por idioma; aunque se listan mas de 30 idiomas, la calidad puede variar entre ellos.
- Restricciones de licencia: la licencia openmdw-1.1 (other) debe revisarse en el enlace oficial antes de uso comercial; no se detallan las condiciones en la informacion disponible.
- Las cuantizaciones Q2_K y Q3_K_M pueden degradar la calidad de los embeddings; se recomienda Q4_K_M o superior para produccion.
- La fecha de creacion del repositorio (2026-12-23) y el bajo numero de descargas y likes indican un modelo poco adoptado o reciente; conviene validar su calidad con datos propios antes de usarlo en produccion.
- No se confirma que las cuantizaciones weighted/imatrix esten disponibles; el autor indica que podrian no estar planificadas.

## Enlaces

- Repositorio Hugging Face (GGUF): https://huggingface.co/mradermacher/Total-Recall-8B-GGUF
- Modelo base: https://huggingface.co/minimodels-ai/Total-Recall-8B
- Pagina de descargas del autor: https://hf.tst.eu/model#Total-Recall-8B-GGUF
- Licencia openmdw-1.1: https://openmdw.ai/license/1-1/
- Guia de uso de GGUF (referencia TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Analisis de cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

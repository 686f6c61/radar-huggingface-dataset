# mradermacher/Yuanbao-Reranker-8B-GGUF

## Resumen

Yuanbao-Reranker-8B-GGUF es la version cuantizada en formato GGUF del modelo Yuanbao-Reranker-8B, un reranker de 8.188.548.096 parametros desarrollado por Yuanbao-Search. Este repositorio, mantenido por mradermacher, ofrece los pesos originales convertidos a GGUF con el objetivo de facilitar la inferencia local y el despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles.

El modelo esta disenado para tareas de recuperacion de informacion (information retrieval), reordenacion de resultados en pipelines RAG (retrieval-augmented generation) y busqueda sobre texto y codigo. Su base arquitectonica se asocia a la familia Qwen3, segun las etiquetas del repositorio, lo que sugiere un transformer denso de aproximadamente 8.000 millones de parametros con capacidades multilingues declaradas para chino, ingles y otros idiomas.

La relevancia actual de esta ficha radica en que permite ejecutar un reranker de 8B en hardware de consumo mediante cuantizaciones que van desde 3,4 GB (Q2_K) hasta 16,5 GB (f16), manteniendo la licencia Apache 2.0 del modelo original, lo que facilita su uso comercial y su integracion en sistemas de recuperacion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3, segun etiquetas del repo) |
| Parametros totales | 8.188.548.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | zh, en, multilingual (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (original en safetensors) |

## Arquitectura y entrenamiento

El modelo base Yuanbao-Reranker-8B es un transformer denso de aproximadamente 8.180 millones de parametros, vinculado a la familia Qwen3 segun las etiquetas del repositorio. Esta especializado en tareas de reranking dentro de pipelines de recuperacion, es decir, recibe una consulta y un conjunto de documentos candidatos y produce una puntuacion de relevancia para reordenarlos. La model card del repositorio cuantizado no detalla la composicion del dataset de entrenamiento, el numero de tokens utilizados ni si se aplicaron tecnicas de RLHF o DPO, por lo que estos datos deben considerarse no disponibles en la informacion proporcionada.

La innovacion principal de este repositorio no reside en el modelo en si, sino en el proceso de cuantizacion estatica realizado por mradermacher, que genera versiones GGUF con distintos niveles de compresion. Segun la model card, no se han publicado (por parte del autor de la cuantizacion) variantes con imatrix o cuantizacion ponderada en el momento de la publicacion, lo que implica que las cuantizaciones disponibles son estaticas y pueden presentar una degradacion de calidad algo mayor en los niveles bajos que sus equivalentes con imatrix.

## Capacidades

- Reranking de documentos para pipelines RAG: puntua la relevancia de pasajes respecto a una consulta.
- Recuperacion de informacion sobre texto (text-retrieval) y sobre codigo (code-retrieval), segun las etiquetas del repositorio.
- Soporte multilingue declarado para chino, ingles y otros idiomas (etiqueta "multilingual").
- Compatibilidad con vLLM y sentence-transformers segun las etiquetas del repositorio.
- Endpoints compatibles (etiqueta "endpoints_compatible"), lo que facilita su integracion en servicios de inferencia.
- Capacidad conversacional declarada en las etiquetas del repositorio.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Reranking en pipelines RAG: tras una primera fase de recuperacion por similitud vectorial, el modelo reordena los candidatos para mejorar la precision del contexto entregado al LLM generador. Su tamano de 8B permite captar senales semanticas mas finas que rerankers ligeros.
- Busqueda en bases de codigo: la etiqueta code-retrieval sugiere su uso para localizar fragmentos de codigo relevantes en repositorios grandes, reordenando resultados de busquedas lexicas o vectoriales.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_S y Q4_K_M (4,9 y 5,1 GB) permiten ejecutar el reranker en GPUs de consumo con 8 GB de VRAM, integrandolo en herramientas de desarrollo locales.
- Atencion al cliente con base de conocimiento: el modelo puede reordenar articulos de ayuda o FAQs antes de que un LLM componga la respuesta, reduciendo alucinaciones al priorizar documentos realmente relevantes.
- Sistemas de busqueda empresarial multilingues: al soportar chino, ingles y otros idiomas, puede emplearse en buscadores internos de documentacion con contenido mixto.
- Evaluacion de calidad en experimentos de recuperacion: su licencia Apache 2.0 permite usarlo como componente de referencia en benchmarks internos de IR sin restricciones comerciales.
- Servicio de reranking via API: la compatibilidad con vLLM y endpoints permite exponerlo como microservicio dedicado dentro de una arquitectura de recuperacion escalable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3,4 GB (Q2_K), 4,9-5,1 GB (Q4_K_S / Q4_K_M), 5,8-5,9 GB (Q5), 6,8 GB (Q6_K), 8,8 GB (Q8_0) y 16,5 GB (f16), segun los tamanos de fichero publicados.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080, RTX 4090, A100 y H100 para las cuantizaciones mas altas o para mayor throughput.
- Cabe en GPU de consumo: si, desde una GTX 1660 6 GB con Q4_K_S hasta una RTX 4090 con Q8_0 o f16.
- Opciones de despliegue: llama.cpp, Ollama (a partir de GGUF), vLLM (segun etiquetas), sentence-transformers y servidores compatibles con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Yuanbao-Reranker-8B-GGUF | 8.188.548.096 | no disponible | Apache 2.0 | GGUF | Hugging Face |
| Yuanbao-Reranker-8B (original) | 8.188.548.096 | no disponible | Apache 2.0 | safetensors | Hugging Face |
| BGE-Reranker-v2-m3 | no disponible en esta ficha | no disponible | no disponible | safetensors, GGUF (comunidad) | Hugging Face |
| Jina Reranker v2 | no disponible en esta ficha | no disponible | no disponible | safetensors | Hugging Face |

La comparacion cuantitativa con alternativas no puede completarse porque la informacion proporcionada no incluye benchmarks ni especificaciones detalladas de los modelos competidores.

## Limitaciones y advertencias

- Las cuantizaciones estaticas de baja precision (Q2_K, Q3_K_S) pueden degradar la calidad del reranking; se recomienda Q4_K_M o superior para produccion.
- No se han publicado cuantizaciones con imatrix o ponderadas por el autor, lo que limita las opciones de optimizacion fina de calidad.
- La longitud de contexto no esta documentada, lo que impide garantizar el comportamiento con documentos muy largos.
- El modelo esta especializado en reranking; no debe emplearse como LLM generativo general.
- Riesgo de sesgos inheridos del corpus de entrenamiento del modelo base, no documentado en la informacion disponible.
- La model card no detalla el dataset de entrenamiento ni los procesos de alineacion, lo que dificulta evaluar riesgos de alucinacion o sesgo.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones del modelo base original antes de un despliegue comercial a gran escala.
- El repositorio tiene 0 likes y fue creado recientemente (2026-12-03), por lo que la validacion comunitaria es limitada.

## Enlaces

- Repositorio Hugging Face (cuantizado): https://huggingface.co/mradermacher/Yuanbao-Reranker-8B-GGUF
- Modelo base original: https://huggingface.co/Yuanbao-Search/Yuanbao-Reranker-8B
- Pagina de descargas del autor: https://hf.tst.eu/model#Yuanbao-Reranker-8B-GGUF
- FAQ y solicitudes de cuantizacion: https://huggingface.co/mradermacher/model_requests
- README de referencia para uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Analisis sobre tipos de cuantizacion (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Grafico comparativo de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Empresa responsable de la cuantizacion: https://www.nethype.de/

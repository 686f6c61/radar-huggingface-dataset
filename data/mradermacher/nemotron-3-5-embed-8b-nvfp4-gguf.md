# mradermacher/Nemotron-3.5-Embed-8B-NVFP4-GGUF

## Resumen

Nemotron-3.5-Embed-8B-NVFP4-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales Nemotron-3.5-Embed-8B-NVFP4, desarrollado originalmente por NVIDIA y publicado en su variante NVFP4. Esta cuantizacion la firma mradermacher, un conocido creador de quants de la comunidad, y su objetivo es hacer el modelo utilizable en entornos con llama.cpp y hardware mas modesto que el que exige la version NVFP4 original.

El modelo base es un encoder de 7.952.683.484 parametros (aproximadamente 8B) especializado en generar embeddings de texto e imagen para tareas de recuperacion, RAG y busqueda semantica. Soporta una amplia lista de idiomas, incluido el castellano, y esta pensado para escenarios multilingues de recuperacion de informacion. La variante NVFP4 del nombre hace referencia al formato de cuantizacion de NVIDIA en 4 bits; esta publicacion traslada ese modelo a GGUF con cuantizaciones K-quant e IQ.

La relevancia actual reside en que permite ejecutar un encoder multimodal de 8B en GPU de consumo con cuantizaciones de entre 3,3 y 5,0 GB, algo imposible con los pesos originales. No obstante, el repositorio no incluye model card propia mas alla de la generica de mradermacher, por lo que muchos detalles tecnicos del modelo base no estan documentados aqui.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings, base transformer) |
| Parametros totales | 7.952.683.484 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M |
| Idiomas soportados | multilingual, en, ar, as, bn, bg, zh, da, nl, fi, fr, de, hi, id, it, ja, ko, ms, mr, ne, no, fa, pt, ro, ru, es, sw, sv, ta, te, th, uk, ur, vi |
| Licencia | openmdw-1.1 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (cuantizado); el modelo base esta en NVFP4 |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la documentacion proporcionada. Por los tags (`multimodal-embedding`, `image-embeddings`, `text-embeddings`, `feature-extraction`) se deduce que se trata de un encoder que proyecta texto e imagenes a un espacio vectorial comun, apto para recuperacion y similitud semantica. El nombre indica que NVIDIA lo entreno y lo publico originalmente en formato NVFP4, un esquema de cuantizacion de 4 bits propio de su stack.

Esta ficha corresponde a la cuantizacion GGUF realizada por mradermacher mediante conversion desde el formato Hugging Face (`convert_type: hf`, `quantize_version: 2`, `output_tensor_quantised: 1`). No se documentan en el repositorio el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO; esos datos corresponderian a la model card del modelo base de NVIDIA, que no se incluye aqui.

## Capacidades

- Generacion de embeddings de texto para recuperacion, busqueda semantica y RAG.
- Generacion de embeddings de imagen (multimodal-embedding), segun los tags del repositorio.
- Soporte multilingue amplio: 34 codigos de idioma listados, incluido el espanol.
- Compatible con `feature-extraction` en transformers y con vLLM segun los tags.
- No se documentan capacidades de generacion de texto, tool calling ni razonamiento multi-paso: es un modelo de embeddings, no un modelo generativo.

## Casos de uso

- Busqueda semantica multilingue: indexar documentos en varios idiomas y recuperar por similitud vectorial, aprovechando la cobertura de 34 idiomas del modelo.
- RAG sobre documentacion corporativa: generar embeddings de fragmentos de texto para alimentar un pipeline de recuperacion aumentada, con cuantizaciones Q4_K_S o Q4_K_M (4,8-5,0 GB) que caben en GPU de consumo.
- Recuperacion multimodal: indexar pares imagen-texto y buscar por similitud entre modalidades, gracias al soporte de image-embeddings.
- Deduplicacion y clustering de contenido: calcular embeddings de grandes volumenes de textos para agrupar documentos similares o detectar duplicados.
- Sistemas de recomendacion basados en contenido: representar items y consultas en el mismo espacio vectorial para ranking por similitud.
- Despliegue en entornos con recursos limitados: usar la cuantizacion Q2_K (3,3 GB) en estaciones de trabajo o servidores sin GPU de datacenter, via llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos): 3,3 GB (Q2_K), 3,7 GB (Q3_K_S), 4,1 GB (Q3_K_M), 4,4 GB (Q3_K_L), 4,5 GB (IQ4_XS), 4,8 GB (Q4_K_S), 5,0 GB (Q4_K_M). Hay que sumar overhead de contexto y de la pila de inferencia.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer con 6-8 GB o mas de VRAM deberia poder cargar las cuantizaciones Q4.
- Cabe en GPU de consumo: si, en tarjetas con al menos 6-8 GB de VRAM para las cuantizaciones de 4 bits.
- Opciones de despliegue: llama.cpp (formato GGUF nativo), y el modelo base es compatible con transformers y vLLM segun los tags.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni modelos comparables de la misma categoria.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no produce texto ni responde preguntas directamente.
- La cuantizacion a 2-3 bits puede degradar la calidad de los embeddings; el autor marca Q3_K_M como "lower quality" y recomienda Q4_K_S y Q4_K_M como opciones rapidas.
- No se documentan sesgos conocidos del modelo base en esta ficha.
- Riesgo de alucinacion no aplica de la misma forma que en modelos generativos, pero la calidad de recuperacion depende de la cuantizacion y del dominio.
- La licencia openmdw-1.1 debe revisarse antes de uso comercial; el repositorio la etiqueta como "other".
- No hay model card propia del modelo base en este repositorio: faltan contexto, detalles de entrenamiento y evaluacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mradermacher/Nemotron-3.5-Embed-8B-NVFP4-GGUF
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-NVFP4
- Quants ponderados/imatrix: https://huggingface.co/mradermacher/Nemotron-3.5-Embed-8B-NVFP4-i1-GGUF
- Pagina de descargas del autor: https://hf.tst.eu/model#Nemotron-3.5-Embed-8B-NVFP4-GGUF
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- FAQ y peticiones de modelos: https://huggingface.co/mradermacher/model_requests
- README de referencia para GGUF: https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Notas sobre tipos de cuantizacion: https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9

# liushifu/qwen3.5-2b-hazard

## Resumen

qwen3.5-2b-hazard es un modelo multimodal de 2.213.241.664 parametros derivado mediante fine-tuning de Qwen/Qwen3.5-2B, publicado por el usuario liushifu. Su proposito declarado es la identificacion de peligros o riesgos ("hazard") a partir de imagenes: dado un par compuesto por una fotografia y un nombre de peligro, el modelo genera terminos de busqueda para recuperar normativa aplicable y reordena los articulos regulatorios candidatos devueltos por un sistema de recuperacion.

El modelo esta orientado a un flujo RAG en el dominio de seguridad y cumplimiento normativo, y forma parte del proyecto HazardRAG (repositorio en GitHub del autor). Se distribuye con licencia Apache 2.0, en formato safetensors y bajo la libreria transformers con el pipeline image-text-to-text, lo que permite su integracion en pipelines de recuperacion aumentada y reranking sin restricciones de uso comercial derivadas de la licencia.

Su relevancia actual es acotada pero especifica: es una pieza de un pipeline de seguridad industrial y cumplimiento (deteccion de riesgos visuales y localizacion normativa) con un coste de inferencia reducido al estar construido sobre un backbone de 2B parametros y ocupar 4.4 GB en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivada de Qwen/Qwen3.5-2B (tipo qwen3_5, capaz de procesar imagen y texto) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (distribucion en safetensors en precision original; no se documentan cuantizaciones publicadas) |
| Idiomas soportados | Chino (zh); el resto de idiomas no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La model card indica unicamente que se trata de un fine-tuning de Qwen/Qwen3.5-2B con el tag qwen3_5 y pipeline image-text-to-text, sin detallar la arquitectura interna mas alla de la heredada del modelo base. El modelo acepta imagenes y texto como entrada (image-text-to-text) y presenta el tag rerank, lo que sugiere que el ajuste cubre tanto la generacion de terminos de consulta como la puntuacion o reordenacion de candidatos.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO u otros metodos de alineacion. Tampoco se describen innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.) mas alla de las propias del modelo base Qwen/Qwen3.5-2B.

## Capacidades

- Generacion de texto multimodal a partir de imagenes: procesa pares de imagen y texto en el pipeline image-text-to-text.
- Generacion de terminos de busqueda normativa a partir de una fotografia y un nombre de peligro (uso declarado).
- Reranking de articulos regulatorios candidatos (tag rerank y uso declarado).
- Procesamiento en chino (idioma declarado).
- Tags de despliegue: endpoints_compatible, lo que indica compatibilidad con la API de endpoints de Hugging Face.
- Soporte de tool calling, modo agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de audio o vision extendida mas alla del pipeline image-text-to-text: no disponible.

## Casos de uso

- Inspeccion de seguridad industrial: el modelo recibe una fotografia de una instalacion y el nombre del peligro observado y genera los terminos de busqueda que permiten recuperar la normativa aplicable, reduciendo el paso de traduccion manual de la observacion visual a la consulta legal.
- Reranking de articulos normativos: dado un conjunto de candidatos devueltos por un buscador en un sistema RAG, el modelo puntua y reordena las clausulas relevantes para el peligro identificado, lo que mejora la precision del top-k entregado al usuario.
- Asistencia a auditores y tecnicos de cumplimiento: integrado en un flujo HazardRAG, el modelo completa la cadena foto + peligro -> normativa aplicable, permitiendo consultar la regulacion aplicable en el propio lugar de trabajo.
- Generacion de informes de riesgos: a partir de imagenes de campo y nombres de peligro, el modelo produce consultas y selecciona clausulas, que el sistema posteriormente ensambla en un informe de incidencias con referencias normativas.
- Automatizacion en flujos de evaluacion de cumplimiento: el modelo puede actuar como filtro de candidatos normativos antes de una revision humana, reduciendo el numero de articulos que un revisor debe leer para cada incidente.
- Desarrollo de asistentes de consulta normativa en chino: con el idioma declarado (zh), el modelo sirve para aplicaciones de busqueda semantica en corpus regulatorios chinos donde la recuperacion puramente lexica es insuficiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4.4 GB en precision completa/fp16 por el tamano del repositorio de pesos; las cuantizaciones reducidas (8 bits, 4 bits) no estan publicadas, por lo que la estimacion a bajar de fp16 seria teoricamente de unos 2.2 GB en 8 bits y unos 1.1 GB en 4 bits, sin soporte documentado por el autor.
- GPU recomendadas: no se indica ninguna especificamente en la model card. Por tamano (2B), una GPU de inferencia de gama media de datacenter o una GPU consumer de gama alta con al menos 8 GB de memoria es suficiente en fp16; una RTX 4090 o superior ofrece margen amplio.
- Cabe en consumer GPU: si, en GPU consumidoras con al menos 8 GB de VRAM en precision fp16, y en GPUs de 4-6 GB en cuantizaciones reducidas, aunque estas no estan documentadas.
- Opciones de despliegue: transformers con AutoProcessor y AutoModelForMultimodalLM (unica forma documentada, con el fragmento de codigo de la model card); etiquetado como endpoints_compatible (inference endpoints de Hugging Face). vLLM, llama.cpp, Ollama y TGI no estan documentados para este modelo en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| liushifu/qwen3.5-2b-hazard | 2.213.241.664 | No disponible | No disponible (sin benchmarks publicados) | Apache 2.0 | Hugging Face, 30 descargas |
| Qwen/Qwen3.5-2B (modelo base) | No disponible (2B segun nomenclatura) | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros modelos de reconversion o safety rerank similares | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion proporcionada modelos comparables de "hazard identification + normativa reranking" con datos de benchmarks que permitan comparacion cuantitativa.

## Limitaciones y advertencias

- Idiomas: la model card declara unicamente chino (zh); no hay garantia de comportamiento correcto en castellano ni en otros idiomas.
- Dominio muy restringido: el ajuste esta orientado a generacion de consultas normativas y reranking, por lo que el modelo puede mostrar un comportamiento degradado en tareas generales de conversacion o razonamiento en comparacion con el modelo base Qwen/Qwen3.5-2B.
- Riesgo de alucinacion: el modelo genera terminos de busqueda y puntuaciones de candidatos, pero no se documenta ningun mecanismo de verificacion ni evaluacion de exactitud; pueden aparecer terminos inventados o candidatos mal ordenados en flujos de recuperacion.
- Sesgos: no se documenta evaluacion de sesgos ni limitaciones por subdominios concretos de seguridad industrial.
- Licencia: Apache 2.0 permite uso comercial con las obligaciones de esa licencia; no obstante, debe verificarse el cumplimiento de las condiciones de Qwen/Qwen3.5-2B, cuyo detalle no consta en la informacion disponible.
- Adopcion muy baja: 30 descargas y 1 like a la fecha de actualizacion (2026-12-31), reparto desequilibrado, y 4.4 GB de repositorio para 2.2B de parametros; conviene validar el modelo en el caso de uso concreto antes de llevarlo a produccion.
- La documentacion es muy reducida: no se especifican longitudes de contexto, datasets de entrenamiento, evaluaciones, cuantizaciones ni requisitos de despliegue fuera de transformers.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/liushifu/qwen3.5-2b-hazard
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Proyecto HazardRAG (GitHub): https://github.com/liushifu12138/HazardRAG

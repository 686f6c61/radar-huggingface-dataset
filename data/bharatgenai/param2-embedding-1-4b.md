# bharatgenai/Param2-Embedding-1.4B

## Resumen

Param2-Embedding-1.4B es un modelo de embeddings multilingue desarrollado por BharatGen AI, orientado a tareas de recuperacion de informacion (retrieval) y generacion aumentada por recuperacion (RAG). Con 1.420.918.784 parametros (aproximadamente 1,4B), se distribuye en formato safetensors y con soporte declarado para vLLM, lo que facilita su despliegue en pipelines de inferencia de alto rendimiento. Su rasgo diferencial es la cobertura de 23 idiomas, con especial enfasis en lenguas indias (hindi, bengali, tamil, telugu, urdu, marathi, entre otras) junto con ingles.

El modelo se enmarca en la categoria de feature-extraction: transforma texto en vectores densos utilizables para busqueda semantica, clustering, reranking y sistemas de recuperacion. La relevancia actual radica en la escasez de modelos de embeddings de tamano medio con cobertura amplia de idiomas indicos, un nicho donde la mayoria de alternativas populares (por ejemplo, modelos entrenados principalmente en ingles) rinden de forma desigual.

La licencia Apache 2.0 permite uso comercial, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face. El modelo se publico en diciembre de 2026 y cuenta con un volumen de descargas bajo (125) y 15 likes en el momento de la consulta, lo que indica una adopcion incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (etiqueta `param2_embedding`, codigo personalizado) |
| Parametros totales | 1.420.918.784 (~1,4B) |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | 23: en, hi, as, bn, brx, doi, gu, kn, ks, kok, mai, ml, mni, mr, ne, or, pa, sa, sat, sd, ta, te, ur |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 6,0 GB |
| Pipeline | feature-extraction |
| Libreria declarada | vllm |
| Acceso | restringido (gated) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo. Los metadatos indican la etiqueta `param2_embedding` y `custom_code`, lo que sugiere una implementacion propia con codigo personalizado para la capa de pooling o normalizacion de embeddings. No se especifica si el backbone es un transformer encoder, decoder o hibrido, ni el numero de capas, dimensiones de atencion o dimension del vector de salida.

Tampoco se han publicado en la informacion proporcionada datos sobre el corpus de entrenamiento (numero de tokens, composicion del dataset, proporciones por idioma), ni sobre el uso de tecnicas de ajuste como contrastive learning, RLHF o DPO. La presencia de la etiqueta `mteb` sugiere que el modelo se evalua o se entrena con el benchmark MTEB (Massive Text Embedding Benchmark), pero no se aportan resultados numericos.

## Capacidades

- Generacion de embeddings de texto para tareas de recuperacion y busqueda semantica.
- Soporte multilingue en 23 idiomas, con cobertura destacada de lenguas indias: assames, bengali, bodo (brx), dogri (doi), gujarati, kannada, kashmiri, konkani, maithili, malayalam, manipuri (mni), marathi, nepali, oriya, punjabi, sanscrito, santali (sat), sindhi, tamil, telugu y urdu, ademas de ingles e hindi.
- Integracion con vLLM para servir el modelo en entornos de produccion.
- Compatible con el ecosistema MTEB para evaluacion estandarizada de embeddings.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, vision, audio, tool calling ni agentes; el pipeline declarado es exclusivamente feature-extraction.

## Casos de uso

- Busqueda semantica multilingue en corpus indicos: el modelo puede indexar documentos en hindi, tamil o bengali y recuperar fragmentos relevantes a partir de consultas en otro idioma del conjunto soportado, aprovechando su cobertura de 23 lenguas.
- RAG sobre bases de conocimiento regionales: integrado como encoder de recuperacion en un pipeline RAG, permite recuperar pasajes de documentacion administrativa o legal en lenguas indias antes de pasarlos a un LLM generador.
- Reranking en motores de busqueda: los embeddings pueden alimentar una etapa de reordenacion de candidatos recuperados por BM25, mejorando la precision en consultas multilingues.
- Deduplicacion y clustering de documentos: al proyectar textos en un espacio vectorial comun, se pueden agrupar noticias o tickets de soporte por similitud semantica entre idiomas.
- Clasificacion de texto por similitud: usando embeddings de etiquetas y de documentos, se puede construir un clasificador zero-shot para categorizar contenidos en cualquiera de los idiomas soportados.
- Moderacion de contenido multilingue: comparar embeddings de mensajes de usuario contra embeddings de referencia de contenido prohibido para detectar casos en lenguas indias donde los clasificadores en ingles fallan.
- Sistemas de recomendacion de contenido: representar articulos o productos en un espacio vectorial y recomendar items similares a partir de la consulta o el historial del usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Aunque el modelo incluye la etiqueta `mteb`, no se proporcionan puntuaciones concretas de MTEB ni de otros conjuntos de evaluacion.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5,7 GB solo para pesos, mas overhead de activaciones y contexto; en la practica se recomienda al menos 8-12 GB.
- En fp16/bf16: aproximadamente 2,8-3 GB para pesos, con margen adicional para batch y secuencia; cabe en GPUs consumer de 8 GB o superiores.
- En cuantizacion de 8 bits: aproximadamente 1,4-1,5 GB para pesos; en 4 bits, alrededor de 0,7-0,8 GB (estimaciones teoricas, no confirmadas por el autor).
- GPUs recomendadas: A100, H100 o L40S para despliegues de alto throughput con vLLM; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPUs consumer de gama media-alta (8 GB o mas) en fp16 y en gama media (4-6 GB) con cuantizacion.
- Opciones de despliegue: vLLM (soporte declarado en los metadatos), y en principio cualquier runtime compatible con safetensors y codigo personalizado; no se confirma soporte de llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| Param2-Embedding-1.4B | ~1,4B | no disponible | 23 (foco indico) | Apache 2.0 | gated |
| Alternativas de embeddings multilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos suficientes para establecer una comparativa cuantitativa con modelos equivalentes. La principal diferencia cualitativa frente a modelos de embeddings genericos es la cobertura explicita de lenguas indias de baja representacion (bodo, dogri, konkani, maithili, manipuri, santali, sindhi), que rara vez aparecen en modelos de embeddings de proposito general.

## Limitaciones y advertencias

- No hay informacion publicada sobre sesgos del modelo ni sobre el equilibrio del corpus de entrenamiento entre idiomas.
- Riesgo de alucinacion no aplica directamente al ser un modelo de embeddings, pero si existe riesgo de recuperar pasajes irrelevantes si el espacio vectorial no esta bien calibrado para dominios especializados.
- La longitud maxima de contexto no esta documentada, lo que impide planificar el troceado (chunking) de documentos largos con precision.
- El acceso esta restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos, lo que puede complicar la automatizacion en CI/CD.
- El modelo requiere codigo personalizado (`custom_code`), por lo que no funciona con todos los runtimes de inferencia sin adaptaciones.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones adicionales del acceso gated.
- El bajo numero de descargas (125) y la ausencia de benchmarks publicados limitan la confianza en su rendimiento en produccion frente a alternativas mas consolidadas.
- No se documentan capacidades de generacion, tool calling ni agentes; no debe emplearse como modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/bharatgenai/Param2-Embedding-1.4B
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repositorios o demos.

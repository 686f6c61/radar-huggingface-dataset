# mradermacher/Tencent-Yuanbao-Reranker-v1.5-2B-GGUF

## Resumen

Tencent-Yuanbao-Reranker-v1.5-2B es un modelo de reranking (cross-encoder) desarrollado por Tencent, disenado para la tarea de ordenar documentos o pasajes por relevancia respecto a una consulta. Esta ficha corresponde a la version cuantizada en formato GGUF publicada por mradermacher, que facilita su despliegue en entornos con recursos limitados mediante llama.cpp y herramientas compatibles. El modelo base cuenta con aproximadamente 2.370 millones de parametros y esta orientado a pipelines de recuperacion aumentada por generacion (RAG) y busqueda semantica.

La relevancia de esta publicacion radica en que ofrece cuantizaciones estaticas en un rango amplio de precisiones (desde Q2_K hasta f16), permitiendo ejecutar un reranker de 2B en hardware de consumo. El modelo emplea tecnicas de poda estructurada y destilacion de conocimiento, segun las etiquetas de la model card, y utiliza atencion con query agrupada (GQA). Soporta ingles, chino y otros idiomas multilingues.

Al tratarse de un cross-encoder, el modelo no genera texto libre, sino que puntua pares consulta-documento, lo que lo hace adecuado como segunda etapa de reordenacion en sistemas de recuperacion de informacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer con GQA (query agrupada) |
| Parametros totales | 2.370.212.864 (~2,37B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, f16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | tencent-yuanbao-reranker-license (other) |
| Formato de pesos | GGUF (cuantizaciones estaticas); modelo base en transformers |

## Arquitectura y entrenamiento

El modelo es un cross-encoder, es decir, procesa conjuntamente la consulta y el documento candidato para producir una puntuacion de relevancia. Segun las etiquetas de la model card, la arquitectura emplea atencion con query agrupada (GQA), una tecnica que reduce el coste de memoria de la cache KV al compartir cabezas de clave y valor entre grupos de cabezas de query.

El entrenamiento incluye poda estructurada (structured pruning) y destilacion de conocimiento (knowledge distillation), lo que sugiere que el modelo deriva de un modelo docente de mayor tamano y fue comprimido hasta los ~2,37B de parametros. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se han publicado detalles sobre innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Reranking de documentos: puntua pares consulta-documento para reordenar resultados de busqueda.
- Cross-encoder: procesa consulta y pasaje de forma conjunta, capturando interacciones finas entre ambos.
- Multilingue: soporte declarado de ingles, chino y otros idiomas.
- Integracion en pipelines RAG: actua como etapa de reordenacion tras un retriever inicial.
- Compatibilidad con llama.cpp y ecosistema GGUF.
- No es un modelo generativo: no produce texto libre ni soporta tool calling, agentes o razonamiento multi-paso.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial con un retriever vectorial o BM25, el modelo reordena los candidatos por relevancia antes de pasarlos al modelo generador, mejorando la calidad de las respuestas.
- Busqueda empresarial: reordenacion de resultados en motores de busqueda internos sobre documentacion corporativa, aprovechando su capacidad multilingue para corpus en ingles y chino.
- Sistemas de preguntas y respuestas: seleccion de los pasajes mas relevantes de una base documental para alimentar respuestas extractivas o generativas.
- Filtrado de contenido en atencion al cliente: priorizacion de articulos de ayuda o tickets relevantes ante una consulta del usuario.
- Recuperacion en comercio electronico: ordenacion de productos o fichas tecnicas segun la relevancia respecto a la consulta del cliente.
- Despliegue en entornos con recursos limitados: gracias a las cuantizaciones GGUF (desde 1,2 GB en Q2_K), puede ejecutarse en estaciones de trabajo o servidores sin GPU de gran capacidad, integrándose en servicios de reranking de baja latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GB en Q2_K, 1,5-1,6 GB en Q4_K_S/Q4_K_M, 2,1 GB en Q6_K, 2,6 GB en Q8_0 y 4,8 GB en f16.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para cuantizaciones bajas; para f16 se recomienda una GPU con 6 GB o mas. Modelos como RTX 3060, RTX 4060 o superiores son suficientes.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna con 4 GB o mas de VRAM puede ejecutar las cuantizaciones Q4_K_M o superiores.
- Opciones de despliegue: llama.cpp, Ollama, y servidores compatibles con GGUF; el modelo base puede servirse con transformers.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tencent-Yuanbao-Reranker-v1.5-2B (GGUF) | ~2,37B | no disponible | tencent-yuanbao-reranker-license | GGUF | Cross-encoder multilingue (en, zh) |
| BAAI/bge-reranker-v2-m3 | no disponible | no disponible | no disponible | safetensors/GGUF | Reranker multilingue popular |
| jina-reranker-v2-base-multilingual | no disponible | no disponible | no disponible | safetensors | Reranker multilingue |

Nota: los datos de los modelos comparables no se han verificado en la informacion proporcionada; se incluyen como referencia de categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: al ser un cross-encoder, no genera texto, por lo que el riesgo de alucinacion se limita a puntuaciones erroneas de relevancia.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada; el soporte multilingue se declara pero no se detalla la cobertura real.
- Restricciones de licencia: la licencia tencent-yuanbao-reranker-license es de tipo "other"; es necesario revisar el archivo LICENSE del modelo base antes de uso comercial.
- Caveats para produccion: las cuantizaciones Q2_K y Q3_K pueden degradar la calidad de las puntuaciones; se recomienda Q4_K_M o superior. Las cuantizaciones ponderadas/imatrix no estaban disponibles en el momento de la publicacion.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/mradermacher/Tencent-Yuanbao-Reranker-v1.5-2B-GGUF
- Modelo base: https://huggingface.co/tencent/Tencent-Yuanbao-Reranker-v1.5-2B
- Pagina de resumen de cuantizaciones: https://hf.tst.eu/model#Tencent-Yuanbao-Reranker-v1.5-2B-GGUF
- Grafica comparativa de cuantizaciones: https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- FAQ y solicitudes de modelos: https://huggingface.co/mradermacher/model_requests

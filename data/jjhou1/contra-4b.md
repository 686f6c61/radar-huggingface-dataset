# JJHou1/ConTra-4B

## Resumen

ConTra-4B es un modelo generador de prefijos contextuales para pipelines de recuperación aumentada por generación (RAG). Lo desarrollan Jiajun Hou y Jingbang Chen (CUHK-Shenzhen y SLAI) y se publica como un fine-tuning por aprendizaje por refuerzo sobre Qwen3.5-4B. Su tarea no es responder preguntas ni generar texto libre, sino escribir un prefijo corto para cada fragmento (chunk) de un documento, de modo que ese fragmento siga siendo comprensible y recuperable cuando se le saca de su contexto original.

La innovación conceptual es que el mismo prefijo acompaña al fragmento en dos fases del pipeline: se antepone al chunk en el momento de indexar (para el modelo de embeddings) y se reutiliza en la fase de reranking. Esto evita el coste de generar contextualizaciones distintas para cada etapa y mantiene coherencia entre recuperación y reordenación. El modelo forma parte de una familia de tres tamanos (0,8B, 2B y 4B) entrenada con el mismo procedimiento.

Con 4.539.265.536 parámetros y pesos en safetensors (repo de 9,1 GB), se posiciona como una alternativa de peso medio para enriquecer índices documentales. Según la model card, ConTra-4B alcanza 0,8465 de nDCG@10 macro en ConTEB y 0,6669 en RecoBench tras reranking con Qwen3-Reranker-4B, por encima de los codificadores contextuales comerciales comparados en la tabla publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3.5-4B), post-entrenado con RL para generacion de prefijos contextuales |
| Parametros totales | 4.539.265.536 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana recomendada de unos 16K tokens para la tarea de contextualizacion (contexto nativo del modelo base: no disponible) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos publicados en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

ConTra-4B parte de Qwen3.5-4B, un transformer decoder-only, y se post-entrena mediante aprendizaje por refuerzo para una tarea concreta: dado un documento (o un conjunto de chunks en su orden original) y un chunk objetivo, producir un prefijo contextual conciso que aporte solo la informacion necesaria para que el chunk sea interpretable y recuperable de forma aislada. El prompt de sistema del ejemplo oficial indica que el modelo debe evitar repetir el chunk objetivo, no introducir informacion no respaldada y emitir exactamente `<NO_CONTEXT>` cuando no haga falta contexto adicional.

El entrenamiento se orienta a la calidad de recuperacion, no a la perplejidad de generacion: la senal de recompensa se mide aguas abajo, con nDCG@10 tras reranking. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni el algoritmo de RL concreto (PPO, GRPO u otro), por lo que esos datos no estan disponibles. El modelo se distribuye con la clase `AutoModelForImageTextToText` de transformers y admite el flag `enable_thinking=False` en la plantilla de chat, lo que sugiere que el modelo base incorpora modo de razonamiento y que este se desactiva para la tarea de contextualizacion.

## Capacidades

- Generacion de prefijos contextuales para chunks documentales, con instrucciones estrictas de concision y fidelidad al documento fuente.
- Emision de la etiqueta especial `<NO_CONTEXT>` cuando el chunk es autosuficiente, lo que permite ahorrar tokens en el indice.
- Procesamiento de documentos fragmentados con marcado explicito de chunks (`<CHUNK index="...">`) y de un chunk objetivo separado (`<TARGET_CHUNK>`).
- Soporte de contexto de aproximadamente 16K tokens, suficiente para documentos completos de tamano medio o ventanas de chunks contiguos en documentos largos.
- Generacion determinista recomendada (`do_sample=False`) para producir prefijos reproducibles en indexacion.
- Integracion con pipelines de embeddings y reranking: el prefijo generado se antepone al chunk y se reutiliza en ambas fases.
- Capacidad multilingue limitada al ingles segun los metadatos del modelo.
- No esta disenado como asistente conversacional general ni como modelo de codigo o matematicas; su uso previsto es la contextualizacion para recuperacion.

## Casos de uso

- Indexacion de bases documentales corporativas: al construir el indice, se genera un prefijo por chunk con ConTra-4B y se almacena el texto aumentado (prefijo + chunk) para el modelo de embeddings. Mejora la recuperacion de fragmentos que dependen de su contexto (pronombres, referencias internas, tablas sin cabecera).
- RAG sobre documentacion tecnica fragmentada: manuales y APIs suelen dividirse en chunks que pierden el nombre del producto o la version; el prefijo recupera esa informacion y reduce falsos negativos en la busqueda semantica.
- Recuperacion legal o administrativa: en expedientes divididos por articulos o clausulas, el prefijo puede anadir el titulo de la seccion y el ambito de aplicacion, manteniendo la trazabilidad del chunk original mediante su ID.
- Reranking coherente con la recuperacion: como el mismo prefijo se reutiliza en la fase de reranking, se evita entrenar o mantener dos contextualizadores distintos; util en pipelines con Qwen3-Reranker u otros rerankers de paso cruzado.
- Busqueda semantica en bases de conocimiento internas (wikis, tickets, actas): los chunks cortos y descontextualizados se enriquecen antes de indexar, lo que mejora la precision en consultas con vocabulario distinto al del documento.
- Preprocesado por lotes en pipelines de ingestion: el modelo se ejecuta offline sobre cada documento al indexar, con generacion determinista y `max_new_tokens=768`, lo que facilita la reproducibilidad y la auditoria del indice.
- Evaluacion y benchmarking de sistemas RAG: sirve como componente de referencia para experimentar con RecoBench y ConTEB y comparar estrategias de contextualizacion frente a codificadores contextuales.

## Benchmarks y rendimiento

Resultados publicados en la model card: nDCG@10 macro-promediado tras reranking con Qwen3-Reranker-4B (top-15). ConTEB promedia ocho tareas; RecoBench promedia cinco colecciones de aplicacion y tres condiciones NanoBEIR.

| Metodo | ConTEB | RecoBench |
|---|---:|---:|
| Qwen3-Embedding-4B, texto original | 0,6483 | 0,6373 |
| InSeNT | 0,6381 | 0,5291 |
| PPLX-context-0.6B | 0,7110 | 0,6083 |
| PPLX-context-4B | 0,7310 | 0,6542 |
| Voyage-context-3 | 0,7292 | 0,6636 |
| Voyage-context-4 | 0,7300 | 0,6608 |
| Qwen3.5-0.8B | 0,6531 | 0,6384 |
| Qwen3.5-2B | 0,7585 | 0,6456 |
| Qwen3.5-4B | 0,8110 | 0,6553 |
| Qwen3.5-9B | 0,8279 | 0,6632 |
| ConTra-0.8B | 0,7346 | 0,6471 |
| ConTra-2B | 0,8525 | 0,6692 |
| ConTra-4B | 0,8465 | 0,6669 |

Observaciones: ConTra-4B supera a su modelo base Qwen3.5-4B en ambas metricas (0,8465 frente a 0,8110 en ConTEB; 0,6669 frente a 0,6553 en RecoBench) y a los codificadores contextuales comerciales listados. En esta release, ConTra-2B obtiene la mejor media de reranking, ligeramente por encima de ConTra-4B en ambas columnas.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: en torno a 9-10 GB solo para pesos (4,54B parametros a 2 bytes), mas overhead de activaciones y cache KV; con contexto de 16K conviene reservar 16-24 GB.
- Cuantizacion: no se publican pesos GGUF ni cuantizados en el repo; para reducir VRAM habria que convertir los safetensors a 8 o 4 bits con herramientas externas, con la perdida de calidad que ello implique en la tarea de contextualizacion.
- GPU recomendadas: A100 40/80 GB, H100 o L40S para indexacion por lotes a gran escala; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 con contexto moderado.
- GPU de consumo: cabe en RTX 4090, RTX 3090 (24 GB) y, con cuantizacion a 8 bits, en GPUs de 16 GB; en 12 GB requeriria cuantizacion a 4 bits.
- Opciones de despliegue: transformers con `AutoModelForImageTextToText` (ejemplo oficial con PyTorch y CUDA); vLLM o TGI son viables para servir el modelo, aunque la model card no documenta configuraciones especificas.
- Latencia y throughput: no disponibles en la informacion proporcionada. La generacion es determinista (`do_sample=False`) y con `max_new_tokens=768`, lo que acota el coste por chunk.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ConTEB (nDCG@10) | RecoBench (nDCG@10) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| ConTra-4B | 4,54B | ~16K recomendado | 0,8465 | 0,6669 | no disponible | Hugging Face (transformers) |
| ConTra-2B | no disponible | ~16K recomendado | 0,8525 | 0,6692 | no disponible | Hugging Face (transformers) |
| Qwen3.5-4B (base) | 4B aprox. | no disponible | 0,8110 | 0,6553 | no disponible | Hugging Face |
| PPLX-context-4B | 4B aprox. | no disponible | 0,7310 | 0,6542 | no disponible | no disponible |
| Voyage-context-4 | no disponible | no disponible | 0,7300 | 0,6608 | propietaria (API) | servicio comercial |

La comparativa se limita a los datos publicados por el autor; no se dispone de cifras independientes ni de especificaciones completas de los modelos de referencia.

## Limitaciones y advertencias

- Licencia no declarada: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Solo ingles: los metadatos indican `en`; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Riesgo de alucinacion: el prefijo puede introducir informacion no respaldada por el documento; el prompt de sistema lo prohibe, pero no hay garantia mecanica. En dominios sensibles (legal, medico, financiero) es recomendable validar o filtrar los prefijos generados.
- Dependencia del chunking: la calidad depende de como se fragmenta el documento y de que los chunks contiguos se aporten en orden; un chunking agresivo degrada el contexto disponible.
- Ventana de 16K recomendada: documentos largos requieren seleccionar chunks vecinos completos, lo que puede omitir contexto relevante situado lejos del objetivo.
- No es un modelo de proposito general: no debe usarse como asistente, para codigo o para matematicas; su entrenamiento esta especializado en contextualizacion para recuperacion.
- Coste de indexacion: generar un prefijo por chunk anade una pasada de inferencia al pipeline de ingestion; en corpus muy grandes el coste computacional es significativo.
- Resultados autoinformados: las cifras de benchmarks provienen de la model card del autor y no se han verificado de forma independiente; ademas, la evaluacion se realiza con un reranker concreto (Qwen3-Reranker-4B), por lo que la ganancia puede variar con otros rerankers.
- Sin datos de sesgo: no se publica informacion sobre sesgos demograficos o de dominio del modelo base ni del post-entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/JJHou1/ConTra-4B
- Paper (arXiv 2611.34366): https://arxiv.org/abs/2611.34366
- Repositorio GitHub: https://github.com/SStan1/ConTra-Context-That-Travels
- Pagina del proyecto: https://sstan1.github.io/ConTra-Context-That-Travels/
- Dataset RecoBench: https://huggingface.co/datasets/JJHou1/RecoBench
- Modelo ConTra-0.8B: https://huggingface.co/JJHou1/ConTra-0.8B
- Modelo ConTra-2B: https://huggingface.co/JJHou1/ConTra-2B
- Modelo base Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B

# Linkup-Platform/linkup-racine-late

## Resumen

Racine-late es un modelo de recuperacion de informacion (retrieval) en ingles basado en arquitectura ModernBERT y entrenado con interaccion tardia (late interaction) de tipo ColBERT. Lo desarrolla Linkup Research, la division de investigacion de Linkup, y se publica bajo licencia Apache 2.0 con 149 millones de parametros. Su funcion es generar representaciones multi-vector por token para busqueda semantica y re-ranking, en lugar de un unico vector por documento.

El modelo se entrena desde cero sobre el backbone Racine, un encoder de 150M con normalizacion de texto BM25, y se afina sobre el dataset Linkup-Platform/racine-fine-tuning-filtered. Frente a alternativas de interaccion tardia como LateOn, el autor declara una codificacion 2x mas rapida y 2x menos tokens almacenados, con resultados de 58.7 en BEIR-15 y 60.1 en MTEB(eng, v2) retrieval.

Es relevante porque ofrece una alternativa ligera y de codigo abierto a los retrievers multi-vector de mayor tamano, con soporte directo en sentence-transformers y text-embeddings-inference, lo que simplifica su despliegue en pipelines de RAG y motores de busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer) con interaccion tardia multi-vector (ColBERT / MaxSim) |
| Parametros totales | 149.015.808 (~149M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el repo ocupa 0.6 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers (con custom-code) |
| Pipeline | feature-extraction |
| Modelo base | Linkup-Platform/linkup-racine-late-pretrain |
| Dataset de ajuste | Linkup-Platform/racine-fine-tuning-filtered |

## Arquitectura y entrenamiento

Racine-late parte de un encoder ModernBERT de 150M parametros entrenado desde cero por Linkup Research. Sobre ese backbone se aplica un ajuste fino para producir embeddings multi-vector por token, siguiendo el paradigma de interaccion tardia de ColBERT: cada documento y cada consulta se representan como una matriz de vectores, y la puntuacion se calcula con el operador MaxSim entre los vectores de consulta y los del documento. Esto permite capturar coincidencias a nivel de termino sin la perdida de informacion de un pooling a vector unico.

Una innovacion destacada es el uso de normalizacion de texto BM25 durante el preentrenamiento del backbone Racine, orientada a alinear la representacion textual con senales lexicas clasicas de recuperacion. El ajuste se realiza sobre el dataset filtrado racine-fine-tuning-filtered. La model card menciona un paper asociado (arXiv 2612.31336) y el tag bm25-normalization. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF o DPO (en un modelo de retrieval no son de aplicacion habitual).

## Capacidades

- Generacion de embeddings multi-vector por token para recuperacion densa y re-ranking (late interaction / MaxSim).
- Busqueda semantica y lexical sobre corpus en ingles, con normalizacion BM25 integrada en el backbone.
- Re-ranking de candidatos recuperados en una primera fase (por ejemplo, combinado con BM25 o un retriever bi-encoder).
- Integracion con sentence-transformers mediante codigo personalizado (custom-code).
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Recuperacion aumentada (RAG) en ingles: indexar documentos con representaciones multi-vector y recuperar los pasajes mas relevantes para alimentar a un LLM, aprovechando el menor almacenamiento de tokens frente a LateOn.
- Re-ranking en motores de busqueda: usar Racine-late como segunda fase tras un retriever lexico o bi-encoder, aplicando MaxSim para reordenar los top-k resultados.
- Busqueda documental empresarial: indexar manuales, contratos o documentacion tecnica en ingles y ofrecer busqueda semantica con buena precision a nivel de termino.
- Sistemas de preguntas y respuestas sobre corpus: localizar pasajes candidatos que contengan la respuesta antes de un modulo de lectura o generacion.
- Filtrado de candidatos en pipelines de anotacion: priorizar documentos relevantes para revision humana en tareas de curaduria de datos.
- Busqueda en bases de conocimiento tecnicas: recuperar fragmentos de codigo, issues o documentacion para asistentes de desarrollo.
- Evaluacion comparativa de retrievers: servir como baseline ligero y de codigo abierto en experimentos de BEIR/MTEB.

## Benchmarks y rendimiento

| Benchmark | Resultado |
|---|---|
| BEIR-15 | 58.7 |
| MTEB(eng, v2) retrieval | 60.1 |

El autor declara ademas una codificacion 2x mas rapida y 2x menos tokens almacenados que LateOn. No se han publicado en la informacion disponible resultados desglosados por subconjunto ni comparativas numericas con otros modelos concretos.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de ~149M parametros, cabe en GPU consumer; en fp16 rondaria los 0.3-0.5 GB de pesos, con overhead adicional por los tensores multi-vector generados.
- GPU recomendadas: cualquier GPU moderna con al menos 4-8 GB de VRAM es suficiente; A100/H100 no son necesarias salvo para indexado a gran escala.
- Cabe en GPU consumer: si, incluidas RTX 3060, RTX 4090 y similares.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, y endpoints compatibles; no se menciona soporte GGUF ni llama.cpp.
- Latencia y throughput: no disponibles de forma numerica; el autor indica 2x mas rapido que LateOn en codificacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Racine-late | ~149M | no disponible | Late interaction (ColBERT/MaxSim) | Apache 2.0 | Hugging Face |
| LateOn | no disponible | no disponible | Late interaction | no disponible | no disponible |
| ColBERTv2 | no disponible | no disponible | Late interaction | no disponible | no disponible |

La informacion disponible solo permite comparar con LateOn en terminos de velocidad de codificacion y tokens almacenados (2x mejor para Racine-late). No hay datos suficientes para comparar parametros, contexto ni licencia de los modelos alternativos.

## Limitaciones y advertencias

- Solo soporta ingles; no es adecuado para recuperacion multilingue.
- Es un modelo de retrieval, no generativo: no puede usarse para generacion de texto, razonamiento ni agentes.
- Requiere codigo personalizado (custom-code) para cargarse en sentence-transformers, lo que puede complicar integraciones fuera de ese ecosistema.
- No se dispone de datos sobre sesgos, tasas de alucinacion (no aplica al no ser generativo) ni robustez en dominios especificos.
- La longitud de contexto no esta documentada, lo que limita la planificacion de chunking en produccion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el paper y la model card para condiciones adicionales.
- El repositorio tiene 0 descargas y fue creado recientemente, por lo que la validacion comunitaria es escasa.

## Enlaces

- Hugging Face: https://huggingface.co/Linkup-Platform/linkup-racine-late
- Modelo base: https://huggingface.co/Linkup-Platform/linkup-racine-late-pretrain
- Dataset de ajuste: https://huggingface.co/datasets/Linkup-Platform/racine-fine-tuning-filtered
- Paper (arXiv): https://arxiv.org/abs/2612.31336
- Web de Linkup: https://www.linkup.so/
- LinkedIn de Linkup: https://www.linkedin.com/company/linkup-platform/
- X de Linkup: https://x.com/Linkup_platform

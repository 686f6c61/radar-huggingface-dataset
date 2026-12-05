# allen-li1231/treehop-rag

## Resumen

TreeHop (allen-li1231/treehop-rag) es un marco ligero de reescritura de consultas a nivel de embeddings, desarrollado por allen-li1231 y presentado en el paper de arXiv 2504.20114. Su objetivo es resolver la ineficiencia computacional del paradigma de recuperacion recursiva en sistemas RAG: en lugar de usar un LLM para reescribir consultas de forma iterativa en cada salto de recuperacion multi-hop, TreeHop actualiza dinamicamente el embedding de la consulta y aplica estrategias de pruning, habilitando un flujo simplificado de "Retrieve-Embed-Retrieve".

El modelo es un afinamiento de BAAI/bge-m3 con 176,3 millones de parametros (0,18B), lo que lo hace orders de magnitud mas pequeno que los reescritores basados en LLM. Segun los autores, reduce la latencia de recuperacion entre un 92,8 % y un 97,8 % frente a enfoques iterativos con LLM, manteniendo un recall de estado del arte en benchmarks multi-hop como HotpotQA, 2WikiMultihop, MuSiQue y MultiHop-RAG. Publicado bajo licencia MIT, resulta relevante para despliegues industriales de RAG donde la latencia y el coste de la recuperacion multi-salto son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reescritor de consultas a nivel de embedding basado en BGE-m3 (transformer encoder) |
| Parametros totales | 176.300.032 (0,18B) |
| Parametros activos | no disponible (no es MoE; todos los parametros estan activos) |
| Longitud de contexto | no disponible (hereda la de BGE-m3, 8192 tokens, segun el modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base BGE-m3 es multilingue) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TreeHop se implementa como un afinamiento de BGE-m3, un codificador transformer multilingue. La innovacion central no es una arquitectura nueva, sino un mecanismo de actualizacion dinamica del embedding de consulta: en lugar de generar textualmente una consulta reescrita con un LLM en cada salto, TreeHop modifica el vector de consulta directamente en el espacio de embeddings, combinandolo con las pasajes recuperados previamente. A esto se anaden estrategias de pruning (criterios de parada por redundancia y por poda top por capa) que controlan el numero de pasajes recuperados por pregunta (k medio de unos 8-9 pasajes en dos saltos con top 5 por salto).

Los detalles sobre el numero de tokens de entrenamiento, la composicion exacta del corpus o el uso de tecnicas como RLHF/DPO no estan disponibles en la model card. El modelo se entrena sobre bases de embeddings generadas con BGE-m3 a partir de los datasets de evaluacion multi-hop (HotpotQA, 2WikiMultihop, MuSiQue, MultiHop-RAG), y el repositorio incluye scripts (init_train_vectors.py, init_multihop_rag.py) para regenerar dichas bases. La model card tampoco detalla el procedimiento de alineamiento del embedding de consulta mas alla del mecanismo descrito en el paper.

## Capacidades

- Recuperacion multi-hop (multi-salto): encadena saltos de recuperacion sin LLM, actualizando el embedding de consulta en cada iteracion.
- Reescritura de consultas a nivel de embedding: sustituye la reescritura textual iterativa por manipulacion vectorial, eliminando llamadas a LLM en el bucle de recuperacion.
- Poda y criterios de parada: control del numero de pasajes recuperados mediante criterios de redundancia y poda por capas, evitando sobrecargar el contexto del LLM generador.
- Compatibilidad con backbones de embedding intercambiables: existe una variante oficial basada en Qwen3-Embedding-0.6B (allen-li1231/treehop-rag-qwen3), lo que indica que el metodo es agnostico al codificador subyacente.
- Integracion en pipelines RAG: se expone como clase Python (InfonceModel) y se integra con un retriever MultiHopRetriever incluido en el repositorio.
- No es un modelo generativo: no produce texto de respuesta, solo mejora la etapa de recuperacion; la generacion corresponde al LLM aguas abajo.

## Casos de uso

- Sistemas RAG sobre corpora extensos con preguntas complejas: cuando una pregunta requiere combinar informacion de varios documentos (por ejemplo, "que empresa fundo el padre de X"), TreeHop encadena los saltos de recuperacion sin invocar un LLM reescritor, reduciendo coste y latencia.
- Chatbots de soporte tecnico con documentacion distribuida: las consultas de usuarios suelen requerir cruzar secciones de manuales o bases de conocimiento; la recuperacion multi-hop con k controlado (unos 8-9 pasajes) mantiene el contexto del generador acotado.
- Asistentes de analisis juridico o de cumplimiento: la variante sobre 2WikiMultihop (recall 0,782 con BGE-m3) sugiere buen manejo de preguntas que exigen seguir cadenas de referencias entre entidades y documentos.
- Investigacion sobre recuperacion multi-hop: el repositorio incluye datasets de evaluacion, bases de embeddings precalculadas y scripts de reproduccion del paper, lo que lo hace idoneo como baseline reproducible.
- Pipelines RAG de baja latencia en produccion: con una reduccion de latencia del 92,8 %-97,8 % frente a reescritores basados en LLM, es adecuado para aplicaciones industriales con requisitos de respuesta en tiempo casi real.
- Indexacion con codificadores alternativos: si la organizacion ya usa Qwen3-Embedding-0.6B, puede adoptarse la variante treehop-rag-qwen3 sin migrar la base vectorial a BGE-m3.
- Sistemas de pregunta-respuesta sobre noticias con consultas temporales o de comparacion: MultiHop-RAG incluye categorias de consulta comparativas y temporales que TreeHop procesa dentro de su protocolo de evaluacion.

## Benchmarks y rendimiento

Resultados publicados en la model card (dos saltos, top 5 por salto, umbral 0, tau 2, ambos criterios de parada; recall sobre titulos gold, en conjuntos de desarrollo bajo el protocolo de evaluacion de TreeHop):

| Dataset | Preguntas | TreeHop + BGE-m3 (recall / chain recall / k) | TreeHop + Qwen3-Embedding-0.6B (recall / chain recall / k) |
|---|---|---|---|
| HotpotQA (distractor) | 5.918 | 0,755 / 0,570 / 9,13 | 0,766 / 0,571 / 8,87 |
| 2WikiMultihop | 9.536 | 0,782 / 0,589 / 9,35 | 0,879 / 0,716 / 9,30 |
| MuSiQue | 2.417 | 0,477 / 0,201 / 8,82 | 0,538 / 0,257 / 8,42 |
| MultiHop-RAG | 816 | 0,590 / 0,215 / 8,07 | 0,652 / 0,248 / 7,48 |

Adicionalmente, los autores reportan una reduccion de latencia de recuperacion del 92,8 % al 97,8 % frente a enfoques iterativos basados en LLM (cifras del paper arXiv, obtenidas con los pesos de la rama paper-reproduction). No se incluyen en la model card comparaciones numericas directas contra otros reescritores concretos.

## Requisitos de hardware

- Memoria: minimo 32 GB de RAM (GPU Nvidia o Apple Metal); 16 GB de RAM para reproducir el paper y 64 GB para entrenamiento.
- Almacenamiento: 50 GB de espacio libre en disco (incluye datasets y bases de embeddings).
- VRAM: no disponible como cifra exacta; dado el tamano de 0,18B de parametros y el tamano del repositorio (2,3 GB), el modelo es plenamente ejecutable en GPUs de consumo (por ejemplo, RTX 3060/4060 o superiores) sin cuantizacion.
- GPU recomendadas: cualquier GPU Nvidia moderna con suficiente RAM de sistema de acompanamiento; la model card no especifica modelos concretos (A100, H100, etc.).
- Ejecucion en CPU/Apple Silicon: soportado via Apple Metal segun los requisitos indicados.
- Despliegue: el modelo se carga con la libreria propia treehop-rag (clase InfonceModel mediante from_pretrained de Hugging Face); no se mencionan vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo. La integracion se realiza via el retriever MultiHopRetriever del repositorio.
- Latencia y throughput: los autores reportan 92,8 %-97,8 % menos latencia de recuperacion que los enfoques iterativos con LLM; no se publican cifras absolutas de latencia en la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | Latencia relativa | Licencia |
|---|---|---|---|---|
| TreeHop (BGE-m3) | 0,18B | Reescritor de consulta a nivel de embedding para multi-hop | Baseline del metodo (92,8 %-97,8 % mas rapido que LLM iterativo, segun autores) | MIT |
| TreeHop + Qwen3-Embedding-0.6B (treehop-rag-qwen3) | ~0,6B (backbone) | Misma tecnica sobre Qwen3-Embedding | Similar; recall superior en 2WikiMultihop (0,879 vs 0,782) | no disponible en la ficha |
| Reescritores iterativos basados en LLM (IRCoT y similares) | Miles de millones | Reescritura textual de consultas con LLM por salto | Mucho mas lentos (referencia del 92,8 %-97,8 % de reduccion) | no disponible |

Nota: la model card no proporciona fichas comparativas detalladas de alternativas concretas (parametros, contexto y licencias de los reescritores LLM usados como referencia en el paper), por lo que la comparacion se limita a lo declarado por los autores.

## Limitaciones y advertencias

- No es un modelo generativo: no responde preguntas ni genera texto; un pipeline TreeHop necesita un LLM aguas abajo para producir la respuesta final.
- Los resultados de benchmark se calculan bajo el protocolo propio de TreeHop, que excluye las preguntas de tipo comparacion (HotpotQA y 2WikiMultihop "comparison"; en MultiHop-RAG, comparison_query, temporal_query y null_query), por lo que el rendimiento en esos tipos de consulta no esta documentado.
- El chain recall en MuSiQue (0,201) y MultiHop-RAG (0,215) es modesto: en muchos casos no se recuperan todos los pasajes gold de la cadena, lo que puede degradar la calidad de respuesta final.
- Al ser un afinamiento de BGE-m3, esta ligado a la calidad y al espacio de embeddings del modelo base; usarlo con otros codificadores requiere la variante correspondiente (por ejemplo, treehop-rag-qwen3).
- Sesgos: hereda los sesgos del modelo base BGE-m3 y de los datasets de entrenamiento (HotpotQA, 2WikiMultihop, MuSiQue, MultiHop-RAG), sin auditoria de sesgos documentada en la model card.
- Riesgo de alucinacion: no aplica directamente al modelo (no genera texto), pero una recuperacion imperfecta en cadenas multi-hop puede inducir alucinaciones en el LLM generador.
- Idiomas: no especificados en la ficha; los benchmarks son en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia MIT: sin restricciones de uso comercial, aunque conviene revisar la licencia del modelo base BGE-m3 para el pipeline completo.
- Advertencia de los autores: las cifras de latencia del paper se obtuvieron con los pesos de la rama paper-reproduction; los resultados con los pesos de la rama principal pueden diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allen-li1231/treehop-rag
- Paper TreeHop (arXiv 2504.20114): https://arxiv.org/abs/2504.20114
- Paper BGE-M3 (arXiv 2402.03216): https://arxiv.org/abs/2402.03216
- Paper MultiHop-RAG (arXiv 2401.15391): https://arxiv.org/abs/2401.15391
- Variante con Qwen3-Embedding-0.6B: https://huggingface.co/allen-li1231/treehop-rag-qwen3
- Modelo base BGE-m3: https://huggingface.co/BAAI/bge-m3
- Datos de entrenamiento y evaluacion (Google Drive): https://drive.google.com/drive/folders/1xW6uTl1WfqpcAdSVymf3EVjyAnjE9Lbh

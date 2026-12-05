# chunsu1002/ruri-v3-reranker-310m-rag-rr001w

## Resumen

ruri-v3-reranker-310m-rag-rr001w es un modelo de reranking (cross-encoder) para recuperacion aumentada por generacion (RAG), desarrollado por el usuario chunsu1002 a partir del modelo base cl-nagoya/ruri-v3-reranker-310m. Se trata de un ajuste fino orientado a la tarea de reordenacion de pasajes en japones, entrenado con datos de cuatro corpus de control de calidad (JEMHopQA, JSQuAD/JGLUE, JaQuAD y TyDi QA) y fusionado con los pesos originales mediante un promedio ponderado al 50 por ciento.

El modelo conserva exactamente la misma estructura que el original: un cross-encoder basado en la arquitectura ModernBERT con una unica salida escalar de relevancia. Cuenta con 315.203.329 parametros totales y un repositorio de 1,3 GB en formato safetensors. Su proposito es servir como segunda etapa de recuperacion en pipelines RAG en japones, donde un retriever inicial (por ejemplo, un modelo bi-encoder) propone candidatos y este reranker los reordena por relevancia real respecto a la consulta.

Es relevante porque demuestra un patron de bajo coste para especializar rerankers multilingues en dominios concretos: partir de un modelo de 310M ya entrenado, ajustarlo con pares consulta-pasaje de alta calidad y promediar pesos para evitar sobreajuste al conjunto de entrenamiento. La licencia Apache 2.0 facilita su adopcion en produccion, aunque el soporte linguistico efectivo esta acotado al japones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (cross-encoder, salida unica) |
| Parametros totales | 315.203.329 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (entrenado sobre corpus japoneses; no se declaran otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder construido sobre ModernBERT, una arquitectura transformer encoder con mejoras de eficiencia respecto a BERT clasico (atencion con rotatory positional embeddings, capas alternas de atencion local y global). Recibe un par consulta-pasaje como entrada unica y produce una puntuacion escalar de relevancia, lo que permite reordenar candidatos de un retriever previo. La estructura es identica a la del modelo base cl-nagoya/ruri-v3-reranker-310m, por lo que es compatible con los mismos pipelines de inferencia.

El entrenamiento consistio en un ajuste fino sobre el checkpoint revision 2c23c61a90583f0348880a2ffb2d7fd29e2d14f1 del modelo base, utilizando pares consulta-pasaje derivados de JEMHopQA, JSQuAD/JGLUE, JaQuAD y el subconjunto japones de TyDi QA, ademas de un conjunto de chunks distribuidos procedentes de Wikipedia en japones. Los datos se filtraron y convirtieron a pares de relevancia. El checkpoint final (ckpt_e025w, ejecucion rr001w) se fusiono con los pesos originales mediante model merging con pesos 0,50/0,50, una tecnica habitual para reducir el olvido catastrofico y estabilizar el rendimiento respecto al modelo de partida. No se detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables en un cross-encoder de reranking).

## Capacidades

- Reranking de pasajes en japones: puntua la relevancia de un par consulta-pasaje y permite reordenar los candidatos devueltos por un retriever.
- Cross-encoding de pares: procesa consulta y pasaje conjuntamente, capturando interacciones finas que un bi-encoder no modela.
- Integracion en pipelines RAG en dos etapas: recuperacion inicial con bi-encoder y reordenacion con este modelo.
- Compatibilidad estructural con el modelo base: puede sustituir directamente a cl-nagoya/ruri-v3-reranker-310m en codigo existente.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de una sola salida.
- Capacidad multilingue limitada: el entrenamiento se realizo exclusivamente sobre corpus japoneses, por lo que su rendimiento fuera del japones no esta garantizado.

## Casos de uso

- Busqueda documental interna en japones: reordenar los resultados de un motor de busqueda vectorial sobre documentacion corporativa, mejorando la precision de los primeros puestos antes de pasarlos al LLM generador.
- Atencion al cliente con base de conocimiento: en un pipeline RAG japones, usar el reranker para seleccionar los articulos de ayuda mas relevantes y reducir respuestas incorrectas del modelo generativo.
- Preguntas sobre Wikipedia japonesa: el modelo se entreno con chunks de Wikipedia en japones, por lo que es adecuado para sistemas de QA abierto sobre ese corpus.
- Recuperacion en dominios cientificos y enciclopedicos: los pares de JEMHopQA y TyDi QA aportan senal para consultas de tipo multi-hop y de respuesta extractiva.
- Filtrado de candidatos en pipelines de alto volumen: con 310M parametros, el coste por par es bajo frente a rerankers de mayor tamano, lo que permite reordenar decenas de candidatos por consulta en produccion.
- Evaluacion y experimentacion academica: util como referencia en cursos y proyectos de RAG (el autor lo publica como entrega de un curso de LLM), y como punto de partida para ajustes adicionales con licencia Apache 2.0.
- Sistemas de recomendacion de contenido textual: reordenar articulos o fragmentos candidatos segun su afinidad con una consulta o perfil de usuario en japones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de evaluacion (nDCG, MRR, MAP) ni comparaciones con el modelo base o con alternativas.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 315M parametros; en fp32 ocupa aproximadamente 1,3 GB, en fp16 unos 0,65 GB y en int8 alrededor de 0,33 GB. La memoria adicional depende del tamano de lote y de la longitud de secuencia.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para inferencia en fp16 con lotes moderados; A100, H100, L4 o RTX 4090 ofrecen mayor throughput para lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 o incluso en CPU para volumenes bajos.
- Opciones de despliegue: al ser un cross-encoder con salida escalar, se integra mejor mediante sentence-transformers, Text Embeddings Inference (TEI), o cargandolo con transformers y un pipeline de clasificacion; llama.cpp y Ollama estan orientados a modelos generativos y no son la via natural para este modelo.
- Latencia y throughput: no disponibles en la informacion proporcionada; dependeran del hardware, la longitud de los pares y el tamano de lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ruri-v3-reranker-310m-rag-rr001w | 315M | no disponible | Cross-encoder ModernBERT | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-reranker-310m (base) | ~310M | no disponible | Cross-encoder ModernBERT | Apache 2.0 | Hugging Face |
| BAAI/bge-reranker-v2-m3 | ~568M | no disponible | Cross-encoder multilingue | Apache 2.0 | Hugging Face |
| jinaai/jina-reranker-v2-base-multilingual | ~278M | no disponible | Cross-encoder multilingue | CC BY-NC 4.0 (no comercial) | Hugging Face |

El modelo se posiciona como una especializacion japonesa del reranker de cl-nagoya, con la ventaja de mantener la licencia Apache 2.0 frente a alternativas multilingues con restricciones no comerciales. No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre corpus japoneses de QA (Wikipedia, JGLUE, JaQuAD, TyDi QA), puede heredar sesgos de cobertura y estilo de esas fuentes, con menor robustez ante dominios muy distintos (legal, medico, conversacional informal).
- Alucinacion: al ser un modelo discriminativo no genera texto, pero una puntuacion de relevancia mal calibrada puede llevar al LLM generador a responder con pasajes irrelevantes.
- Limitaciones de idioma: el entrenamiento es exclusivamente en japones; el rendimiento en castellano u otros idiomas no esta garantizado ni documentado.
- Contexto: no se especifica la longitud maxima de secuencia soportada, lo que es un riesgo para pasajes largos en produccion.
- Licencia: Apache 2.0 permite uso comercial, pero los datos de entrenamiento incluyen corpus con licencias CC BY-SA 4.0 y CC BY-SA 3.0 (JEMHopQA, JSQuAD/JGLUE, JaQuAD), lo que puede requerir revision legal si se redistribuye el modelo o se usa en contextos donde apliquen esas condiciones.
- Modelo de nicho: con 116 descargas y 0 likes en el momento de la consulta, carece de validacion comunitaria amplia; conviene evaluarlo en el dominio propio antes de desplegarlo.
- Fusion de pesos: el promedio 50/50 con el modelo base puede diluir parte de la especializacion adquirida en el ajuste fino; no se documenta una comparacion con el checkpoint sin fusionar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/chunsu1002/ruri-v3-reranker-310m-rag-rr001w
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- JEMHopQA: https://github.com/aiishii/JEMHopQA
- JSQuAD / JGLUE: https://github.com/yahoojapan/JGLUE
- JaQuAD: https://github.com/SkelterLabsInc/JaQuAD
- TyDi QA: https://github.com/google-research-datasets/tydiqa
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Licencia CC BY-SA 3.0: https://creativecommons.org/licenses/by-sa/3.0/

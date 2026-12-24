# mradermacher/sabi-noema-1.5-Heretic-GGUF

## Resumen

sabi-noema-1.5-Heretic-GGUF es una coleccion de cuantizaciones en formato GGUF del modelo cleyesode/sabi-noema-1.5-Heretic, publicada por mradermacher. El modelo original es una variante "heretic" (abliterada o decensurada) orientada a agentes, programacion y uso de herramientas, con atencion hibrida y soporte conversacional. Segun los metadatos del Hub, los pesos completos suman 26.895.998.464 parametros (aproximadamente 26,9 mil millones).

La relevancia de esta ficha radica en que ofrece cuantizaciones estaticas que van desde Q2_K (11,2 GB) hasta Q8_0 (28,7 GB), lo que permite ejecutar un modelo de casi 27 mil millones de parametros en hardware de consumo y en servidores economicos. El modelo esta etiquetado como multilingue solo en ingles (en), bajo licencia Apache 2.0, e incluye ficheros auxiliares mmproj para entrada multimodal.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | transformer con atencion hibrida (segun etiqueta hybrid-attention); detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q2_K, Q3_K_S, Q3_K_M, Q3_K_L, Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0, ademas de mmproj-Q8_0 y mmproj-f16 |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (ademas, modelo base en formato Hugging Face/transformers) |

## Arquitectura y entrenamiento

La model card del repositorio cuantizado no detalla la arquitectura interna mas alla de las etiquetas: atencion hibrida (hybrid-attention), orientacion agentica, uso de herramientas y programacion. Los parametros totales publicados en los metadatos del Hub son 26.895.998.464. La presencia de ficheros mmproj (multi-modal supplement) sugiere capacidad de procesamiento multimodal, aunque no se especifica que modalidades ni como se integran.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO ni sobre innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). El sufijo "Heretic" y las etiquetas uncensored, decensored y abliterated indican que se ha aplicado alguna tecnica de eliminacion o supresion de rechazos (abliteration) sobre el modelo base, pero los detalles del procedimiento no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles.
- Razonamiento agentico y flujos de multiples pasos (etiqueta agentic).
- Programacion y generacion de codigo (etiqueta coding).
- Uso de herramientas y llamada a funciones (etiqueta tool-use).
- Capacidad multimodal aparente mediante ficheros mmproj (tipo de modalidades no especificado).
- Comportamiento "decensurado" o sin rechazos por contenido, derivado del proceso heretic/abliterated.
- Soporte multilingue limitado al ingles.

## Casos de uso

- Asistente de programacion en local: con cuantizaciones Q4_K_M (16,9 GB) o Q5_K_M (19,5 GB) el modelo puede generar y revisar codigo en entornos sin conexion, integrandose en editores o CLIs mediante backends GGUF.
- Agentes autonomos con uso de herramientas: la orientacion agentic y tool-use permite construir pipelines donde el modelo decide que funciones invocar (APIs, busquedas, scripts) en tareas multi-paso.
- Automatizacion de tareas conversacionales internas: el modelo puede gestionar dialogos multi-turno en ingles para soporte interno o asistencia documental, desplegado con llama.cpp o Ollama en servidores propios.
- Procesamiento multimodal en local: los ficheros mmproj-Q8_0 (0,7 GB) y mmproj-f16 (1,0 GB) permiten cargar componentes multimodales junto al modelo para tareas que combinen texto e imagenes, si el backend lo soporta.
- Entornos de investigacion con requisitos de contenido permisivo: la naturaleza heretic/abliterated es adecuada para estudios sobre comportamiento de modelos sin filtros de rechazo, siempre con las cautelas eticas correspondientes.
- Despliegue en hardware de consumo con cuantizaciones agresivas: Q2_K (11,2 GB) o Q3_K_S (12,2 GB) permiten ejecutar el modelo en GPU consumer de 12-16 GB de VRAM o en CPU con RAM suficiente, a costa de calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre aproximadamente 11,2 GB (Q2_K) y 28,7 GB (Q8_0); Q4_K_M ocupa 16,9 GB y Q5_K_M 19,5 GB. A estos valores hay que sumar el espacio de contexto KV-cache y, si se usa, el mmproj (0,7-1,0 GB).
- GPU recomendadas: A100 40/80 GB, H100 o L40S para Q8_0 y Q6_K con contexto amplio; RTX 4090 (24 GB) puede ejecutar hasta Q6_K (22,2 GB) con margen limitado.
- GPU de consumo: RTX 3090/4090 (24 GB) admiten Q4_K_M, Q5_K_M y Q6_K; GPU de 16 GB (RTX 4080, 4060 Ti 16 GB) admiten Q4_K_S (15,7 GB) con contexto reducido; GPU de 12 GB solo con Q2_K o Q3_K_S.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y otros backends compatibles con GGUF; los ficheros mmproj requieren backends con soporte multimodal (por ejemplo, llama.cpp con soporte de vision, segun la documentacion del proyecto).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sabi-noema-1.5-Heretic-GGUF (este) | 26,9 mil millones | no disponible | Apache 2.0 | GGUF en HF | Cuantizaciones Q2_K a Q8_0, etiquetas heretic y agentic, solo ingles |
| cleyesode/sabi-noema-1.5-Heretic | 26,9 mil millones | no disponible | Apache 2.0 | Hugging Face (pesos completos) | Modelo base sin cuantizar |
| Alternativas GGUF de ~27B con licencia Apache/permitiva | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

No hay datos de benchmarks ni comparativas publicadas en la informacion disponible, por lo que no es posible realizar una comparacion cuantitativa fiable con otros modelos.

## Limitaciones y advertencias

- Solo soporta ingles; no hay declaracion de soporte para castellano ni otros idiomas.
- Longitud de contexto no especificada: hay que verificarla en el modelo base antes de usarlo en tareas con ventanas largas.
- El proceso heretic/abliteration suele degradar ligeramente el rendimiento en tareas de seguridad y puede aumentar el riesgo de respuestas inapropiadas o sesgadas; requiere evaluacion propia antes de produccion.
- Riesgo de alucinacion inherente a los modelos de lenguaje, sin datos de mitigacion publicados.
- Las cuantizaciones muy bajas (Q2_K, Q3_K_S) reducen la calidad; para produccion se recomienda Q4_K_M o superior.
- La licencia Apache 2.0 permite uso comercial, pero el modelo derivado "heretic" puede plantear cuestiones eticas y de responsabilidad en aplicaciones orientadas a usuarios finales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un artefacto recien publicado sin validacion comunitaria.
- No se ofrecen cuantizaciones ponderadas/imatrix por parte de este autor en el momento de la publicacion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/mradermacher/sabi-noema-1.5-Heretic-GGUF
- Modelo base: https://huggingface.co/cleyesode/sabi-noema-1.5-Heretic
- Listado de cuantizaciones: https://hf.tst.eu/model#sabi-noema-1.5-Heretic-GGUF
- Guia de uso de ficheros GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
- Grafica comparativa de cuantizaciones (ikawrakow): https://www.nethype.de/huggingface_embed/quantpplgraph.png
- Notas sobre cuantizaciones (Artefact2): https://gist.github.com/Artefact2/b5f810600771265fc1e39442288e8ec9
- Peticiones de cuantizacion del autor: https://huggingface.co/mradermacher/model_requests
- nethype GmbH: https://www.nethype.de/

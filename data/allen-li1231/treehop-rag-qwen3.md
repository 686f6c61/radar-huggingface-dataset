# allen-li1231/treehop-rag-qwen3

## Resumen

TreeHop para Qwen3-Embedding-0.6B es un reescritor de consultas a nivel de embedding disenado para recuperacion multi-salto (multi-hop retrieval). Lo desarrolla Zhonghao Li y colaboradores (Universidad de Ciencia y Tecnologia de Hong Kong y afiliados) y se publica en el repositorio de Hugging Face de allen-li1231. En lugar de pedir a un LLM que reescriba la consulta en lenguaje natural, TreeHop actualiza directamente el vector de consulta a partir del pasaje recuperado, creando un bucle "Retrieve-Embed-Retrieve" que evita el coste y la latencia de una llamada generativa en cada salto.

El checkpoint parte de Qwen/Qwen3-Embedding-0.6B y anade un modulo de reescritura de 176,3 millones de parametros (dos compuertas, update y forget, cada una con tres capas de atencion apiladas, gating sigmoide y RMSNorm en los bloques MLP). Es relevante porque demuestra que la reescritura de consultas para RAG multi-salto puede hacerse a nivel de embedding con un modelo ligero, superando a la variante BGE-m3 del mismo metodo en tres de los cuatro benchmarks evaluados.

La version de diciembre de 2026 incorpora un objetivo de embedding-matching durante el entrenamiento que mejora el recall y el chain recall en HotpotQA, 2WikiMultihop y MuSiQue con menos pasajes recuperados por pregunta. La licencia es MIT, lo que facilita su integracion en pipelines de recuperacion comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Reescritor de consultas a nivel de embedding sobre Qwen3-Embedding-0.6B; dos compuertas (update y forget) con tres capas de atencion apiladas cada una, gating sigmoide y RMSNorm en bloques MLP |
| Parametros totales | 176.300.032 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (heredados de Qwen3-Embedding-0.6B, no especificados en la model card) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria treehop-rag, con pytorch_model_hub_mixin) |

## Arquitectura y entrenamiento

TreeHop no es un modelo generativo: es un modulo que transforma el embedding de la consulta actual usando la informacion del pasaje recuperado. La arquitectura replica la del release BGE-m3: una compuerta de actualizacion (update gate) y otra de olvido (forget gate), cada una con tres capas de atencion apiladas, activacion sigmoide y RMSNorm en los bloques MLP. El checkpoint se carga con el codigo actual del repositorio, en el que esos bloques MLP usan RMSNorm.

El entrenamiento usa los conjuntos de entrenamiento de HotpotQA, 2WikiMultihop y MuSiQue con tres objetivos simultaneos en cada estado: una perdida InfoNCE hacia los siguientes pasajes dorados (enmascarando los ya recuperados en la rama), una destilacion hacia un profesor LLM (plantillas mas reescrituras de Qwen3.5-9B, conservadas solo si recuperan la evidencia faltante, convertidas en distribucion objetivo sobre pasajes candidatos con temperatura 0,10 y temperatura de estudiante 0,15) y una perdida de embedding-matching que acerca la siguiente consulta de TreeHop al embedding de la reescritura aceptada del profesor (peso 512 sobre el error cuadratico medio por coordenada de los dos vectores unitarios, equivalente a uno menos su similitud coseno). Se entreno con tasa de aprendizaje 1e-4, tamano de lote 160 y 5 epocas; los estados de entrenamiento se balancean por pregunta dentro de cada dataset y la cuota de cada dataset es proporcional a la raiz cuadrada de su numero de preguntas. La semilla es 1307 y el checkpoint se selecciono entre las epocas por el recall medio de dos saltos sobre subconjuntos de desarrollo de hasta 2.000 preguntas.

## Capacidades

- Reescritura de consultas a nivel de embedding para recuperacion multi-salto (dos o mas saltos).
- Recuperacion iterativa con criterios de parada: poda de redundancia y poda por capas (layer-wise top pruning).
- Funciona con bases de pasajes embebidas mediante Qwen3-Embedding-0.6B con el formato `Title: {title}\nContext: {text}` tras la normalizacion de texto de TreeHop.
- Integracion con el componente `MultiHopRetriever` del paquete `passage_retrieval`.
- No realiza generacion de texto, tool calling, razonamiento generativo ni vision; su funcion es exclusivamente de recuperacion.
- Capacidades multilingues: no disponibles de forma explicita en la model card.

## Casos de uso

- Preguntas multi-salto en dominios documentales: el modelo encadena dos recuperaciones actualizando el embedding de la consulta con la evidencia del primer salto, util para preguntas que requieren combinar dos pasajes distintos (por ejemplo, comparar dos eventos reportados en fuentes separadas).
- RAG sobre bases de conocimiento con preguntas de comparacion y temporales: con la configuracion de dos saltos, top 5 por salto y poda de redundancia, se obtiene un recall de 0,648 en MultiHop-RAG, adecuado para asistentes que necesitan evidencia de varias fuentes.
- Verificacion de hechos con evidencia encadenada: la recuperacion por saltos permite localizar primero una entidad y despues el pasaje que la relaciona con la afirmacion a verificar.
- Busqueda empresarial sobre documentacion interna: al ser un modulo ligero (176,3 M de parametros) puede desplegarse junto al indice vectorial sin coste de inferencia generativa por salto.
- Pipelines de atencion al cliente con base documental: reduce la latencia frente a reescrituras con LLM, ya que sustituye la llamada generativa por una pasada de embedding.
- Investigacion en recuperacion de informacion: sirve como referencia reproducible del metodo TreeHop sobre embeddings Qwen3, con pesos anteriores disponibles en la revision `f55f7bb` para comparaciones controladas.
- Evaluacion de sistemas RAG: util para medir el impacto de la reescritura de consultas en el recall de evidencia antes de la generacion.

## Benchmarks y rendimiento

Resultados con dos saltos, top 5 por salto, umbral 0, tau 2 y ambos criterios de parada, sobre los conjuntos de desarrollo del protocolo de TreeHop (excluye preguntas de comparacion en HotpotQA y 2WikiMultihop, y `comparison_query`, `temporal_query` y `null_query` en MultiHop-RAG). Recall es la proporcion de titulos de soporte recuperados; chain recall, la proporcion de preguntas con todos sus titulos dorados recuperados; k es el numero medio de pasajes recuperados por pregunta.

| Dataset | Preguntas | TreeHop + Qwen3-Embedding-0.6B (recall / chain recall / k) | TreeHop + BGE-m3 (recall / chain recall / k) |
|---|---|---|---|
| HotpotQA (distractor) | 5.918 | 0,779 / 0,595 / 8,60 | 0,755 / 0,570 / 9,13 |
| 2WikiMultihop | 9.536 | 0,892 / 0,746 / 9,27 | 0,782 / 0,589 / 9,35 |
| MuSiQue | 2.417 | 0,547 / 0,260 / 8,13 | 0,477 / 0,201 / 8,82 |
| MultiHop-RAG | 816 | 0,648 / 0,237 / 7,26 | 0,590 / 0,215 / 8,07 |

Frente a la revision anterior `f55f7bb` (misma semilla y receta sin el objetivo de embedding-matching: 0,766 / 0,571, 0,879 / 0,716, 0,538 / 0,257 y 0,652 / 0,248), el recall y el chain recall suben en HotpotQA, 2WikiMultihop y MuSiQue con menos pasajes recuperados, y bajan ligeramente en MultiHop-RAG.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 176,3 M de parametros en precision completa (fp32) el peso ronda los 0,7 GB, y en fp16/bf16 unos 0,35 GB, sin contar el indice vectorial ni los embeddings de pasajes.
- GPU recomendadas: no especificadas en la model card; por tamano, cualquier GPU con al menos 2-4 GB libres deberia bastar para el modelo, aunque el cuello de botella real es el indice de embeddings de la base de pasajes.
- Cabe en GPU de consumo: si, por el tamano del checkpoint; el autor menciona ejecucion del indice en `cuda` o en CPU sobre Apple Metal (`index_device="cuda"` o `cpu`).
- Opciones de despliegue: paquete `treehop-rag` con `MultiHopRetriever`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no es un modelo generativo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Contexto | Licencia | Recall HotpotQA / 2WikiMultihop / MuSiQue / MultiHop-RAG |
|---|---|---|---|---|---|
| treehop-rag-qwen3 | 176,3 M | Reescritura a nivel de embedding sobre Qwen3-Embedding-0.6B | no disponible | MIT | 0,779 / 0,892 / 0,547 / 0,648 |
| treehop-rag (BGE-m3) | no disponible | Reescritura a nivel de embedding sobre BGE-m3 | no disponible | MIT (segun repositorio del autor) | 0,755 / 0,782 / 0,477 / 0,590 |
| Reescritura con LLM generativo | variable (miles de millones) | Reescritura de consulta en lenguaje natural con LLM | depende del LLM | depende del LLM | no disponible en la informacion proporcionada |

## Limitaciones y advertencias

- Solo funciona con bases de pasajes embebidas con Qwen3-Embedding-0.6B y el formato de texto de TreeHop; las bases de BGE-m3 del repositorio principal no son compatibles.
- Requiere el codigo actual del repositorio (bloques MLP con RMSNorm); cargar el checkpoint con versiones anteriores del codigo puede fallar.
- Los resultados excluyen preguntas de comparacion en HotpotQA y 2WikiMultihop y ciertos tipos de consulta en MultiHop-RAG, por lo que el rendimiento en esos casos no esta medido.
- El chain recall en MuSiQue (0,260) y MultiHop-RAG (0,237) es bajo: el modelo recupera evidencia parcial en muchos casos.
- No es un modelo generativo: no produce respuestas, solo actualiza embeddings de consulta; cualquier respuesta final requiere un generador aparte.
- La model card no documenta sesgos, idiomas soportados ni comportamiento fuera del dominio de entrenamiento (HotpotQA, 2WikiMultihop, MuSiQue).
- Riesgo de alucinacion no aplicable al modelo en si, pero la recuperacion incompleta puede inducir respuestas erroneas en el generador que consuma sus pasajes.
- Licencia MIT: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3-Embedding-0.6B.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/allen-li1231/treehop-rag-qwen3
- Version BGE-m3 del metodo: https://huggingface.co/allen-li1231/treehop-rag
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Paper (arXiv 2504.20114): https://arxiv.org/abs/2504.20114

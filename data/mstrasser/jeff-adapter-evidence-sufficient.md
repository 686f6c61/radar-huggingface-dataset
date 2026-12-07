# mstrasser/jeff-adapter-evidence-sufficient

## Resumen

jeff-adapter-evidence-sufficient es un adaptador LoRA (PEFT) publicado por el usuario mstrasser sobre el modelo base mstrasser/jeff-base v1.4, un fine-tune de Qwen3.5-0.8B descrito por el autor como un modelo de decisión abierto y pequeno. El adaptador resuelve un problema muy concreto dentro de pipelines RAG: determinar si los pasajes recuperados bastan para responder a una pregunta, si son insuficientes o si se contradicen entre sí. Devuelve una de tres etiquetas (sufficient, insufficient, conflicting) con una probabilidad calibrada en un único forward pass, sin generar texto que haya que parsear.

Su relevancia actual radica en que sustituye heuristicas fragiles (umbrales de similitud, rerankers genericos) por un clasificador especifico de suficiencia de evidencia, con umbral de confianza y metricas de calibracion publicadas. El adaptador es diminuto (repo de 0,1 GB), se distribuye con licencia Apache 2.0 y esta pensado para integrarse en el motor Jeff (SDK Python, servidor y API remota).

La informacion disponible no detalla el numero exacto de parametros del adaptador ni del modelo base; el autor solo indica que jeff-base es un fine-tune de Qwen3.5-0.8B, por lo que el tamano del base ronda los 0,8 mil millones de parametros. El adaptador esta entrenado y evaluado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (jeff-base v1.4, fine-tune de Qwen3.5-0.8B) |
| Parametros totales | no disponible (adaptador LoRA; base de ~0,8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador es un modulo LoRA acoplado a jeff-base v1.4, un modelo de decision que, dada una situacion y una pregunta con opciones nombradas, devuelve una probabilidad calibrada por opcion en un solo forward pass. En este caso la funcion concreta es `jeff.retrieval.evidence-sufficient.sufficient`, una clasificacion de tres clases (sufficient, insufficient, conflicting) que recibe como contexto la pregunta y como entrada la lista de pasajes recuperados. El motor rechaza adaptadores entrenados sobre otra revision del base, de modo que este adaptador solo carga sobre jeff-base en la revision v1.4.

El autor indica que el adaptador se entreno el 2026-10-25, pero no publica el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La evaluacion se realizo sobre HotpotQA (2.000 filas, benchmark publico con etiquetas humanas), un test interno generado por el mismo generador que los datos de entrenamiento (2.000 filas) y un test interno en dominios no vistos durante el entrenamiento (2.000 filas). La innovacion principal no es arquitectonica sino de calibracion: el modelo expone un umbral de confianza (0,499) con precision y cobertura medidas sobre un conjunto de calibracion de 2.000 filas.

## Capacidades

- Clasificacion de suficiencia de evidencia en tres clases: sufficient, insufficient y conflicting.
- Deteccion de contradicciones entre pasajes cuando dos textos dan valores distintos para el mismo dato, mismo sujeto y mismo periodo.
- Razonamiento multi-pasaje: puede considerar suficiente la evidencia cuando la respuesta requiere combinar dos o mas pasajes (por ejemplo, uno que nombra al proveedor y otro que da la cifra).
- Distincion de sujeto y periodo: hechos sobre un sujeto distinto (aunque tenga nombre parecido) o sobre otro periodo no cuentan como evidencia valida.
- Deteccion de ausencia explicita de datos: un pasaje que afirma que un detalle aun no se conoce no se considera evidencia suficiente.
- Salida de probabilidad calibrada por clase en un unico forward pass, sin generacion de texto.
- Integracion via SDK Python (modo local y remoto) y API HTTP.
- No genera respuestas: solo evalua la evidencia.
- Capacidades multilingues: no disponibles; solo ingles.

## Casos de uso

- Control de calidad en pipelines RAG: antes de invocar al modelo generador, el adaptador decide si los pasajes recuperados bastan. Si la etiqueta es sufficient, se genera la respuesta; si es insufficient, se relanza la busqueda con otra consulta o se amplia el top-k.
- Deteccion de contradicciones documentales: en bases de conocimiento con varias fuentes (manuales de producto, normativas, fichas tecnicas), el adaptador marca como conflicting los casos en que dos pasajes discrepan sobre el mismo dato, lo que permite enrutar a revision humana.
- Enrutado de consultas en atencion al cliente: con el umbral de confianza de 0,499 y una precision reportada del 99,4% sobre respuestas confiadas, el sistema puede decidir entre responder automaticamente, escalar a un agente o pedir aclaracion al usuario.
- Verificacion de respuestas en dominios regulados: en escenarios donde una respuesta incorrecta tiene coste alto (garantias, seguros, cumplimiento normativo), el adaptador actua como compuerta de evidencia antes de mostrar la respuesta al usuario final.
- Evaluacion offline de sistemas de recuperacion: permite medir la calidad de un retriever no solo por relevancia sino por suficiencia, comparando configuraciones de chunking, embeddings o reranking sobre el mismo corpus.
- Filtrado de ruido en busquedas multi-documento: cuando el retriever devuelve pasajes sobre productos o periodos parecidos pero no equivalentes, el adaptador descarta los que no corresponden al sujeto o periodo preguntado.
- Automatizacion de flujos de investigacion: en asistentes que consultan varias fuentes, el adaptador indica cuando conviene seguir buscando antes de sintetizar, reduciendo alucinaciones por evidencia incompleta.

## Benchmarks y rendimiento

| Test | Filas | Precision (accuracy) |
|---|--:|--:|
| HotpotQA (benchmark publico con etiquetas humanas) | 2.000 | 93,0% |
| Test interno (generador) | 2.000 | 98,4% |
| Test interno en dominios no vistos en entrenamiento (generador) | 2.000 | 98,5% |

| Funcion | Umbral | Precision | Cobertura | Filas de calibracion |
|---|--:|--:|--:|--:|
| `sufficient` | 0,499 | 99,4% | 100,0% | 2.000 |

El autor advierte que los tests internos proceden del mismo generador que los datos de entrenamiento y, por tanto, miden menos que un benchmark publico o un conjunto de documentos reales. La metrica de precision se refiere a la proporcion de respuestas confiadas que resultaron correctas, y la cobertura a la proporcion de respuestas que superaron el umbral.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repo del adaptador ocupa 0,1 GB; el modelo base es un fine-tune de Qwen3.5-0.8B, por lo que en fp16 el base ronda 1,6 GB y en cuantizaciones de 8 bits o 4 bits cabe holgadamente en GPUs de consumo.
- GPU recomendadas: al tratarse de un modelo de ~0,8B, cualquier GPU consumer reciente (RTX 3060 12 GB, RTX 4060 Ti, RTX 4090) es suficiente; para despliegues en servidor, A100 o H100 no son necesarias salvo por agregacion de carga.
- Cabe en GPU consumer: si, segun el tamano del base (0,8B). El autor no publica requisitos oficiales.
- Opciones de despliegue: el adaptador se carga a traves del motor Jeff (SDK Python, modo local o API remota en api.jeffhub.ai). No se documenta soporte para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El diseno de un unico forward pass sin generacion de texto sugiere latencia baja, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| jeff-adapter-evidence-sufficient | LoRA sobre jeff-base (Qwen3.5-0.8B) | adaptador + ~0,8B base | no disponible | Clasificacion de suficiencia de evidencia (3 clases) | Apache 2.0 | Hugging Face, SDK Jeff |
| Rerankers genericos (p. ej. cross-encoders tipo bge-reranker) | Cross-encoder | variable (decenas a cientos de millones) | variable | Ranking de relevancia, no suficiencia | variable | Hugging Face, amplia adopcion |
| LLM generador con prompt de verificacion | Decoder-only | miles de millones | variable | Verificacion mediante generacion de texto | variable | Amplia |
| Clasificadores NLI (p. ej. DeBERTa NLI) | Encoder | cientos de millones | 512 tokens tipicamente | Inferencia textual (entailment/contradiction) | variable | Hugging Face |

La comparacion cuantitativa con alternativas no esta disponible en la informacion proporcionada. La diferencia conceptual frente a rerankers y clasificadores NLI es que este adaptador distingue explicitamente entre evidencia insuficiente y contradictoria, y devuelve probabilidades calibradas con umbral y cobertura medidos.

## Limitaciones y advertencias

- Solo evalua evidencia; no genera respuestas. No debe usarse como modelo generativo.
- Entrenado y evaluado unicamente en ingles; el rendimiento en otros idiomas no esta documentado.
- Los tests internos proceden del mismo generador que los datos de entrenamiento, lo que puede sobreestimar el rendimiento real; el dato mas fiable es el 93,0% en HotpotQA.
- El adaptador solo carga sobre jeff-base en la revision v1.4; el motor rechaza otras revisiones, lo que limita la portabilidad.
- Requiere el ecosistema Jeff (SDK Python, motor y, en modo remoto, clave de API); no se documenta compatibilidad con stacks de inferencia estandar.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si puede clasificar erroneamente la suficiencia si los pasajes contienen ambiguedades de sujeto o periodo no cubiertas en entrenamiento.
- Sesgos conocidos: no documentados por el autor.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base jeff-base y sus dependencias deben verificarse por separado; la informacion disponible no detalla la licencia del base.
- El umbral de calibracion (0,499) se midio sobre un conjunto concreto; en dominios muy distintos puede requerir recalibracion.
- El numero de descargas (62) y de likes (0) indica adopcion muy limitada; no hay evidencia de uso en produccion a escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mstrasser/jeff-adapter-evidence-sufficient
- Modelo base: https://huggingface.co/mstrasser/jeff-base
- Pagina de catalogo: https://jeffhub.ai/catalogue/jeff.retrieval.evidence-sufficient
- Codigo, servidor y SDKs: https://github.com/firelex/jeff
- Guia de instalacion del SDK: https://jeffhub.ai/docs/sdk/install
- API remota: https://api.jeffhub.ai
- Plataforma: https://jeffhub.ai

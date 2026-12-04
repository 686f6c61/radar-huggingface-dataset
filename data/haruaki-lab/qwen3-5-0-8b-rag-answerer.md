# haruaki-lab/qwen3.5-0.8b-rag-answerer

## Resumen

Qwen3.5-0.8B RAG Answerer es un modelo de lenguaje especializado desarrollado por haruaki-lab que actúa como componente final de un sistema RAG (Retrieval-Augmented Generation) de dos pasadas para pregunta-respuesta multihop en japones. Partiendo del modelo base Qwen/Qwen3.5-0.8B, ha sido afinado para recibir entre cinco y siete fragmentos de contexto y devolver un JSON estricto con la respuesta corta y el identificador del fragmento que constituye la evidencia primaria. El modelo resuelve el problema de la atribucion de fuentes en sistemas RAG: no solo responde, sino que senala exactamente que documento sustenta la respuesta.

El modelo tiene 752 millones de parametros totales, se distribuye bajo licencia Apache-2.0 y esta disenado exclusivamente para japones. Su relevancia radica en que demuestra que un modelo de menos de mil millones de parametros, con un entrenamiento cuidadoso basado en SFT y GRPO, puede alcanzar un rendimiento competitivo en tareas de QA multihop sobre Wikipedia japonesa (aproximadamente 49.000 articulos y un millon de fragmentos), superando en mas de 53 puntos porcentuales al modelo base sin entrenar en la misma configuracion de evaluacion.

La arquitectura subyacente es la del modelo Qwen3.5, que mantiene la estructura `Qwen3_5ForConditionalGeneration`, por lo que conserva componentes multimodales aunque el uso previsto sea exclusivamente textual. El contexto de entrada practico esta limitado a los cinco a siete fragmentos seleccionados por el pipeline de recuperacion, no a una ventana de contexto extendida declarada de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen3.5 (`Qwen3_5ForConditionalGeneration`) |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (uso practico limitado a 5-7 fragmentos de entrada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, bfloat16 en el ejemplo de uso) |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B y conserva la estructura `Qwen3_5ForConditionalGeneration`, lo que implica que mantiene modulos multimodales heredados del modelo base aunque el entrenamiento y el uso previsto sean puramente textuales. El entrenamiento se articula en dos fases. Primero, un ajuste supervisado (SFT) sobre 50.098 ejemplos en formato de contexto completo con prompt tipo "query-sandwich", donde la pregunta se repite antes y despues del bloque de documentos para evitar que el modelo olvide la consulta al final de contextos largos. Durante el SFT se aplico una ponderacion de perdida centrada en el sufijo del identificador de fragmento (`cid_suffix=4.5x`) para priorizar la precision en los ultimos digitos del `chunk_id`, que es donde se concentran los errores de atribucion.

Sobre esa base se aplico GRPO (Group Relative Policy Optimization) en linea sobre un entorno real de recuperacion con datos de validacion reservados, con `kl_beta=0.04` y una recompensa escalonada: +1,00 por respuesta exacta con identificador de evidencia primaria correcto, +0,55 por seleccion de fragmento intermedio y -0,45 por abstencion incorrecta. El modelo final es una media lineal en FP32 (model soup) de dos trayectorias de entrenamiento: un 70% de un modelo entrenado con contexto completo y un 30% de un modelo entrenado con contexto comprimido (extractos de las oraciones relevantes mas un 15,2% de repeticion de contexto completo). Esta combinacion busca conservar la capacidad de extraccion precisa de spans del modelo comprimido y la robustez en la decision de limites del modelo de contexto completo.

## Capacidades

- Generacion de respuestas cortas y factuales en japones a partir de fragmentos de contexto recuperados.
- Identificacion de evidencia primaria: devuelve el `chunk_id` del fragmento que contiene directamente la respuesta, en formato JSON estricto `{"answer": "...", "chunk_id": <int|null>}`.
- Razonamiento multihop: capaz de combinar informacion de varios fragmentos para responder preguntas que requieren dos saltos de inferencia.
- Deteccion de preguntas sin respuesta en el contexto: devuelve la cadena "資料からは特定できません" y `chunk_id: null` cuando la evidencia no permite responder.
- Manejo de preguntas comparativas: selecciona el fragmento correspondiente al lado de la comparacion que constituye la respuesta.
- Generacion determinista: funciona correctamente con `temperature=0.0` y `do_sample=False`, lo que facilita su uso en produccion.
- Cumplimiento estricto de formato JSON: tasa de validez sintactica del 100,0% en el benchmark local de 1.650 preguntas.
- No soporta tool calling ni function calling de forma nativa segun la informacion disponible.
- No soporta agentes ni razonamiento multi-paso autonomo mas alla del multihop dentro del contexto proporcionado.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Atencion al cliente sobre base de conocimiento japonesa: el modelo recibe los fragmentos recuperados por el sistema de busqueda y devuelve una respuesta concisa junto con la referencia exacta del articulo de ayuda que la sustenta, lo que permite auditar cada respuesta y mostrar enlaces de fuente al usuario.
- Busqueda empresarial con trazabilidad documental: en un corpus interno de manuales o politicas en japones, el modelo responde preguntas y devuelve el identificador del documento fuente, facilitando el cumplimiento normativo y la revision humana.
- Preguntas multihop sobre Wikipedia u obras de referencia: el modelo puede responder preguntas que requieren combinar dos hechos de articulos distintos, seleccionando el fragmento donde se encuentra la respuesta final, lo que lo hace adecuado para asistentes de investigacion.
- Verificacion de hechos (fact-checking): dado un conjunto de fuentes candidatas, el modelo devuelve la respuesta y la evidencia primaria, lo que permite a un periodista o editor comprobar rapidamente la procedencia de una afirmacion.
- Generacion de FAQ automaticas con cita de fuente: a partir de documentos corporativos, el pipeline puede generar pares pregunta-respuesta donde cada respuesta incluye el identificador del fragmento de origen, reduciendo el riesgo de alucinacion en contenido publicado.
- Sistemas de soporte tecnico en japones: el modelo responde consultas sobre documentacion tecnica y senala el apartado exacto del manual, lo que acelera la resolucion de incidencias y permite al tecnico consultar la fuente original.
- Moderacion y respuesta en foros o comunidades: integrado en un pipeline RAG, puede responder preguntas frecuentes citando la politica o el hilo de referencia, con abstenerse explicita cuando la evidencia no es suficiente.

## Benchmarks y rendimiento

Resultados en el leaderboard publico de la competicion (301 preguntas, metrica `0.5·EM + 0.5·Primary CID`):

| Etapa del pipeline | Descripcion | Public LB | Ganancia vs inicial |
|---|---|---|---|
| Baseline 2-Pass inicial | Answerer SFT inicial + retrieval/LTR inicial | 0,70930 | — |
| Baseline RL intermedio | GRPO inicial (Answerer, Q2, reranker Ruri) | 0,73256 | +2,33 pt |
| SFT query-sandwich | SFT contexto completo + retrieval mejorado (v4) | 0,80897 | +9,97 pt |
| Soup intermedio 50:50 | SFT (50%) + GRPO contexto comprimido (50%) | 0,82558 | +11,63 pt |
| Modelo final (soup 70:30) | GRPO contexto completo (70%) + GRPO contexto comprimido (30%) | 0,84385 | +13,46 pt |

Benchmark local controlado (1.650 preguntas: 450 de QA natural + 1.200 sinteticas multihop/1-hop):

| Modelo | Dual-Axis Macro Score | QA natural 450 (EM / Primary CID) | Sintetico 1.200 (EM / Primary CID) |
|---|---|---|---|
| Qwen3.5-0.8B zero-shot (1-Pass RRF) | no disponible | no disponible | 0,2692 / no disponible |
| Modelo final (soup 70:30) | 0,8166 | 0,8200 / 0,8889 | 0,8000 / 0,7575 |

Datos adicionales: tasa de validez sintactica JSON del 100,0% en las 1.650 preguntas; tasa de abstencion incorrecta del 0,0% en QA natural; tiempo de inferencia medido de 102,67 minutos en una Tesla T4 para las 301 preguntas del leaderboard publico.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5 GB en bfloat16 (752 millones de parametros); alrededor de 0,8 GB en cuantizacion de 8 bits y 0,4-0,5 GB en 4 bits, aunque no se publican ficheros GGUF oficiales.
- GPU recomendadas: el modelo se ha validado en Tesla T4; cabe holgadamente en cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 3060, etc.).
- Cabe en GPU consumer: si, en practicamente cualquier GPU dedicada moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers (validado), vLLM con `limit_mm_per_prompt={"image": 0, "video": 0}` y `enable_thinking=False`. No se mencionan despliegues con llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 102,67 minutos para 301 preguntas en Tesla T4, lo que equivale a aproximadamente 20,5 segundos por pregunta incluyendo el pipeline completo de recuperacion y generacion.
- Parametros de generacion recomendados: `presence_penalty=0.0`, `temperature=0.0`, `do_sample=False`, `max_new_tokens=128`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| haruaki-lab/qwen3.5-0.8b-rag-answerer | 752 M | no disponible (5-7 fragmentos) | Public LB 0,84385; EM sintetico 0,8000 | Apache-2.0 | Hugging Face |
| Qwen/Qwen3.5-0.8B (base, zero-shot) | no disponible | no disponible | EM sintetico 0,2692 en la misma configuracion | Apache-2.0 | Hugging Face |
| haruaki-lab/qwen3.5-0.8b-rag-q2-generator | no disponible | no disponible | componente complementario del mismo pipeline | no disponible | Hugging Face |
| haruaki-lab/ruri-v3-reranker-310m-for-multihop | 310 M | no disponible | reranker del mismo pipeline | no disponible | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado exclusivamente en japones; su rendimiento en castellano u otros idiomas no esta evaluado y previsiblemente sera deficiente.
- Esta disenado como componente de un pipeline RAG concreto: espera entre cinco y siete fragmentos con formato `[chunk_id=N] titulo texto [/chunk_id=N]` y un prompt de tipo query-sandwich. Su uso fuera de ese formato puede degradar gravemente los resultados.
- Riesgo de alucinacion: aunque el entrenamiento con GRPO penaliza la abstencion incorrecta y el benchmark reporta 0,0% de falsas abstenciones en QA natural, el modelo puede generar respuestas plausibles no sustentadas si los fragmentos de contexto son ambiguos o contradictorios.
- La seleccion del `chunk_id` de evidencia primaria puede fallar en preguntas multihop donde la respuesta se construye a partir de varios fragmentos (Primary CID de 0,7575 en el conjunto sintetico frente a 0,8889 en QA natural).
- Requiere `enable_thinking=False` y la desactivacion de entradas multimodales (`limit_mm_per_prompt={"image": 0, "video": 0}`) en vLLM; ignorar esta configuracion puede provocar comportamientos inesperados.
- El uso de `presence_penalty` distinto de 0,0 puede degradar la copia exacta de nombres propios y cifras.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-0.8B tambien es Apache-2.0, por lo que no se identifican restricciones adicionales de licencia.
- El modelo se publico en noviembre de 2026 y cuenta con 556 descargas y 0 likes en el momento de la consulta, lo que indica una validacion externa limitada.
- No se han publicado datos sobre sesgos especificos del modelo mas alla de los heredados del corpus de entrenamiento (Wikipedia japonesa, JaQuAD y JGLUE).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-answerer
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Generador de consultas complementario: https://huggingface.co/haruaki-lab/qwen3.5-0.8b-rag-q2-generator
- Reranker Ruri del pipeline: https://huggingface.co/haruaki-lab/ruri-v3-reranker-310m-for-multihop
- Reranker BGE del pipeline: https://huggingface.co/haruaki-lab/bge-reranker-v2-m3-for-multihop
- Dataset de curso: https://huggingface.co/datasets/bumbuboon/llm-course-final-2026
- Dataset JaQuAD: https://huggingface.co/datasets/SkelterLabsInc/JaQuAD
- Dataset JGLUE: https://huggingface.co/datasets/yahoojapan/JGLUE

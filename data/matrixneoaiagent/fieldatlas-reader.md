# matrixneoaiagent/fieldatlas-reader

## Resumen

Field Atlas reader es un modelo de respuesta a preguntas extractiva y con citas, desarrollado por el usuario matrixneoaiagent a partir del modelo base Qwen/Qwen3.5-2B. Su funcion principal es leer un conjunto de pasajes numerados y responder la pregunta del usuario citando la fuente con el formato `[S#]`, absteniendose explicitamente cuando los pasajes no contienen la respuesta. Esta especializado en un dominio concreto denominado "field atlas", lo que sugiere su uso en tareas de consulta sobre documentacion tecnica o de campo estructurada en fragmentos.

El modelo se distribuye en formato GGUF para llama.cpp, con dos builds derivados del mismo base: una primera ejecucion del 10 de noviembre de 2026 y una segunda del 12 de noviembre de 2026 entrenada con un conjunto destilado de 9.497 ejemplos de SFT mas pares de corrupcion para DPO. Segun la model card, la segunda version alcanza un 73,3% de respuestas correctas en un conjunto de evaluacion propio de 60 items, frente al 45,0% de la primera.

Con 1.881.825.088 parametros y un tamano de repositorio de 2,6 GB, es un modelo pequeno pensado para despliegue local y eficiente. Su licencia Apache-2.0 y la disponibilidad de pesos en safetensors y GGUF lo hacen adecuado para integracion en pipelines de recuperacion aumentada (RAG) donde se requiera trazabilidad de las respuestas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B); no se detalla en la informacion disponible |
| Parametros totales | 1.881.825.088 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); F16 en el modelo fusionado usado para evaluacion |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |
| Modelo base | Qwen/Qwen3.5-2B |
| Libreria | llama.cpp |
| Tamano del repositorio | 2,6 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se afina mediante QLoRA. La model card describe dos ejecuciones: la primera (2026-11-10) produjo un GGUF Q4_K_M con un 45,0% de acierto en desarrollo; la segunda (2026-11-12) se entreno sobre un conjunto destilado de 9.497 ejemplos de SFT combinado con pares de corrupcion para DPO, y el modelo fusionado en F16 alcanzo un 73,3% de acierto en el conjunto de 60 items `reader_bench.py`. El archivo Q4_K_M de esta segunda ejecucion es una cuantizacion de los mismos pesos y no fue evaluado por separado.

El entrenamiento esta orientado a una tarea muy concreta: responder a partir de pasajes numerados, citar la fuente con `[S#]`, abstenerse cuando la evidencia no alcanza y evitar cifras no respaldadas por el texto. Los datos de entrenamiento provienen de SAFWAAN/fieldatlas-reader-data (CC BY-SA 4.0) y el benchmark de 0x94t3z/fieldatlas en el commit 4e2bf50b. No se detalla en la informacion disponible la composicion exacta del dataset ni innovaciones arquitectonicas adicionales.

## Capacidades

- Respuesta a preguntas extractiva sobre pasajes numerados.
- Citacion de fuentes en el formato `[S#]` para cada afirmacion respaldada.
- Abtencion explicita cuando los pasajes no contienen la respuesta.
- Restriccion de cifras y datos numericos a lo presente en el contexto.
- Generacion de texto conversacional en ingles.
- Formato GGUF compatible con llama.cpp para inferencia local.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles segun la informacion disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Sistemas RAG sobre documentacion tecnica: el modelo recibe fragmentos recuperados y responde citando `[S#]`, lo que permite verificar cada afirmacion contra el pasaje original y reduce el riesgo de respuestas sin respaldo.
- Asistentes de consulta sobre manuales de campo: dado un conjunto de pasajes de un "field atlas", el modelo responde preguntas concretas y se abstiene cuando la informacion no esta en los fragmentos, evitando inventar procedimientos.
- Atencion al cliente con base de conocimiento: integrado en un pipeline que recupera articulos de ayuda, genera respuestas con cita a la fuente y senala cuando la consulta queda fuera del corpus.
- Verificacion de respuestas en flujos de compliance: la abtencion ante falta de evidencia y la restriccion de cifras no respaldadas lo hacen util para respuestas auditables en entornos regulados.
- Extraccion de datos numericos de documentos: al limitar las cifras a las presentes en los pasajes, sirve para consultas sobre tablas o informes donde la exactitud numerica es critica.
- Despliegue en entornos con recursos limitados: con 1.881 millones de parametros y cuantizacion Q4_K_M, puede ejecutarse en CPU o GPU de gama media mediante llama.cpp, sin depender de infraestructura cloud.
- Prototipado rapido de pipelines de QA: su tamano reducido y formato GGUF permiten iterar localmente sobre conjuntos de evaluacion propios como `reader_bench.py`.

## Benchmarks y rendimiento

| Modelo / version | Metrica | Resultado |
|---|---|---|
| fieldatlas-reader-qwen3.5-2b-Q4_K_M (run 2026-11-10) | `reader_bench.py` (60 items), dev correct | 45,0% |
| fieldatlas-reader-qwen3.5-2b-train3 (F16 fusionado, run 2026-11-12) | `reader_bench.py` (60 items), dev correct | 73,3% |
| fieldatlas-reader-qwen3.5-2b-train3-Q4_K_M | no evaluado por separado | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El unico dato de rendimiento es el conjunto propio `reader_bench.py` de 60 items.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en Q4_K_M (1.881 millones de parametros a ~4 bits por peso mas overhead), y en torno a 3,8-4,2 GB en F16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para Q4_K_M (GTX 1650, RTX 3050, RTX 4060, etc.); para F16 se recomienda 6 GB o mas (RTX 3060, RTX 4060 Ti).
- Cabe en GPU consumer: si, en la mayoria de GPU consumer actuales con la cuantizacion Q4_K_M.
- Opciones de despliegue: llama.cpp (libreria declarada), Ollama y otros runners compatibles con GGUF; safetensors para despliegue con frameworks estandar.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| fieldatlas-reader (este modelo) | 1.881.825.088 | no disponible | Apache-2.0 | safetensors, GGUF | Especializado en QA con citas `[S#]` sobre pasajes numerados |
| Qwen/Qwen3.5-2B (base) | ~2B | no disponible | Apache-2.0 (segun modelo base) | safetensors | Modelo generalista del que deriva; sin la especializacion en citas y abtencion |
| Alternativas de ~2B para QA con citas | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificables en la informacion proporcionada |

La comparacion con otros modelos de QA especializados no esta disponible en la informacion proporcionada. El unico punto de referencia solido es el modelo base Qwen3.5-2B, del que este modelo hereda arquitectura y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion proporcionada; al entrenarse sobre un corpus especifico ("field atlas"), puede heredar los sesgos de ese dominio.
- Riesgo de alucinacion: mitigado por diseno (abtencion y restriccion de cifras), pero no eliminado; la evaluacion propia reporta un 26,7% de respuestas incorrectas en el conjunto de 60 items.
- Limitaciones de contexto e idioma: solo se declara soporte de ingles; la longitud de contexto no esta documentada.
- La cuantizacion Q4_K_M de la segunda ejecucion no fue evaluada por separado, por lo que el rendimiento real del archivo GGUF puede diferir del 73,3% reportado en F16.
- Restricciones de licencia: el modelo es Apache-2.0, pero los datos de entrenamiento (SAFWAAN/fieldatlas-reader-data) son CC BY-SA 4.0, lo que puede imponer obligaciones de atribucion y comparticion sobre derivados entrenados con ellos.
- El conjunto de evaluacion es muy pequeno (60 items) y propio del autor, por lo que las cifras deben tomarse con cautela y no son comparables con benchmarks estandar.
- Para produccion: verificar el comportamiento de abtencion en el dominio propio y validar que las citas `[S#]` apunten correctamente a los pasajes antes de desplegar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/matrixneoaiagent/fieldatlas-reader
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/SAFWAAN/fieldatlas-reader-data
- Benchmark: https://huggingface.co/0x94t3z/fieldatlas (commit 4e2bf50b)
- Informe de la ejecucion: `train3/REPORT.md` y `train3/summary.json` en el repositorio del modelo
- Script de evaluacion: `reader_bench.py` (referenciado en la model card)

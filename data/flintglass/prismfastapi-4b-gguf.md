# flintglass/PrismFastAPI-4B-GGUF

## Resumen

PrismFastAPI-4B-GGUF es la distribucion cuantizada en formato GGUF (Q4_K_M) del modelo flintglass/PrismFastAPI-4B, un modelo denso de 4.205.751.296 parametros derivado de Qwen/Qwen3.5-4B y ajustado especificamente para generar APIs REST con FastAPI y Pydantic v2. Lo desarrolla el usuario flintglass y se publica bajo licencia Apache-2.0. El modelo esta disenado para resolver un problema concreto: la generacion de codigo backend que cumpla estrictamente el contrato HTTP y las convenciones de Pydantic v2, un escenario donde los modelos generalistas suelen fallar por usar APIs de Pydantic v1 o por no superar pruebas reales de ejecucion.

La propuesta es relevante porque el autor reporta una mejora de +50,40 puntos porcentuales frente al modelo base sin ajustar en una evaluacion con TestClient real (20,60% a 71,00% de Pass@1 sobre 10 peticiones HTTP adversariales), con una reduccion del 31,5% en tokens generados. El modelo se distribuye como GGUF para ejecucion local con llama.cpp y Ollama, con un tamano de repositorio de 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-4B) |
| Parametros totales | 4.205.751.296 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer denso de aproximadamente 4,2 mil millones de parametros, y se ha ajustado (fine-tuning) sobre el corpus sintetico flintglass/PrismFastAPI-Hard-Corpus, publicado tambien bajo Apache-2.0. El corpus esta compuesto por especificaciones sinteticas de APIs REST de un solo modulo con la firma `create_app() -> FastAPI` y estado en memoria, verificadas en vivo mediante `TestClient` de FastAPI.

La evaluacion se realizo en un subproceso aislado con `fastapi.testclient.TestClient(create_app())`, empleando 5 peticiones HTTP visibles y 5 ocultas adversariales por caso (n=500, 5.000 comprobaciones HTTP en total), junto con comprobaciones estrictas de AST y de higiene de Pydantic v2 (cero uso de APIs de Pydantic v1). El checkpoint se selecciono unicamente sobre el conjunto de validacion (n=300, epoca 1). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generacion de codigo Python para APIs REST con FastAPI.
- Generacion de modelos de datos y validacion con Pydantic v2 (sin APIs de v1).
- Cumplimiento de contratos HTTP verificables mediante TestClient.
- Generacion de aplicaciones de un solo modulo con estado en memoria.
- Soporte de conversacion multi-turno (tag conversacional en el Hub).
- Capacidad de ejecucion local via llama.cpp y Ollama.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Generacion de endpoints CRUD en FastAPI: el modelo produce handlers y esquemas Pydantic v2 que cumplen el contrato HTTP definido, util para prototipado rapido de backends.
- Creacion de modelos de validacion Pydantic v2: genera clases con validadores y tipos correctos para la version 2, evitando APIs obsoletas de v1 en proyectos nuevos.
- Pruebas automatizadas de contrato HTTP: al estar ajustado contra TestClient, el codigo generado tiende a pasar comprobaciones de estado y respuesta sin retoques manuales.
- Asistente de codigo en IDE para backend Python: integrable en flujos de autocompletado o generacion de modulos FastAPI en local con Ollama.
- Migracion de codigo Pydantic v1 a v2: el modelo puede reescribir modelos y validadores al estilo v2 manteniendo la semantica.
- Generacion de microservicios de un solo modulo para demos y pruebas de concepto: el modelo esta entrenado sobre aplicaciones con estado en memoria, adecuado para entornos de prototipado.
- Pipelines de CI/CD para revision de codigo backend: puede generar o corregir endpoints en pull requests con verificacion automatica posterior mediante TestClient.

## Benchmarks y rendimiento

Evaluacion live con `TestClient` y Pydantic v2 (hard_test, n=500, 5.000 comprobaciones HTTP):

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismFastAPI-4B (Trained, Ep 1) | 71,00% | 79,4% | 79,0% | 99,4% | 793,1 |
| Qwen/Qwen3.5-4B (Zero-Shot Base) | 20,60% | 29,2% | 28,0% | 79,4% | 1157,5 |
| Qwen3.8-27B (Frontier Zero-Shot) | 61,40% | 69,0% | 63,6% | 96,2% | 1090,1 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 58,20% | 67,2% | 59,4% | 78,2% | 1182,8 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 58,00% | 71,0% | 63,2% | 86,8% | 1286,8 |
| GPT-OSS-120B (Frontier Zero-Shot) | 51,00% | 60,4% | 53,2% | 73,4% | 1745,4 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 21,20% | 25,0% | 23,2% | 53,6% | 1706,0 |

- Ganancia neta frente al base identico: 20,60% -> 71,00% (+50,40 puntos).
- Eficiencia de tokens frente al base: 1157,5 -> 793,1 (-31,5%).
- Los benchmarks reflejan el contrato HTTP exacto y el cumplimiento de Pydantic v2 en esta distribucion sintetica; el autor advierte que no garantizan ganancias equivalentes en aplicaciones de produccion con SQL/ORM asincrono y multiples servicios.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB con cuantizacion Q4_K_M (4,2B parametros a ~4 bits mas overhead).
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM (RTX 3050, RTX 4060, RTX 4090); tambien ejecutable en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con 4 GB o mas.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/PrismFastAPI-4B-GGUF:Q4_K_M`), endpoints compatibles con la API de Hugging Face.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismFastAPI-4B-GGUF | 4,2B denso | no disponible | 71,00% | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.5-4B (base) | ~4B denso | no disponible | 20,60% | no disponible | HF |
| Qwen3.8-27B | 27B | no disponible | 61,40% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 58,20% | no disponible | no disponible |

La comparativa se limita a la tarea especifica de generacion de APIs FastAPI con Pydantic v2; no se dispone de datos comparativos en tareas generales de codigo.

## Limitaciones y advertencias

- Entrenado y evaluado exclusivamente sobre especificaciones sinteticas de FastAPI de un solo modulo con estado en memoria; el rendimiento en aplicaciones reales con SQL/ORM asincrono, multiples servicios o dependencias externas no esta garantizado.
- Idioma limitado al ingles segun los metadatos; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion en APIs o patrones no presentes en el corpus de entrenamiento.
- Los benchmarks son autoinformados por el autor y no han sido replicados de forma independiente.
- La longitud de contexto no esta documentada, lo que dificulta planificar tareas con ventanas largas.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.5-4B puede tener condiciones adicionales que conviene verificar.
- El numero de descargas (13) y likes (0) es muy bajo, lo que indica ausencia de validacion comunitaria.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismFastAPI-4B-GGUF
- Modelo original: https://huggingface.co/flintglass/PrismFastAPI-4B
- Dataset: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B

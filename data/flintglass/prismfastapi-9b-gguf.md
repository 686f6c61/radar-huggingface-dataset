# flintglass/PrismFastAPI-9B-GGUF

## Resumen

PrismFastAPI-9B-GGUF es la distribucion en formato GGUF del modelo PrismFastAPI-9B, un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B desarrollado por el usuario flintglass y especializado en la generacion de APIs REST con FastAPI y Pydantic v2. El modelo esta disenado para producir codigo Python de backend que cumple contratos HTTP verificados mediante TestClient, con un enfoque explicito en la limpieza de Pydantic v2 (sin APIs de la version 1).

Se trata de un modelo denso de aproximadamente 8.950 millones de parametros, con licencia Apache-2.0 y entrenado sobre el dataset sintetico flintglass/PrismFastAPI-Hard-Corpus. Su relevancia radica en que demuestra una mejora sustancial frente a su modelo base en una tarea concreta: pasa de un 26,20% a un 79,40% de exito en pruebas HTTP en vivo, reduciendo ademas el numero medio de tokens generados un 27,7%.

La distribucion GGUF esta pensada para ejecucion local con llama.cpp y Ollama, lo que facilita su despliegue en entornos de desarrollo sin infraestructura de GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.5-9B) |
| Parametros totales | 8.953.803.264 (~9B) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer denso de unos 9.000 millones de parametros, y se ajusta mediante fine-tuning supervisado sobre el corpus sintetico flintglass/PrismFastAPI-Hard-Corpus (100% Apache-2.0). El corpus consiste en especificaciones de APIs REST de un solo modulo con FastAPI y Pydantic v2, definidas como `create_app() -> FastAPI` con estado en memoria, y verificadas en vivo mediante `fastapi.testclient.TestClient`.

La evaluacion se realiza en un subproceso aislado con 5 peticiones HTTP visibles y 5 ocultas adversariales, junto con comprobaciones estrictas de AST y de higiene de Pydantic v2 (cero uso de APIs de Pydantic v1). El mejor checkpoint se selecciona estrictamente sobre el conjunto de validacion (n=300, epoca 2). No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python para APIs REST con FastAPI.
- Cumplimiento de contratos HTTP verificables mediante TestClient.
- Uso correcto de Pydantic v2 (99,6% de limpieza en el benchmark reportado, sin APIs de v1).
- Generacion de aplicaciones de un solo modulo con estado en memoria.
- Capacidad conversacional (tag `conversational` en metadatos).
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Generacion de endpoints CRUD en FastAPI: el modelo produce codigo de `create_app()` con rutas, modelos Pydantic v2 y estado en memoria, adecuado para prototipado rapido de servicios REST.
- Pruebas automatizadas de contratos HTTP: al estar entrenado contra TestClient, el codigo generado puede validarse directamente en pipelines de CI ejecutando peticiones visibles y ocultas.
- Migracion de Pydantic v1 a v2: su higiene del 99,6% en APIs v2 lo hace util para reescribir modelos y validadores heredados.
- Asistencia en entornos de desarrollo local: la distribucion GGUF Q4_K_M permite ejecutarlo con Ollama (`ollama run hf.co/flintglass/PrismFastAPI-9B-GGUF:Q4_K_M`) en estaciones de trabajo sin GPU dedicada.
- Generacion de especificaciones de API para documentacion: el modelo puede producir esquemas y rutas consistentes con el contrato HTTP esperado.
- Educacion y formacion en backend Python: sirve como ejemplo de codigo FastAPI + Pydantic v2 verificado, util en materiales didacticos.
- Integracion en pipelines de generacion de codigo con validacion automatica: el codigo generado puede someterse a comprobaciones AST y de TestClient antes de aceptarse.

## Benchmarks y rendimiento

Evaluacion en `hard_test` (n=500, 5.000 comprobaciones HTTP en vivo) con TestClient real:

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| PrismFastAPI-9B (Trained, Ep 2) | 79,40% | 88,0% | 83,6% | 99,6% | 805,5 |
| Qwen/Qwen3.5-9B (Zero-Shot Base) | 26,20% | 38,2% | 39,4% | 87,6% | 1114,6 |
| Qwen3.8-27B (Frontier Zero-Shot) | 61,40% | 69,0% | 63,6% | 96,2% | 1090,1 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 58,20% | 67,2% | 59,4% | 78,2% | 1182,8 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 58,00% | 71,0% | 63,2% | 86,8% | 1286,8 |
| GPT-OSS-120B (Frontier Zero-Shot) | 51,00% | 60,4% | 53,2% | 73,4% | 1745,4 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 21,20% | 25,0% | 23,2% | 53,6% | 1706,0 |

- Ganancia neta frente al modelo base identico: 26,20% -> 79,40% (+53,20 puntos).
- Eficiencia de tokens frente al base: 1114,6 -> 805,5 (-27,7%).

## Requisitos de hardware

- VRAM estimada para inferencia: el repo GGUF ocupa 5,7 GB en Q4_K_M; se estima un uso de VRAM en torno a 6-7 GB con overhead de contexto.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: por el tamano de la cuantizacion Q4_K_M (5,7 GB), es plausible su ejecucion en GPU de consumo con 8 GB o mas de VRAM, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: llama.cpp y Ollama (documentado); vLLM y TGI no se mencionan.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Enfoque | Pass@1 (hard_test) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismFastAPI-9B-GGUF | ~9B denso | FastAPI + Pydantic v2 | 79,40% | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B denso | Generalista | 26,20% | Apache-2.0 (segun base) | Hugging Face |
| Qwen3.8-27B | 27B | Generalista frontier | 61,40% | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | Generalista frontier | 58,20% | no disponible | no disponible |

La comparativa refleja que el ajuste especializado supera a modelos frontier de mayor tamano en esta tarea concreta, aunque los datos de los modelos frontier proceden del propio benchmark del autor y no se dispone de informacion adicional sobre sus contextos o licencias en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado sobre especificaciones sinteticas de un solo modulo; los resultados no garantizan mejoras equivalentes en aplicaciones de produccion con SQL/ORM asincrono o multiples servicios.
- Solo soporta ingles (`language: en`); no se documenta soporte multilingue.
- Longitud de contexto no disponible; puede limitar conversaciones o ficheros extensos.
- Riesgo de alucinacion en APIs o patrones no presentes en la distribucion sintetica de entrenamiento.
- La cuantizacion Q4_K_M introduce perdida de precision frente a pesos completos; no se reportan metricas de degradacion por cuantizacion.
- El modelo esta orientado a una tarea muy especifica (FastAPI + Pydantic v2); su uso fuera de ese dominio no esta respaldado por evaluaciones.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- Repositorio con muy pocas descargas (16) y sin likes; madurez y soporte comunitario limitados.

## Enlaces

- Modelo GGUF: https://huggingface.co/flintglass/PrismFastAPI-9B-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/PrismFastAPI-9B
- Modelo fundacional: https://huggingface.co/Qwen/Qwen3.5-9B
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Ejecucion con Ollama: `ollama run hf.co/flintglass/PrismFastAPI-9B-GGUF:Q4_K_M`

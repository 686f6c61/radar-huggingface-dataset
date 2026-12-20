# flintglass/Gemma-4-E4B-PrismFastAPI

## Resumen

Gemma-4-E4B-PrismFastAPI es un adaptador LoRA PEFT de codigo abierto, publicado por el usuario flintglass, que especializa el modelo base google/gemma-4-e4b-it en la sintesis de APIs REST con FastAPI y Pydantic v2. El adaptador se entrena sobre el corpus sintetico flintglass/PrismFastAPI-Hard-Corpus y se evalua con un arnes que ejecuta realmente la aplicacion generada mediante fastapi.testclient.TestClient, comprobando contratos HTTP y limpieza estricta de Pydantic v2 (sin APIs de la version 1).

El modelo base pertenece a la familia Gemma 4 en su variante E4B, con aproximadamente 4.500 millones de parametros efectivos. El adaptador se distribuye en formato safetensors con licencia Apache 2.0 y un tamano de repositorio de 0,3 GB, lo que lo hace ligero de almacenar y facil de aplicar sobre el modelo base con PEFT. Su relevancia actual radica en que demuestra una mejora sustancial en una tarea muy concreta: frente al modelo base en modo zero-shot, el adaptador pasa de un 27,20% a un 81,60% de exito en el conjunto de evaluacion de diez peticiones HTTP por caso, con una reduccion del 43,5% en tokens generados.

Es un artefacto pensado para desarrolladores que necesitan generar codigo de backend FastAPI conforme a Pydantic v2 de forma fiable y verificable, no un modelo generalista. La evaluacion se limita a especificaciones sinteticas de un unico modulo con estado en memoria, por lo que las ganancias no deben extrapolarse sin validacion a aplicaciones de produccion con SQL, ORM o servicios asincronos multiples.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Gemma 4 E4B) con adaptador LoRA PEFT |
| Parametros totales | No disponible (modelo base descrito como E4B, 4.5B efectivos; tamano del adaptador no especificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la ficha; existe una variante GGUF publicada en flintglass/Gemma-4-E4B-PrismFastAPI-GGUF para Ollama, llama.cpp y LM Studio |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); variante GGUF disponible por separado |

## Arquitectura y entrenamiento

El adaptador se construye sobre google/gemma-4-e4b-it, un modelo de la familia Gemma 4 en configuracion E4B, con unos 4.500 millones de parametros efectivos. La especializacion se realiza mediante PEFT LoRA, es decir, se congelan los pesos del modelo base y se entrenan matrices de bajo rango que ajustan la generacion hacia el dominio objetivo. El repositorio del adaptador ocupa 0,3 GB en safetensors, coherente con un adaptador LoRA de rango moderado.

El entrenamiento utiliza el dataset flintglass/PrismFastAPI-Hard-Corpus, un corpus sintetico de especificaciones de APIs REST de un unico modulo con funcion create_app() -> FastAPI y estado en memoria. La evaluacion y la seleccion de checkpoint se realizan ejecutando la aplicacion generada en un subproceso aislado con fastapi.testclient.TestClient, con cinco peticiones HTTP visibles y cinco adversariales ocultas por caso, mas comprobaciones de AST y de higiene Pydantic v2 (v2_clean, cero APIs de Pydantic v1). El mejor checkpoint se elige estrictamente sobre el conjunto de validacion (n=300, epoca 2). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Python para APIs REST con FastAPI, incluyendo definicion de rutas, modelos de peticion y respuesta y manejo de errores HTTP.
- Cumplimiento estricto de Pydantic v2: el modelo evita APIs de Pydantic v1, con un 99,2% de limpieza v2_clean en la evaluacion.
- Generacion de aplicaciones de un unico modulo con funcion create_app() -> FastAPI y estado en memoria, verificables mediante TestClient.
- Razonamiento de contrato HTTP: el modelo produce endpoints que responden correctamente a peticiones visibles y adversariales ocultas.
- Eficiencia de tokens: reduce la longitud media de salida de 1.629,5 a 920,2 tokens frente al modelo base.
- Capacidades generales heredadas del modelo base Gemma 4 E4B (generacion de texto, razonamiento y codigo general), aunque no se detallan en la informacion disponible.
- Soporte de tool calling, function calling, agentes multi-paso, vision o audio: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles declarado; no se documenta soporte de otros idiomas.

## Casos de uso

- Generacion de esqueletos de API REST en FastAPI: el modelo produce codigo de create_app() con rutas, modelos Pydantic v2 y respuestas HTTP conformes al contrato, lo que acelera el arranque de microservicios y prototipos.
- Migracion de codigo Pydantic v1 a v2: gracias a su 99,2% de limpieza v2_clean, el adaptador es adecuado para reescribir modelos y validadores evitando APIs obsoletas de la version 1.
- Pruebas automatizadas de contrato HTTP: al generar aplicaciones ejecutables con TestClient, el modelo encaja en pipelines que validan endpoints visibles y adversariales antes de integrar el codigo.
- Asistencia en editores y entornos de desarrollo: el adaptador puede integrarse como autocompletado especializado en FastAPI y Pydantic v2, reduciendo tokens generados (920,2 de media) frente al base.
- Generacion de validadores y modelos de datos: el modelo sintetiza clases Pydantic v2 con restricciones, tipos y validaciones personalizadas para formularios y payloads de API.
- Prototipado rapido de backends con estado en memoria: adecuado para demos, pruebas de concepto y entornos de formacion donde no se requiere persistencia real.
- Evaluacion comparativa de modelos de codigo: el arnes de TestClient y las metricas de pass@1 permiten usar este adaptador como referencia en estudios de sintesis de codigo verificable.

## Benchmarks y rendimiento

Evaluacion live TestClient + Pydantic v2 sobre hard_test (n=500, 5.000 comprobaciones HTTP en vivo), con 5 peticiones visibles y 5 ocultas adversariales por caso. El checkpoint seleccionado es la epoca 2, elegida sobre validacion (n=300).

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismFastAPI (Trained, Ep 2) | 81,60% | 89,8% | 86,4% | 99,2% | 920,2 |
| google/gemma-4-e4b-it (Zero-Shot Base) | 27,20% | 32,0% | 32,2% | 57,6% | 1.629,5 |
| Qwen3.8-27B (Frontier Zero-Shot) | 61,40% | 69,0% | 63,6% | 96,2% | 1.090,1 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 58,20% | 67,2% | 59,4% | 78,2% | 1.182,8 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 58,00% | 71,0% | 63,2% | 86,8% | 1.286,8 |
| GPT-OSS-120B (Frontier Zero-Shot) | 51,00% | 60,4% | 53,2% | 73,4% | 1.745,4 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 21,20% | 25,0% | 23,2% | 53,6% | 1.706,0 |

Ganancia neta frente al modelo base identico: de 27,20% a 81,60% (+54,40 puntos). Eficiencia de tokens frente al base: de 1.629,5 a 920,2 (-43,5%). Los datos provienen de la model card del autor; no se han publicado resultados independientes en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El modelo base tiene unos 4.500 millones de parametros efectivos; el adaptador LoRA anade 0,3 GB en disco.
- GPU recomendadas: no disponible. Por el tamano del modelo base, cabria esperar ejecucion en GPU de consumo de gama alta y en GPU profesionales, pero no hay datos confirmados en la ficha.
- Cabe en GPU de consumo: no disponible como dato confirmado; existe variante GGUF para Ollama, llama.cpp y LM Studio, lo que sugiere despliegue en equipos locales, aunque no se especifican requisitos minimos.
- Opciones de despliegue: PEFT sobre el modelo base; variante GGUF para Ollama, llama.cpp y LM Studio; vLLM, TGI u otros no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponible. Solo se reporta la longitud media de tokens generados (920,2 frente a 1.629,5 del base), que afecta al coste de inferencia pero no equivale a una medida de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 HTTP (hard_test) | Pydantic v2 Clean | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Gemma-4-E4B-PrismFastAPI (Ep 2) | ~4,5B efectivos (base) + LoRA | No disponible | 81,60% | 99,2% | Apache 2.0 | Hugging Face (adaptador y GGUF) |
| google/gemma-4-e4b-it (base) | ~4,5B efectivos | No disponible | 27,20% | 57,6% | No disponible en la ficha; Gemma suele usar licencia propia | Hugging Face |
| Qwen3.8-27B | 27B | No disponible | 61,40% | 96,2% | No disponible | No disponible en la ficha |
| Gemma-4-31B-IT | 31B | No disponible | 58,20% | 78,2% | No disponible | No disponible en la ficha |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos segun nombre) | No disponible | 58,00% | 86,8% | No disponible | No disponible en la ficha |
| GPT-OSS-120B | 120B | No disponible | 51,00% | 73,4% | No disponible | No disponible en la ficha |
| DeepSeek-V3.2 | No disponible | No disponible | 21,20% | 53,6% | No disponible | No disponible en la ficha |

La comparativa se limita al benchmark del autor sobre el corpus sintetico PrismFastAPI-Hard-Corpus. Los modelos frontier se evaluan en modo zero-shot, mientras que el adaptador esta entrenado en la distribucion, por lo que la comparacion no es homogenea en esfuerzo de adaptacion.

## Limitaciones y advertencias

- Distribucion sintetica: el entrenamiento y la evaluacion usan especificaciones sinteticas de un unico modulo con estado en memoria; las ganancias no garantizan resultados equivalentes en aplicaciones de produccion con multiples servicios, SQL, ORM o asincronia compleja.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion disponible; al ser un modelo de codigo en ingles, puede heredar sesgos del modelo base y del corpus sintetico.
- Riesgo de alucinacion: el modelo puede generar endpoints, modelos o validaciones inexistentes o incorrectos; por eso el autor verifica con ejecucion real mediante TestClient, y se recomienda mantener esa verificacion en produccion.
- Limitacion de idioma: solo se declara ingles; no hay soporte documentado de castellano ni de otros idiomas.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el uso comercial depende tambien de la licencia del modelo base google/gemma-4-e4b-it, que no se detalla en la informacion disponible; conviene revisarla antes de desplegar.
- Caveat de evaluacion: los modelos frontier se evaluan zero-shot y el adaptador esta entrenado en la distribucion, lo que favorece al adaptador en la comparativa; los resultados no son directamente extrapolables a otros dominios.
- Trazabilidad: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no hay resultados de benchmarks independientes; la evidencia procede unicamente de la model card del autor.
- Contexto y cuantizacion: no se especifican la longitud de contexto ni los tipos de cuantizacion del adaptador; la variante GGUF se distribuye en un repositorio separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-E4B-PrismFastAPI
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismFastAPI-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: google/gemma-4-e4b-it (referenciado en la model card; no se proporciona URL directa en la informacion disponible)

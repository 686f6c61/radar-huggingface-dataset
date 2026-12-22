# flintglass/Gemma-4-26B-A4B-PrismFastAPI-GGUF

## Resumen

Gemma-4-26B-A4B-PrismFastAPI-GGUF es un ajuste fino (fine-tune) del modelo `google/gemma-4-26b-a4b-it` especializado en la generacion de APIs REST con FastAPI y Pydantic v2. Lo publica el usuario `flintglass` y se distribuye como un unico archivo GGUF en cuantizacion `Q4_K_M`, listo para ejecutarse con llama.cpp u Ollama. El modelo base es un Mixture of Experts de 26.000 millones de parametros totales con aproximadamente 4.000 millones activos por token, lo que permite una inferencia mucho mas ligera que un modelo denso del mismo tamano.

El problema que aborda es muy concreto: producir codigo de backend FastAPI que pase pruebas HTTP reales contra `fastapi.testclient.TestClient` y que cumpla estrictamente con la API de Pydantic v2, evitando patrones obsoletos de Pydantic v1. Segun la model card, el ajuste se entreno sobre el corpus sintetico `flintglass/PrismFastAPI-Hard-Corpus` (licencia Apache-2.0) y se evaluo con 500 casos y 5.000 comprobaciones HTTP en vivo.

Su relevancia radica en la mejora reportada frente al modelo base sin ajustar: 86,20 % de acierto en las 10 peticiones HTTP adversariales frente al 70,60 % del base, con una reduccion del 44,9 % en tokens generados. La licencia Apache-2.0 y el formato GGUF lo hacen directamente desplegable en entornos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de Gemma 4 (detalles de capas no disponibles) |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (indicado en el nombre A4B y en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (unica publicada en este repo) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp y Ollama) |

Otros datos del repositorio: tamano total 16,8 GB, 419 descargas, 0 likes, creado el 21 de diciembre de 2026. Tags relevantes: `gguf`, `llama.cpp`, `ollama`, `fastapi`, `pydantic-v2`, `python`, `rest-api`, `backend`, `execution-verified`, `endpoints_compatible`, `conversational`.

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base `google/gemma-4-26b-a4b-it`, un transformer con capas de mezcla de expertos (MoE) de 26B parametros totales y unos 4B activos por token. Esta configuracion reduce el coste computacional por token en comparacion con un modelo denso de 26B, manteniendo la capacidad de representacion de un modelo grande. La model card no detalla el numero de capas, cabezas de atencion, dimension de embedding ni la longitud de contexto nativa.

El ajuste fino se realizo sobre el dataset sintetico `flintglass/PrismFastAPI-Hard-Corpus`, compuesto por especificaciones de APIs REST de un solo modulo (`create_app() -> FastAPI` con estado en memoria) verificadas en vivo con `TestClient`. La evaluacion emplea 5 peticiones HTTP visibles y 5 ocultas adversariales, junto con comprobaciones estrictas de AST y de higiene Pydantic v2 (cero APIs de Pydantic v1). El checkpoint se selecciono unicamente por validacion (n=300, epoca 1). No se especifica si se uso RLHF, DPO u otro metodo de alineacion, ni el numero de tokens de entrenamiento.

## Capacidades

- Generacion de codigo Python para APIs REST con FastAPI, incluyendo definicion de rutas, modelos Pydantic v2, validacion de entrada y manejo de errores HTTP.
- Cumplimiento estricto de la API de Pydantic v2 (98,2 % de limpieza reportada en el benchmark), evitando constructores y validadores obsoletos de v1.
- Generacion de aplicaciones de un solo modulo con estado en memoria, verificables mediante `fastapi.testclient.TestClient`.
- Razonamiento multi-paso acotado al dominio de backend: el modelo produce codigo completo y coherente con el contrato HTTP solicitado.
- Conversacion multi-turno (tag `conversational`), aunque no se documenta soporte de tool calling ni function calling.
- Capacidad multilingue limitada al ingles (`language: en`); no se declara soporte de otros idiomas.
- No se documentan capacidades de vision, audio, modo de razonamiento extendido (etiquetas think) ni agentes autonomos.

## Casos de uso

- Generacion de endpoints CRUD en FastAPI: el modelo puede producir un modulo `create_app()` con rutas, modelos Pydantic v2 y estado en memoria a partir de una especificacion textual, gracias a su ajuste especifico sobre el corpus `PrismFastAPI-Hard-Corpus`.
- Prototipado rapido de APIs internas: para equipos que necesitan un esqueleto funcional de servicio REST verificable con `TestClient` antes de integrar base de datos o autenticacion, el modelo reduce el tiempo de arranque al generar codigo ya conforme a Pydantic v2.
- Migracion de codigo Pydantic v1 a v2: el modelo puede reescribir validadores, `Config` y constructores obsoletos a sus equivalentes v2, aprovechando su 98,2 % de limpieza reportada en el benchmark.
- Generacion de pruebas HTTP: puede producir tests con `TestClient` que cubran casos visibles y adversariales, util para completar suites de integracion en pipelines de CI/CD.
- Asistente de codigo en IDE para backend Python: integrado via Ollama o llama.cpp, sirve como autocompletado especializado en FastAPI sin salir del entorno local, con la ventaja de que el modelo pesa 16,8 GB en `Q4_K_M`.
- Formacion y evaluacion de modelos: el corpus y el benchmark publicados permiten reproducir la evaluacion de especializacion en FastAPI y comparar con el base `gemma-4-26b-a4b-it`.
- Generacion de documentacion OpenAPI: al conocer los modelos Pydantic v2, el modelo puede derivar esquemas y ejemplos de request/response coherentes con las rutas definidas.

## Benchmarks y rendimiento

La model card publica un benchmark propio (`hard_test`, n=500, 5.000 comprobaciones HTTP en vivo con `TestClient`). Los resultados son los siguientes:

| Modelo | All-10 HTTP Pass@1 | Visible-5 | Hidden-5 | Pydantic v2 Clean | Avg Tokens |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismFastAPI (Trained, Ep 1) | 86,20 % | 93,4 % | 87,0 % | 98,2 % | 906,4 |
| google/gemma-4-26b-a4b-it (Zero-Shot Base) | 70,60 % | 79,4 % | 72,8 % | 87,8 % | 1645,4 |
| Qwen3.8-27B (Frontier Zero-Shot) | 61,40 % | 69,0 % | 63,6 % | 96,2 % | 1090,1 |
| Gemma-4-31B-IT (Frontier Zero-Shot) | 58,20 % | 67,2 % | 59,4 % | 78,2 % | 1182,8 |
| Qwen3.6-35B-A3B (Frontier Zero-Shot) | 58,00 % | 71,0 % | 63,2 % | 86,8 % | 1286,8 |
| GPT-OSS-120B (Frontier Zero-Shot) | 51,00 % | 60,4 % | 53,2 % | 73,4 % | 1745,4 |
| DeepSeek-V3.2 (Frontier Zero-Shot) | 21,20 % | 25,0 % | 23,2 % | 53,6 % | 1706,0 |

Resumen de ganancias reportadas: +15,60 puntos frente al base identico y -44,9 % de tokens generados. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo `Q4_K_M` ocupa 16,8 GB, por lo que se necesitan al menos ~18-20 GB de VRAM para cargarlo completo en GPU, o menos si se descargan capas a CPU con llama.cpp.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para ejecucion completa en GPU. En GPUs de 16 GB o menos hay que usar offload parcial a CPU.
- Cabe en consumer GPU: si, en RTX 4090 (24 GB) y RTX 3090 (24 GB) con margen; en GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) solo con offload parcial.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismFastAPI-GGUF:Q4_K_M`), y servidores compatibles con endpoints GGUF. La model card no menciona vLLM ni TGI, que no soportan GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el benchmark del autor | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismFastAPI-GGUF | 26B MoE (4B activos) | no disponible | 86,20 % All-10 HTTP | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | 26B MoE (4B activos) | no disponible | 70,60 % All-10 HTTP | Apache-2.0 (base) | HF |
| Qwen3.8-27B | 27B (denso, segun nombre) | no disponible | 61,40 % All-10 HTTP | no disponible | no disponible |
| Gemma-4-31B-IT | 31B | no disponible | 58,20 % All-10 HTTP | no disponible | no disponible |
| Qwen3.6-35B-A3B | 35B MoE (3B activos) | no disponible | 58,00 % All-10 HTTP | no disponible | no disponible |

La comparativa debe interpretarse con cautela: el benchmark es propio del autor y mide exclusivamente generacion de APIs FastAPI de un solo modulo con Pydantic v2, no capacidades generales de razonamiento o codigo.

## Limitaciones y advertencias

- Distribucion sintetica: el autor advierte explicitamente que el entrenamiento y la evaluacion usan especificaciones sinteticas de un solo modulo con estado en memoria; las ganancias no estan garantizadas en aplicaciones de produccion con SQL, ORM, asincronia o multiples servicios.
- Riesgo de alucinacion: como todo modelo generativo de codigo, puede inventar endpoints, metodos o parametros inexistentes; la verificacion con `TestClient` en CI es imprescindible.
- Idioma: solo ingles (`en`); el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- Contexto: no se publica la longitud de contexto nativa, por lo que no se puede garantizar el manejo de especificaciones largas o codebases extensos.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base `google/gemma-4-26b-a4b-it` por si imponen terminos adicionales.
- Unica cuantizacion publicada: solo `Q4_K_M`; no hay versiones de mayor precision (Q8, FP16) en este repo, lo que limita la evaluacion de calidad maxima.
- Sin soporte documentado de tool calling ni function calling, lo que restringe su uso en pipelines de agentes.
- Repositorio con 0 likes y 419 descargas: modelo muy reciente y poco validado por la comunidad.
- El benchmark del autor no ha sido replicado de forma independiente y compara modelos frontier en modo zero-shot, no en sus versiones ajustadas al dominio.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismFastAPI-GGUF
- Modelo ajustado en safetensors: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismFastAPI
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it

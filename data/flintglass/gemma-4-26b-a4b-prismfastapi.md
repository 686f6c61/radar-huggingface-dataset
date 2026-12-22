# flintglass/Gemma-4-26B-A4B-PrismFastAPI

## Resumen

Gemma-4-26B-A4B-PrismFastAPI es un adaptador LoRA (PEFT) publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, un modelo de mezcla de expertos (MoE) de 26.000 millones de parámetros totales con 4.000 millones activos. El adaptador está especializado en la síntesis de APIs REST con FastAPI y Pydantic v2, entrenado sobre el corpus sintético flintglass/PrismFastAPI-Hard-Corpus y verificado mediante ejecución real con fastapi.testclient.TestClient.

El problema que aborda es la baja tasa de acierto de los modelos generalistas al generar aplicaciones FastAPI ejecutables y conformes con Pydantic v2 (sin APIs de la v1). Según la model card, el adaptador eleva el Pass@1 en 10 comprobaciones HTTP en vivo del 70,60 % del modelo base al 86,20 %, con una reducción del 44,9 % en tokens generados (de 1645,4 a 906,4 de media).

Es relevante porque demuestra un patrón de especialización vertical sobre un MoE grande con un adaptador pequeño (el repositorio ocupa 0,1 GB) y licencia Apache-2.0, lo que permite desplegar el modelo base y cargar el LoRA encima sin redistribuir pesos completos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) sobre transformer, heredada de google/gemma-4-26b-a4b-it; el artefacto es un adaptador LoRA (PEFT) |
| Parametros totales | 26.000 millones (modelo base); el adaptador LoRA no declara su número de parámetros entrenables |
| Parametros activos | 4.000 millones (modelo base) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador; existe una variante GGUF publicada por el mismo autor (flintglass/Gemma-4-26B-A4B-PrismFastAPI-GGUF) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (adaptador PEFT); variante GGUF disponible en repositorio separado |
| Modelo base | google/gemma-4-26b-a4b-it |
| Dataset de entrenamiento | flintglass/PrismFastAPI-Hard-Corpus |
| Tamano del repositorio | 0,1 GB |
| Fecha de creacion | 2026-12-21 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/gemma-4-26b-a4b-it, un modelo MoE con 26.000 millones de parámetros totales y 4.000 millones activos por token. El autor no detalla en la información disponible la arquitectura interna del modelo base (número de capas, número de expertos, mecanismo de enrutamiento ni función de activación), por lo que esos datos deben consultarse en la model card del modelo base.

El entrenamiento se realizó como fine-tuning con LoRA (PEFT) sobre el corpus sintético flintglass/PrismFastAPI-Hard-Corpus, compuesto por especificaciones de APIs REST de un solo módulo con la firma create_app() -> FastAPI y estado en memoria. La selección de checkpoint se hizo estrictamente sobre el conjunto de validación (n=300, época 1). La evaluación se ejecuta en un subproceso aislado con fastapi.testclient.TestClient(create_app()) sobre 5 peticiones HTTP visibles y 5 ocultas adversariales, más comprobaciones de higiene AST y de conformidad con Pydantic v2 (v2_clean, cero APIs de Pydantic v1). No se indica en la información disponible si hubo RLHF, DPO u otras etapas de alineamiento, ni el número de tokens de entrenamiento.

## Capacidades

- Generación de código Python para APIs REST con FastAPI, incluyendo definición de rutas, modelos de petición y respuesta y estado en memoria.
- Conformidad con Pydantic v2: el adaptador evita APIs de la v1 (98,2 % de limpieza v2 frente al 87,8 % del base).
- Generación de aplicaciones verificables en ejecución: el modelo produce código que pasa pruebas HTTP reales con TestClient.
- Reducción del número de tokens generados por solución (906,4 de media frente a 1645,4 del base), lo que reduce coste y latencia.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponibles en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la etiqueta de idioma del repositorio.
- Capacidades de visión, audio o modo de razonamiento extendido: no disponibles en la información proporcionada.
- La variante GGUF permite ejecución local en Ollama, llama.cpp y LM Studio.

## Casos de uso

- Generación de microservicios FastAPI en pipelines de desarrollo: el adaptador produce create_app() ejecutables con rutas, modelos Pydantic v2 y estado en memoria, lo que permite generar esqueletos de servicio que ya pasan pruebas HTTP básicas sin revisión manual extensa.
- Prototipado rápido de APIs REST: para equipos que necesitan un backend funcional de un solo módulo (CRUD en memoria, validación de entrada, códigos de estado HTTP), el modelo entrega código conforme a Pydantic v2 con un 86,20 % de acierto en las 10 comprobaciones HTTP de la evaluación.
- Asistente de migración a Pydantic v2: al estar entrenado para evitar APIs de la v1 (98,2 % de limpieza), puede usarse para reescribir modelos y validadores heredados de Pydantic v1 a la sintaxis v2.
- Generación de pruebas de contrato HTTP: el modelo puede producir handlers y modelos que se validan con TestClient, útil para crear fixtures y pruebas de integración en CI.
- Evaluación comparativa de modelos de código: el benchmark de la model card (Pass@1 HTTP en vivo, limpieza Pydantic v2, tokens medios) sirve como referencia para comparar modelos generalistas frente a especialistas en una tarea concreta de backend.
- Despliegue local con cuantización: mediante la variante GGUF publicada por el mismo autor, el modelo puede ejecutarse en Ollama, llama.cpp o LM Studio para asistencia de código sin conexión a servicios en la nube.
- Educación y formación en FastAPI: el modelo genera ejemplos ejecutables y verificables de APIs con Pydantic v2, útiles como material didáctico en talleres de backend.

## Benchmarks y rendimiento

Evaluación con fastapi.testclient.TestClient(create_app()) en un subproceso aislado, hard_test con n=500 y 5.000 comprobaciones HTTP en vivo (5 peticiones visibles y 5 ocultas adversariales por caso), más comprobaciones AST y de higiene Pydantic v2:

| Modelo | Pass@1 HTTP (10) | Visibles-5 | Ocultas-5 | Limpieza Pydantic v2 | Tokens medios |
|---|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismFastAPI (entrenado, época 1) | 86,20 % | 93,4 % | 87,0 % | 98,2 % | 906,4 |
| google/gemma-4-26b-a4b-it (base, zero-shot) | 70,60 % | 79,4 % | 72,8 % | 87,8 % | 1645,4 |
| Qwen3.8-27B (zero-shot) | 61,40 % | 69,0 % | 63,6 % | 96,2 % | 1090,1 |
| Gemma-4-31B-IT (zero-shot) | 58,20 % | 67,2 % | 59,4 % | 78,2 % | 1182,8 |
| Qwen3.6-35B-A3B (zero-shot) | 58,00 % | 71,0 % | 63,2 % | 86,8 % | 1286,8 |
| GPT-OSS-120B (zero-shot) | 51,00 % | 60,4 % | 53,2 % | 73,4 % | 1745,4 |
| DeepSeek-V3.2 (zero-shot) | 21,20 % | 25,0 % | 23,2 % | 53,6 % | 1706,0 |

- Ganancia neta frente al base idéntico: de 70,60 % a 86,20 % (+15,60 puntos).
- Eficiencia de tokens frente al base: de 1645,4 a 906,4 (−44,9 %).
- No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible de forma explícita. Como referencia, el modelo base MoE de 26.000 millones de parámetros totales y 4.000 millones activos requiere cargar los pesos totales (o una cuantización de estos); el adaptador LoRA añade un coste marginal (repositorio de 0,1 GB).
- GPU recomendadas: no indicadas en la información disponible. Para el modelo base MoE de 26B en precisión completa se necesitan aceleradores de centro de datos (A100, H100 o equivalentes); la variante GGUF cuantizada puede reducir el requisito a GPUs de consumo de gama alta (RTX 4090 o similares), aunque el autor no publica cifras concretas.
- Cabe en GPU de consumo: no confirmado en la información disponible; depende de la cuantización elegida de la variante GGUF.
- Opciones de despliegue: Ollama, llama.cpp y LM Studio mediante la variante GGUF (flintglass/Gemma-4-26B-A4B-PrismFastAPI-GGUF); para el adaptador PEFT, carga con la librería PEFT sobre el modelo base. vLLM, TGI u otros servidores no están mencionados en la información disponible.
- Latencia y throughput estimados: no disponibles. El único dato indirecto es la reducción del 44,9 % en tokens generados por solución frente al base, lo que se traduce en menor coste de decodificación por tarea.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Pass@1 HTTP (10) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| Gemma-4-26B-A4B-PrismFastAPI | 26B MoE (4B activos) + LoRA | No disponible | 86,20 % | Apache-2.0 | PEFT LoRA en HF; GGUF separado |
| google/gemma-4-26b-a4b-it | 26B MoE (4B activos) | No disponible | 70,60 % | No disponible en la información | HF |
| Qwen3.8-27B | 27B | No disponible | 61,40 % | No disponible en la información | HF |
| Gemma-4-31B-IT | 31B | No disponible | 58,20 % | No disponible en la información | HF |
| Qwen3.6-35B-A3B | 35B MoE (3B activos) | No disponible | 58,00 % | No disponible en la información | HF |

La comparación se limita a la tarea de síntesis FastAPI + Pydantic v2 evaluada por el autor; no hay datos de benchmarks generales que permitan comparar capacidades fuera de ese dominio.

## Limitaciones y advertencias

- Distribución sintética: el entrenamiento y la evaluación usan especificaciones sintéticas de APIs FastAPI de un solo módulo con estado en memoria; la model card advierte explícitamente de que los resultados no garantizan ganancias equivalentes en aplicaciones de producción multi-servicio con SQL/ORM asíncrono.
- Sesgo de dominio: el adaptador está especializado únicamente en FastAPI + Pydantic v2; fuera de esa tarea su comportamiento es el del modelo base y no se han medido posibles regresiones en otras capacidades.
- Idioma: solo inglés según la etiqueta del repositorio; el rendimiento en castellano no está evaluado.
- Riesgo de alucinación: no evaluado en la información disponible; como todo modelo generativo de código, puede producir APIs que compilan pero no cumplen el contrato HTTP esperado, aunque la tasa de fallo medida es del 13,8 %.
- Licencia: el adaptador es Apache-2.0, pero la licencia del modelo base google/gemma-4-26b-a4b-it no se detalla en la información proporcionada y debe verificarse antes de uso comercial.
- Contexto: la longitud de contexto del modelo base no está indicada en la información disponible.
- Repositorio recién creado: 0 descargas y 0 likes en el momento de la consulta; no hay validación independiente de los resultados publicados por el autor.
- El benchmark compara el adaptador entrenado contra modelos en zero-shot, no contra versiones fine-tuned equivalentes, por lo que la comparación no es homogénea en esfuerzo de ajuste.

## Enlaces

- Repositorio del adaptador en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismFastAPI
- Variante GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismFastAPI-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismFastAPI-Hard-Corpus
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en la model card; no se proporciona URL directa en la información disponible)

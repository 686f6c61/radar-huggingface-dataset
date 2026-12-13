# flintglass/Inkling-2-Mini-PrismTool-Clean-GGUF

## Resumen

Inkling-2-Mini-PrismTool-Clean es un ajuste fino (fine-tune) especializado en function calling y uso de herramientas, desarrollado por Flintglass Labs sobre el modelo base `thinkingmachines/Inkling-2-Mini`. El objetivo declarado es ofrecer un modelo de ~26.000 millones de parametros con alta fiabilidad en la generacion de llamadas a herramientas en formato JSON, incluyendo la capacidad de abstenerse correctamente cuando no procede invocar ninguna funcion. Este repositorio concreto contiene las cuantizaciones GGUF verificadas para `llama.cpp` (Q4_K_M, Q6_K y Q8_0), lo que facilita su despliegue en entornos locales.

El modelo se entrena mediante RLVR (reinforcement learning with verifiable rewards) sobre el corpus propio `flintglass/PrismTool-Clean-Corpus`, con el objetivo de maximizar la exactitud en tareas de tool calling y abstencion. Segun la model card, el checkpoint seleccionado alcanza un 99,20% de exactitud global en un conjunto de test de 500 tareas repartidas en cuatro dominios disjuntos, superando ligeramente a su modelo base en la mayoria de metricas y reduciendo el numero medio de tokens generados.

La relevancia actual radica en que se distribuye bajo licencia Apache-2.0 sin dependencias de datos de Salesforce xLAM, lo que lo hace atractivo para integraciones comerciales en pipelines de agentes y automatizacion, y en que ofrece pesos GGUF listos para usar con `llama.cpp` en hardware de consumo o servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `thinkingmachines/Inkling-2-Mini`; presumiblemente transformer, sin confirmar) |
| Parametros totales | 26.070.385.152 (~26,07 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K, Q8_0 (GGUF); pesos BF16 en el repo base |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (este repo); safetensors/BF16 en el repo base |

## Arquitectura y entrenamiento

No se detalla en la informacion disponible la arquitectura interna del modelo base `thinkingmachines/Inkling-2-Mini` (tipo de transformer, atencion, posibles componentes multimodales). La presencia de un fichero `mmproj-Inkling-2-Mini-BF16.gguf` en el repositorio GGUF sugiere soporte de proyeccion multimodal en el modelo base, aunque la model card no lo describe explicitamente ni lo incluye entre las capacidades evaluadas.

El ajuste fino se realizo con RLVR sobre el corpus `flintglass/PrismTool-Clean-Corpus`, orientado a tareas verificables de tool calling y abstencion. La seleccion del checkpoint (step 20) se hizo estrictamente sobre validacion (n = 500, exactitud global del 100,00%), y la evaluacion final se realizo una sola vez sobre test (n = 500) con decodificacion greedy identica para todos los modelos comparados (`temperature=0.0`, `max_tokens=512`, `reasoning_effort=0.0`). No se especifican el numero de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas adicionales como DPO.

## Capacidades

- Generacion de texto conversacional en ingles.
- Function calling / tool use: genera llamadas a herramientas en JSON valido, con una tasa de JSON valido del 99,60% en el conjunto de test.
- Abstencion: capaz de no emitir llamada a herramienta cuando la tarea no lo requiere (98,90% de exactitud en abstencion).
- Razonamiento multi-step orientado a agentes: el modelo esta disenado para tareas de agente con invocacion de herramientas.
- Integracion con `llama.cpp` mediante formato GGUF.
- Capacidad multimodal: el repositorio incluye un fichero `mmproj` (proyeccion multimodal), aunque la model card no documenta ni evalua capacidades de vision.
- Soporte multilingue: limitado a ingles segun los metadatos.
- Etiquetas think: la model card menciona el parametro `reasoning_effort`, lo que sugiere un modo de razonamiento controlable, aunque no se detalla su funcionamiento.

## Casos de uso

- Agentes de automatizacion de tareas: el modelo puede decidir cuando invocar una herramienta y generar la llamada en JSON valido, lo que permite construir agentes que consulten APIs, bases de datos o servicios externos con alta fiabilidad en el formato.
- Orquestacion de pipelines de CI/CD: integrado via `llama.cpp` o un servidor compatible, puede interpretar instrucciones en lenguaje natural y traducirlas a llamadas de herramientas del pipeline (despliegues, consultas de estado, ejecucion de tests).
- Asistentes de atencion al cliente con backend de acciones: puede gestionar conversaciones y derivar a funciones concretas (consultar pedido, abrir incidencia) con abstencion correcta cuando la consulta es puramente informativa.
- Enrutamiento de intenciones en sistemas multi-herramienta: su alta exactitud en tool call (99,37%) lo hace adecuado como capa de seleccion de herramienta en arquitecturas con muchas funciones disponibles.
- Evaluacion y generacion de datos sinteticos de tool calling: util para generar trazas de llamadas a funciones etiquetadas en ingles para entrenar o validar otros sistemas.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M y Q6_K permiten ejecutar el modelo en estaciones de trabajo con GPU de gama alta o incluso en CPU con `llama.cpp`, sin depender de APIs externas.
- Prototipado de agentes en entornos aislados: al ser Apache-2.0 y ejecutable localmente, encaja en entornos con requisitos de privacidad o sin conectividad.

## Benchmarks y rendimiento

Resultados medidos sobre el modelo sin cuantizar, en test (n = 500), con decodificacion greedy identica:

| Modelo | Overall exact | Tool call exact | Abstention exact | JSON valido | Tokens medios |
|---|---:|---:|---:|---:|---:|
| `thinkingmachines/Inkling-2-Mini` (base) | 98,60% | 98,43% | 98,90% | 98,60% | 211,3 |
| **`flintglass/Inkling-2-Mini-PrismTool-Clean`** | **99,20%** | **99,37%** | **98,90%** | **99,60%** | **198,2** |
| Delta vs base | +0,60 pts | +0,94 pts | 0,00 pts | +1,00 pts | -13,1 (-6,2%) |

Baselines de referencia guardados (mismo prompt y scorer, n = 500):

| Modelo de referencia | Overall exact | Tool call exact | Abstention exact | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (Gen) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (Ver) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B | 93,60% | 94,04% | 92,82% | 96,40% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa por tamano (~26,07 mil millones de parametros): Q4_K_M aproximadamente 15-17 GB, Q6_K aproximadamente 21-23 GB, Q8_0 aproximadamente 27-29 GB (estimaciones por tamano de pesos, no confirmadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamano, una RTX 4090 (24 GB) podria ejecutar Q4_K_M y Q6_K; Q8_0 requeriria GPU de 32 GB o superior (A100 40 GB, H100, RTX A6000).
- Cabe en GPU de consumo: previsiblemente si con Q4_K_M en GPUs de 24 GB; no confirmado.
- Opciones de despliegue: `llama.cpp` (verificado con `llama-cli` en Q4_K_M), y por extension cualquier frontend compatible con GGUF (Ollama, LM Studio, servidores compatibles con la API de OpenAI). No se mencionan vLLM ni TGI para este formato.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Overall exact (n=500) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismTool-Clean | ~26,07 B | no disponible | 99,20% | Apache-2.0 | GGUF + BF16 en HF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | 98,60% | no disponible | HF |
| Qwen3.8-27B | 27 B (nominal) | no disponible | 98,00% | no disponible | referencia OpenRouter |
| GPT-OSS-120B | 120 B | no disponible | 98,80% | no disponible | referencia OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% | no disponible | referencia OpenRouter |

La comparacion se limita al benchmark propio de tool calling del autor; no hay datos de benchmarks generales que permitan una comparacion mas amplia.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta evaluado.
- Los resultados de benchmarks provienen del propio autor y de un unico conjunto de test de 500 tareas; no hay validacion independiente.
- La evaluacion se realizo sobre el modelo sin cuantizar; las cuantizaciones GGUF pueden degradar ligeramente la exactitud (solo se confirma un smoke test en Q4_K_M).
- Riesgo de alucinacion en la generacion de argumentos de herramientas no visto en el corpus de entrenamiento; no se documentan tasas de error fuera del dominio evaluado.
- No se documentan sesgos conocidos ni evaluaciones de seguridad.
- La longitud de contexto no esta especificada, lo que dificulta planificar su uso en conversaciones largas o documentos extensos.
- Aunque la licencia es Apache-2.0 (uso comercial permitido), conviene verificar la licencia del modelo base `thinkingmachines/Inkling-2-Mini`, no indicada en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismTool-Clean-GGUF
- Modelo base del fine-tune (BF16): https://huggingface.co/flintglass/Inkling-2-Mini-PrismTool-Clean
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- `llama.cpp`: https://github.com/ggml-org/llama.cpp

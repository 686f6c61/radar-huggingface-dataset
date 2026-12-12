# flintglass/PrismTool-Clean-27B-GGUF

## Resumen

PrismTool-Clean-27B-GGUF es la distribucion en formato GGUF del modelo PrismTool-Clean-27B, desarrollado por Flintglass Labs. Se trata de un ajuste fino (LoRA) sobre el modelo base Qwen/Qwen3.8-27B, orientado especificamente a la llamada de funciones (function calling), el uso de herramientas y la abstencion controlada (es decir, la capacidad de no invocar una herramienta cuando no procede). El modelo resuelve el problema de la fiabilidad en pipelines de agentes: reducir las llamadas erroneas y mejorar la decision de abstenerse cuando la peticion no encaja con ninguna herramienta disponible.

El modelo cuenta con 27.320.697.856 parametros (aproximadamente 27,3 mil millones) y se distribuye bajo licencia Apache-2.0, lo que permite uso comercial sin restricciones adicionales. El repositorio incluye tres cuantizaciones verificadas para llama.cpp (Q4_K_M, Q5_K_M y Q6_K), pensadas para despliegue local con llama-cli y otras herramientas compatibles. El ajuste se entreno exclusivamente sobre el corpus PrismTool-Clean-Corpus, tambien bajo Apache-2.0.

La relevancia actual del modelo radica en su enfoque en la precision de las llamadas a herramientas y en la abstencion, dos aspectos criticos para sistemas de agentes en produccion. Los resultados publicados por el autor muestran una mejora de +2,21 puntos en exactitud de abstencion y +0,80 puntos en exactitud global frente al modelo base, manteniendo un 100% de JSON valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3.8-27B) con ajuste LoRA |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF); BF16 en el repo del modelo base |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones); safetensors/BF16 en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer derivado de Qwen/Qwen3.8-27B, ajustado mediante LoRA sobre el checkpoint base. El entrenamiento se realizo estrictamente sobre el corpus PrismTool-Clean-Corpus, compuesto al 100% por datos bajo licencia Apache-2.0. El autor indica que el ajuste empleo RLVR (Reinforcement Learning with Verifiable Rewards) y tecnicas de abstencion, segun las etiquetas del repositorio. El checkpoint seleccionado fue el paso 40, elegido exclusivamente sobre el conjunto de validacion (n = 500, exactitud de validacion del 100,00%).

La evaluacion se realizo con decodificacion greedy identica (temperature=0.0, max_tokens=512, enable_thinking=False) tanto para el modelo base como para el ajustado, sobre un conjunto de test disjunto de 500 ejemplos sinteticos. No se dispone de informacion sobre el numero total de tokens de entrenamiento ni sobre la composicion detallada del dataset mas alla de su origen. Las cuantizaciones GGUF fueron verificadas con una prueba de humo en vivo mediante llama-cli para Q4_K_M.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen3.8-27B.
- Llamada de funciones (function calling) y uso de herramientas con salida en JSON valido (100% en las evaluaciones publicadas).
- Abstencion controlada: el modelo decide no invocar una herramienta cuando la peticion no encaja, con una exactitud del 99,45% en el conjunto de test.
- Soporte para pipelines de agentes y razonamiento multi-paso orientado a herramientas.
- Capacidades multilingues limitadas al ingles segun la model card.
- Compatibilidad con llama.cpp y endpoints compatibles (segun etiquetas del repositorio).
- No se menciona soporte de vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Atencion al cliente automatizada con agentes: el modelo puede decidir cuando consultar una API de pedidos, un sistema de tickets o una base de conocimiento, y abstenerse cuando la consulta del usuario no requiere ninguna herramienta, reduciendo llamadas innecesarias.
- Orquestacion de herramientas en produccion: su alta exactitud en llamada de funciones (99,69%) y JSON valido (100%) lo hace adecuado para integrarse en pipelines donde la salida debe ser parseable sin errores.
- Asistentes de desarrollo integrados en IDE: el modelo puede invocar herramientas de compilacion, busqueda de codigo o ejecucion de tests, y abstenerse cuando la peticion es puramente conversacional.
- Automatizacion de flujos RPA: invocacion de acciones concretas (envio de correo, creacion de registros) con decision previa de si la accion procede o no.
- Sistemas de agentes con verificacion de precondiciones: la capacidad de abstencion permite descartar llamadas cuando faltan parametros o el contexto no es suficiente, evitando errores en cascada.
- Despliegue local en estaciones de trabajo: las cuantizaciones Q4_K_M y Q5_K_M permiten ejecutar el modelo en hardware de consumo mediante llama.cpp para prototipado de agentes sin depender de APIs externas.
- Evaluacion y benchmarking de pipelines de tool calling: util como modelo de referencia para medir la fiabilidad de abstencion en sistemas propios.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre el checkpoint BF16/LoRA sin cuantizar (n = 500, decodificacion greedy identica, temperature=0.0, max_tokens=512, enable_thinking=False):

| Modelo | Modo de evaluacion | Exactitud global | Llamada de herramienta | Abstencion | JSON valido | Tokens medios |
|---|---|---:|---:|---:|---:|---:|
| Qwen/Qwen3.8-27B (base) | Greedy identico | 98,80% | 99,69% | 97,24% | 100,00% | 120,0 |
| PrismTool-Clean-27B | Greedy identico | 99,60% | 99,69% | 99,45% | 100,00% | 120,7 |
| Delta vs base | — | +0,80 pts | 0,00 pts | +2,21 pts | 0,00 pts | +0,7 |

Baselines de referencia sin ajuste (JSON guardados, API de OpenRouter, n = 500):

| Modelo | Exactitud global | Llamada de herramienta | Abstencion | JSON valido |
|---|---:|---:|---:|---:|
| Gemma-4-31B-IT (referencia OpenRouter) | 100,00% | 100,00% | 100,00% | 100,00% |
| GPT-OSS-120B (referencia OpenRouter) | 98,80% | 99,06% | 98,34% | 100,00% |
| Qwen3.8-27B (referencia OpenRouter) | 98,00% | 99,06% | 96,13% | 99,80% |
| DeepSeek-V3.2 (referencia OpenRouter) | 95,80% | 99,37% | 89,50% | 100,00% |
| Qwen3.6-35B-A3B (referencia OpenRouter) | 93,60% | 94,04% | 92,82% | 96,40% |

Nota del autor: Gemma-4-31B-IT genero y GPT-OSS-120B verifico a ciegas el corpus; los baselines de Qwen en OpenRouter se ejecutaron con reasoning.effort="low" y max_tokens=2800, mientras que las filas base/entrenado se ejecutaron en local sin thinking y max_tokens=512. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para 27,3 mil millones de parametros, Q4_K_M requiere aproximadamente 16-18 GB, Q5_K_M en torno a 19-21 GB y Q6_K cerca de 22-24 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, cabria esperar A100 40GB, H100, RTX 4090 (24 GB) para Q4_K_M y Q5_K_M, y RTX 3090 para Q4_K_M.
- Cabe en GPU de consumo: si, previsiblemente en RTX 4090, RTX 3090 y RTX 4080 para cuantizaciones Q4_K_M; Q6_K puede requerir 24 GB o mas.
- Opciones de despliegue: llama.cpp (verificado con llama-cli), Ollama y otros entornos compatibles con GGUF; el modelo base en BF16 puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Exactitud global (test propio) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismTool-Clean-27B | 27,3B | no disponible | 99,60% | Apache-2.0 | GGUF + BF16 |
| Qwen/Qwen3.8-27B (base) | ~27B | no disponible | 98,80% | Apache-2.0 | safetensors |
| Gemma-4-31B-IT | ~31B | no disponible | 100,00% (referencia) | no disponible | API OpenRouter |
| DeepSeek-V3.2 | no disponible | no disponible | 95,80% (referencia) | no disponible | API OpenRouter |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | no disponible | 93,60% (referencia) | no disponible | API OpenRouter |

La comparacion debe interpretarse con cautela: los baselines de OpenRouter se ejecutaron con configuraciones de decodificacion distintas (reasoning.effort="low", max_tokens=2800) y sobre el mismo conjunto sintetico del autor, no sobre benchmarks estandar. No se dispone de datos de contexto ni de rendimiento en tareas generales para una comparacion completa.

## Limitaciones y advertencias

- El modelo solo declara soporte de ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Los benchmarks publicados proceden de un conjunto sintetico propio del autor (n = 500), no de benchmarks estandar, por lo que la generalizacion a dominios reales no esta verificada.
- Riesgo de alucinacion inherente al modelo base Qwen3.8-27B; el ajuste se centra en tool calling y abstencion, no en reducir alucinaciones factuales.
- La longitud de contexto no se especifica en la informacion disponible; conviene consultar la model card del modelo base.
- Las cuantizaciones GGUF solo se verificaron con una prueba de humo en llama-cli para Q4_K_M; Q5_K_M y Q6_K no tienen verificacion en vivo documentada.
- El repositorio tiene 2 descargas y 0 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- Aunque la licencia es Apache-2.0 y permite uso comercial, el modelo base Qwen3.8-27B debe cumplir su propia licencia; conviene verificar la compatibilidad antes de desplegar en produccion.
- No se dispone de informacion sobre sesgos conocidos ni sobre el proceso de alineacion mas alla de RLVR.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismTool-Clean-27B-GGUF
- Modelo base (BF16 + LoRA): https://huggingface.co/flintglass/PrismTool-Clean-27B
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismTool-Clean-Corpus
- Modelo original Qwen/Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B

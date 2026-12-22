# flintglass/Gemma-4-26B-A4B-PrismGo-GGUF

## Resumen

Gemma-4-26B-A4B-PrismGo-GGUF es una cuantizacion Q4_K_M en formato GGUF del modelo ajustado Gemma-4-26B-A4B-PrismGo, publicado por el usuario flintglass. Se trata de un fine-tuning del modelo base google/gemma-4-26b-a4b-it (arquitectura MoE de 26B parametros totales con 4B activos) especializado en generacion de codigo Go 1.23 para tareas de sistemas y concurrencia, con verificacion de ejecucion mediante `go vet` y `go test -race`.

El modelo se distribuye como un unico fichero GGUF listo para ejecutarse con llama.cpp u Ollama, lo que facilita su despliegue en entornos locales sin infraestructura GPU de gran escala. Su relevancia radica en que muestra que un fine-tuning sobre un corpus sintetico verificado por ejecucion puede mejorar la tasa de exito en tareas de concurrencia Go respecto al modelo base, reduciendo ademas el numero de tokens generados por solucion.

El repositorio ocupa 16.8 GB y fue creado el 22 de diciembre de 2026. No registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) derivada de google/gemma-4-26b-a4b-it |
| Parametros totales | 25.233.142.046 (~26B) |
| Parametros activos | ~4B (segun el nombre A4B del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp / Ollama) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base google/gemma-4-26b-a4b-it, con aproximadamente 26B parametros totales y unos 4B activos por token. El ajuste se realizo sobre el corpus sintetico flintglass/PrismGo-Hard-Corpus (licencia Apache-2.0), compuesto por tareas de un solo fichero `package solution` en Go 1.23 con biblioteca estandar, orientadas a concurrencia, genericos y handlers HTTP.

La particularidad del entrenamiento es que las soluciones se validan por ejecucion con `go vet ./...` y `go test -race` (ThreadSanitizer) sobre pruebas visibles y pruebas ocultas de estres de alta concurrencia. El checkpoint se selecciono sobre un conjunto de validacion de 300 ejemplos (epoca 1). No se especifica el numero de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de codigo Go 1.23 para tareas de sistemas y concurrencia (goroutines, canales, sincronizacion).
- Sintesis de paquetes Go de un solo fichero con biblioteca estandar.
- Uso de genericos en Go y patrones de concurrencia segura frente a data races.
- Generacion de handlers HTTP en Go.
- Razonamiento de varios pasos para resolver problemas de sistemas.
- Capacidad conversacional (etiqueta `conversational` en el Hub).
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Revision automatizada de codigo Go concurrente: el modelo puede generar y revisar implementaciones de goroutines y canales, detectando patrones propensos a data races gracias a su entrenamiento con `go test -race`.
- Generacion de handlers HTTP en Go: util para prototipar servicios web con biblioteca estandar en pipelines de desarrollo rapido.
- Asistente de refactorizacion de codigo Go con genericos: el modelo ha sido entrenado especificamente en genericos de Go 1.23, por lo que puede proponer versiones genericas de funciones y estructuras existentes.
- Integracion en CI/CD para sugerencias de correccion: al estar en GGUF, puede desplegarse en runners con Ollama y generar parches propuestos que luego se validan con `go vet` y `go test -race` en el propio pipeline.
- Formacion y documentacion tecnica de concurrencia en Go: el modelo puede explicar patrones de sincronizacion y proponer ejemplos verificables.
- Prototipado local sin GPU dedicada: la cuantizacion Q4_K_M permite ejecutar el modelo en portatiles o estaciones de trabajo para tareas de codigo Go sin depender de APIs externas.
- Evaluacion comparativa de soluciones Go: el modelo puede generar multiples alternativas de una misma tarea de concurrencia para que el desarrollador las contraste con pruebas de race detector.

## Benchmarks y rendimiento

Evaluacion oficial con `go1.23.4 linux/amd64` (`go vet ./...` + `go test -race -v ./...`) sobre `hard_test`, `n=500`:

| Modelo | All-Race Pass@1 | go vet Clean | Visible Pass | Hidden Pass | Race-Free | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismGo (Ep 1) | 76.80% | 84.8% | 79.4% | 78.0% | 82.4% | 790.4 |
| google/gemma-4-26b-a4b-it (zero-shot) | 75.20% | 82.8% | 77.6% | 76.2% | 84.4% | 1523.3 |
| GPT-OSS-120B (zero-shot) | 80.40% | 90.0% | 84.4% | 81.6% | 87.8% | 1834.8 |
| Gemma-4-31B-IT (zero-shot) | 75.00% | 83.8% | 77.8% | 76.2% | 80.2% | 969.1 |
| DeepSeek-V3.2 (zero-shot) | 67.00% | 82.8% | 73.2% | 69.4% | 79.0% | 801.3 |
| Qwen3.8-27B (zero-shot) | 57.00% | 68.8% | 60.8% | 58.6% | 70.8% | 1179.5 |
| Qwen3.6-35B-A3B (zero-shot) | 52.40% | 67.4% | 56.2% | 55.8% | 64.2% | 1111.0 |

- Ganancia neta frente al base identico: 75.20% a 76.80% (+1.60 puntos).
- Eficiencia de tokens frente al base: 1523.3 a 790.4 (-48.1%).

## Requisitos de hardware

- VRAM estimada para inferencia en Q4_K_M: aproximadamente 14-16 GB, coherente con un repo de 16.8 GB y un modelo MoE de 26B con 4B activos.
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para ejecucion holgada en Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y previsiblemente en GPUs de 16 GB con margen ajustado; en GPUs de 12 GB requeriria cuantizaciones menores no incluidas en este repo.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/flintglass/Gemma-4-26B-A4B-PrismGo-GGUF:Q4_K_M`), y cualquier runtime compatible con GGUF. vLLM y TGI no estan confirmados para este formato en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | All-Race Pass@1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGo-GGUF | ~26B totales / ~4B activos | no disponible | 76.80% | Apache-2.0 | GGUF en HF |
| google/gemma-4-26b-a4b-it | ~26B totales / ~4B activos | no disponible | 75.20% | no disponible | HF |
| Gemma-4-31B-IT | 31B | no disponible | 75.00% | no disponible | HF |
| DeepSeek-V3.2 | no disponible | no disponible | 67.00% | no disponible | HF |
| Qwen3.6-35B-A3B | 35B totales / 3B activos | no disponible | 52.40% | no disponible | HF |

La comparativa se limita al benchmark de concurrencia Go publicado por el autor; no hay datos de MMLU, HumanEval u otros benchmarks generales en la informacion disponible.

## Limitaciones y advertencias

- El entrenamiento y la evaluacion se realizaron sobre tareas sinteticas de un solo fichero `package solution` en Go 1.23; el autor advierte explicitamente de que las mejoras no garantizan resultados equivalentes en microservicios Go multi-repositorio.
- El modelo esta orientado al ingles segun los metadatos; el rendimiento en otros idiomas no esta documentado.
- Riesgo de alucinacion en APIs de Go o en detalles de concurrencia no cubiertos por el corpus sintetico; se recomienda validar siempre con `go vet` y `go test -race`.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base google/gemma-4-26b-a4b-it, cuya licencia no figura en la informacion proporcionada.
- El modelo no registra descargas ni likes en el momento de la consulta, por lo que no existe validacion independiente de la comunidad sobre las cifras publicadas.
- La cuantizacion Q4_K_M introduce perdida de precision respecto al modelo original en punto flotante; el impacto concreto en las metricas no esta documentado.
- No se dispone de datos sobre longitud de contexto, soporte de tool calling ni modo de razonamiento extendido.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGo-GGUF
- Modelo original ajustado: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGo
- Corpus de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: google/gemma-4-26b-a4b-it (referenciado en los metadatos del Hub)

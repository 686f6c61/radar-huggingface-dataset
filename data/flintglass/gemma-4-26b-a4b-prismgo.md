# flintglass/Gemma-4-26B-A4B-PrismGo

## Resumen
Gemma-4-26B-A4B-PrismGo es un adaptador PEFT LoRA publicado por el usuario flintglass sobre el modelo base google/gemma-4-26b-a4b-it, un modelo de arquitectura Mixture of Experts (MoE) de 26.000 millones de parametros totales con 4.000 millones activos. El adaptador especializa al modelo base en generacion de codigo Go 1.23 para tareas de sistemas y concurrencia, con enfasis en codigo libre de condiciones de carrera (race conditions), uso de generics y manejo de la biblioteca estandar.

El modelo resuelve un problema muy concreto: la generacion de codigo Go concurrente correcto, verificable mediante las herramientas oficiales del ecosistema (go vet y go test -race). A diferencia de ajustes genericos, el autor reporta que el adaptador fue entrenado y evaluado sobre un corpus sintetico (flintglass/PrismGo-Hard-Corpus) de tareas de un solo fichero verificadas ejecutando el detector de carreras de Go (ThreadSanitizer).

Su relevancia radica en que, partiendo de un modelo MoE compacto en activacion (4B parametros activos), consigue una mejora medible frente al base (+1,60 puntos en Pass@1 en su benchmark propio) y una reduccion del 48,1% en tokens generados, lo que lo hace atractivo para despliegues locales con requisitos de eficiencia en generacion de codigo Go.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) sobre el modelo base google/gemma-4-26b-a4b-it; adaptador PEFT LoRA |
| Parametros totales | 26B (modelo base); tamano del adaptador no disponible (repo de 0,1 GB) |
| Parametros activos | 4B (modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (existe una version GGUF publicada por el autor) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT LoRA); GGUF disponible en repositorio separado |

## Arquitectura y entrenamiento
El adaptador se aplica sobre google/gemma-4-26b-a4b-it, un transformer con arquitectura Mixture of Experts que activa 4.000 millones de parametros de un total de 26.000 millones. El ajuste se realizo mediante PEFT LoRA, es decir, se entrenan matrices de baja dimension anadidas a las capas del modelo base sin modificar los pesos originales, lo que reduce drasticamente los requisitos de memoria durante el entrenamiento.

El entrenamiento se realizo sobre el dataset flintglass/PrismGo-Hard-Corpus, descrito por el autor como un corpus sintetico de tareas de un solo fichero en Go 1.23 (paquete solution) centradas en concurrencia, generics y handlers HTTP, verificadas con go vet y go test -race (ThreadSanitizer). El autor indica que el mejor checkpoint se selecciono estrictamente sobre el conjunto de validacion (n=300, epoca 1). No se proporcionan datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es el uso de verificacion ejecutable (execution-verified) como criterio de calidad del dataset, algo poco comun en ajustes de codigo.

## Capacidades
- Generacion de codigo Go 1.23 para tareas de sistemas y concurrencia, con enfasis en codigo libre de race conditions.
- Uso de goroutines, channels, sync y primitivas de concurrencia de la biblioteca estandar.
- Generics en Go y sintaxis moderna del lenguaje.
- Generacion de handlers HTTP con net/http.
- Razonamiento sobre codigo verificable con go vet y go test -race.
- Capacidades generales heredadas del modelo base Gemma-4-26B-A4B-it (generacion de texto, razonamiento, codigo general), aunque el adaptador esta especializado en Go.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos del modelo.

## Casos de uso
- Generacion de codigo concurrente en Go para revision humana: el modelo produce paquetes de un fichero con goroutines y channels que pasan go vet y go test -race, reduciendo el tiempo de revision en tareas de concurrencia.
- Asistente de codigo en IDE para proyectos Go: integrado como backend de autocompletado o chat, aprovecha la especializacion en Go 1.23 y la eficiencia de tokens (790,4 de media frente a 1523,3 del base) para respuestas mas concisas.
- Generacion de handlers HTTP en microservicios: el modelo esta entrenado especificamente en sintesis de handlers HTTP, por lo que es adecuado para prototipar endpoints con net/http.
- Correccion de condiciones de carrera: dada una funcion Go con problemas de concurrencia, el modelo puede reescribirla usando sync.Mutex, channels o atomic, con verificacion posterior mediante go test -race.
- Formacion y evaluacion de desarrolladores: el modelo sirve para generar ejercicios de concurrencia en Go con soluciones verificadas, gracias a su entrenamiento sobre un corpus verificado ejecutablemente.
- Integracion en pipelines de CI/CD para generacion de tests: puede producir tests unitarios de paquetes Go que se ejecutan con el race detector en el pipeline.
- Despliegue local en entornos con recursos limitados: al ser un adaptador LoRA sobre un MoE de 4B activos, permite inferencia en una sola GPU consumer, util para equipos que no pueden usar APIs en la nube.

## Benchmarks y rendimiento
El autor publica un benchmark propio denominado hard_test (n=500), evaluado con go1.23.4 linux/amd64, go vet ./... y go test -race -v ./... sobre tests visibles y tests de estres ocultos de alta concurrencia:

| Modelo | All-Race Pass@1 | go vet Clean | Visible Pass | Hidden Pass | Race-Free | Avg Tokens |
|---|---:|---:|---:|---:|---:|---:|
| Gemma-4-26B-A4B-PrismGo (Ep 1) | 76,80% | 84,8% | 79,4% | 78,0% | 82,4% | 790,4 |
| google/gemma-4-26b-a4b-it (base, zero-shot) | 75,20% | 82,8% | 77,6% | 76,2% | 84,4% | 1523,3 |
| GPT-OSS-120B (zero-shot) | 80,40% | 90,0% | 84,4% | 81,6% | 87,8% | 1834,8 |
| Gemma-4-31B-IT (zero-shot) | 75,00% | 83,8% | 77,8% | 76,2% | 80,2% | 969,1 |
| DeepSeek-V3.2 (zero-shot) | 67,00% | 82,8% | 73,2% | 69,4% | 79,0% | 801,3 |
| Qwen3.8-27B (zero-shot) | 57,00% | 68,8% | 60,8% | 58,6% | 70,8% | 1179,5 |
| Qwen3.6-35B-A3B (zero-shot) | 52,40% | 67,4% | 56,2% | 55,8% | 64,2% | 1111,0 |

Datos destacados reportados por el autor: ganancia neta frente al base de +1,60 puntos (75,20% a 76,80%) y reduccion del 48,1% en tokens generados (1523,3 a 790,4). Cabe senalar que la tasa Race-Free del adaptador (82,4%) es ligeramente inferior a la del base (84,4%). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Como referencia, un MoE de 26B totales con 4B activos en cuantizacion de 4 bits requiere del orden de 14-16 GB de VRAM, aunque el autor no publica cifras oficiales.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: no confirmado por el autor; el modelo base es un MoE de 26B, por lo que en cuantizacion baja podria caber en GPUs de 24 GB (RTX 4090, RTX 3090), pero no hay datos oficiales.
- Opciones de despliegue: el autor publica una version GGUF en flintglass/Gemma-4-26B-A4B-PrismGo-GGUF, lo que permite despliegue con Ollama, llama.cpp y LM Studio. Para el adaptador PEFT LoRA en safetensors se requiere cargar el modelo base con librerias compatibles (transformers/PEFT), aunque el autor no detalla el procedimiento.
- Latencia y throughput estimados: no disponibles. El unico dato de eficiencia es el promedio de tokens generados en el benchmark (790,4 frente a 1523,3 del base).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Pass@1 (benchmark del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-26B-A4B-PrismGo | 26B MoE (4B activos) | no disponible | 76,80% | Apache 2.0 | HF (adaptador LoRA + GGUF) |
| google/gemma-4-26b-a4b-it (base) | 26B MoE (4B activos) | no disponible | 75,20% | Apache 2.0 | HF |
| Gemma-4-31B-IT | 31B | no disponible | 75,00% | no disponible | HF |
| Qwen3.6-35B-A3B | 35B MoE (3B activos) | no disponible | 52,40% | no disponible | HF |
| GPT-OSS-120B | 120B | no disponible | 80,40% | no disponible | no disponible |

La comparativa se basa exclusivamente en el benchmark propio del autor sobre tareas Go verificadas con go vet y go test -race; no hay datos de benchmarks estandar comparables. El adaptador supera al base en Pass@1 y en eficiencia de tokens, pero queda por debajo de GPT-OSS-120B en todas las metricas del benchmark, a costa de un modelo mucho mayor.

## Limitaciones y advertencias
- El entrenamiento y la evaluacion se realizaron sobre tareas sinteticas de un solo fichero (package solution); el autor advierte explicitamente que el rendimiento no garantiza mejoras equivalentes en microservicios Go multi-repositorio.
- La tasa Race-Free del adaptador (82,4%) es ligeramente inferior a la del modelo base (84,4%), por lo que la especializacion mejora Pass@1 pero no la ausencia de carreras en todos los casos.
- El modelo solo soporta ingles segun los metadatos; no hay soporte multilingue confirmado.
- La longitud de contexto no esta documentada; no se recomienda asumir la del modelo base sin verificarla.
- El adaptador es un PEFT LoRA: requiere cargar el modelo base google/gemma-4-26b-a4b-it (26B) para su uso en safetensors, lo que implica los requisitos de memoria del modelo completo.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 22 de diciembre de 2026; no existe validacion independiente de la comunidad.
- Riesgo de alucinacion en codigo Go fuera del dominio de concurrencia y sistemas: el ajuste esta sesgado hacia ese dominio.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo base Gemma-4, que pueden imponer condiciones adicionales.
- No hay informacion sobre sesgos conocidos ni sobre el procedimiento de evaluacion de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGo
- Version GGUF: https://huggingface.co/flintglass/Gemma-4-26B-A4B-PrismGo-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismGo-Hard-Corpus
- Modelo base: https://huggingface.co/google/gemma-4-26b-a4b-it

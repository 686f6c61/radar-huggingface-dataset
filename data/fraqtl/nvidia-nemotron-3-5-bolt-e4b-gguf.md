# fraQtl/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF

## Resumen

NVIDIA-Nemotron-3.5-Bolt-E4B es un modelo de lenguaje conversacional desarrollado por NVIDIA, distribuido originalmente en formato BF16 bajo la licencia OpenMDW-1.1. Esta ficha describe la cuantizacion GGUF Q4_K publicada por el usuario fraQtl, que reduce el peso del modelo un 18,1 % respecto a la version Q4_K_M oficial de NVIDIA manteniendo un comportamiento cercano al modelo original en tareas de instrucciones y tool calling. El repositorio contiene unicamente los pesos del modelo de lenguaje en un solo fichero GGUF de 5.060.482.208 bytes.

El modelo base cuenta con 7.518.069.290 parametros totales segun los safetensors publicados, lo que lo situa en la categoria de modelos de ~7,5B. La nomenclatura "E4B" sugiere una variante con aproximadamente 4 mil millones de parametros activos, aunque no se dispone de confirmacion tecnica en la informacion proporcionada. El contexto, los idiomas soportados y la arquitectura interna no estan documentados en la model card de esta cuantizacion.

La relevancia de esta publicacion es metodologica: el autor documenta con mediciones reproducibles (KL por ventanas congeladas, MMLU-Pro completo sobre 12.032 preguntas y BFCL v4 sobre 1.240 prompts) como un type map distinto y una calibracion propia producen una cuantizacion mas compacta que la de NVIDIA con menos respuestas alteradas. Es un ejemplo de evaluacion rigurosa de cuantizaciones, no solo de un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base NVIDIA Nemotron-3.5-Bolt-E4B; transformer segun nomenclatura Nemotron, no confirmado en la informacion) |
| Parametros totales | 7.518.069.290 |
| Parametros activos | no disponible (la nomenclatura E4B sugiere ~4B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K (unico fichero en el repo) |
| Idiomas soportados | no disponible |
| Licencia | openmdw-1.1 (Open Model Development and Weights) |
| Formato de pesos | GGUF (llama.cpp); el modelo base en BF16 usa safetensors |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo base en la documentacion proporcionada: ni el tipo de transformer, ni si emplea mezcla de expertos, atencion lineal o mecanismos hibridos. La nomenclatura "E4B" y el tamano total de 7,5B parametros apuntan a una posible configuracion con expertos y ~4B parametros activos, pero es una inferencia no verificada. Tampoco se documentan los datos de entrenamiento, el numero de tokens, la composicion del dataset ni si hubo fases de RLHF o DPO.

Lo que si esta documentado es el proceso de cuantizacion de esta version concreta. El autor parte del layout de tipos de tensor de unsloth UD-Q4_K_XL (32 bytes mas pequeno que el fichero de unsloth) y aplica una importance matrix derivada de una mezcla propia de calibracion de chat y tool calling. Ademas, aplica un paso de redondeo propio sobre tensores que representan aproximadamente el 55 % de los bytes del fichero; el resto, incluido el embedding y la cabeza de salida atados, conserva los codigos estandar de llama.cpp. Un build de control sin ese redondeo cambia 1.106 respuestas frente a las 1.150 de este fichero (p = 0,21), lo que indica que la mejora frente al Q4_K_M de NVIDIA proviene del type map y de la calibracion, no del redondeo.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repo y el uso de plantillas de chat en la calibracion confirman uso en dialogos multi-turno.
- Tool calling / function calling: evaluado explicitamente con BFCL v4 sobre 1.240 prompts, con puntuacion de 1.112 (practicamente identica a las versiones de NVIDIA y unsloth).
- Razonamiento y conocimiento: evaluado con MMLU-Pro completo (12.032 preguntas), lo que implica capacidad de razonamiento de nivel experto en dominios academicos.
- Capacidades multilingues: no disponible en la informacion.
- Vision: el modelo base parece incluir un proyector de vision (la model card indica que no esta incluido en este repo), por lo que esta cuantizacion es solo texto.
- Modo thinking, audio u otras capacidades especiales: no disponible.

## Casos de uso

- Asistentes conversacionales en produccion con recursos limitados: al ocupar 5,06 GB en disco y comportarse de forma casi identica al original en instrucciones y tool calling, es adecuado para desplegar un asistente de chat en una sola GPU de consumo o incluso en CPU con llama.cpp.
- Agentes con function calling: la puntuacion BFCL v4 de 1.112 sobre 1.240 prompts (frente a 1.121 de NVIDIA y 1.115 de unsloth) lo hace valido para pipelines de agentes que invocan APIs, siempre que se acepte una diferencia marginal de aciertos.
- Razonamiento y respuesta a preguntas de dominio academico: con 4.894 respuestas correctas en MMLU-Pro frente a 4.992 del bf16 original, sirve para tareas de QA tecnico donde un 2 % de perdida de precision sea aceptable a cambio de reducir el peso casi cinco veces respecto al BF16.
- Despliegue en entornos con VRAM ajustada: en una RTX 4090 o RTX 3090 (24 GB) cabe holgadamente con contexto largo; en GPUs de 8 GB es viable con offload parcial de capas a CPU.
- Prototipado e investigacion de cuantizaciones: el repositorio documenta metodologia reproducible (KL por ventanas, bootstrap pareado, intervalos de confianza), util para quien quiera replicar o comparar tecnicas de cuantizacion.
- Servicio de chat de bajo coste en CPU: con llama.cpp y decodificacion greedy, el modelo puede servir peticiones secuenciales en servidores sin GPU, aunque el throughput sera bajo y no se dispone de cifras medidas.
- Integracion en pipelines CI/CD de evaluacion de modelos: el harness descrito (MMLU-Pro greedy, BFCL v4) se puede reutilizar para validar regresiones de cuantizacion antes de desplegar.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y miden el comportamiento de esta cuantizacion frente al modelo original y a otras cuantizaciones. Decodificacion greedy, mismo harness para todos los ficheros.

| Fichero | Bytes | Respuestas cambiadas vs original (MMLU-Pro) | Respuestas correctas |
|---|---|---|---|
| Original bf16 | no disponible | 0 | 4.992 |
| NVIDIA Q4_K_M | 6.180.446.208 | 2.522 | 4.819 |
| unsloth UD-Q4_K_XL | 5.060.482.240 | 1.031 | 4.980 |
| fraQtl Q4_K (este repo) | 5.060.482.208 | 1.150 | 4.894 |

| Prueba | NVIDIA Q4_K_M | unsloth UD-Q4_K_XL | fraQtl Q4_K |
|---|---|---|---|
| BFCL v4 (1.240 prompts) | 1.121 | 1.115 | 1.112 |

| Metrica KL | Este fichero vs unsloth UD-Q4_K_XL |
|---|---|
| KL de tarea (cambio, IC 95 %) | -16,0 % [-22,7, -8,8]; 0,0762 vs 0,0907 |
| KL general (cambio, IC 95 %) | +3,4 % [-13,2, +23,9]; 0,149 vs 0,144 |
| Ventanas con menor KL (tarea / general) | 54/80 / 32/64 |

El autor senala que el KL general no es significativamente distinto del de unsloth, y que sobre texto de conocimiento puro este fichero esta un 21,6 % mas lejos del original. Frente a NVIDIA Q4_K_M, la reduccion de respuestas cambiadas es estadisticamente solida (p = 3,4e-180) y se mantiene en la mitad par predefinida (260 vs 978). No se han publicado resultados de benchmarks estandar adicionales (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero pesa 5,06 GB; con overhead de contexto y cache KV, una estimacion prudente es 6-8 GB para contexto moderado. No se dispone de cifras oficiales de contexto ni de consumo de cache KV.
- GPU recomendadas: RTX 4090 o RTX 3090 (24 GB) para contexto largo sin offload; RTX 4070 Ti / 4080 (12-16 GB) para contexto medio; A100 o H100 solo si se necesita concurrencia alta, ya que el modelo es pequeno para esas GPUs.
- GPU de consumo: cabe en GPUs de 8 GB (RTX 3060 Ti, RTX 4060) con contexto limitado; en 6 GB requiere offload parcial de capas a CPU.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama (importando el GGUF), y servidores compatibles con endpoints GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requeririan el modelo base en safetensors.
- Latencia y throughput: no disponibles; el autor no publica mediciones de velocidad. En CPU el rendimiento sera bajo para uso interactivo; en una RTX 4090 se espera un throughput alto por el tamano reducido, pero sin cifras verificadas no se puede concretar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro (correctas) | BFCL v4 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| fraQtl Q4_K (este repo) | 7,52B totales | no disponible | 4.894 | 1.112 | openmdw-1.1 | GGUF, 5,06 GB |
| NVIDIA Q4_K_M oficial | 7,52B totales | no disponible | 4.819 | 1.121 | openmdw-1.1 | GGUF, 6,18 GB |
| unsloth UD-Q4_K_XL | 7,52B totales | no disponible | 4.980 | 1.115 | openmdw-1.1 | GGUF, 5,06 GB |
| Modelo base bf16 | 7,52B totales | no disponible | 4.992 | no disponible | openmdw-1.1 | safetensors BF16 |

La comparativa se limita a variantes del mismo modelo base porque no se dispone de datos de benchmarks frente a modelos de otros desarrolladores. Cabe destacar que unsloth UD-Q4_K_XL obtiene mas respuestas correctas (4.980) que este fichero (4.894) con practicamente el mismo tamano, aunque este ultimo tiene un KL de tarea un 16 % menor.

## Limitaciones y advertencias

- Solo contiene los pesos del modelo de lenguaje: el proyector de vision del modelo base no esta incluido, por lo que no hay capacidades multimodales en este repo.
- Perdida de precision medible: cambia 1.150 respuestas de MMLU-Pro respecto al bf16 original y acierta 98 respuestas menos que este (4.894 vs 4.992). Para tareas sensibles a la exactitud, conviene validar con el harness propio.
- Peor en conocimiento puro: el KL sobre texto de conocimiento es un 21,6 % peor que el de unsloth UD-Q4_K_XL, aunque la diferencia en KL general no es significativa.
- Licencia OpenMDW-1.1: es una licencia "other" con terminos propios; antes de uso comercial hay que revisar el texto en openmdw.ai, ya que no es una licencia OSI estandar.
- Idiomas y contexto no documentados: no se puede garantizar el comportamiento en castellano ni en contextos largos sin pruebas propias.
- Riesgo de alucinacion: inherente a los modelos de ~7,5B; no hay evaluaciones de factualidad en la informacion disponible.
- Sesgos: no se documentan evaluaciones de sesgo o toxicidad para el modelo base ni para esta cuantizacion.
- Resultados acotados: el autor indica explicitamente que las mediciones describen solo este fichero y los rivales nombrados, con decodificacion greedy y un unico harness; no son extrapolables a otras configuraciones de sampling.
- Repositorio de terceros: la cuantizacion la publica un usuario independiente (fraQtl), no NVIDIA; la trazabilidad y el mantenimiento dependen de ese autor.

## Enlaces

- Repositorio GGUF: https://huggingface.co/fraQtl/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Cuantizacion oficial NVIDIA Q4_K_M: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-4GB
- Cuantizacion unsloth: https://huggingface.co/unsloth/NVIDIA-Nemotron-3.5-Bolt-E4B-GGUF
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1-1/
- llama.cpp: https://github.com/ggml-org/llama.cpp

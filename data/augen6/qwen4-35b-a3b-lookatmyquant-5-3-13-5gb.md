# augen6/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB

## Resumen

Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB es una cuantizacion extrema del modelo base Qwen/Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) con 35.000 millones de parametros totales y 3.000 millones activos. La publica el usuario independiente augen6 bajo el ecosistema LookAtMyQuant, un runtime de inferencia que combina pesos residentes en RAM con expertos en frio almacenados en disco y leidos bajo demanda mediante `os.pread`. El objetivo es ejecutar un MoE de 35B con un pico de solo 5,3 GB de RAM, manteniendo 13,5 GB de pesos en almacenamiento flash, lo que permite desplegarlo en equipos con memoria unificada limitada (Apple Silicon) o GPUs de consumo.

El checkpoint se construye a partir de los pesos de la variante LookAtMyQuant de 14,7 GB y anade cuatro conjuntos de enrutadores intercambiables (`stock`, `balanced`, `sweetspot` y `turbo`) que permiten canjear precision por reduccion del trafico de lectura desde flash, sin modificar los pesos de los expertos. La relevancia actual reside en que demuestra una via practica para servir modelos MoE grandes en hardware modesto, aunque a costa de latencia dependiente del ancho de banda de almacenamiento y de una precision inferior a la del modelo original.

El repositorio tiene un tamano de 21,9 GB en disco y una licencia no especificada en la informacion disponible. La model card esta redactada en ingles y declara unicamente el idioma ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) del modelo base Qwen4-35B-A3B, empaquetado con runtime LookAtMyQuant (split RAM/flash) |
| Parametros totales | 35.000 millones (heredados del modelo base) |
| Parametros activos | 3.000 millones (heredados del modelo base) |
| Longitud de contexto | no disponible (la model card menciona evaluaciones de 8K a 32K y divergencia 0-16K, pero no declara el contexto maximo) |
| Tipos de cuantizacion | Cuantizacion propietaria LookAtMyQuant con expertos en frio empaquetados; no se detallan bits por peso |
| Idiomas soportados | Ingles (`en`) |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetados (`layer_XX_packed.safetensors`, `head_packed.safetensors`, `embed_packed.safetensors`, `steering.safetensors`, `luts.safetensors`) y binarios de expertos en frio (`layer_XX_cold.bin`) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer MoE con 35B parametros totales y 3B activos por token. Esta ficha no reentrena el modelo: aplica una cuantizacion y un esquema de almacenamiento jerarquico. Las capas densas, la cabeza de salida y los expertos enrutados mas calientes residen en memoria (4,78 GB de pesos calientes mas enrutadores conmutables, 0,256 GB de cache LRU de expertos frios y unos 0,45 GB de cache KV y sobrecarga de runtime). Los expertos frios se guardan en ficheros `layer_XX_cold.bin` alineados a 4096 bytes y se leen bajo demanda mediante `os.pread` con una cache LRU de 256 MB.

La innovacion principal es el conjunto de cuatro enrutadores intercambiables incluidos en `steering.safetensors` (unos 40 MB cada uno), que permiten ajustar el trafico de lectura por token sin tocar los pesos de los expertos. Ademas, incorpora una tabla n-gram/embedding de 100 millones de tokens (7,07 GB) con lectura en paralelo de 16 vias y fijacion opcional de buckets calientes en RAM (`--ple-ram-mb`). El runtime soporta Apple Silicon (MLX) y NVIDIA CUDA, y puede combinarse con un drafter especulativo de 4 bits de 51,9 MB. No se detallan en la informacion disponible los datos de entrenamiento, el numero de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento matemático: la model card reporta resultados en competicion matematica (60 items), MATH-500 nivel 5 (67 items) y ciencia de posgrado (64 items).
- Razonamiento multi-hop con contexto largo: evaluaciones de 8K a 32K tokens con hasta 100 % de acierto en el modo `balanced` y `sweetspot`.
- Modo de pensamiento: la API de Python expone un parametro `thinking=True` para activar razonamiento extendido (etiquetas think).
- Generacion de codigo: no se documenta de forma explicita en la model card; no disponible como capacidad verificada.
- Tool calling / function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma explicita; el modo thinking y el contexto largo lo permiten tecnicamente, pero no hay validacion publicada.
- Multilingue: solo ingles declarado.
- Decodificacion especulativa: compatible con el drafter de 4 bits del mismo autor (1,87 tokens por paso de verificacion, sin perdida).

## Casos de uso

- Inferencia de un MoE de 35B en equipos con poca memoria: el split de 5,3 GB de pico permite ejecutar el modelo en un Apple M5 Max o en una GPU de consumo con 8-12 GB de VRAM, leyendo expertos frios desde SSD NVMe a 12,51 GB/s medidos.
- Razonamiento matematico asistido en local: los modos `stock` y `balanced` alcanzan 80,00 % y 71,67 % en competicion matematica, adecuados para tutoria o verificacion de calculos sin conexion.
- Analisis de documentos largos: las pruebas de 8K-32K multi-hop con 98-100 % de acierto permiten resumir o responder preguntas sobre informes extensos en un solo paso.
- Despliegue en portatiles Apple Silicon: con MLX y el drafter de 4 bits se alcanzan 71,8 tokens/s en modo `sweetspot`, suficiente para chat interactivo.
- Servicio por lotes en GPU H100: 157 tokens/s en modo `sweetspot` con lectura de expertos solapada, util para procesar colas de peticiones donde la precision del 84,41 % sea aceptable.
- Prototipado de bajo coste: al reducir el requisito de RAM a 5,3 GB, permite experimentar con un MoE de 35B en estaciones de trabajo sin GPUs de gama alta, a cambio de depender del almacenamiento.
- Evaluacion de tecnicas de cuantizacion: los cuatro enrutadores y las metricas de divergencia por token lo convierten en banco de pruebas para estudiar el equilibrio precision/rendimiento en MoE.

## Benchmarks y rendimiento

Resultados declarados en la model card para los cuatro modos de enrutador (263 items combinados):

| Modo de enrutador | Lectura flash/token | Comp. matematica (60) | MATH-500 L5 (67) | Ciencia posgrado (64) | Multi-hop 8K-32K (72) | Precision combinada | Divergencia 0-16K (nats/token) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `stock` | 160,0 MB | 80,00 % | 98,51 % | 75,00 % | 98,61 % | 88,59 % | 0,0495 |
| `balanced` | 139,7 MB | 71,67 % | 97,01 % | 73,44 % | 100,00 % | 86,31 % | 0,0628 |
| `sweetspot` (por defecto) | 78,4 MB | 70,00 % | 95,52 % | 68,75 % | 100,00 % | 84,41 % | 0,0813 |
| `turbo` | 53,2 MB | 70,00 % | 100,00 % | 59,38 % | 81,94 % | 78,33 % | 0,1004 |

Velocidad de decodificacion en un solo flujo (suma de kernels de GPU y lecturas solapadas, `bs=1`):

| Modo | H100 (tokens/s) | Apple M5 Max (tokens/s) | M5 Max + drafter 4 bits (tokens/s) |
|---|---:|---:|---:|
| `stock` | 151,5 | 57,5 | 54,9 |
| `balanced` | 152,8 | 58,3 | 61,8 |
| `sweetspot` | 157,0 | 61,0 | 71,8 |
| `turbo` | 158,8 | 62,1 | 73,8 |

No se han publicado resultados de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- RAM: pico de 5,3 GB (4,78 GB de pesos calientes, 0,256 GB de cache LRU y unos 0,45 GB de cache KV y runtime).
- Almacenamiento: 17,07 GB de expertos frios y 21,89 GB totales en disco; se recomienda SSD NVMe por el ancho de banda de lectura (12,51 GB/s medidos en M5 Max).
- GPU recomendadas: NVIDIA H100 (151-159 tokens/s), Apple M5 Max con memoria unificada (57-74 tokens/s). No se documentan resultados en RTX 4090 ni en otras GPU de consumo.
- GPU de consumo: no hay datos publicados de VRAM necesaria ni de rendimiento en RTX 4090, 4080 o similares; el diseno de 5,3 GB de pico sugiere que podria caber en GPUs de 8-12 GB, pero no esta verificado en la informacion disponible.
- Opciones de despliegue: runtime LookAtMyQuant (`pip install git+https://github.com/ShinMegamiBoson/lookatmyquant.git`), con soporte MLX (Apple Silicon) y CUDA (NVIDIA). No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: ver tabla de velocidad de decodificacion; el rendimiento depende criticamente del ancho de banda del almacenamiento y del modo de enrutador.

## Comparativa con modelos similares

Comparativa dentro de la propia familia LookAtMyQuant del modelo base Qwen4-35B-A3B:

| Version | Memoria | Almacenamiento | Precision combinada | Divergencia 0-16K (nats/token) |
|---|---:|---:|---:|---:|
| 19,1 GB | 19,1 GB | 26,13 GB | 90,11 % | 0,0206 |
| 14,7 GB | 14,7 GB | 21,69 GB | 88,59 % | 0,0495 |
| 11,4 GB | 11,4 GB | 18,45 GB | 85,17 % | 0,0922 |
| **5,3-13,5 GB split (esta ficha)** | **5,3 GB pico** | **17,07 GB frio** | **84,41 % / 88,59 %** | **0,0813 / 0,0495** |
| 3,5-10,6 GB mobile split | 3,5 GB pico | 15,62 GB frio | 85,17 % / 74,90 % | 0,0922 / 0,1284 |

No se dispone de datos de benchmarks de otros modelos de 35B MoE en la informacion proporcionada para una comparativa cruzada; no disponible.

## Limitaciones y advertencias

- Precision reducida: el modo por defecto (`sweetspot`) baja al 84,41 % en la evaluacion combinada frente al 90,11 % de la variante de 19,1 GB; el modo `turbo` cae al 78,33 %.
- Dependencia del almacenamiento: el rendimiento depende del ancho de banda del SSD; discos lentos degradaran gravemente la latencia.
- Solo ingles declarado; no hay soporte multilingue verificado.
- Licencia no disponible: no se puede confirmar el uso comercial ni las restricciones de redistribucion.
- Riesgo de alucinacion: no se documentan evaluaciones de veracidad ni de sesgos; el modelo base no se describe en la informacion disponible.
- Ecosistema cerrado: requiere el runtime LookAtMyQuant; no hay soporte declarado para vLLM, llama.cpp u otros motores estandar.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que limita la validacion independiente.
- Tool calling y capacidades de agente no documentadas; no apto para produccion en esos escenarios sin validacion propia.
- El contexto maximo no se declara; las pruebas llegan a 32K, pero no se confirma el limite real del modelo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/augen6/Qwen4-35B-A3B-LookAtMyQuant-5.3-13.5GB
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de 14,7 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-14.7GB
- Variante de 19,1 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-19.1GB
- Variante de 11,4 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-11.4GB
- Variante mobile split de 3,5-10,6 GB: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-3.5-10.6GB
- Drafter especulativo de 4 bits: https://huggingface.co/shinmegamiboson/Qwen4-35B-A3B-LookAtMyQuant-drafter
- Runtime LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant

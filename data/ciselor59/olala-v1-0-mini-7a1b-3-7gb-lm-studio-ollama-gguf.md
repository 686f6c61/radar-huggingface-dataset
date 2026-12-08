# ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo transformer desarrollado por OVHai LLM (OVHcloud) y publicado bajo licencia Apache 2.0. Esta ficha concreta corresponde a una cuantización GGUF independiente realizada por el usuario ciselor59, que reduce el modelo original de 13,59 GB en bf16 a 3,72 GB mediante una receta de cuantización mixta por tensor (un formato distinto por tensor) optimizada con imatrix. El resultado es un archivo que conserva el 88,8 % de coincidencia en el token top-1 respecto al bf16 original, por encima de cuantizaciones Q4_K_M de terceros de mayor tamaño.

El modelo base cuenta con 6.775.272.608 parámetros reales (aproximadamente 6,78 mil millones), pese a la denominación comercial "7A1B" del autor original. Está orientado a generación de texto conversacional y dispone de un modo de razonamiento configurable mediante el parámetro `reasoning_effort` (valores `low`, `medium`, `high`), controlado a través de la plantilla de chat.

La relevancia de esta ficha es doble: por un lado, demuestra que es posible obtener una fidelidad superior a cuantizaciones más grandes con un archivo notablemente más pequeño; por otro, advierte de una limitación crítica de despliegue: el modelo requiere el fork de llama.cpp de OVHcloud, ya que la arquitectura `olala` no está soportada por llama.cpp estándar, LM Studio ni Ollama sin el adaptador propietario del cuantizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (arquitectura `olala`, requiere fork de llama.cpp de OVHcloud) |
| Parametros totales | 6.775.272.608 (aprox. 6,78 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta mixta por tensor (imatrix); el repo ofrece variantes Ciselor 3.7G y Q5_K_M v4; el modelo base dispone de q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | No disponible (el benchmark incluye pruebas en frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tamano del repo: 7,5 GB; archivo principal de 3,72 GB) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su identificador (`olala`) y de que se trata de un transformer de aproximadamente 6,78 mil millones de parametros. El modelo incorpora un modo de razonamiento configurable mediante `reasoning_effort`, con valores `low`, `medium` y `high`; el valor `none` provoco bucles en las pruebas del cuantizador y se desaconseja. La plantilla de chat v4 modifica unicamente la cabecera del GGUF (plantilla y `general.name`), manteniendo los pesos byte a byte identicos a la version con plantilla original.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. La cuantizacion se realizo con `llama-quantize` del propio fork de OVHcloud, aplicando una receta de un formato de cuantizacion por tensor verificada por Ciselor, lo que permite reproducibilidad completa. El benchmark del cuantizador emplea 40 preguntas con respuesta verificable (matematicas, logica, datos factuales, instrucciones, codigo, frances y rechazo a inventar), a temperatura 0 y con un maximo de 2.000 tokens por respuesta.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento configurable mediante `reasoning_effort` (`low`, `medium`, `high`), con modo `low` por defecto en la plantilla v4.
- Resolucion de problemas matematicos y de logica (incluidos en el benchmark de 40 preguntas).
- Generacion de codigo (evaluada en el benchmark del cuantizador).
- Seguimiento de instrucciones y capacidad de rechazar la invencion de datos.
- Capacidades multilingues: el benchmark incluye preguntas en frances; el resto de idiomas no esta documentado.
- No se documenta soporte de tool calling, function calling, agentes, vision ni audio.

## Casos de uso

- Despliegue en CPU sin GPU: con 3,72 GB y un rendimiento medido de 23,3 tokens/s en un Intel i7-9750H de 6 hilos, es viable para asistentes locales en equipos sin acelerador dedicado.
- Prototipado de chatbots conversacionales en local: la ventana de contexto no esta documentada, pero el modo conversacional y la plantilla de chat permiten integrarlo en interfaces de chat mediante el adaptador de Ciselor para LM Studio u Ollama.
- Razonamiento ligero en entornos con memoria limitada: el modo `reasoning_effort` permite ajustar el coste computacional por consulta, usando `low` para respuestas rapidas y `high` para tareas que requieren mas pasos.
- Evaluacion comparativa de cuantizaciones: el repositorio incluye el conjunto de 40 preguntas y el protocolo, lo que permite reproducir y auditar la calidad de la cuantizacion en hardware propio.
- Tareas de generacion de codigo y matematicas en entornos educativos o de investigacion, dado que el benchmark cubre ambas areas y el modelo base es Apache 2.0.
- Distribucion de un modelo compacto en aplicaciones de escritorio: el adaptador descarga el modelo automaticamente en Windows y Linux, lo que simplifica la integracion en herramientas de escritorio.
- Investigacion sobre tecnicas de cuantizacion: la receta mixta por tensor y los datos de fidelidad (88,8 % top-1) sirven como referencia para estudiar el compromiso tamano-fidelidad.

## Benchmarks y rendimiento

Benchmark de 40 preguntas del cuantizador (temperatura 0, una ejecucion por pregunta, maximo 2.000 tokens, `llama-cli` del fork de OVHcloud, commit `55c22dc`, CPU Intel i7-9750H, 6 hilos, `-fa 1 -nr -ctk q8_0 -ctv q8_0`):

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Metricas adicionales del cuantizador:

| Metrica | Ciselor 3.7G v4 | Referencia |
|---|---|---|
| Tamano | 3,72 GB | Q5_K_M oficial 5,99 GB (-38 %); Q4_K_M de terceros 5,69 GB (-35 %); receta compacta documentada 4,27 GB (-13 %) |
| Fidelidad top-1 respecto a bf16 | 88,8 % | Q4_K_M de terceros 85,2 %; receta compacta 85,2 %; Q5_K_M oficial 92,2 % |
| Velocidad de generacion | 23,26 ± 0,06 tokens/s | Q5_K_M oficial 22,34 ± 0,14 tokens/s (+4 %) |
| Procesamiento de prompt | Igual que Q5_K_M | - |

Las dos respuestas incorrectas de la version 3.7G v4 coinciden con las del Q5_K_M oficial: "je irai" en lugar de "j'irai" (el bf16 acierta) y la pregunta trampa sobre cuantos meses tienen 28 dias (ningun archivo acierta). El cuantizador advierte que se trata de una ejecucion por pregunta: son indicaciones, no estadisticas.

## Requisitos de hardware

- VRAM estimada: el archivo pesa 3,72 GB; con overhead de contexto y cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) cabe en GPUs de 6 GB o mas. En CPU pura funciona sin VRAM dedicada.
- GPU recomendadas: no hay datos especificos del cuantizador; por tamano, es adecuado para RTX 3060, RTX 4060, RTX 4090, A100 y H100, aunque el benchmark publicado se ejecuto exclusivamente en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con 6 GB o mas de VRAM, siempre que se use el fork de llama.cpp de OVHcloud.
- Opciones de despliegue: exclusivamente el fork de llama.cpp de OVHcloud (github.com/OVHai-LLM/llama.cpp); en LM Studio y Ollama solo mediante el Ciselor Adapter. Los botones "Use this model" de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- Latencia y throughput: 23,26 tokens/s de generacion en CPU (Intel i7-9750H, 6 hilos); procesamiento de prompt igual al Q5_K_M oficial. Tiempo de 18 minutos para 40 preguntas con hasta 2.000 tokens por respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tamano del archivo | Fidelidad top-1 vs bf16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Olala v1.0 mini 7A1B Ciselor 3.7G v4 | 6,78 mil millones | No disponible | 3,72 GB | 88,8 % | Apache 2.0 | Requiere fork de OVHcloud o adaptador |
| Olala v1.0 mini 7A1B Q5_K_M v4 (Ciselor) | 6,78 mil millones | No disponible | 5,99 GB | 92,2 % | Apache 2.0 | Requiere fork de OVHcloud o adaptador |
| Olala v1.0 mini 7A1B bf16 (OVHcloud) | 6,78 mil millones | No disponible | 13,59 GB | 100 % (referencia) | Apache 2.0 | Requiere fork de OVHcloud |
| Q4_K_M de terceros (Olala) | 6,78 mil millones | No disponible | 5,69 GB | 85,2 % | Apache 2.0 | No especificado |

No se dispone de datos de benchmarks comparativos con modelos de otros desarrolladores de tamano similar en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no se carga en llama.cpp estandar, LM Studio ni Ollama sin el fork de OVHcloud o el Ciselor Adapter; los botones de despliegue automatico de Hugging Face no funcionan.
- El valor `reasoning_effort: none` provoca bucles de repeticion segun las pruebas del cuantizador.
- A temperatura 0 con decodificacion greedy, el modelo tiende a repetirse hasta el limite de tokens; este comportamiento ya aparece en el bf16 original y no es atribuible a la cuantizacion.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion; el benchmark incluye pruebas de rechazo a inventar, pero con una sola ejecucion por pregunta.
- La longitud de contexto no esta documentada, lo que limita la planificacion de cargas con entradas largas.
- Los idiomas soportados no estan documentados; solo hay evidencia de pruebas en frances e ingles.
- La fidelidad del 88,8 % top-1 implica que aproximadamente una de cada nueve predicciones difiere del bf16, con impacto potencial en tareas sensibles a la precision.
- El benchmark se ejecuto en CPU con una unica ejecucion por pregunta; el propio autor lo califica de indicativo, no estadistico.
- No hay informacion sobre sesgos conocidos del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero el requisito de un fork especifico de llama.cpp puede condicionar el despliegue en produccion.
- El cuantizador no esta afiliado a OVHcloud; se trata de una cuantizacion independiente del modelo oficial.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-Ollama.GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Cuantizacion Q5_K_M v4 del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Ciselor Adapter para LM Studio y Ollama: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga directa del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp

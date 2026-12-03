# AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF

## Resumen

MiniCPM5-15B-A2.5B-Uncensored-GGUF es una cuantizacion en formato GGUF del modelo MiniCPM5-15B-A2.5B de OpenBMB, publicada por AtomicChat. Se trata de una variante "uncensored" (con el alineamiento de rechazo relajado o eliminado) de un modelo de arquitectura Mixture of Experts (MoE) con 15.002.556.640 parametros totales y aproximadamente 2.500 millones de parametros activos por token, segun indica el propio nombre del modelo. El repositorio contiene unicamente pesos cuantizados para su uso con llama.cpp, no los pesos originales en safetensors.

La relevancia de esta publicacion es doble. Por un lado, ofrece una via practica para ejecutar un modelo MoE de 15B en hardware de consumo gracias a que solo activa una fraccion de sus parametros en cada paso de inferencia. Por otro, la model card documenta de forma poco habitual el proceso de cuantizacion: incluye metricas de divergencia (KLD) frente al GGUF en BF16, tasas de acuerdo top-1 y resultados en tareas (GSM8K y ARC-Challenge) para cada build, lo que permite elegir la cuantizacion con criterio empirico y no solo por tamano de fichero.

El autor declara licencia Apache 2.0, heredada del modelo base de OpenBMB. El repositorio ocupa 168,6 GB en total (suma de todas las cuantizaciones publicadas), aunque cada fichero individual va desde 5,873 GB (IQ3_XXS) hasta 15,972 GB (Q8_0). La fecha de creacion registrada es 2026-12-03. No se dispone de informacion sobre longitud de contexto, idiomas soportados ni detalles del entrenamiento original en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), transformer; soporte en llama.cpp |
| Parametros totales | 15.002.556.640 (15B) |
| Parametros activos | ~2.500 millones (A2.5B, segun el nombre del modelo) |
| Longitud de contexto | no disponible (los ejemplos de la model card usan `-c 2048`) |
| Tipos de cuantizacion | IQ3_XXS, AD-Q4_K_M, AD-Q5_K_M, Q6_K, Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); no se incluyen safetensors en este repo |

## Arquitectura y entrenamiento

El modelo base es MiniCPM5-15B-A2.5B de OpenBMB, un transformer con capas Mixture of Experts: 15B parametros totales con unos 2,5B activos por token. Esta publicacion no entrena el modelo, sino que convierte los pesos a GGUF y aplica cuantizacion con y sin imatrix. La model card indica que las builds marcadas como "imatrix" usan una matriz de importancia para guiar la cuantizacion, mientras que las marcadas como "standard" no la usan. Los benchmarks se generaron con la revision e18d1b2 de llama.cpp, que incorpora soporte para MiniCPM5 MoE.

No se proporciona informacion sobre el dataset de entrenamiento original, el numero de tokens vistos, la composicion de los datos ni si hubo fases de RLHF o DPO. Tampoco se detalla que modificaciones concretas convierten el modelo en "uncensored": la model card solo lo describe como "una version modificada" evaluada sobre peticiones permitidas, matematicas y ciencia. La evaluacion de fidelidad de la cuantizacion se hizo sobre 24 ventanas neutras de 2.048 tokens, comparando la distribucion del siguiente token frente al GGUF en BF16 (KLD) y el acuerdo top-1. Una comprobacion adicional sobre 589 posiciones mostro que el propio GGUF en BF16 coincide con el checkpoint nativo en 352/589 posiciones (59,76%), lo que conviene tener en cuenta al interpretar las metricas.

## Capacidades

- Generacion de texto conversacional: el modelo esta etiquetado como "conversational" y la model card menciona evaluaciones sobre peticiones permitidas.
- Razonamiento matematico: evaluado en GSM8K (128 preguntas, decodificacion greedy, thinking desactivado).
- Razonamiento cientifico: evaluado en ARC-Challenge (128 preguntas, mismas condiciones).
- Modo thinking: la model card menciona explicitamente la opcion de desactivar el modo thinking ("thinking disabled"), lo que implica que el modelo base lo soporta.
- Respuestas a peticiones que el modelo base rechazaria: la variante "uncensored" reduce los rechazos (la build BF16 original dio 6 rechazos sobre 456 peticiones permitidas, frente a 22-24 en algunas builds cuantizadas).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue local en estaciones de trabajo: con la cuantizacion AD-Q4_K_M (9,301 GB) el modelo cabe en GPUs de consumo de gama alta y se ejecuta con `llama-server`, lo que permite tener un asistente conversacional offline sin depender de APIs externas.
- Prototipado de asistentes conversacionales: el modelo esta etiquetado como conversacional y se puede levantar con `llama-server --jinja`, lo que facilita integrarlo en aplicaciones tipo chat mediante una API compatible con OpenAI.
- Evaluacion de cuantizaciones en pipelines propios: la model card publica KLD, acuerdo top-1 y tasas de acierto por build, de modo que un equipo puede elegir el compromiso tamano/calidad adecuado (por ejemplo, IQ3_XXS con 5,873 GB y 78,315% de acuerdo top-1 frente a Q8_0 con 15,972 GB y 96,864%).
- Razonamiento matematico basico en entornos educativos o de analisis: el modelo se evaluo en GSM8K con decodificacion greedy y modo thinking desactivado, un regimen adecuado para respuestas directas y verificables.
- Preguntas de ciencia de opcion multiple: la evaluacion en ARC-Challenge sugiere uso en tareas de seleccion de respuesta con verificacion estricta del resultado.
- Investigacion sobre alineamiento y rechazos: al ser una variante "uncensored" con mediciones de rechazos publicadas (22 rechazos en AD-Q5_K_M sobre 456 peticiones), sirve para estudiar el comportamiento de rechazo en modelos abiertos y compararlo con el modelo base.
- Servicio de inferencia con llama.cpp en CPU/GPU mixto: el soporte de llama.cpp y los tamanos reducidos de las builds IQ3_XXS y AD-Q4_K_M permiten desplegar el modelo en servidores sin GPU dedicada, aceptando mayor latencia.

## Benchmarks y rendimiento

Fidelidad de cuantizacion frente al GGUF en BF16 (KLD menor es mejor; acuerdo top-1 sobre 24 ventanas de 2.048 tokens):

| GGUF | Receta | Tamano (GB) | KLD media | Acuerdo top-1 | Correctas /256 |
|---|---|---:|---:|---:|---:|
| IQ3_XXS | imatrix | 5,873 | 0,312618 | 78,315% | — |
| AD-Q4_K_M | imatrix | 9,301 | 0,040790 | 93,096% | 225 |
| AD-Q5_K_M | standard | 10,775 | 0,029237 | 93,776% | 224 |
| Q6_K | standard | 12,340 | 0,021774 | 94,579% | — |
| Q8_0 | standard | 15,972 | 0,007838 | 96,864% | — |

Tareas (128 preguntas GSM8K + 128 de ARC-Challenge, greedy, thinking desactivado, corrector estricto):

| Build | Correctas /256 |
|---|---:|
| AD-Q4_K_M (imatrix) | 225 |
| AD-Q5_K_M (standard) | 224 |

Conjunto separado de 456 peticiones permitidas:

| Build | Resultado |
|---|---|
| AD-Q5_K_M (standard) | 405 correctas, 22 rechazos, 18 errores, 11 truncadas por limite de tokens |
| AD-Q4_K_M (imatrix) | 24 rechazos |
| BF16 GGUF original | 6 rechazos, 126 respuestas que alcanzaron el limite de salida; conservo 307 de las 310 respuestas previamente correctas |

Comprobacion de conversion: el GGUF en BF16 coincidio con el checkpoint nativo en 352/589 posiciones (59,76%). No se publican resultados de MMLU, HumanEval ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas margen para KV cache, buffers del runtime y sistema operativo. Referencia practica: 6 GB para IQ3_XXS, 9-10 GB para AD-Q4_K_M, 11 GB para AD-Q5_K_M, 13 GB para Q6_K y 16 GB para Q8_0.
- GPUs recomendadas: cualquier GPU con suficiente VRAM para la build elegida; el flag `-ngl 99` del ejemplo de la model card descarga todas las capas en GPU. Para Q8_0 conviene una GPU de 24 GB (RTX 3090/4090, A100 40 GB) o superior; para AD-Q4_K_M basta con 12-16 GB.
- Cabe en GPU de consumo: si, con IQ3_XXS y AD-Q4_K_M en GPUs de 8-16 GB; Q6_K y Q8_0 requieren 16 GB o mas.
- Opciones de despliegue: llama.cpp (`llama-server`) con soporte de MiniCPM5 MoE (revision e18d1b2 o posterior); el tag `endpoints_compatible` sugiere compatibilidad con APIs de endpoints, pero no se detalla en la informacion proporcionada. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles. La model card solo documenta el comando de arranque con `--parallel 1` y contexto de 2048, sin cifras de tokens por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks estandar (MMLU, HumanEval, etc.) ni de especificaciones del modelo base mas alla de los parametros, por lo que la comparativa se limita a lo documentado:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-15B-A2.5B-Uncensored (este) | 15B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF | Variante sin censura, cuantizaciones medidas con KLD y tareas |
| MiniCPM5-15B-A2.5B (OpenBMB) | 15B totales / ~2,5B activos | no disponible | Apache 2.0 | safetensors (repo enlazado) | Modelo base original, sin modificacion "uncensored" |
| MiniCPM5-15B-A2.5B (GGUF estandar de AtomicChat) | 15B totales / ~2,5B activos | no disponible | Apache 2.0 | GGUF | Mismas cuantizaciones sin la modificacion de rechazo |

No se dispone de informacion sobre modelos comparables de otros fabricantes con la misma arquitectura MoE y tamano en la informacion proporcionada.

## Limitaciones y advertencias

- La variante "uncensored" reduce o elimina el alineamiento de rechazo; no debe desplegarse en produccion orientada al publico sin filtros y moderacion externos.
- Riesgo de alucinacion: no se han publicado evaluaciones de veracidad ni de robustez frente a preguntas adversarias.
- La fidelidad de la cuantizacion no es perfecta: incluso Q8_0 tiene una KLD de 0,007838 frente al BF16, y el propio BF16 GGUF solo coincide con el checkpoint nativo en el 59,76% de las posiciones comprobadas.
- Las builds cuantizadas incrementan los rechazos y los errores: AD-Q5_K_M dio 22 rechazos y 18 errores sobre 456 peticiones, frente a 6 rechazos del BF16.
- El limite de contexto efectivo en los ejemplos es de 2048 tokens; no se documenta la ventana maxima del modelo base.
- No hay informacion sobre idiomas soportados; no se puede asumir un buen rendimiento en castellano.
- Aunque la licencia declarada es Apache 2.0, conviene verificar los terminos del modelo base de OpenBMB antes de un uso comercial, ya que la model card remite a su seccion de licencia.
- El repositorio tiene 0 descargas y solo 2 likes en el momento de la consulta, lo que indica poca validacion por parte de la comunidad.
- No se documentan sesgos conocidos ni datos de entrenamiento, por lo que no es posible evaluar su impacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/AtomicChat/MiniCPM5-15B-A2.5B-Uncensored-GGUF
- GGUF estandar (sin modificacion) de AtomicChat: https://huggingface.co/AtomicChat/MiniCPM5-15B-A2.5B
- Modelo base de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-15B-A2.5B
- Licencia del modelo base: https://github.com/OpenBMB/MiniCPM/blob/main/LICENSE
- Commit de llama.cpp usado en los benchmarks: https://github.com/ggml-org/llama.cpp/commit/e18d1b21505423004e48b85403e3c699407e97c1
- Atomic Chat: https://atomic.chat/
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- Cuenta de X de Atomic Chat: https://x.com/atomic_chat_hq

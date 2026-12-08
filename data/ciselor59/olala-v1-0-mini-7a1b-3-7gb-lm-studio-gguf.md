# ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-GGUF

## Resumen

Olala v1.0 mini 7A1B es un modelo de lenguaje de tipo Mixture of Experts (MoE) desarrollado por OVHai LLM (la división de IA de OVHcloud) que activa aproximadamente 1.000 millones de parámetros de un total de 6.775 millones. Esta ficha corresponde concretamente a la cuantización GGUF de 3,72 GB publicada por el usuario independiente ciselor59 bajo el nombre Ciselor 3.7G, una receta de cuantización mixta (un formato distinto por tensor) construida con el `llama-quantize` oficial de OVHcloud sobre los pesos en bf16 del modelo base (13,59 GB).

El interés de esta publicación no está en el modelo en sí, sino en el trabajo de compresión: consigue un archivo un 38 % más pequeño que el Q5_K_M oficial (5,99 GB) manteniendo una fidelidad del 88,8 % de coincidencia en el token top-1 respecto a bf16, superior a la de cuantizaciones hasta un 53 % más grandes. Además incluye una plantilla de chat revisada (v4) que reduce un 44 % los tokens generados sin aumentar los errores en el conjunto de prueba del autor.

Es relevante ahora porque demuestra que las arquitecturas MoE con pocos parámetros activos se pueden llevar a tamaños manejables en CPU y equipos de consumo, aunque con una advertencia importante: requiere el fork de llama.cpp de OVHcloud y no funciona con llama.cpp estándar, LM Studio ni Ollama sin el adaptador propietario del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE), tipo transformer; requiere el fork de llama.cpp de OVHcloud (arquitectura `olala`) |
| Parametros totales | 6.775.272.608 (6,78 mil millones) |
| Parametros activos | aproximadamente 1.000 millones (denominacion 7A1B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta Ciselor 3.7G (un formato por tensor); el modelo base ofrece q5_k_m, q6_k, q8_0 y bf16 |
| Idiomas soportados | no disponible (la model card menciona pruebas en frances e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (3,72 GB); el modelo base en safetensors bf16 (13,59 GB) |
| Tamano del repositorio | 7,5 GB |
| Descargas | 5.270 |
| Fecha de creacion | 23 de noviembre de 2026 |

## Arquitectura y entrenamiento

El modelo base es un transformer con capas de mezcla de expertos: de los 6.775 millones de parametros totales solo se activan aproximadamente 1.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo una capacidad de representacion propia de un modelo de mayor tamano. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esa informacion no esta disponible en la documentacion proporcionada.

La innovacion destacable de esta publicacion concreta es doble. Por un lado, la receta de cuantizacion por tensor de Ciselor, que asigna formatos distintos a cada matriz de pesos para maximizar la fidelidad por byte. Por otro, la plantilla de chat v4, que introduce un parametro `reasoning_effort` con valores `low`, `medium` y `high` (por defecto `low` en v4) y una linea de sistema mas corta; los pesos son identicos byte a byte entre ambas plantillas, solo cambia la cabecera GGUF. El autor advierte de que el valor `none` provoca bucles de repeticion. La cuantizacion se genero con el binario `llama-quantize` oficial de OVHcloud, lo que permite reproducir el archivo y verificar las metricas.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con niveles de esfuerzo configurables mediante `reasoning_effort` (`low`, `medium`, `high`).
- Resolucion de problemas matematicos y de logica sencillos (incluidos en el conjunto de 40 preguntas del autor).
- Generacion de codigo basico y seguimiento de instrucciones.
- Capacidad de rechazar la invencion de datos: el conjunto de prueba incluye preguntas especificas de "negarse a inventar".
- Soporte multilingue limitado: las pruebas documentadas cubren frances e ingles.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio en la informacion disponible.

## Casos de uso

- Asistente conversacional local en equipos sin GPU dedicada: con 3,72 GB y 23,3 tokens/s en un Intel i7-9750H de 6 hilos, el modelo es viable en portatiles de gama media para chat de uso personal.
- Prototipado rapido de aplicaciones de razonamiento: el parametro `reasoning_effort` permite ajustar el coste entre respuestas cortas (`low`) y respuestas mas elaboradas (`high`) sin cambiar de modelo.
- Evaluacion de tecnicas de cuantizacion: el repositorio incluye el protocolo completo (40 preguntas, temperatura 0, `benchmark_v4_questions.json`), util para investigadores que quieran replicar o comparar recetas de compresion.
- Generacion de codigo en entornos con recursos limitados: el modelo maneja instrucciones de programacion basicas y cabe en un contenedor de 4 GB de RAM.
- Tareas de clasificacion y extraccion de informacion en frances e ingles: el modelo muestra competencia en ambos idiomas en las pruebas del autor.
- Educacion y demostraciones de IA local: el adaptador de Ciselor permite desplegarlo en LM Studio u Ollama con un solo comando (`CONNECT_OLLAMA` y `ollama run ciselor/olala`), lo que facilita talleres y demos sin infraestructura cloud.
- Filtrado y moderacion de contenido con capacidad de rechazo: la prueba explicita de "negarse a inventar" sugiere utilidad en tareas donde la abstención es preferible a la alucinacion.

## Benchmarks y rendimiento

Datos del autor sobre 40 preguntas con respuesta verificable (matematicas, logica, hechos, instrucciones, codigo, frances y rechazo a inventar), temperatura 0, una ejecucion por pregunta, maximo 2.000 tokens, `llama-cli` de OVHcloud (commit `55c22dc`), CPU Intel i7-9750H con 6 hilos, `-fa 1 -nr -ctk q8_0 -ctv q8_0`:

| Configuracion | Correctas | Incorrectas | Bucles de repeticion | Tokens generados | Tiempo total |
|---|---|---|---|---|---|
| OVHcloud bf16, plantilla original | 34 | 0 | 6 | 27.901 | 53 min |
| OVHcloud Q5_K_M, plantilla original | 35 | 2 | 3 | 23.196 | 23 min |
| Ciselor 3.7G, plantilla original | 33 | 2 | 5 | 28.980 | 28 min |
| Ciselor 3.7G v4 | 35 | 2 | 3 | 16.296 | 18 min |

Velocidad medida con `llama-bench` (misma CPU, 6 hilos, 5 ejecuciones, generacion de 128 tokens): Ciselor 3.7G alcanza 23,26 ± 0,06 tokens/s frente a 22,34 ± 0,14 tokens/s del Q5_K_M oficial, un 4 % mas rapido. El procesamiento de prompt es equivalente. La fidelidad de token top-1 respecto a bf16 es del 88,8 %, frente al 85,2 % de un Q4_K_M de terceros y del 85,2 % de la receta compacta documentada por OVHcloud. El autor advierte de que son indicaciones de una sola ejecucion por pregunta, no estadisticas.

## Requisitos de hardware

- VRAM/RAM estimada: 3,72 GB para los pesos mas overhead de contexto; con cache KV cuantizada (`-ctk q8_0 -ctv q8_0`) el consumo adicional es reducido.
- GPU recomendadas: no se documentan pruebas en GPU; el autor solo publica mediciones en CPU (Intel i7-9750H, 6 hilos).
- Cabe en GPU de consumo: si, cualquier GPU con 6 GB o mas de VRAM deberia poder alojarlo, aunque no hay datos publicados de rendimiento en GPU.
- Cabe en CPU: si, con 23,3 tokens/s en un portatil de 2019 de 6 hilos.
- Opciones de despliegue: exclusivamente mediante el fork de llama.cpp de OVHcloud (`github.com/OVHai-LLM/llama.cpp`); con el adaptador de Ciselor funciona en LM Studio y Ollama (Windows y Linux). Los botones "Use this model" de Hugging Face (llama.cpp estandar, Ollama, vLLM) no funcionan con este archivo.
- Latencia y throughput: 23,26 tokens/s en generacion y procesamiento de prompt equivalente al Q5_K_M oficial en la CPU de prueba.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Fidelidad top-1 vs bf16 | Tamano | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Ciselor 3.7G v4 (esta ficha) | 6,78 B totales / ~1 B activos | no disponible | 88,8 % | 3,72 GB | Apache 2.0 | GGUF, requiere fork de OVHcloud o adaptador |
| OVHcloud Q5_K_M (oficial) | 6,78 B totales / ~1 B activos | no disponible | 92,2 % | 5,99 GB | Apache 2.0 | GGUF oficial, mismo fork |
| Q4_K_M de terceros | 6,78 B totales / ~1 B activos | no disponible | 85,2 % | 5,69 GB | Apache 2.0 | GGUF, mismo fork |
| Receta compacta documentada por OVHcloud | 6,78 B totales / ~1 B activos | no disponible | 85,2 % | 4,27 GB | Apache 2.0 | GGUF, mismo fork |

No se dispone de datos de benchmarks comparativos con modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Requiere el fork de llama.cpp de OVHcloud: llama.cpp estandar, LM Studio y Ollama no pueden cargar la arquitectura `olala` por si solos; sin el adaptador de Ciselor el archivo es inutilizable en las herramientas habituales.
- Los botones de descarga e inferencia de Hugging Face (llama.cpp, Ollama, vLLM) no funcionan con este archivo.
- El modelo base presenta bucles de repeticion con decodificacion greedy a temperatura 0, incluso en bf16; el autor lo documenta como comportamiento del modelo, no de la cuantizacion. El valor `reasoning_effort: none` provoca bucles adicionales.
- Fidelidad inferior al Q5_K_M oficial (88,8 % frente a 92,2 % de coincidencia top-1): si se prioriza la maxima calidad, el autor recomienda su propia publicacion Q5_K_M v4.
- Las metricas provienen de una sola ejecucion por pregunta en una CPU concreta; no son estadisticamente robustas.
- No hay informacion sobre sesgos, composicion del dataset de entrenamiento, numero de tokens vistos ni proceso de alineacion (RLHF/DPO).
- Idiomas soportados no documentados oficialmente; las pruebas se limitan a frances e ingles.
- Longitud de contexto no disponible, lo que impide planificar casos de uso con documentos largos.
- El autor declara no estar afiliado a OVHcloud; es una cuantizacion independiente de un modelo Apache 2.0, por lo que la licencia permisiva se mantiene, pero sin soporte oficial.
- El repositorio tiene 5.270 descargas y solo 1 like, lo que sugiere poca validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face de esta cuantizacion: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-3.7GB-LM-Studio-GGUF
- Modelo base: https://huggingface.co/OVHaiLLM/Olala-v1.0-mini-7A1B
- Cuantizacion Q5_K_M v4 del mismo autor: https://huggingface.co/ciselor59/Olala-v1.0-mini-7A1B-Q5_K_M-v4-LM-Studio-Ollama.GGUF
- Adaptador de Ciselor para LM Studio y Ollama: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio
- Descarga directa del adaptador: https://huggingface.co/ciselor59/Ciselor-Adapter-for-LM-Studio/resolve/main/Ciselor_Adapter.zip
- Fork de llama.cpp de OVHcloud: https://github.com/OVHai-LLM/llama.cpp

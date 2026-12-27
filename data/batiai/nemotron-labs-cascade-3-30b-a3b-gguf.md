# batiai/Nemotron-Labs-Cascade-3-30B-A3B-GGUF

## Resumen

Nemotron-Labs-Cascade-3-30B-A3B es un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por NVIDIA, disenado especificamente para tareas de codigo agentico y razonamiento. Cuenta con 31,6 mil millones de parametros totales pero solo 3 mil millones activos por token, lo que permite velocidades de decodificacion muy altas para su tamano y una ventana de contexto de hasta 1 millon de tokens.

Esta ficha corresponde a la version cuantizada en GGUF publicada por BatiAI, que facilita su ejecucion en llama.cpp y Ollama en hardware de consumo y estaciones de trabajo. La cuantizacion recomendada es IQ4_XS (17,1 GB), que segun las pruebas del publicador obtiene 8/8 en un conjunto propio de problemas de programacion con prompts en coreano y alcanza unos 279 tokens por segundo en una RTX 6000 Ada con descarga completa de capas.

Su relevancia actual radica en combinar razonamiento con modo de pensamiento activado, soporte de tool calling y un rendimiento reportado por NVIDIA de 75,7 en SWE-bench Verified y 93,8 en AIME 2026, todo ello en un paquete que cabe en un Mac de 32 GB o en una GPU consumer de gama alta con la cuantizacion adecuada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE), transformer |
| Parametros totales | 31.577.940.288 (31,6B) |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 1M tokens (en la practica limitada por memoria) |
| Tipos de cuantizacion | IQ3_XXS, IQ4_XS (recomendada), Q3_K_M, Q4_K_M, Q6_K |
| Idiomas soportados | Coreano (ko), ingles (en) |
| Licencia | OpenMDW License Agreement v1.1 (heredada de NVIDIA) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en BF16 en el repo base de NVIDIA |
| Tamano del repo | 36,0 GB |
| Libreria | llama.cpp |
| Modelo base | nvidia/Nemotron-Labs-Cascade-3-30B-A3B |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Mixture-of-Experts con 31,6B de parametros totales y 3B activos por token, lo que reduce drasticamente el coste computacional por token generado frente a un modelo denso de tamano equivalente. Esta caracteristica explica que, con solo 3B parametros activos, la decodificacion sea muy rapida incluso en cuantizaciones de 4 bits. NVIDIA lo entrena como modelo de razonamiento, con un modo de pensamiento activado por defecto que precede a la respuesta final.

El modelo base fue entrenado por NVIDIA; la model card de esta version cuantizada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos figuran como no disponibles. La cuantizacion de BatiAI se genero directamente desde los pesos BF16 oficiales con una matriz de importancia (imatrix) y se verifico mediante una puerta de publicacion que comprueba carga, firma del autor, salida en coreano, aritmetica y una llamada real a herramienta. Un detalle tecnico relevante es que los tensores de expertos de esta arquitectura no se dividen en bloques IQ3, por lo que caen a un tipo de 4 bits: IQ3_XXS acaba con un tamano casi identico a IQ4_XS pero con menor precision, lo que convierte a IQ4_XS en la opcion dominante.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento con modo de pensamiento (etiquetas think) activado por defecto.
- Generacion de codigo: el publicador verifico tareas de intervalos, cache LRU, Dijkstra, parser de expresiones sin `eval`, programacion dinamica de monedas y extraccion de chosung coreano.
- Soporte de tool calling / function calling, siempre que el modo de pensamiento permanezca activado.
- Capacidades agenticas y de razonamiento multi-paso, orientadas a flujos de trabajo de programacion agentica.
- Matematicas y resolucion de problemas de competicion (NVIDIA reporta 93,8 en AIME 2026).
- Despliegue en llama.cpp con `--jinja` para aplicar la plantilla de chat del modelo y obtener llamadas a herramientas en JSON estandar.

## Casos de uso

- Asistente de programacion agentico en local: con tool calling y modo de pensamiento activo, el modelo puede editar archivos, ejecutar comprobaciones y encadenar pasos multi-paso en un flujo tipo IDE o CLI, ejecutandose en una estacion de trabajo con 32 GB de RAM o una GPU de gama alta.
- Automatizacion de tareas de codigo en pipelines: integrado via llama-server con `--jinja`, puede generar parches o fragmentos de codigo a partir de issues y validarlos con asserts en un paso de CI, aprovechando la velocidad de decodificacion (~280 tok/s en RTX 6000 Ada) para reducir la latencia por tarea.
- Atencion en coreano e ingles: el modelo produce coreano fluido y puede gestionar conversaciones multi-turno; resulta adecuado para servicios bilingues ko/en que necesitan respuestas naturales en coreano sin depender de traduccion intermedia.
- Resolucion de problemas matematicos y logicos: su rendimiento reportado en AIME 2026 (93,8) lo hace apto para tutoria asistida o generacion de explicaciones paso a paso con modo de pensamiento, siempre que se acepte el coste de tokens de razonamiento.
- Agentes de herramienta en entornos con presupuesto de memoria: al ocupar solo 17,1 GB en IQ4_XS, se puede desplegar en un Mac de 32 GB para agentes que llaman a APIs externas (consultas de tiempo, bases de datos, herramientas internas) con contexto moderado.
- Extraccion y procesamiento de texto en coreano: tareas como extraccion de chosung, normalizacion o generacion de resumenes en coreano, con la advertencia de que a temperatura 0,7 puede colar alguna palabra en ingles.
- Razonamiento sobre contextos largos: aunque la ventana teorica es de 1M tokens, en la practica se limita al memoria disponible; con `-c 65536` sobre 32 GB se pueden cubrir documentos extensos o repositorios de tamano medio.

## Benchmarks y rendimiento

Datos reportados por NVIDIA (segun la model card de la cuantizacion):

| Benchmark | Resultado |
|---|---|
| SWE-bench Verified | 75,7 |
| AIME 2026 | 93,8 |

Pruebas propias del publicador (BatiAI). No son un benchmark formal y corresponden a una unica ejecucion greedy de 8 problemas con prompts en coreano, por lo que una diferencia de ±1 es ruido:

| Cuantizacion | Aciertos (8 problemas) | Tiempo total | Velocidad (llama-bench tg128, RTX 6000 Ada) |
|---|---|---|---|
| IQ3_XXS | 6/8 | 84 s | 282,8 tok/s |
| IQ4_XS (recomendada) | 8/8 | 28 s | 279,3 tok/s |
| Q4_K_M | 8/8 | 49 s | 242,7 tok/s |
| Q3_K_M | no evaluado en ese conjunto | no disponible | 271,8 tok/s |
| Q6_K | 7/8 | 124 s | 196,2 tok/s |

Puerta de publicacion por cuantizacion (salida en coreano, caracteres Han/kana y llamada a herramienta):

| Cuantizacion | Hangul (greedy) | Han / kana | Tool call |
|---|---|---|---|
| IQ3_XXS | 76,0 % | 0 / 0 | Si |
| Q3_K_M | 70,9 % | 0 / 0 | Si (pero fallo la puerta de Ollama) |
| IQ4_XS | 74,0 % | 0 / 0 | Si |
| Q4_K_M | 63,3 % | 2 / 2 | Si |
| Q6_K | 66,1 % | 0 / 0 | Si |

## Requisitos de hardware

- VRAM/RAM estimada para inferencia segun cuantizacion: IQ3_XXS ~17,1 GB; IQ4_XS ~17,1 GB; Q3_K_M ~18,9 GB; Q4_K_M ~23,4 GB; Q6_K ~32,0 GB. Hay que anadir margen para la cache KV, que crece con la longitud de contexto elegida.
- GPU recomendadas: RTX 6000 Ada (mediciones del publicador con descarga completa), GPUs de estacion de trabajo con 24-48 GB de VRAM y, en general, cualquier GPU con memoria suficiente para la cuantizacion mas la cache KV.
- Cabe en consumer GPU: si, en tarjetas de 24 GB como RTX 4090 o RTX 3090 con IQ4_XS y contextos moderados; segun el publicador, ninguna cuantizacion cabe con margen en un Mac de 16 GB o 24 GB, y la recomendada es un Mac de 32 GB o superior.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), Ollama 0.32.9 o superior (`ollama run batiai/nemotron-cascade-3`, que equivale a IQ4_XS por defecto, y variantes `:iq3`, `:q4`). No hay build oficial de Ollama todavia.
- Latencia y throughput: ~279 tok/s con IQ4_XS en una RTX 6000 Ada con descarga completa (llama-bench tg128); 28 s para los 8 problemas de la prueba de humo. No se han publicado cifras para Mac.
- Ajuste de contexto: para 1M tokens hace falta mucha memoria, por lo que conviene fijar `-c` al maximo que soporte la maquina (el ejemplo de la model card usa `-c 65536`).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de la misma categoria. Los unicos puntos de referencia son el modelo base de NVIDIA (mismos parametros, contexto y licencia, pesos BF16 en lugar de GGUF) y las distintas cuantizaciones de esta misma familia, que se comparan en las tablas de benchmarks y rendimiento.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| nvidia/Nemotron-Labs-Cascade-3-30B-A3B (base) | 31,6B totales / 3B activos | 1M | OpenMDW 1.1 | BF16 (safetensors, presumiblemente) |
| batiai/Nemotron-Labs-Cascade-3-30B-A3B-GGUF (esta ficha) | 31,6B totales / 3B activos | 1M | OpenMDW 1.1 | GGUF |

## Limitaciones y advertencias

- Riesgo de alucinacion en tool calling si se desactiva el modo de pensamiento: en Ollama con `think: false` el modelo a menudo inventa una respuesta (por ejemplo, sobre el tiempo) en lugar de llamar a la herramienta; con Q4_K_M se registraron 0 llamadas en 3 ejecuciones en ese modo, frente a 4 de 5 con pensamiento activado. Mantener el pensamiento activo al usar herramientas.
- Q3_K_M fallo la puerta de herramienta de Ollama incluso en modo por defecto, por lo que no se publico en esa plataforma; no se recomienda para flujos agenticos.
- Idioma: solo coreano e ingles. A temperatura 0,7 la salida en coreano puede mezclar alguna palabra en ingles (por ejemplo, "필수_side dish"). No se ha verificado cobertura de espanol.
- La ventana de 1M tokens es teorica y queda limitada por la memoria disponible; no esperar contexto completo en equipos con 32 GB.
- La prueba de humo de codigo es un conjunto propio de 8 problemas con una sola ejecucion greedy, no un benchmark publicado; sirve para detectar regresiones, no para comparar rendimiento.
- Licencia OpenMDW 1.1 heredada de NVIDIA: hay que revisar sus terminos antes de uso comercial; la model card la clasifica como `license: other` con nombre OpenMDW 1.1.
- No hay build oficial de Ollama todavia; la version de BatiAI es no oficial.
- Algunas cuantizaciones (Q4_K_M, Q6_K, Q3_K_M, IQ3_XXS) no estan subidas a este repo y se ofrecen bajo peticion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/batiai/Nemotron-Labs-Cascade-3-30B-A3B-GGUF
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-Labs-Cascade-3-30B-A3B
- Ollama: `batiai/nemotron-cascade-3`
- Script de prueba de humo de codigo: https://github.com/batiai/batiai-models/blob/main/scripts/dev/coding-smoke.py
- Web de BatiAI: https://flow.bati.ai
- Licencia OpenMDW v1.1: https://openmdw.ai/license/1-1/

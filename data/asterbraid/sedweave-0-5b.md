# asterbraid/sedweave-0.5b

## Resumen

Sedweave 0.5B es un modelo de lenguaje especializado en la traduccion de peticiones en ingles de procesamiento de texto a comandos `sed` ejecutables. Lo desarrolla el usuario asterbraid como un fine-tune LoRA de Qwen2.5-Coder-0.5B-Instruct, con el adaptador fusionado en pesos estandar de Transformers para permitir inferencia local y offline sin claves de API. El modelo resuelve un problema muy acotado: dado un texto de peticion en ingles y una muestra de entrada representativa, genera un unico comando `sed` sin nombre de fichero, sin pipeline, sin Markdown y sin explicaciones.

Con 494 millones de parametros, es un modelo pequeno disenado para ejecutarse en CPU y en hardware de consumo. Su interes reside en la verificacion de ejecucion: cada comando de referencia del dataset fue ejecutado con GNU sed sobre dos entradas, y el modelo reporta un 100 por ciento de comandos validos y correctos en su split de test sintetico (1700 filas), aunque cae al 71,4 por ciento de validez y 23,8 por ciento de correccion en un conjunto de 42 preguntas reales de Stack Overflow. Es relevante como ejemplo de especializacion extrema de un modelo base pequeno para una tarea de generacion de codigo shell con contrato de salida estricto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-0.5B-Instruct con adaptador LoRA fusionado) |
| Parametros totales | 494.032.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con longitud maxima de secuencia de 1024 tokens) |
| Tipos de cuantizacion | Q4_K_M y Q8_0 en GGUF; BF16 en safetensors |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parametros, y se ajusta mediante LoRA de rango 32, alpha 64 y dropout 0,05, aplicado a las proyecciones de atencion y MLP. Tras el entrenamiento, el adaptador se fusiona en los pesos base, de modo que el resultado es un modelo Transformers estandar sin dependencia de PEFT en inferencia. El entrenamiento usa BF16 con gradient checkpointing, AdamW no fusionado, norma maxima de gradiente 0,5, una epoca con decaimiento coseno, learning rate 5e-05, tamano de lote efectivo 64 y longitud maxima de secuencia de 1024.

El dataset, asterbraid/sedweave-data, contiene 30.600 filas con 1.700 filas de validacion, generadas por gramatica a partir de 34 familias de tareas. Cada comando de referencia fue ejecutado sobre dos entradas con GNU sed, lo que constituye la innovacion principal: la supervision esta verificada por ejecucion, no solo por coincidencia textual. No se menciona RLHF ni DPO en la informacion disponible. El contrato de salida es estricto: un unico comando `sed` desnudo.

## Capacidades

- Generacion de comandos `sed` a partir de una peticion en ingles y una muestra de entrada, con contrato de salida de un comando desnudo.
- Generacion de codigo shell acotada a la herramienta `sed`; no cubre otros comandos ni pipelines.
- Razonamiento de un solo paso: traduce la operacion descrita (sustitucion, borrado, insercion, etc.) a sintaxis `sed`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: modo de generacion verificado por ejecucion en el CLI y en el Space opcionales, con guardas de seguridad que rechazan nombres de fichero, ediciones in-place, comandos de fichero, pipes y ejecucion de shell.

## Casos de uso

- Automatizacion de tareas de edicion de texto en pipelines de datos: el modelo convierte una instruccion en lenguaje natural en un comando `sed` que se puede revisar y ejecutar sobre ficheros de texto en procesos ETL, aprovechando su contrato de salida sin Markdown ni pipelines.
- Asistente integrado en herramientas de linea de comandos: un wrapper puede llamar al modelo para sugerir el `sed` adecuado a partir de una descripcion y una muestra de entrada, con el CLI incluido y el flag `--run` para ejecucion supervisada.
- Generacion de comandos en entornos sin conectividad: al ser un modelo de 0,5B con builds GGUF, puede desplegarse offline en estaciones de trabajo o servidores aislados donde no se permite llamar a APIs externas.
- Educacion y documentacion: sirve para ilustrar la sintaxis de `sed` generando comandos a partir de peticiones y mostrando la salida ejecutada, con la ventaja de que el modelo base falla sistematicamente en esta tarea (0 por ciento de validez).
- Preprocesado de logs y ficheros de configuracion: dado un patron y una muestra de lineas, el modelo propone la sustitucion o transformacion correspondiente, adecuada para tareas repetitivas de limpieza de texto en scripts de mantenimiento.
- Prototipado rapido de reglas de transformacion: un desarrollador puede describir la operacion deseada y obtener un comando candidato para validar manualmente antes de incorporarlo a un script, reduciendo el tiempo de escritura de expresiones regulares.
- Despliegue en CPU de bajo coste: con un consumo de memoria de 0,52 GiB en Q4_K_M y una mediana en caliente de 0,35 s por generacion corta, encaja en servidores modestos o en contenedores con recursos limitados.

## Benchmarks y rendimiento

Resultados reportados por el autor. Generacion greedy, una prediccion por fila. Valido significa que `sed` ejecuta el comando sobre la entrada primaria; correcto exige igualdad exacta de salida en la entrada primaria y la secundaria.

| Modelo | Test valido | Test correcto |
|---|---:|---:|
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,0 % (0/1700) | 0,0 % (0/1700) |
| Sedweave 0.5B | 100,0 % (1700/1700) | 100,0 % (1700/1700) |

| Modelo | Preguntas reales validas | Preguntas reales correctas |
|---|---:|---:|
| Sedweave 0.5B | 71,4 % (30/42) | 23,8 % (10/42) |

El split de test contiene 1700 filas generadas por gramatica de las mismas 34 familias de tareas que el entrenamiento, por lo que mide comportamiento en distribucion, no competencia real amplia. El conjunto de preguntas reales son 42 tareas revisadas manualmente derivadas de preguntas de Stack Overflow, sin solapamiento de entradas ni de pares peticion/comando con los datos sinteticos.

Rendimiento en CPU medido con 8 hilos, cinco generaciones cortas identicas y decodificacion determinista:

| Formato | Total en frio | Mediana en caliente | Memoria pico |
|---|---:|---:|---:|
| Transformers | 16,82 s | 1,52 s | 3,67 GiB |
| Q4_K_M GGUF / llama.cpp | 17,30 s | 0,35 s | 0,52 GiB |

Entorno: Transformers 5.17.0, torch 2.14.0+cu130, llama.cpp commit 57577675aaefbc37119e7246f526843af2f44836. Son medidas de peticiones cortas, no un benchmark de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; la memoria pico medida en CPU es de 3,67 GiB en Transformers (BF16) y 0,52 GiB en Q4_K_M GGUF.
- GPU recomendadas: no disponible; el modelo esta disenado para inferencia local en CPU y hardware de consumo.
- Cabe en GPU de consumo: si, por su tamano de 0,5B; cualquier GPU con al menos 1-2 GB de memoria libre puede alojarlo en cuantizacion Q4_K_M.
- Opciones de despliegue: Transformers, llama.cpp (`llama-server`), Ollama (mediante `Modelfile` incluido), text-generation-inference segun los tags del repo, y el CLI propio del repositorio.
- Latencia y throughput: mediana en caliente de 0,35 s por generacion corta con Q4_K_M y llama.cpp en 8 hilos de CPU; 1,52 s con Transformers. No se reporta throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea sed | Licencia | Disponibilidad |
|---|---:|---|---|---|---|
| Sedweave 0.5B | 494 M | no disponible | 100 % test sintetico; 23,8 % correcto en preguntas reales | Apache-2.0 | Hugging Face, GGUF, Ollama |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494 M | no disponible | 0 % valido en test sintetico | Apache-2.0 | Hugging Face |
| Modelos generalistas de mayor tamano (p. ej. familia Qwen2.5-Coder de 7B o superior) | 7B+ | no disponible | no disponible para esta tarea concreta | Apache-2.0 en variantes abiertas | Hugging Face |

La comparacion directa con alternativas especializadas en generacion de comandos `sed` no esta disponible en la informacion proporcionada. El base model es la referencia natural y falla de forma sistematica porque envuelve las predicciones en Markdown y emite pipelines de shell en lugar de un comando desnudo.

## Limitaciones y advertencias

- Solo ingles: las peticiones en otros idiomas no estan soportadas.
- Solo `sed` de entrada unica: no genera nombres de fichero, ediciones in-place, comandos de fichero, pipelines externos ni ejecucion de shell.
- El test sintetico esta en distribucion y no establece precision real amplia; la caida a 23,8 por ciento de correccion en preguntas reales de Stack Overflow es una advertencia clara.
- La salida es sensible a la formulacion de la peticion; se recomiendan operaciones explicitas.
- Un comando valido puede implementar la peticion equivocada; hay que revisar los comandos generados antes de usarlos.
- Riesgo de alucinacion en operaciones fuera de las 34 familias de tareas vistas en entrenamiento.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder-0.5B-Instruct tambien es Apache-2.0; conviene revisar los terminos del dataset asterbraid/sedweave-data antes de reutilizarlo.
- La ejecucion opcional con `--run` aplica guardas de seguridad (solo `sed` sobre stdin/stdout, limites de CPU, memoria, tamano de fichero y tiempo), pero no sustituye la revision humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/asterbraid/sedweave-0.5b
- Dataset de entrenamiento: https://huggingface.co/datasets/asterbraid/sedweave-data
- Dataset de preguntas reales: https://huggingface.co/datasets/asterbraid/sedweave-so-data
- Demo (Space): https://huggingface.co/spaces/asterbraid/sedweave-demo
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct

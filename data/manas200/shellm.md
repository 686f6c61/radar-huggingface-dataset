# Manas200/shellm

## Resumen

Shellm (publicado en el Hub como `Manas200/shellm`, denominado en su model card "nl2sh-shellm-small", version 0.6) es un modelo de lenguaje de 0,5B de parametros afinado a partir de Qwen/Qwen2.5-Coder-0.5B-Instruct cuyo unico proposito es traducir peticiones en ingles a una unica orden de shell de Linux. Lo desarrolla Manas200 (proyecto derpx06/shellm) y se distribuye en formato GGUF cuantizado en Q8 (fichero `shellm-q8.gguf`, 531 MB) para ejecucion en CPU con llama.cpp, sin GPU ni conexion a la nube.

El problema que resuelve es el de la generacion de comandos CLI a partir de lenguaje natural con coste de inferencia minimo y privacidad total: la peticion no sale de la maquina. Es relevante ahora porque demuestra que un modelo especializado de 0,5B, entrenado con datos sinteticos y reales de alta calidad, iguala o supera a modelos generalistas de 7B-8B en la tarea concreta de NL2Bash segun las pruebas publicadas por el propio autor (62 % en InterCode-ALFA frente al 62 % de Qwen Coder 7B y el 56 % de Llama 3.1 8B). El modelo base aporta una ventana de contexto corta, que el autor fija en 1536 tokens en el ejemplo de uso.

La informacion disponible procede unicamente de la model card y de los metadatos del Hub; no hay ficha tecnica independiente ni resultados de terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-Coder-0.5B-Instruct, afinado completo); detalles internos no disponibles |
| Parametros totales | 494.032.768 segun metadatos del Hub (0,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1536 tokens segun el ejemplo de uso de la model card (ventana nativa del modelo base no indicada) |
| Tipos de cuantizacion | Q8 GGUF (fichero `shellm-q8.gguf`, 531 MB); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (etiqueta `en` en metadatos y model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors no publicados en el repo |

## Arquitectura y entrenamiento

El modelo parte de los pesos publicos de Qwen/Qwen2.5-Coder-0.5B-Instruct y se obtiene mediante tres ajustes finos completos sobre versiones crecientes del conjunto de datos (244.497, 253.140 y 265.724 filas), cuyos pesos se promedian en un unico modelo. Cada pasada usa una epoca, tasa de aprendizaje 2e-5 con planificador coseno y calculo de la perdida unicamente sobre la orden generada (no sobre el prompt). El autor indica explicitamente que no se empleo DPO ni destilacion desde un modelo profesor.

El conjunto de datos, publicado como `Manas200/nl2sh-shellm-small-data` (265.724 filas), se compone de peticiones en ingles emparejadas con una orden de shell de Linux y una etiqueta de dialecto de sistema (posix, debian, rhel, arch, alpine o suse). Incluye como fuentes tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT), segun la model card y el fichero NOTICE del repositorio.

El prompt debe respetarse literalmente: mensaje de sistema "Convert the request to one Linux shell command. Output only the command.", mensaje de usuario con el formato `[tag] request` y etiquetas de chat tipo ChatML (etiquetas `im_start`/`im_end`). El autor advierte de que desviarse de este formato degrada la calidad de las respuestas.

## Capacidades

- Traduccion de una peticion en ingles a una unica orden de shell de Linux, sin explicaciones ni texto conversacional adicional.
- Salida parametrizada por dialecto de distribucion: posix, debian (apt), rhel (dnf), arch (pacman), alpine (apk) y suse (zypper).
- Generacion determinista recomendada (`temperature=0.0`, `max_tokens=128`, parada en la etiqueta `im_end`).
- Integracion en un cliente CLI (`shellm`) que valida que el programa exista, que las opciones sean reales, marca comandos de riesgo y no ejecuta nada sin confirmacion del usuario.
- Inferencia en CPU mediante llama.cpp y llama-cpp-python, sin GPU ni API key.
- No dispone de tool calling generico, modo razonamiento, vision, audio ni capacidades de agente multi-paso; cualquier flujo de varias ordenes debe orquestarse externamente.

## Casos de uso

- Asistente de terminal en el portatil del desarrollador: el modelo se ejecuta en CPU con el GGUF Q8 (531 MB) y responde en aproximadamente un segundo tras la carga; el usuario describe en ingles lo que quiere hacer y obtiene una orden lista para revisar y ejecutar.
- Generacion de ordenes especificas de distribucion: con la etiqueta `[debian]`, `[rhel]`, `[arch]`, `[alpine]` o `[suse]` el modelo selecciona el gestor de paquetes correcto (apt, dnf, pacman, apk, zypper) sin reentrenamiento.
- Entornos sin salida a internet o con requisitos de confidencialidad: al no requerir servicio en la nube, las peticiones del operador no abandonan la maquina, lo que encaja en bastiones, laboratorios aislados y equipos con datos sensibles.
- Capa de sugerencia en herramientas internas de operaciones: el cliente `shellm` combina la orden generada con comprobaciones de programa y opciones existentes y avisos de riesgo, de modo que el modelo actua como proponente y la herramienta como validador.
- Automatizacion de documentacion y runbooks: convertir descripciones en lenguaje natural de procedimientos habituales (buscar ficheros grandes, revisar uso de disco, filtrar logs) en comandos reproducibles y revisables.
- Educacion y soporte a usuarios noveles de Linux: el modelo responde solo con la orden, sin ruido conversacional, y el aviso de riesgo de la herramienta ayuda a explicar por que un comando puede ser destructivo.
- Integracion en pipelines de CI ligeros o scripts de provisionamiento: dado el bajo consumo de memoria y la ausencia de dependencias de GPU, puede invocarse desde contenedores pequenos para materializarordenes a partir de plantillas en lenguaje natural.

## Benchmarks y rendimiento

Tabla comparativa publicada por el autor (porcentaje de peticiones superadas):

| Prueba | shellm 0.5B | Qwen Coder 7B | Qwen Coder 3B | Llama 3.1 8B | Qwen Coder 1.5B | Llama 3.2 3B | Qwen Coder 0.5B | Llama 3.2 1B |
|---|---|---|---|---|---|---|---|---|
| InterCode-ALFA publico (300) | 62 % | 62 % | 58 % | 56 % | 50 % | 49 % | 36 % | 34 % |
| Prueba propia "everyday" (676) | 84 % | 81 % | 69 % | 70 % | 58 % | 49 % | 37 % | 28 % |

Evolucion respecto a la version 0.5.5 del propio modelo (pruebas propias):

| Prueba | Version 0.5.5 | Version 0.6 |
|---|---|---|
| Peticiones naturales cotidianas (676) | 64,2 % | 82,8 % |
| Conjunto cotidiano antiguo (394) | 72,6 % | 86,3 % |
| Comandos simples (777, comprobacion automatica) | 85,3 % | 94,3 % |
| Conjunto practico dificil (1.000) | 49,9 % | 55,6 % |
| Examen final bloqueado (1.910 dificiles) | 54,8 % | 59,5 % |

Notas sobre la metodologia segun la model card: los conjuntos de 676 y 394 peticiones se ejecutan a traves de la herramienta `shellm`, los otros tres con el modelo solo; los conjuntos de 676 y 394 se evaluaron con modelos como jueces con respuestas erroneas plantadas como control, y el conjunto de 676 se uso tambien para elegir el modelo, mientras que el examen final no. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM para inferencia: el fichero GGUF Q8 ocupa 531 MB en disco; con los buffers de contexto de 1536 tokens cabe holgadamente en menos de 1 GB de RAM.
- GPU: no es necesaria; el modelo esta pensado para ejecucion en CPU. Puede acelerarse en GPU mediante llama.cpp, pero no se documentan requisitos especificos.
- GPU de consumo: cabe en cualquier GPU consumer (y en la propia CPU), dado el tamano del fichero; no se indican modelos concretos ni VRAM minima.
- Opciones de despliegue: llama.cpp / llama-cpp-python (documentado), y la CLI `shellm` (script de instalacion en shellm.derpx06.com). Compatible con endpoints que sigan el formato de chat; no se menciona integracion con vLLM, TGI, Ollama ni SGLang.
- Latencia y throughput: el autor indica "en torno a un segundo" de respuesta tras la carga del modelo en CPU; no se publican tasas de tokens por segundo ni cifras de hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | InterCode-ALFA (300) | Prueba cotidiana (676) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| shellm 0.5B (v0.6) | 0,5B | 1536 tokens (ejemplo de uso) | 62 % | 84 % | Apache-2.0 | GGUF Q8 en Hugging Face |
| Qwen2.5-Coder-7B-Instruct | 7B | no disponible en la informacion | 62 % | 81 % | Apache-2.0 | Hugging Face |
| Llama 3.1 8B | 8B | no disponible en la informacion | 56 % | 70 % | Llama 3.1 Community License | Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 0,5B | no disponible en la informacion | 36 % | 37 % | Apache-2.0 | Hugging Face |

Las cifras de la comparativa son las publicadas por el autor de shellm; no se dispone de evaluaciones independientes. El modelo compite con alternativas generalistas mucho mayores en la tarea de NL2Bash y con su propio modelo base, al que supera ampliamente en los conjuntos del autor.

## Limitaciones y advertencias

- El modelo solo genera una orden por peticion; falla con peticiones que combinan dos tareas en una frase y con flujos de varios pasos.
- Debilidad documentada frente a erratas en la peticion y frente a comandos largos o complejos (55,6 % en el conjunto practico dificil y 59,5 % en el examen final de 1.910 peticiones).
- Normalmente omite `sudo` en comandos de paquetes; la herramienta `shellm` lo anade, pero el modelo por si solo no lo incluye.
- Solo soporta ingles y solo ordenes de Linux; la version 0.6 es unicamente para Linux, y Windows/macOS estan anunciados pero no disponibles.
- Riesgo de alucinacion de opciones o combinaciones de opciones no validas: el autor recomienda leer la orden antes de ejecutarla y ofrece la validacion en la herramienta cliente.
- No se han publicado evaluaciones independientes ni estudio de sesgos; el modelo hereda los del base Qwen2.5-Coder-0.5B-Instruct.
- Licencia Apache-2.0 permite uso comercial; el conjunto de datos incorpora tldr-pages (CC BY 4.0) y NL2Bash/NL2SH-ALFA (MIT), cuyas condiciones deben respetarse segun el NOTICE del repositorio.
- El prompt debe seguir exactamente el formato especificado; desviarse degrada las respuestas.
- La ventana de contexto de 1536 tokens limita el tamano de la peticion y no esta pensada para conversaciones multi-turno largas.

## Enlaces

- Hugging Face: https://huggingface.co/Manas200/shellm
- Dataset de entrenamiento: https://huggingface.co/datasets/Manas200/nl2sh-shellm-small-data
- Repositorio y herramienta: https://github.com/derpx06/shellm
- Documentacion y proceso de construccion: https://shellm.derpx06.com/how-it-was-built/
- Instalacion de la CLI: https://shellm.derpx06.com/install.sh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct
- Version anterior (tag): https://huggingface.co/Manas200/nl2sh-shellm-small/tree/v0.5.5

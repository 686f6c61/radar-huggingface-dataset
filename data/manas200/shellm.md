# Manas200/shellm

## Resumen

shellm es un ajuste fino (fine-tune) de Qwen2.5-Coder-0.5B-Instruct orientado a una tarea muy concreta: convertir una peticion en lenguaje natural en un unico comando de shell de Linux. Lo desarrolla Manas200 y se distribuye como un unico fichero GGUF cuantizado a 8 bits (`shellm-q8.gguf`, unos 530 MB), lo que permite ejecutarlo en CPU o en GPU de gama baja con llama.cpp. El modelo base aporta 494 millones de parametros y una arquitectura transformer decoder-only de la familia Qwen2.5.

Su relevancia practica radica en la especializacion y el formato de prompt estricto: el modelo espera un mensaje de sistema fijo ("Convert the request to one Linux shell command. Output only the command.") y un mensaje de usuario con una etiqueta de distribucion o familia (`posix`, `debian`, `rhel`, `arch`, `alpine` o `suse`) seguida de la peticion. Está pensado para integrarse en la herramienta shellm, que añade comprobaciones de seguridad (programa conocido, flags reales, marcado de riesgo y no ejecucion automatica) que el modelo por si solo no ofrece.

El autor lo etiqueta como version beta: en sus propias pruebas, con dos evaluadores automaticos independientes, obtiene un 86 % de acierto en 160 peticiones cotidianas y un 50 % en 1.000 peticiones dificiles. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-Coder-0.5B-Instruct, ajuste fino) |
| Parametros totales | 494.032.768 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1536 tokens en el ejemplo de uso del autor (`n_ctx=1536`); contexto nativo del modelo base no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF 8 bits (`shellm-q8.gguf`) |
| Idiomas soportados | no disponible (el prompt de ejemplo y la tarea estan en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Qwen2.5-Coder-0.5B-Instruct, un transformer decoder-only de 494 millones de parametros. La informacion proporcionada no detalla hiperparametros de entrenamiento, numero de tokens ni si se empleo RLHF o DPO; el autor remite a la pagina "How it was built" (https://shellm.derpx06.com/how-it-was-built/) para esos detalles.

Los datos de entrenamiento se publican en el dataset `Manas200/shellm-data` e incluyen, segun la model card, tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT). La innovacion tecnica destacable no es arquitectonica sino de formato: el modelo esta entrenado para responder con un unico comando y nada mas, condicionado por una etiqueta de distribucion que orienta la sintaxis de flags y utilidades (por ejemplo, diferencias entre Debian y Alpine). El autor advierte que el prompt debe respetarse exactamente o la calidad de las respuestas empeora.

## Capacidades

- Traduccion de una peticion en lenguaje natural a un unico comando de shell de Linux.
- Condicionamiento por distribucion o familia: `posix`, `debian`, `rhel`, `arch`, `alpine` y `suse`.
- Salida restringida a un solo comando, sin explicaciones ni texto adicional, lo que facilita el parseo en pipelines.
- Generacion determinista recomendada (`temperature=0.0`, `max_tokens=128`, parada en el token de fin de turno de chat).
- No dispone de tool calling, modo de razonamiento extendido, vision, audio ni capacidades de agente multi-paso documentadas.
- Capacidades multilingues: no disponibles en la informacion proporcionada; el prompt de referencia esta en ingles.

## Casos de uso

- Asistente de terminal integrado: el modelo recibe una peticion como "show disk usage of each folder here, biggest first" y devuelve un comando como `du -sh * | sort -hr`. Encaja porque la salida es un unico comando y el consumo de recursos es minimo (530 MB en 8 bits).
- Autocompletado en herramientas de linea de comandos: un plugin de shell puede invocar el modelo con la etiqueta de la distribucion detectada en el sistema (`debian`, `rhel`, etc.) para proponer el comando correcto en cuanto a sintaxis de flags.
- Generacion de comandos para entornos contenedores: con la etiqueta `alpine` o `posix`, el modelo produce comandos compatibles con imagenes minimas donde utilidades como `bash` o `gnu-sed` no estan disponibles.
- Educacion y documentacion: generar ejemplos de comandos a partir de descripciones en lenguaje natural para guias, runbooks o paginas de manual, siempre con revision humana posterior.
- Automatizacion de scripts de administracion: como primer borrador en la construccion de scripts de mantenimiento (limpieza de discos, listado de procesos, gestion de paquetes), reduciendo el tiempo de consulta de manuales.
- Evaluacion de modelos pequenos para tareas de codigo: sirve como referencia de hasta donde llega un modelo de 0.5B especializado en una tarea acotada, util en investigacion sobre ajuste fino de modelos diminutos.
- Filtrado previo en asistentes de operaciones: al ser tan ligero, puede ejecutarse en el propio servidor para sugerir comandos antes de escalar a un modelo mayor cuando la peticion es ambigua.

## Benchmarks y rendimiento

El autor publica resultados de evaluacion propia, no de benchmarks estandar:

| Evaluacion | Resultado | Metodologia |
|---|---|---|
| Peticiones cotidianas (160) | 86 % correctas | Dos evaluadores automaticos independientes basados en modelos de lenguaje |
| Peticiones dificiles (1.000) | 50 % correctas | Dos evaluadores automaticos independientes basados en modelos de lenguaje |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 530 MB para el fichero GGUF de 8 bits, mas la memoria de la ventana de contexto (1536 tokens). Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo con 1-2 GB de VRAM libre es suficiente (GTX 1650, RTX 3060, RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: si, en practicamente todas, incluidas integradas con memoria compartida.
- Opciones de despliegue: llama.cpp y llama-cpp-python (ejemplo oficial del autor), y por el formato GGUF, tambien Ollama y otros runners compatibles con GGUF. El Hub lo marca como `endpoints_compatible`.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| shellm (Manas200) | 494 M | 1536 en el ejemplo de uso | Comando shell unico, condicionado por distribucion | Apache-2.0 | GGUF en Hugging Face |
| Qwen2.5-Coder-0.5B-Instruct (base) | 494 M | no disponible en la informacion | Generacion de codigo general e instrucciones | Apache-2.0 | Hugging Face |
| Modelos generalistas de mayor tamano (por ejemplo, familia Qwen2.5-Coder de 7B o superior) | no disponible en la informacion | no disponible en la informacion | Codigo general, mas capacidad pero mayor coste | Apache-2.0 en la familia Qwen2.5-Coder | Hugging Face |

La ventaja de shellm frente al modelo base es la especializacion y el formato de salida estricto; frente a modelos mayores, el coste de ejecucion (530 MB, CPU) y la latencia baja. No hay datos comparativos de rendimiento frente a alternativas en la informacion disponible.

## Limitaciones y advertencias

- Version beta segun el autor: aproximadamente la mitad de las peticiones dificiles salen incorrectas. Leer siempre el comando antes de ejecutarlo.
- Riesgo de alucinacion en flags y programas: el modelo puede inventar opciones inexistentes; las comprobaciones de seguridad viven en la herramienta shellm, no en el modelo.
- El prompt debe seguir exactamente el formato documentado (mensaje de sistema fijo, etiqueta de distribucion entre corchetes, mensaje de usuario); desviarse degrada la calidad.
- Sin datos sobre sesgos, idiomas soportados ni comportamiento fuera de la tarea de generacion de comandos.
- La salida es un unico comando: no genera scripts complejos ni explicaciones, y no dispone de razonamiento multi-paso.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero los datos de entrenamiento incluyen tldr-pages (CC BY 4.0), NL2Bash (MIT) y NL2SH-ALFA (MIT); revisar el fichero NOTICE del repositorio shellm para atribuciones.
- No ejecutar automaticamente la salida en entornos de produccion sin revision humana o sin las comprobaciones de la herramienta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Manas200/shellm
- Dataset de entrenamiento: https://huggingface.co/datasets/Manas200/shellm-data
- Repositorio de la herramienta shellm: https://github.com/derpx06/shellm
- Documentacion de construccion del modelo: https://shellm.derpx06.com/how-it-was-built/
- Script de instalacion de la herramienta: https://shellm.derpx06.com/install.sh
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-0.5B-Instruct

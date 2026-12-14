# jenmud/gorun-qwen3-4b-GGUF

## Resumen

gorun-qwen3-4b es un ajuste fino de Qwen3-4B-Instruct-2507 (4.000 millones de parametros, transformer decoder-only) desarrollado por jenmud como asistente integrado de la interfaz web de gorun (`gorun web`), una herramienta de automatizacion de tareas de infraestructura escrita en Go. El modelo esta especializado en redactar Gorunfile tasks con `check` y `verify`, explicar conceptos de gorun, responder preguntas sobre un Gorunfile cargado, diagnosticar ejecuciones fallidas y resumir el historial de runs.

La distribucion se realiza exclusivamente en formato GGUF (cuantizacion Q4_K_M, 2,5 GB por fichero) y es compatible con cualquier runtime basado en llama.cpp. El entrenamiento se hizo con QLoRA (base 4-bit nf4, LoRA rank 16, alpha 32) sobre una unica RTX 2060 SUPER, en una serie iterativa de versiones (v1 a v10) que acumulan entre 3.146 y 6.209 ejemplos generados por el propio codigo de prompts de gorun a partir de semillas escritas a mano.

Es relevante porque ejemplifica un caso de uso muy concreto: un modelo pequeno, afinado en local con hardware de consumo, embebido como asistente por defecto en una herramienta DevOps. El autor lo declara experimental y advierte de que necesita mucho mas entrenamiento y de que puede inventar opciones o ajustes en preguntas generales sobre gorun.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (heredados del modelo base; no verificado en el repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenamiento con ejemplos de hasta 4.096 tokens) |
| Tipos de cuantizacion | Q4_K_M (unica publicada) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp b12359) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.000 millones de parametros, y se ajusta mediante QLoRA: base cuantizada en 4-bit nf4, LoRA de rank 16 y alpha 32 aplicado a todas las proyecciones lineales, en fp16, sobre una RTX 2060 SUPER. El adaptador se fusiono con la base fp16 y se convirtio a GGUF con llama.cpp b12359. Usa la plantilla ChatML de Qwen3.

El entrenamiento es incremental por versiones: v3 arranca desde la base (1 epoch, lr 2e-4, 3.146 ejemplos de hasta 3.072 tokens, unas 3 horas); v4 a v8 y v10 continuan el adaptador de la version anterior (1 epoch, lr 1e-4) con conjuntos crecientes de 3.908, 4.768, 5.129, 5.486, 5.751 y 6.209 ejemplos respectivamente, hasta 4.096 tokens y entre 5 y 10 horas por iteracion. v9 se entreno pero no se publico. Los ejemplos se generan a partir de semillas escritas a mano mediante el codigo de prompts de gorun; cada ejemplo incluye el contexto que recibe el asistente en `gorun -serve` y cada tarea de la respuesta se valida para que cargue. Las versiones sucesivas anaden cobertura de schedules y cron, Docker y Docker Compose, administracion Linux, parseo con awk/grep/jq, plantillas Go, familias Linux por servidor (Debian/Ubuntu, Red Hat, Alpine, Arch) y correcciones extraidas de conversaciones reales. La receta esta en el directorio `training/` del repositorio de gorun.

## Capacidades

- Generacion de texto conversacional en ingles con la plantilla ChatML de Qwen3.
- Redaccion de Gorunfile tasks pequenas, cada una con `check` y `verify`.
- Descomposicion de trabajos grandes en tareas pequenas con dependencias entre ellas.
- Creacion y modificacion de entradas `[[schedule]]`, con calculo de campos cron a partir de una descripcion temporal.
- Generacion de comandos especificos de la familia Linux de cada servidor, o de una parte por familia en flotas mixtas.
- Explicacion de conceptos de gorun, go-run.dev y la interfaz web.
- Respuestas sobre un Gorunfile cargado en contexto.
- Diagnostico de ejecuciones fallidas y resumen del historial de runs.
- Cambio en chat de timeouts, reintentos, dependencias o sudo de una tarea.
- Declinacion de preguntas fuera de alcance y peticion de aclaracion ante solicitudes vagas (a partir de v7).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles (modelo de texto).
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente integrado de `gorun web`: es el modelo por defecto que la herramienta descarga en la primera pregunta del asistente, sin configuracion adicional; se usa para redactar y revisar Gorunfiles desde la interfaz web.
- Generacion de tareas de despliegue con verificacion: el modelo escribe tasks con `check` y `verify`, lo que permite validar el resultado de cada paso en lugar de ejecutar comandos a ciegas.
- Orquestacion de trabajos complejos: divide un objetivo grande en tareas pequenas con dependencias explicitas, adecuado para pipelines de aprovisionamiento multi-paso.
- Flotas heterogeneas: genera comandos adaptados a la familia Linux de cada servidor (apt, dnf, apk, pacman) o una parte por familia cuando la flota es mixta.
- Programacion de tareas periodicas: crea y edita entradas `[[schedule]]` y explica que significa un cron dado o que cron corresponde a una franja horaria solicitada.
- Diagnostico post-ejecucion: con el registro del run y el Gorunfile en contexto, identifica que tareas no cambiaron y por que, que tareas se ejecutaron, que imprimio una tarea concreta y corrige recuentos erroneos.
- Administracion de sistemas: interpreta salidas de comandos habituales (`df -h`, `docker ps`, `docker inspect`, `ss`) y las resume; cubre Docker, Docker Compose y parseo con awk, grep y jq.
- Ajuste de tareas en conversacion: modifica timeouts, reintentos, dependencias o sudo de una tarea existente sin editar el fichero a mano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 2,5 GB de pesos en Q4_K_M mas la cache KV y overhead del runtime; el autor no publica cifras de VRAM.
- GPU recomendadas: no disponible. El entrenamiento se realizo en una RTX 2060 SUPER (8 GB), lo que indica que la inferencia en Q4_K_M cabe holgadamente en GPUs de consumo de gama media.
- Cabe en GPU de consumo: si, al ser un GGUF de 2,5 GB; es ejecutable tambien en CPU con llama.cpp.
- Opciones de despliegue: cualquier runtime basado en llama.cpp; la integracion nativa es `gorun web`, que lo descarga automaticamente. Se puede fijar un build concreto mediante la variable `GORUN_LLM_MODEL`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gorun-qwen3-4b-GGUF | 4B | No disponible | Asistente DevOps para gorun (Gorunfiles, schedules, Linux) | Apache 2.0 | GGUF en Hugging Face |
| Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Proposito general, instrucciones | Apache 2.0 | Hugging Face (safetensors y GGUF) |
| Alternativas de 4B para DevOps | No disponible | No disponible | No disponible | No disponible | No disponible |

El unico comparable directo identificable en la informacion proporcionada es el modelo base Qwen3-4B-Instruct-2507: mismo tamano y licencia, pero sin el ajuste especifico para Gorunfiles, schedules y diagnostico de runs. No se dispone de datos de benchmarks que permitan comparar rendimiento entre ambos.

## Limitaciones y advertencias

- El autor lo declara experimental y afirma que necesita mucho mas entrenamiento.
- Puede inventar opciones o ajustes en respuestas a preguntas generales sobre gorun; hay que contrastarlas con la documentacion oficial.
- Solo soporta ingles (`en`); no hay soporte multilingue declarado.
- Entrenado con conjuntos pequenos (hasta 6.209 ejemplos) y en una unica GPU de consumo, lo que limita la generalizacion fuera del dominio de gorun.
- Riesgo de alucinacion en preguntas fuera del ambito cubierto por los datos de entrenamiento; las versiones v7 y posteriores anaden ejemplos de declinacion y de respuestas que explicitan lo que el contexto no muestra, pero no eliminan el riesgo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- El repo incluye versiones obsoletas (v1 a v8) de 2,5 GB cada una, lo que eleva el tamano total a 22,5 GB; conviene fijar el fichero v10 por nombre o SHA-256.
- La longitud de contexto efectiva no esta documentada; los ejemplos de entrenamiento llegan a 4.096 tokens, por lo que contextos mayores no estan garantizados.
- No hay informacion sobre soporte de tool calling ni modo thinking; no asumir su disponibilidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/jenmud/gorun-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de gorun: https://github.com/jenmud/gorun
- Receta de entrenamiento: https://github.com/jenmud/gorun/tree/master/training
- Documentacion de gorun: https://github.com/jenmud/gorun/tree/master/docs
- Sitio del proyecto: https://go-run.dev

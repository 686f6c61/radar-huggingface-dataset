# jenmud/gorun-qwen3-4b-GGUF

## Resumen

gorun Qwen3 4B es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 de Alibaba Qwen, desarrollado por jenmud como asistente integrado en la interfaz web de gorun (`gorun -serve`), una herramienta de automatización de tareas DevOps basada en ficheros Gorunfile. El modelo está especializado en escribir tareas Gorunfile, explicar los conceptos de gorun, responder preguntas sobre un Gorunfile cargado, diagnosticar ejecuciones fallidas y resumir el historial de ejecuciones. Se distribuye exclusivamente en formato GGUF cuantizado Q4_K_M (2,5 GB por fichero) y funciona con cualquier runtime basado en llama.cpp.

La relevancia de este modelo radica en su enfoque vertical: en lugar de competir en capacidades generales, está entrenado con ejemplos construidos a partir de semillas escritas a mano y conversaciones reales, con validación automática de que cada tarea generada carga correctamente en gorun. Esto lo convierte en un caso de estudio de ajuste fino QLoRA de bajo coste (entrenado en una única RTX 2060 SUPER) orientado a una DSL concreta de infraestructura.

El autor lo describe explícitamente como experimental y necesitado de mucho más entrenamiento, y advierte de que las respuestas a preguntas generales sobre gorun pueden contener opciones o ajustes inventados que deben contrastarse con la documentación oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-4B-Instruct-2507), ajuste fino QLoRA |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (entrenamiento con ejemplos de hasta 4096 tokens en v7/v8) |
| Tipos de cuantizacion | Q4_K_M (unico publicado) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo para el modelo base) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer decoder-only de 4.022 millones de parametros, y se ajusta mediante QLoRA con base cuantizada a 4 bits nf4, rango LoRA 16, alpha 32, aplicado a todas las proyecciones lineales, en precision fp16 sobre una unica RTX 2060 SUPER. El entrenamiento es incremental por versiones: v3 se entrena desde la base durante 1 epoca a learning rate 2e-4 sobre 3.146 ejemplos de hasta 3.072 tokens (unas 3 horas); las versiones v4 a v8 continuan el adaptador de la version anterior, 1 epoca a 1e-4, con conjuntos crecientes de 3.908, 4.768, 5.129, 5.486 y 5.751 ejemplos respectivamente, ampliando la longitud maxima a 4.096 tokens en v7 y v8.

Los datos de entrenamiento se generan a partir de semillas escritas a mano mediante el propio codigo de prompt de gorun: cada ejemplo incorpora el contexto que recibe el asistente en `gorun -serve` y cada tarea de la respuesta se valida para que cargue correctamente. Las sucesivas versiones anaden semillas para dividir trabajos en tareas dependientes, tareas de una linea con `check` y `verify`, tareas `local = true`, escritura y modificacion de entradas `[[schedule]]`, un Gorunfile de produccion (balanceadores, servidores de aplicacion, Postgres, Redis, schedules), estacion de trabajo de desarrollador, salidas reales de comandos (`df -h`, `docker ps`, `docker inspect`, `ss`), Docker y Docker Compose, procesamiento con awk, grep y jq, plantillas Go, cron desglosado campo a campo y correcciones extraidas de conversaciones reales. El adaptador se fusiona en la base fp16, se convierte con llama.cpp b12359 y se cuantiza a Q4_K_M. No se menciona RLHF ni DPO. El modelo usa la plantilla ChatML de Qwen3.

## Capacidades

- Generacion de tareas Gorunfile pequenas, cada una con `check` y `verify`.
- Descomposicion de trabajos grandes en tareas pequenas con dependencias entre ellas.
- Escritura y modificacion de entradas `[[schedule]]`, incluyendo cron desglosado campo a campo y explicacion del significado de un cron.
- Explicacion de los conceptos de gorun, go-run.dev y la interfaz web.
- Respuesta a preguntas sobre un Gorunfile cargado en contexto.
- Diagnostico de ejecuciones fallidas y resumen del historial de ejecuciones (que tareas no cambiaron y por que, cuales se ejecutaron, que imprimio una tarea).
- Modificacion en chat del timeout, reintentos, dependencias o sudo de una tarea, y consulta de que servidores ejecutan una tarea.
- Capacidad de declinar preguntas fuera de alcance y de indicar que el contexto no muestra algo en lugar de adivinar.
- Solicitud de aclaracion ante peticiones vagas antes de escribir tareas.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad general; el modelo opera como asistente conversacional de un unico dominio.
- Capacidades multilingues: solo ingles.
- Capacidades especiales: ninguna declarada (sin vision, audio ni modo thinking).

## Casos de uso

- Asistente integrado en gorun: el modelo es el modelo por defecto de `gorun -serve` y se descarga automaticamente en la primera pregunta del asistente, sin configuracion adicional; es su caso de uso principal y el unico para el que fue entrenado.
- Escritura de tareas de automatizacion de infraestructura: dado un contexto de Gorunfile, genera tareas con `check` y `verify` que el autor valida que cargan correctamente, lo que reduce el ciclo de prueba y error al escribir automatizaciones.
- Descomposicion de trabajos complejos: divide una operacion grande en tareas pequenas con dependencias mutuas, adecuado para pipelines de despliegue por etapas donde el orden y las dependencias importan.
- Programacion de tareas con cron: escribe y modifica entradas `[[schedule]]`, desglosa cada campo del cron a partir de la peticion y explica que cron corresponde a una frecuencia dada; util para equipos que gestionan backups, rotaciones o tareas periodicas.
- Diagnostico de ejecuciones fallidas: con el registro de la ejecucion y el Gorunfile en contexto, identifica por que fallo una tarea y que tareas no cambiaron respecto a la ejecucion anterior; encaja en flujos de post-mortem automatizados.
- Resumen de historial de ejecuciones: condensa el registro completo de una ejecucion (que se ejecuto, que imprimio cada tarea, conteos) en un resumen legible, util para paneles de operaciones o notificaciones.
- Modificacion conversacional de tareas existentes: permite cambiar timeout, reintentos, dependencias o sudo de una tarea mediante lenguaje natural en el chat, sin editar el Gorunfile a mano.
- Despliegue en entornos con hardware limitado: al cuantizarse a Q4_K_M (2,5 GB), puede ejecutarse en CPU o en GPU de consumo mediante llama.cpp, lo que facilita su integracion en servidores de automatizacion modestos.

## Benchmarks y rendimiento

El autor publica una evaluacion sobre ejemplos retenidos (938 ejemplos en v8), ejecutada con el motor llama.cpp integrado en gorun, comparando v7 y v8:

| Tipo de prueba | v7 | v8 |
|---|---|---|
| Escribir tareas (chat) | 117/141 | 126/141 |
| Cambiar una tarea (chat) | 19/19 | 18/19 |
| Escribir y cambiar schedules | 93/118 | 118/118 |
| Escribir tareas | 122/133 | 122/133 |
| Corregir tareas que no cargaban | 20/20 | 20/20 |
| Diagnosticar una ejecucion fallida | 76/76 | 76/76 |
| Resumir ejecuciones | 148/149 | 149/149 |
| Decir que imprimio una tarea | 14/16 | 16/16 |
| Preguntas sobre el Gorunfile | 93/94 | 93/94 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB solo para los pesos en Q4_K_M; con overhead de contexto y cache KV, un valor practico de 3 a 4 GB para contextos moderados.
- GPU recomendadas: cualquier GPU con 4 GB o mas de VRAM; el autor entreno el ajuste en una RTX 2060 SUPER (8 GB), lo que da una idea del perfil de recursos.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna de consumo (RTX 2060 o superior, series GTX 16xx con suficiente VRAM) y tambien en CPU.
- Opciones de despliegue: llama.cpp (runtime integrado en gorun), cualquier runtime basado en llama.cpp (Ollama, llama-server); vLLM y TGI no estan confirmados para este artefacto GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Formato |
|---|---|---|---|---|---|
| gorun Qwen3 4B | 4.022 M | no disponible | Asistente DevOps para gorun | apache-2.0 | GGUF Q4_K_M |
| Qwen3-4B-Instruct-2507 (base) | 4.022 M | no disponible en la informacion | Proposito general, multilingue | apache-2.0 | safetensors, GGUF |
| Qwen3-4B (generacion original) | 4.022 M | no disponible en la informacion | Proposito general, modo thinking | apache-2.0 | safetensors, GGUF |

La comparativa se limita al modelo base y a la generacion original de Qwen3-4B por falta de datos verificables sobre alternativas especializadas en la misma tarea. No se dispone de resultados de benchmarks estandar para comparar rendimiento general con otros modelos.

## Limitaciones y advertencias

- El autor lo describe como experimental y necesitado de mucho mas entrenamiento; no debe tratarse como un modelo maduro de produccion.
- Las respuestas a preguntas generales sobre gorun pueden contener opciones o ajustes inventados; deben contrastarse con la documentacion oficial del proyecto.
- Entrenado unicamente en ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Riesgo de alucinacion en opciones, ajustes y comandos fuera del dominio de entrenamiento; el modelo esta entrenado para declinar preguntas fuera de alcance, pero no es infalible.
- La evaluacion publicada es interna, sobre ejemplos retenidos del propio dominio, sin benchmarks estandar comparables.
- La longitud de contexto efectiva no esta documentada; el entrenamiento uso ejemplos de hasta 4.096 tokens, por lo que contextos mayores no estan validados.
- Licencia apache-2.0, permisiva para uso comercial, pero el modelo base Qwen3-4B-Instruct-2507 tambien es apache-2.0, sin restricciones adicionales conocidas.
- Solo se publica cuantizacion Q4_K_M; no hay versiones fp16 ni de mayor precision del ajuste en el repositorio.
- Dependencia fuerte del ecosistema gorun: fuera de ese dominio, el modelo hereda las capacidades del base pero con el riesgo de degradacion por el ajuste fino.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jenmud/gorun-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de gorun: https://github.com/jenmud/gorun
- Documentacion de gorun: https://github.com/jenmud/gorun/tree/master/docs
- Receta de entrenamiento: https://github.com/jenmud/gorun/tree/master/training
- Sitio de go-run.dev: no disponible como URL directa en la informacion proporcionada

# jenmud/gorun-qwen3-4b-GGUF

## Resumen

gorun Qwen3 4B es un ajuste fino (fine-tune) del modelo Qwen3-4B-Instruct-2507 de Alibaba, desarrollado por jenmud como asistente integrado en la interfaz web de gorun (`gorun -serve`), una herramienta de automatización de tareas y despliegues basada en ficheros Gorunfile. El modelo está especializado en escribir tareas Gorunfile, explicar los conceptos de gorun, responder preguntas sobre un Gorunfile cargado, diagnosticar ejecuciones fallidas y resumir el historial de ejecuciones.

Se distribuye exclusivamente en formato GGUF cuantizado a Q4_K_M (2,5 GB), lo que permite ejecutarlo en hardware de consumo. El modelo base tiene 4.022 millones de parámetros (aproximadamente 4B) y hereda la arquitectura transformer densa de la familia Qwen3, con una ventana de contexto que el autor no detalla en la model card. El ajuste se realizó mediante QLoRA sobre una única RTX 2060 SUPER.

Es relevante porque ejemplifica el patrón de modelos pequeños y muy especializados para dominios concretos (en este caso, DevOps y automatización de infraestructura), donde un modelo de 4B ajustado supera ampliamente al modelo base en la tarea específica (83,2 % frente a 59,2 % en el conjunto de evaluación del autor). El propio autor lo califica de experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4.022.468.096 (aproximadamente 4B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (el entrenamiento usó ejemplos de hasta 3.072 tokens) |
| Tipos de cuantizacion | Q4_K_M (única cuantización publicada) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), compatible con plantilla ChatML de Qwen3 |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-4B-Instruct-2507, un transformer denso de aproximadamente 4.000 millones de parámetros. El ajuste se realizó con QLoRA: base cuantizada a 4 bits nf4, LoRA de rango 16 con alpha 32 aplicado a todas las proyecciones lineales, precisión fp16 y entrenamiento en una sola RTX 2060 SUPER. El adaptador se fusionó posteriormente con la base en fp16, se convirtió con llama.cpp b12359 y se cuantizó a Q4_K_M.

El entrenamiento es iterativo y acumulativo a lo largo de seis versiones. La v3 partió de la base con 1 época, learning rate 2e-4 y 3.146 ejemplos (unas 3 horas); la v4 continuó el adaptador de la v3 con 1 época, learning rate 1e-4 y 3.908 ejemplos (unas 5 horas); la v5 continuó con 4.768 ejemplos (unas 6 horas); y la v6, la actual, continuó con 5.129 ejemplos (unas 7 horas). Los ejemplos se generan a partir de semillas escritas a mano mediante el propio código de prompts de gorun, e incluyen el contexto que recibe el asistente en `gorun -serve`; cada tarea de una respuesta se valida para comprobar que carga correctamente. La v6 añade semillas de Docker, Docker Compose y administración de Linux, parseo de salida con awk, grep y jq, plantillas Go en tareas (variables, bucles, `raw`), variables anidadas y programaciones cron detalladas campo a campo. La receta está publicada en el directorio `training/` del repositorio de gorun.

## Capacidades

- Generación de tareas Gorunfile pequeñas, cada una con un `check` y un `verify`.
- Descomposición de trabajos grandes en tareas pequeñas con dependencias entre ellas.
- Escritura y modificación de entradas `[[schedule]]`, incluidas expresiones cron detalladas campo a campo.
- Modificación de tareas en conversación: timeout, reintentos, dependencias o sudo.
- Explicación de conceptos de gorun y respuesta a preguntas sobre un Gorunfile cargado.
- Diagnóstico de ejecuciones fallidas y resumen del historial de ejecuciones (qué tareas cambiaron y por qué, qué imprimió una tarea).
- Respuesta sobre qué servidores ejecutan una tarea y sobre ejecuciones firmadas y usuarios.
- Conocimiento operativo añadido en la v5 y v6: salida de comandos habituales (`df -h`, `docker ps`, `docker inspect`, `ss`), estadísticas de host Docker y locales, parseo con awk, grep y jq, y plantillas Go en tareas.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente multi-paso: no documentadas de forma explícita; el modelo genera tareas encadenadas por dependencias, pero no se describe un bucle de agente autónomo.
- Capacidades multilingües: solo inglés.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Asistente integrado en gorun: es el modelo por defecto de `gorun -serve`, que lo descarga automáticamente en la primera pregunta del asistente. Se usa para redactar tareas directamente desde la interfaz web sin configuración adicional.
- Autoría de Gorunfiles: el modelo genera tareas con `check` y `verify` a partir de una descripción en lenguaje natural, lo que reduce el tiempo de escritura de ficheros de automatización y despliegue.
- Descomposición de trabajos complejos: divide una operación grande (por ejemplo, aprovisionar balanceadores, servidores de aplicación, Postgres y Redis) en tareas pequeñas con dependencias explícitas, adecuado para Gorunfiles de producción.
- Diagnóstico de ejecuciones fallidas: dado el registro de una ejecución, identifica la causa probable del fallo; en la evaluación del autor acierta 83 de 83 casos en la v6.
- Resumen de historial de ejecuciones: explica qué tareas no cambiaron y por qué, cuáles se ejecutaron y qué imprimió cada una (101 de 102 casos en la v6).
- Gestión de programaciones: escribe y modifica entradas `[[schedule]]` con cron detallado, útil para mantener tareas periódicas de backups, certificados o replicación.
- Administración de Linux y Docker en tareas: incorpora en la v6 semillas de Docker, Docker Compose y comandos de administración, además de parseo de salida con awk, grep y jq, para tareas que procesan la salida de comandos.
- Preguntas sobre un Gorunfile cargado: responde en conversación sobre qué hace una tarea, qué servidores la ejecutan o cómo cambiar su timeout o sus reintentos.

## Benchmarks y rendimiento

Evaluación del autor sobre ejemplos retenidos, ejecutados con el motor llama.cpp integrado de gorun. El conjunto de la v6 tiene 821 ejemplos; la v5 se puntuó sobre el mismo conjunto.

| Tipo de prueba | v5 | v6 |
|---|---|---|
| Escribir tareas (chat) | 117/139 | 114/139 |
| Cambiar una tarea (chat) | 5/5 | 5/5 |
| Escribir y cambiar programaciones | 53/68 | 58/68 |
| Escribir tareas | 123/133 | 119/133 |
| Corregir tareas que no cargaban | 20/20 | 20/20 |
| Diagnosticar una ejecución fallida | 81/83 | 83/83 |
| Resumir ejecuciones | 102/102 | 101/102 |
| Decir qué imprimió una tarea | 17/22 | 20/22 |
| Preguntas sobre el Gorunfile | 88/93 | 92/93 |
| Preguntas sobre gorun | 70/156 | 71/156 |
| **Total** | **82,3 %** | **83,2 %** |

Comparaciones adicionales publicadas por el autor: sobre el conjunto de 724 ejemplos de la v5, la v4 obtuvo 81,5 % y la v5 84,7 %; sobre el conjunto de 622 ejemplos de la v4, la v3 obtuvo 78,0 % y la v4 83,1 %; sobre el conjunto de 120 ejemplos de la v3, la v2 obtuvo 68,3 % y la v3 80,8 %; y sobre el conjunto de la v2, el Qwen3 4B Instruct 2507 original obtuvo 59,2 %. La comprobación es mecánica: las tareas deben cargar y las palabras esperadas deben aparecer en la respuesta.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 3 GB con la cuantización Q4_K_M publicada (fichero de 2,5 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; el propio autor entrenó con una RTX 2060 SUPER. Para mayor throughput, GPU de gama alta como A100 o H100, aunque el modelo no las necesita.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más de VRAM (por ejemplo, RTX 2060 SUPER, RTX 3060, RTX 4060). También puede ejecutarse en CPU mediante llama.cpp.
- Opciones de despliegue: cualquier runtime basado en llama.cpp (llama.cpp, Ollama, LM Studio); el tag `endpoints_compatible` sugiere compatibilidad con endpoints tipo OpenAI. No se documenta soporte de vLLM ni TGI para este formato GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Especialización |
|---|---|---|---|---|---|
| gorun Qwen3 4B (este) | 4B | No disponible | Apache 2.0 | GGUF Q4_K_M | DevOps y Gorunfile; 83,2 % en el conjunto del autor |
| Qwen/Qwen3-4B-Instruct-2507 (base) | 4B | No disponible | Apache 2.0 | safetensors, GGUF | Propósito general; 59,2 % en el conjunto de la v2 |
| Qwen3-4B-Instruct-2507 en otras variantes GGUF | 4B | No disponible | Apache 2.0 | GGUF | Propósito general, sin ajuste de dominio |

El modelo base es la referencia directa: mismo tamaño y licencia, pero sin especialización en gorun. No se dispone de datos de benchmarks de modelos comparables de la misma categoría (asistentes DevOps de 4B) en la información proporcionada.

## Limitaciones y advertencias

- El autor lo describe como experimental y afirma que necesita mucho más entrenamiento.
- Las respuestas a preguntas generales sobre gorun pueden contener opciones o ajustes inventados; el propio autor recomienda verificarlas contra la documentación. Las preguntas sobre gorun son su punto débil: 71 de 156 en la v6.
- Riesgo de alucinación en flags, opciones y ajustes de configuración de gorun.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- La longitud de contexto no está documentada; el entrenamiento usó ejemplos de hasta 3.072 tokens, por lo que contextos mucho mayores pueden degradar el rendimiento.
- Solo se publica una cuantización (Q4_K_M); no hay versiones fp16 ni de mayor precisión en el repositorio.
- Licencia Apache 2.0, igual que el modelo base, sin restricciones adicionales para uso comercial documentadas por el autor.
- El repositorio incluye versiones superseded (v1 a v5); conviene fijar la v6 mediante el SHA-256 publicado para evitar descargas de versiones antiguas.
- La evaluación es del propio autor, con comprobación mecánica (carga de tareas y presencia de palabras esperadas), no con benchmarks estándar como MMLU o HumanEval.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jenmud/gorun-qwen3-4b-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de gorun: https://github.com/jenmud/gorun
- Documentación de gorun: https://github.com/jenmud/gorun/tree/master/docs
- Receta de entrenamiento: https://github.com/jenmud/gorun/tree/master/training
- Sitio web de gorun: https://go-run.dev

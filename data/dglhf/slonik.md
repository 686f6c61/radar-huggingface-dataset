# dglhf/Slonik

## Resumen

Slonik es una familia de dos modelos de lenguaje para codificacion agentica desarrollada por Postgres Professional, presentada en noviembre de 2026. El modelo se entrena especificamente sobre tareas de desarrollo del motor de PostgreSQL: reparacion a nivel de codigo fuente, implementacion de funciones internas en C, desarrollo de extensiones y uso de retroalimentacion ejecutable como senal de entrenamiento. El objetivo declarado es que las mejoras obtenidas en un dominio tan exigente como un motor de base de datos se transfieran a tareas generales de ingenieria de software.

La familia incluye Slonik-27B (partiendo de Qwen3.8-27B, checkpoint RL en la actualizacion DAPO 116) y Slonik-9B (partiendo de Qwen3.5-9B, checkpoint RL en la actualizacion DAPO 177). Ambos se distribuyen como checkpoints BF16 completos en formato Safetensors, conservan la arquitectura `qwen3_5` y estan publicados bajo licencia Apache 2.0. El repositorio ocupa 124,8 GB e incluye tokenizer, plantilla de chat y ficheros de configuracion por subcarpeta.

El interes actual del modelo reside en su enfoque de entrenamiento: preentrenamiento continuado, ajuste supervisado y aprendizaje por refuerzo con recompensas basadas en tests, aplicado a un corpus de 517 millones de tokens. Es un caso poco habitual de modelo especializado en infraestructura de bases de datos, un nicho donde los agentes de codigo genericos suelen fallar por no respetar invariantes del motor ni las convenciones del proyecto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, familia `qwen3_5` (conservada del checkpoint base) |
| Parametros totales | 27B (Slonik-27B) y 9B (Slonik-9B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (configuracion de despliegue indicada para vLLM) |
| Tipos de cuantizacion | BF16 nativo; cuantizaciones MLX oQ4e, oQ6e y oQ8 con MTP para Apple Silicon (proporcionadas por kakoka) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (BF16) |

## Arquitectura y entrenamiento

Ambos modelos parten de checkpoints de la familia Qwen (Qwen3.8-27B y Qwen3.5-9B) y conservan la arquitectura `qwen3_5`, por lo que son transformers densos convencionales, no MoE ni hibridos. El pipeline de entrenamiento consta de tres fases: preentrenamiento continuado sobre un corpus seleccionado de 517 millones de tokens, ajuste supervisado y aprendizaje por refuerzo con recompensas basadas en tests (DAPO). Las tareas de PostgreSQL aportan reparaciones a nivel de codigo fuente, tareas de funciones internas en C y tareas de extensiones, junto con retroalimentacion ejecutable que alimenta la senal de recompensa.

Un detalle relevante es que los checkpoints de partida pertenecen a familias backbone distintas, de modo que la comparacion entre Slonik-27B y Slonik-9B no aisla el numero de parametros. El checkpoint RL de Slonik-9B en la actualizacion 177 tiene una evaluacion SWE-bench provisional: una ronda completo 55 de 58 tareas. La ejecucion de 9B llego despues a la actualizacion 397, sin evaluacion completa de las cinco suites en el informe. Los checkpoints conservan componentes de vision del modelo base, aunque el autor indica que la evaluacion se centra en flujos de texto y codigo y que la vision queda fuera de alcance.

## Capacidades

- Generacion de texto y codigo con foco en ingenieria de software y desarrollo del motor PostgreSQL.
- Razonamiento multi-paso dentro de agentes que usan herramientas (investigacion de codigo, generacion de parches, depuracion).
- Tool calling y function calling, con parser `qwen3_coder` en vLLM y soporte de `--enable-auto-tool-choice`.
- Modo thinking configurable mediante la etiqueta `enable_thinking` de la plantilla de chat (desactivado por defecto en los ejemplos).
- Trabajo con retroalimentacion ejecutable: el agente que invoca al modelo aporta la ejecucion de herramientas, el bucle de conversacion y los entornos de tarea.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Componentes de vision heredados del modelo base, fuera del alcance declarado de evaluacion.

## Casos de uso

- Reparacion de codigo fuente en PostgreSQL: el modelo genera parches sobre el arbol de fuentes del motor, un escenario para el que fue entrenado con tareas de reparacion a nivel de fuente y retroalimentacion ejecutable.
- Implementacion de funciones internas en C: adecuado para tareas de funciones built-in donde se exige respetar invariantes del motor y convenciones del proyecto.
- Desarrollo de extensiones de PostgreSQL: el entrenamiento incluye tareas de extensiones, por lo que puede asistir en la creacion y mantenimiento de modulos externos.
- Agente de depuracion en CI/CD: integrado mediante vLLM con tool calling, el agente ejecuta tests, recibe la salida y el modelo propone correcciones iterativas sobre el fallo.
- Revision de codigo asistida: el modelo puede analizar parches candidatos y senalar desviaciones respecto a las convenciones del proyecto y a las invariantes de la base de datos antes de enviarlos a revision.
- Asistencia en discusiones tecnicas de listas de correo: dado su entrenamiento orientado a pasar revision comunitaria, puede redactar justificaciones tecnicas y respuestas a comentarios de revisores.
- Investigacion de codigo en bases de datos grandes: con 32768 tokens de contexto y capacidad de invocar herramientas de busqueda, puede recorrer el arbol de fuentes para localizar la causa de un comportamiento anomalo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona evaluaciones en cinco suites y una puntuacion SWE-bench provisional para Slonik-9B en la actualizacion 177 (55 de 58 tareas completadas en una ronda), pero no se proporcionan los valores numericos.

## Requisitos de hardware

- VRAM estimada para Slonik-27B en BF16: aproximadamente 54 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica requiere multiples GPU o una GPU de 80 GB con cuantizacion.
- VRAM estimada para Slonik-9B en BF16: aproximadamente 18 GB para pesos, ajustable en una GPU de 24 GB con margen limitado.
- GPU recomendadas: A100 80 GB, H100 80 GB o configuraciones multi-GPU con tensor parallelism para el modelo de 27B; RTX 4090 (24 GB) para el 9B en BF16 o para el 27B con cuantizacion.
- Consumer GPU: el 9B cabe en RTX 4090 y en GPUs de 24 GB; el 27B requiere cuantizacion o reparto entre varias GPU.
- Apple Silicon: cuantizaciones MLX oQ4e, oQ6e y oQ8 con MTP disponibles para el 27B.
- Despliegue: vLLM (recomendado, con `--language-model-only`, `--max-model-len 32768` y parser `qwen3_coder`), Transformers 5.9.0 con Accelerate 1.14.0, y MLX en Apple Silicon. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Slonik-27B | 27B | 32768 | Codigo agentico en PostgreSQL | Apache 2.0 | Hugging Face (BF16, MLX) |
| Slonik-9B | 9B | 32768 | Codigo agentico en PostgreSQL | Apache 2.0 | Hugging Face (BF16) |
| Qwen3.8-27B | 27B | No disponible | Proposito general | No disponible | Hugging Face |
| Qwen3.5-9B | 9B | No disponible | Proposito general | No disponible | Hugging Face |

La comparacion con alternativas especializadas en bases de datos no esta disponible en la informacion proporcionada. Los trabajos citados en la model card (Database Gyms, QueryGym, SWE-SQL, OpenCook) abordan tareas relacionadas pero no se ofrecen datos comparativos de rendimiento.

## Limitaciones y advertencias

- La comparacion entre 27B y 9B no aisla el efecto del tamano, ya que parten de familias backbone distintas.
- La puntuacion SWE-bench de Slonik-9B en la actualizacion 177 es provisional (55 de 58 tareas en una ronda) y la actualizacion 397 carece de evaluacion completa de las cinco suites.
- El modelo esta especializado en PostgreSQL; su rendimiento en dominios ajenos a bases de datos o ingenieria de software no esta documentado.
- Los componentes de vision se conservan del modelo base pero quedan fuera del alcance de evaluacion declarado.
- Riesgo de alucinacion en la generacion de parches: el agente debe validar con tests ejecutables antes de aplicar cambios en produccion.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue uniforme.
- El agente invocador debe aportar la ejecucion de herramientas, el bucle de conversacion y los entornos de tarea; el modelo no los incluye.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los ficheros LICENSE, NOTICE y licenses/ incluidos en el repositorio por posibles atribuciones heredadas del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dglhf/Slonik
- Carpeta Slonik-27B: https://huggingface.co/dglhf/Slonik/tree/main/27B
- Carpeta Slonik-9B: https://huggingface.co/dglhf/Slonik/tree/main/9B
- Postgres Professional: https://postgrespro.com/
- Checkpoint base Qwen3.8-27B: https://huggingface.co/Qwen/Qwen3.8-27B
- Checkpoint base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Cuantizacion MLX oQ4e: https://huggingface.co/kakoka/Slonik-27B-oQ4e-mtp
- Cuantizacion MLX oQ6e: https://huggingface.co/kakoka/Slonik-27B-oQ6e-mtp
- Cuantizacion MLX oQ8: https://huggingface.co/kakoka/Slonik-27B-oQ8-mtp
- Paper SWE-SQL: https://arxiv.org/abs/2506.18951
- Paper OpenCook: https://arxiv.org/abs/2604.06231
- Database Gyms: https://vldb.org/cidrdb/2023/database-gyms.html
- QueryGym: https://doi.org/10.1609/aaai.v40i48.42334

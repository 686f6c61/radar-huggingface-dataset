# aryan0078/qwen4-coding-lab

## Resumen

Qwen4 Coding Lab es un proyecto abierto de evaluacion y seguimiento de benchmarks, alojado en Hugging Face por el usuario aryan0078, cuyo objetivo es medir la distancia entre el modelo Qwen4-35B-A3B (en su variante Unbound v1.4 A-KF) y Claude Opus 5.5 en tareas de programacion ejecutables en GPU de consumo. No se trata de un modelo entrenado ni de un repositorio de pesos: la model card indica explicitamente que todavia no hay pesos entrenados y que solo se anadira un adaptador cuando supere al modelo sin modificar en problemas no vistos durante el entrenamiento.

El proyecto publica resultados de tres suites propias (Hard-v1, Core-v2 y HumanEval+) ejecutadas sobre hardware modesto (2 x RTX 3060 de 12 GiB). Los datos muestran que el modelo evaluado acierta 15 de 18 tareas en Core-v2 frente a 18 de 18 de Opus 5.5 (16,7 puntos porcentuales de diferencia) y 149 de 164 en HumanEval+ (90,9%), pero solo 10 de 60 respuestas correctas en Hard-v1 a lo largo de cinco ejecuciones, frente a 12 de 12 de Opus 5.5 en una sola ejecucion.

Su relevancia ahora es metodologica: ofrece un protocolo reproducible de evaluacion de modelos de codigo en GPU de consumo, con informes por tarea, grading en Docker y evidencia enlazada, para analizar el gap real entre modelos abiertos de ~35B y modelos propietarios frontera.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el proyecto evalua Qwen4-35B-A3B y variantes derivadas; no se describe arquitectura propia) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el nombre del modelo evaluado sugiere 35B totales y 3B activos en configuracion MoE, dato no confirmado en la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | apache-2.0 (codigo del laboratorio; los modelos y datasets enlazados conservan sus propias licencias) |
| Formato de pesos | no disponible (no hay pesos entrenados publicados en este repositorio) |

## Arquitectura y entrenamiento

Qwen4 Coding Lab no publica arquitectura ni pesos propios. Funciona como repositorio de benchmarks y pagina de resultados: la model card advierte que no contiene pesos entrenados y que un adaptador se anadira unicamente cuando supere al modelo original en problemas no vistos en entrenamiento. El objeto de estudio es Qwen4-35B-A3B, en concreto la variante Unbound v1.4 A-KF de nokeepai, comparada con Claude Opus 5.5 ejecutado a traves de Claude Code. No se aportan detalles sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de RLHF o DPO.

La innovacion del proyecto es el metodo de evaluacion: suites de tareas pequenas y autocontenidas, un unico intento por tarea, grading en Docker, las respuestas truncadas se cuentan como fallos y cada resultado se acompana de un informe con ajustes y desenlace por tarea. Los datos se generan con `python3 -m lab.hf_card` a partir de los informes publicados.

## Capacidades

- Generacion de codigo ejecutable en tareas pequenas y autocontenidas, medida con graduacion en contenedor Docker.
- Resolucion de problemas de programacion de dificultad media: 15 de 18 en Core-v2 y 149 de 164 en HumanEval+ con Qwen4-35B-A3B-Unbound v1.4 A-KF.
- Evaluacion comparativa frente a modelos propietarios frontera (Claude Opus 5.5) en las mismas suites.
- Ejecucion reproducible en hardware de consumo: 2 x RTX 3060 de 12 GiB y, en otra contribucion, 1 x RTX 3090 de 24 GiB con unos 40 GiB de RAM de sistema utilizables.
- Soporte multilingue: solo ingles (idioma declarado: en).
- Capacidades no cubiertas ni evaluadas segun la informacion disponible: razonamiento largo, agentes multi-paso, vision, audio, tool calling o function calling, y trabajo sobre codebases grandes.

## Casos de uso

- Evaluacion reproducible de modelos de codigo: el proyecto permite lanzar suites Hard-v1, Core-v2 y HumanEval+ sobre un modelo y publicar el informe con configuracion y resultados por tarea, lo que facilita comparar modelos con el mismo protocolo.
- Validacion de modelos abiertos de ~35B en GPU de consumo: los datos demuestran que se pueden ejecutar y medir Qwen4-35B-A3B y derivados en 2 x RTX 3060 de 12 GiB, lo que sirve para decidir si una estacion de trabajo local es suficiente.
- Seguimiento del gap frente a modelos propietarios: el proyecto mide de forma continua la diferencia respecto a Claude Opus 5.5 (por ejemplo, 16,7 puntos porcentuales en Core-v2) para calibrar expectativas antes de migrar flujos de trabajo a modelos abiertos.
- Contribucion comunitaria a benchmarks: cualquier usuario puede enviar una ejecucion siguiendo el documento REPORTING.md y aportar evidencia enlazada, lo que amplia la cobertura de modelos y hardware evaluados.
- Control de calidad de fine-tunes y adaptadores: la condicion del proyecto (publicar un adaptador solo si supera al modelo sin modificar en problemas no vistos) sirve como criterio de aceptacion para decidir si un ajuste merece difusion.
- Deteccion de sobreajuste a benchmarks publicos: al incluir HumanEval+ junto a suites propias escritas para el laboratorio, el proyecto permite contrastar el rendimiento en problemas publicos desde 2021 (149/164) con el rendimiento en tareas nuevas (15/18 en Core-v2, 10/60 en Hard-v1).
- Planificacion de capacidad en inferencia local: los informes registran el hardware utilizado (2 x RTX 3060 de 12 GiB; 1 x RTX 3090 de 24 GiB con ~40 GiB de RAM de sistema), dato util para estimar requisitos reales antes de desplegar.

## Benchmarks y rendimiento

Hard-v1 (12 tareas mas dificiles; un intento por tarea, grading en Docker):

| Modelo | Hardware | Resultado | Opus 5.5 en la misma ejecucion | Fecha |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 3/12 (25,0%) | no ejecutado | 2026-12-22 |
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 3/12 (25,0%) | no ejecutado | 2026-12-22 |
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 2/12 (16,7%) | no ejecutado | 2026-12-22 |
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 2/12 (16,7%) | no ejecutado | 2026-12-22 |
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 0/12 (0,0%) | 12/12 | 2026-12-22 |

En conjunto: 10 de 60 respuestas correctas en cinco ejecuciones, frente a 12 de 12 de Opus 5.5 en una ejecucion.

Core-v2 (18 tareas escritas para el laboratorio):

| Modelo | Hardware | Resultado | Opus 5.5 en la misma ejecucion | Fecha |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 15/18 (83,3%) | 18/18 | 2026-12-22 |
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 14/18 (77,8%) | no ejecutado | 2026-12-22 |
| ukisai/Swift-Qwen4-35B-A3B | 1 x RTX 3090 (24 GiB), 93 GiB de RAM de sistema (~40 GiB utilizables) | 11/18 (61,1%) | no ejecutado | 2026-12-22 |

HumanEval+ (164 tareas abiertas, dataset evalplus/humanevalplus):

| Modelo | Hardware | Resultado | Fecha |
|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF | 2 x RTX 3060, 12 GiB cada una | 149/164 (90,9%) | 2026-12-22 |

Advertencias del propio autor sobre estas cifras: las ejecuciones las realizan los contribuyentes, cada tarea recibe un solo intento, las respuestas truncadas cuentan como fallo y las suites son pequenas, por lo que un mismo modelo puede variar una o dos tareas entre ejecuciones. Las tareas de Hard-v1 las escribio Claude, lo que puede favorecer a Opus; Opus se ejecuto a traves de Claude Code y no mediante la API. Las puntuaciones de distintas suites no son comparables entre si y HumanEval+ es publico desde 2021, por lo que puede haber sido visto en entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (no se publican cuantizaciones ni consumos de memoria).
- Hardware documentado en las evaluaciones: 2 x RTX 3060 de 12 GiB cada una para Qwen4-35B-A3B-Unbound v1.4 A-KF; 1 x NVIDIA RTX 3090 de 24 GiB con 93 GiB de RAM de sistema (~40 GiB utilizables) para ukisai/Swift-Qwen4-35B-A3B.
- GPU recomendadas: no disponibles.
- Cabida en GPU de consumo: si, segun las ejecuciones registradas, en dos RTX 3060 de 12 GiB y en una RTX 3090 de 24 GiB.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en Core-v2 | Rendimiento en Hard-v1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF (nokeepai) | no disponible (variante de Qwen4-35B-A3B) | no disponible | 15/18 (83,3%) y 14/18 (77,8%) | 3/12, 3/12, 2/12, 2/12 y 0/12 | no disponible en la informacion proporcionada | disponible en Hugging Face (tag v1.4) |
| ukisai/Swift-Qwen4-35B-A3B | no disponible | no disponible | 11/18 (61,1%) | no ejecutado | no disponible | disponible en Hugging Face |
| Qwen4-35B-A3B (equipo Qwen, modelo original) | no disponible (nombre indica 35B totales y 3B activos) | no disponible | no ejecutado en las tablas publicadas | no ejecutado en las tablas publicadas | no disponible en la informacion proporcionada | disponible en Hugging Face (Qwen/Qwen4-35B-A3B) |
| Claude Opus 5.5 (propietario, referencia) | no disponible | no disponible | 18/18 | 12/12 | propietaria | acceso via Claude Code, no API en estas ejecuciones |

## Limitaciones y advertencias

- No hay pesos entrenados publicados: el repositorio es un banco de pruebas y una pagina de resultados, no un modelo listo para usar.
- Las suites son pequenas y de desarrollo; el propio autor advierte que un mismo modelo puede variar una o dos tareas entre ejecuciones (en Hard-v1 se observo un rango de 0/12 a 3/12 en la misma configuracion).
- Las tareas de Hard-v1 fueron escritas por Claude, lo que puede sesgar los resultados a favor de Opus 5.5; ademas, Opus se ejecuto mediante Claude Code y no por la API.
- HumanEval+ es publico desde 2021 y puede estar presente en datos de entrenamiento, por lo que su puntuacion puede sobreestimar la capacidad real; las puntuaciones de distintas suites no son comparables.
- Solo se evaluaron tareas pequenas y autocontenidas: no hay datos sobre codebases grandes, trabajo agente prolongado, tool calling, contexto largo ni razonamiento multi-paso.
- Idioma declarado: unicamente ingles.
- Licencia: el codigo del laboratorio es Apache 2.0; los modelos y datasets enlazados conservan sus propias licencias, que deben verificarse antes de uso comercial.
- Cualquier respuesta truncada durante la evaluacion se cuenta como fallo, y cada tarea recibe un solo intento, por lo que las cifras no reflejan capacidades de reintento o decodificacion especulativa.
- No se proporcionan datos de cuantizacion, contexto, latencia ni throughput para planificar un despliegue en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/aryan0078/qwen4-coding-lab
- Web del proyecto: https://aryan0078.github.io/qwen4-coding-lab/
- Resultados completos: https://aryan0078.github.io/qwen4-coding-lab/results.html
- Repositorio GitHub: https://github.com/aryan0078/qwen4-coding-lab
- Instrucciones para enviar ejecuciones: https://github.com/aryan0078/qwen4-coding-lab/blob/main/docs/REPORTING.md
- Creditos: https://github.com/aryan0078/qwen4-coding-lab/blob/main/CREDITS.md
- Patrocinio: https://github.com/sponsors/aryan0078
- Modelo de referencia Unbound v1.4 (nokeepai): https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset HumanEval+: https://huggingface.co/datasets/evalplus/humanevalplus
- Informes de ejemplo Hard-v1: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/aryan0078/20261222-hard-v1-01
- Informe de ejemplo Core-v2: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/aryan0078/20261222-core-v2-opus-01
- Informe de ejemplo HumanEval+: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/aryan0078/20261222-humanevalplus

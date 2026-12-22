# aryan0078/qwen4-coding-lab

## Resumen

Qwen4 Coding Lab es un proyecto de evaluación abierto, alojado en Hugging Face bajo el identificador `aryan0078/qwen4-coding-lab`, cuyo objetivo es medir y mejorar el rendimiento en programación de Qwen4-35B-A3B sobre GPU de consumo, y cuantificar la distancia que lo separa de Claude Opus 5.5. No se trata de un modelo con pesos entrenados: la model card indica explícitamente que todavía no se han publicado checkpoints ni adaptadores, y que solo se añadirá un adaptador cuando supere al modelo sin modificar en problemas que no haya visto durante el entrenamiento. Por tanto, el repositorio funciona en la práctica como un banco de pruebas reproducible con informes por ejecución.

El proyecto compara principalmente dos referencias: Qwen4-35B-A3B-Unbound v1.4 (de nokeepai), usado como modelo de referencia, y Qwen4-35B-A3B original del equipo Qwen. Los resultados se publican con evidencia enlazada (ajustes de ejecución y resultado por tarea) y se evalúan en dos suites: Core-v2, con 18 tareas escritas específicamente para el laboratorio, y HumanEval+ de EvalPlus, con 164 tareas abiertas.

Su relevancia actual es metodológica: aporta un protocolo de evaluación transparente (un intento por tarea, corrección en Docker, respuestas truncadas contadas como fallo) y datos de ejecución real sobre hardware asequible, como dos RTX 3060 de 12 GiB, en lugar de cifras agregadas sin trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio no contiene pesos de modelo; es un banco de evaluación) |
| Parametros totales | No disponible para el repositorio. Los modelos evaluados se denominan Qwen4-35B-A3B, lo que sugiere 35B totales, pero no se confirma en la información disponible |
| Parametros activos | No disponible de forma oficial; la nomenclatura A3B sugiere 3B activos, sin confirmación en la información proporcionada |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (no hay pesos publicados en el repositorio) |

## Arquitectura y entrenamiento

No se dispone de información sobre arquitectura, composición del dataset de entrenamiento, número de tokens ni métodos de alineación (RLHF, DPO) para el repositorio Qwen4 Coding Lab, ya que no publica pesos propios. La model card describe únicamente la metodología del banco de pruebas: tareas de programación evaluadas con un único intento por tarea, corrección automática dentro de contenedores Docker y contabilización de respuestas cortadas como fallos.

El proyecto declara que un adaptador se incorporará solo cuando mejore al modelo base en problemas no vistos durante el entrenamiento, lo que implica un protocolo de generalización explícito. Las suites empleadas son Core-v2 (18 tareas propias del laboratorio) y HumanEval+ de EvalPlus (164 tareas), con la advertencia de que HumanEval+ es público desde 2021 y puede estar presente en datos de entrenamiento, por lo que sus puntuaciones no son comparables con las de Core-v2.

## Capacidades

- Evaluación de modelos de programación mediante ejecución de código en Docker.
- Publicación de informes reproducibles con ajustes de ejecución y desglose por tarea.
- Comparación directa entre modelos en la misma ejecución (Qwen4-35B-A3B-Unbound v1.4 frente a Claude Opus 5.5).
- Soporte de contribuciones externas mediante envío de ejecuciones documentadas.
- Generación automática de la model card a partir de los informes publicados (`python3 -m lab.hf_card`).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio propias del repositorio.

## Casos de uso

- Evaluación reproducible de modelos de código en hardware de consumo: el laboratorio permite ejecutar suites de programación sobre dos RTX 3060 de 12 GiB y registrar los resultados con evidencia enlazada, útil para equipos sin acceso a clústeres.
- Selección de modelo base para tareas de programación: los resultados de Core-v2 (15/18 y 14/18 para Unbound v1.4 frente a 11/18 para Swift-Qwen4-35B-A3B) permiten comparar variantes antes de invertir en infraestructura.
- Medición de la brecha frente a modelos propietarios: la comparación en la misma ejecución con Claude Opus 5.5 (18/18 frente a 15/18, 16,7 puntos porcentuales de diferencia) sirve para fijar expectativas realistas de rendimiento.
- Validación de adaptadores antes de publicarlos: el criterio de aceptación declarado (superar al modelo sin modificar en problemas no vistos) se puede aplicar como puerta de calidad en pipelines internos de ajuste fino.
- Auditoría de benchmarks públicos: la distinción explícita entre Core-v2 y HumanEval+ (público desde 2021, posible contaminación) ayuda a diseñar evaluaciones con menor riesgo de fuga de datos.
- Reproducción de resultados por terceros: cualquier contribuyente puede enviar una ejecución siguiendo el documento REPORTING.md, lo que facilita la verificación independiente de cifras publicadas.

## Benchmarks y rendimiento

Core-v2 (18 tareas):

| Modelo | Contribuidor | Hardware | Puntuacion | Opus 5.5, misma ejecucion | Fecha |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF | @aryan0078 | 2 x RTX 3060, 12 GiB cada una | 15/18 (83,3 %) | 18/18 | 2026-12-22 |
| Qwen4-35B-A3B-Unbound v1.4 A-KF | @aryan0078 | 2 x RTX 3060, 12 GiB cada una | 14/18 (77,8 %) | No ejecutado | 2026-12-22 |
| ukisai/Swift-Qwen4-35B-A3B | @adamjen | 1 x NVIDIA RTX 3090 (24 GiB), 93 GiB de RAM de sistema (~40 GiB utilizables) | 11/18 (61,1 %) | No ejecutado | 2026-12-22 |

HumanEval+ (164 tareas abiertas):

| Modelo | Contribuidor | Hardware | Puntuacion | Fecha |
|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF | @aryan0078 | 2 x RTX 3060, 12 GiB cada una | 149/164 (90,9 %) | 2026-12-22 |

Advertencias del propio autor: cada tarea recibe un único intento, las respuestas se corrigen en Docker y las truncadas cuentan como fallo; las suites son pequeñas, por lo que un mismo modelo puede variar una o dos tareas entre ejecuciones; y las puntuaciones de Core-v2 y HumanEval+ no son comparables entre sí. Claude Opus 5.5 se ejecutó a través de Claude Code, no mediante la API.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada para el repositorio (no contiene pesos). Las ejecuciones registradas indican que los modelos evaluados se han servido en configuraciones de 2 x RTX 3060 de 12 GiB y en 1 x RTX 3090 de 24 GiB con 93 GiB de RAM de sistema (~40 GiB utilizables).
- GPU recomendadas: RTX 3060 de 12 GiB (en pareja) y RTX 3090 de 24 GiB son las empleadas en los informes publicados. No se documentan A100, H100 ni otras.
- Cabe en GPU de consumo: sí, según los informes (dos RTX 3060 de 12 GiB y una RTX 3090 de 24 GiB).
- Opciones de despliegue: no disponible (no se especifican vLLM, llama.cpp, Ollama ni TGI en la información proporcionada).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Hardware de referencia en el laboratorio | Core-v2 | HumanEval+ | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-Unbound v1.4 A-KF | Modelo evaluado (referencia del laboratorio) | 2 x RTX 3060, 12 GiB | 15/18 (83,3 %) y 14/18 (77,8 %) | 149/164 (90,9 %) | No disponible en la información proporcionada | Publicado en Hugging Face (nokeepai/Qwen4-35B-A3B-Unbound, rama v1.4) |
| ukisai/Swift-Qwen4-35B-A3B | Modelo evaluado | 1 x RTX 3090 (24 GiB) | 11/18 (61,1 %) | No ejecutado | No disponible | No disponible en la información proporcionada |
| Qwen4-35B-A3B | Modelo original del equipo Qwen | No ejecutado en los informes citados | No disponible | No disponible | No disponible | Publicado en Hugging Face (Qwen/Qwen4-35B-A3B) |
| Claude Opus 5.5 | Modelo propietario de referencia | Ejecutado vía Claude Code | 18/18 | No ejecutado | Propietaria | Solo acceso gestionado |

## Limitaciones y advertencias

- El repositorio no contiene pesos entrenados ni adaptadores; no es un modelo desplegable, sino un banco de evaluación.
- Las suites son pequeñas (18 tareas en Core-v2), por lo que la variación entre ejecuciones puede ser de una o dos tareas.
- HumanEval+ es público desde 2021 y puede estar incluido en los datos de entrenamiento de los modelos evaluados; sus puntuaciones no son comparables con las de Core-v2.
- Cada tarea se evalúa con un único intento y las respuestas truncadas se contabilizan como fallo, lo que puede penalizar configuraciones con límites de longitud agresivos.
- La comparación con Claude Opus 5.5 se hizo a través de Claude Code y no de la API, por lo que las condiciones de ejecución no son idénticas.
- El autor advierte de que, al haber resuelto Opus todas las tareas, la brecha real puede ser mayor que los 16,7 puntos porcentuales medidos.
- Licencia Apache 2.0 para el código del laboratorio; los modelos y datasets enlazados mantienen sus propias licencias, que no se detallan en la información proporcionada.
- Idioma declarado: únicamente inglés.
- No se documentan sesgos, tasas de alucinación ni restricciones específicas de uso comercial más allá de la licencia Apache 2.0 del código.

## Enlaces

- Hugging Face: https://huggingface.co/aryan0078/qwen4-coding-lab
- Sitio web del proyecto: https://aryan0078.github.io/qwen4-coding-lab/
- Resultados completos: https://aryan0078.github.io/qwen4-coding-lab/results.html
- Repositorio GitHub: https://github.com/aryan0078/qwen4-coding-lab
- Guía para enviar ejecuciones: https://github.com/aryan0078/qwen4-coding-lab/blob/main/docs/REPORTING.md
- Créditos: https://github.com/aryan0078/qwen4-coding-lab/blob/main/CREDITS.md
- Patrocinio: https://github.com/sponsors/aryan0078
- Modelo de referencia Unbound v1.4: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound/tree/v1.4
- Modelo original Qwen4-35B-A3B: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset HumanEval+ (EvalPlus): https://huggingface.co/datasets/evalplus/humanevalplus
- Informe Core-v2 con Opus 5.5: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/aryan0078/20261222-core-v2-opus-01
- Informe Core-v2: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/aryan0078/20261222-core-v2
- Informe Core-v2 de Swift-Qwen4-35B-A3B: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/adamjen/20261223-core-v2-trial-01
- Informe HumanEval+: https://github.com/aryan0078/qwen4-coding-lab/tree/main/reports/aryan0078/20261222-humanevalplus

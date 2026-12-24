# DenRakEiw/microduck-songkran-duck-sock-heist-4688

## Resumen

`DenRakEiw/microduck-songkran-duck-sock-heist-4688` es una politica de control para el robot bipedo microduck desarrollada por el usuario DenRakEiw (rama `denrakeiw-070` del repositorio `pollen-robotics/microduck_rl`, commit `6c0b5d452`). Se trata de un remix afinado sobre `rumezhak/microduck-sock-heist-composite-v18` que codifica cinco "cintas de acciones" fijas, una por cada semilla oficial de la arena de simulacion, reconocidas a partir de la pose inicial. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz.

El objetivo es el entrenamiento reforzado (reinforcement learning) de politicas de marcha y sprints en simulacion, orientadas a la competicion Arena indicada en la model card. La innovacion principal respecto a la base es un arranque de estilo sprint mas rapido (pasando de 4.700 s a 4.555-5.020 s segun la semilla), conseguido mediante busqueda local aleatoria estabilizada con un LQR y un CMA-ES por etapas que persigue las propias ejecuciones del autor.

Los tiempos registrados son 4.555, 5.020, 4.565, 4.570 y 4.730 s, con una media de 4.688 s. El modelo esta marcado por el autor como "simulation only, not for a real robot". No se dispone de datos sobre licencia, idiomas ni parametros del modelo en la informacion proporcionada. El repositorio ocupa 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de red neuronal para control de robot (formato ONNX); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observacion de 61 dimensiones, emision de 14 acciones a 50 Hz |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de control robotico, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 de microduck policy manifest) |

## Arquitectura y entrenamiento

El modelo es una politica de red neuronal entrenada con reinforcement learning para el robot bipedo microduck. La interfaz de entrada/salida esta documentada: 61 dimensiones de observacion y 14 acciones emitidas a 50 Hz, con el normalizador de observaciones integrado en `policy.onnx`. La arquitectura interna de la red, el numero de capas y el tamano exacto no se detallan en la model card.

El entrenamiento parte de `rumezhak/microduck-sock-heist-composite-v18` (4.700 s) y aplica dos tecnicas secuenciales: primero un CMA-ES por etapas para perseguir ligeramente las ejecuciones propias en el tramo denominado "last green", y despues una busqueda local aleatoria estabilizada por un LQR (utilizado solo durante la busqueda, sobre una replica exacta del evaluador de la Arena). Las cinco cintas se han construido reconociendo la pose inicial correspondiente a cada semilla oficial; desde cualquier otra pose, el modelo recurre a una red anterior denominada `songkran-duck_6027`.

## Capacidades

- Generacion de cintas de accion fijas para cinco poses iniciales oficiales de la Arena, una por semilla.
- Control de marcha y sprint sobre el robot microduck (61-D observacion, 14 acciones, 50 Hz).
- Politica perpetua: sigue ejecutandose hasta que se detiene externamente, configurada como gait dentro de una ranura de politica (`policy load`).
- Reconocimiento de pose inicial para seleccionar la cinta correspondiente.
- Fallback a una red anterior (`songkran-duck_6027`) para poses iniciales distintas a las cinco reconocidas.
- No incluye capacidades de lenguaje, vision, tool calling, agentes ni multilingueismo: es exclusivamente un modelo de control robotico.

## Casos de uso

- Evaluacion en la Arena de simulacion de microduck: el modelo ejecuta las cinco cintas oficiales con tiempos medios de 4.688 s, mejorando la base de 4.700 s, por lo que sirve como candidato competitivo en la categoria de sprint.
- Experimentacion en simulacion con reinforcement learning: sirve de referencia para estudiar el efecto del arranque tipo sprint y de la busqueda local estabilizada con LQR.
- Despliegue mediante `robotctl` en el daemon de microduck (`sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-sock-heist-4688`), cargando la politica en una ranura.
- Investigacion sobre politicas "perpetuas" (gait): al ejecutarse indefinidamente hasta que se detiene, es util para tests de estabilidad sostenida a 50 Hz.
- Comparacion de metodos de optimizacion: el repo `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, permite reproducir la comparativa frente a las politicas base de otros autores.
- Integracion en pipelines ONNX de bajo coste en inferencia: el modelo esta exportado a ONNX con el normalizador integrado, lo que simplifica el despliegue en dispositivos sin dependencias de normalizacion externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para metricas estandar (MMLU, HumanEval, GSM8K, etc.), al no ser un modelo de lenguaje. Se ofrece en su lugar la tabla de tiempos por semilla de la Arena, segun la model card:

| Semilla | Tiempo (s) |
|---|---|
| 0 | 4.555 |
| 1 | 5.020 |
| 2 | 4.565 |
| 3 | 4.570 |
| 4 | 4.730 |
| Media | 4.688 |

Tiempo de la base `rumezhak/microduck-sock-heist-composite-v18`: 4.700 s (la model card menciona ademas una entrada anterior del autor con 4.690 s).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (repo de 0.0 GB; el modelo exportado a ONNX es de tamano no especificado en la informacion proporcionada).
- GPU recomendadas: no disponible. Al tratarse de una politica ONNX de 61-D observacion a 50 Hz, es previsiblemente ejecutable en CPU o en hardware de baja potencia, pero no hay datos confirmados en la model card.
- Compatibilidad con GPU consumer: no disponible.
- Opciones de despliegue: ONNX runtime y el daemon de microduck (`robotctl policy load`). No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplica a este tipo de modelo).
- Latencia y throughput: la frecuencia nominal de control es 50 Hz (no hay mediciones de latencia reales).

## Comparativa con modelos similares

| Modelo | Relacion | Tiempo medio Arena (s) | Licencia | Disponibilidad |
|---|---|---|---|---|
| DenRakEiw/microduck-songkran-duck-sock-heist-4688 | Este modelo | 4.688 | no disponible | Hugging Face (0 descargas, 0 likes) |
| rumezhak/microduck-sock-heist-composite-v18 | Base de este modelo | 4.700 | no disponible | Hugging Face |
| rumezhak sprint-composite-v6 | Referencia de la idea de "chasing own run" | no disponible | no disponible | Hugging Face (mencionado en la card) |
| songkran-duck_6027 (red previa del propio autor) | Fallback para otras poses | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El autor indica explicitamente "simulation only, not for a real robot": no debe desplegarse en hardware fisico.
- Las cintas solo funcionan para las cinco poses iniciales oficiales; desde cualquier otra, el modelo recurre a la red anterior `songkran-duck_6027`, con tiempos presumiblemente peores.
- Es un remix de terceros: la model card agradece a rumezhak, bp-tsuji, HlibPlakhtii, lphatnguyen, jrubiosainz y a1rb4Ck, y solicita abrir discusion si algun autor objeta; persiste riesgo de reclamacion de atribucion.
- Licencia no indicada: no hay autorizacion explicita para uso comercial.
- Exportado "from a checkout with uncommitted changes", lo que dificulta la reproducibilidad exacta del entrenamiento.
- Sin datos publicados sobre sesgos ni sobre alucinacion (no aplica en un modelo de control); no obstante, la ausencia de metricas de generalizacion fuera de la Arena limita su uso.
- Sin descargas ni likes, y creado y actualizado en el mismo minuto (2026-12-24T12:16), lo que sugiere un artefacto recien subido y sin validacion comunitaria.
- No se dispone de informacion sobre parametros, cuantizacion ni arquitectura interna, por lo que no es auditable sin inspeccionar el ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-sock-heist-4688
- Modelo base: https://huggingface.co/rumezhak/microduck-sock-heist-composite-v18
- Repositorio del robot: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento mencionado: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`); URL exacta no disponible en la informacion proporcionada.
- Manifest schema: `docs/policy-manifest.md` en el repositorio del daemon (URL exacta no disponible).

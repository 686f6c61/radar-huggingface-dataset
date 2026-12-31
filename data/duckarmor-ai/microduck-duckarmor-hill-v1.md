# duckarmor-ai/microduck-duckarmor-hill-v1

## Resumen

microduck-duckarmor-hill-v1 es una politica de control por aprendizaje por refuerzo (RL) publicada por duckarmor-ai para el robot cuadrupedo miniaturizado microduck de Pollen Robotics. No es un modelo de lenguaje: es un controlador que recibe una observacion de 61 dimensiones y emite 14 acciones a 50 Hz, pensado para ejecutarse de forma perpetua sobre el robot hasta recibir una orden de parada.

La politica esta entrenada especificamente para la tarea de ascenso de pendientes ("Hill Climb 1.5 m", tarea `Mjlab-HillClimb1m5-MicroDuck`), con una pendiente de 8 grados y ascensos de 4,00 s, y se ha inicializado en caliente desde la politica `duckarmor-sprint-v1` (warm start desde el checkpoint `model_750.pt`). Su relevancia radica en que demuestra un flujo completo de entrenamiento en simulacion con mjlab y despliegue en hardware real mediante un unico fichero ONNX con normalizador integrado.

El artefacto se distribuye como un paquete de politica para el daemon `robotctl`, con manifiesto conforme al esquema 2 de microduck, y esta vinculado al proyecto de kits de armadura imprimibles en 3D de DuckArmor (duckarmor.ai/microduck-armor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (control continuo) exportada a ONNX; arquitectura de red no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo Mixture of Experts) |
| Longitud de contexto | no aplica; observacion de 61 dimensiones por paso, bucle continuo a 50 Hz |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) con normalizador de observaciones integrado, mas `manifest.json` (esquema 2 de microduck) |

Datos adicionales del paquete:

| Parametro | Valor |
|---|---|
| Dimension de observacion | 61 |
| Dimension de acciones | 14 |
| Frecuencia de control | 50 Hz |
| Modo de ejecucion | perpetuo (se ejecuta hasta recibir orden de parada) |
| Tarea de entrenamiento | `Mjlab-HillClimb1m5-MicroDuck` |
| Checkpoint | 249 |
| Semilla | 42 |
| Entornos paralelos | 2048 |
| Iteraciones maximas | 250 |
| Inicializacion | warm start desde `duckarmor-sprint-v1`, `model_750.pt` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia interna de la red (capas, activaciones ni numero de parametros); solo se indica que es una politica de RL entrenada con mjlab (base `mjlab-microduck 0.1.0 @ 1efd853be`) y exportada a ONNX para inferencia en el robot. El bucle de control opera a 50 Hz con 61 entradas de observacion y 14 salidas de accion.

El entrenamiento se realizo sobre la tarea `Mjlab-HillClimb1m5-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `7b94c73b6`), iniciado el 2026-12-30T22:09:05Z, con 2048 entornos simulados en paralelo, 250 iteraciones maximas, guardado cada 100 iteraciones y semilla 42. La politica parte de un warm start sobre la politica de sprint (`model_750.pt` del run `warmstart_from_sprint750`). No se documentan datos sobre recompensas, dominio de aleatorizacion ni tecnicas adicionales de robustez. El autor advierte de que el entrenamiento no es reproducible bit a bit entre maquinas: repetir el pipeline con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, no los mismos pesos.

## Capacidades

- Locomocion cuadrupeda en pendientes de 8 grados con ascensos de 4,00 s (tarea Hill Climb 1.5 m).
- Politica perpetua: mantiene la marcha de forma continua hasta que se le envia una orden de parada.
- Inferencia autocontenida en ONNX: el normalizador de observaciones va integrado en `policy.onnx`, por lo que se alimentan observaciones crudas.
- Despliegue via daemon: se carga en una ranura de politica mediante `robotctl policy load <slot> duckarmor-ai/microduck-duckarmor-hill-v1`.
- Compatibilidad con el manifiesto de politicas de microduck, esquema 2.
- No soporta tool calling, generacion de texto, vision, audio ni razonamiento simbolico: es exclusivamente un controlador motor.

## Casos de uso

- Locomocion en terreno inclinado: el robot microduck asciende rampas de 8 grados manteniendo una marcha estable durante 4,00 s por ascenso, lo que permite superar desniveles suaves en interiores, maquetas o circuitos de pruebas.
- Demostraciones de locomotora en robotica educativa: el modelo se carga en una ranura mediante `robotctl` y sirve como ejemplo reproducible de un pipeline sim-a-real para estudiantes e investigadores.
- Pruebas de robustez de hardware: al ser una politica perpetua, se puede dejar corriendo para evaluar consumo, calentamiento de servos y desgaste mecanico en ciclos largos.
- Evaluacion comparativa de politicas: al compartir interfaz (61-D observacion, 14 acciones, 50 Hz) con `duckarmor-sprint-v1`, permite comparar estrategias de marcha cargando distintas politicas en la misma ranura.
- Integracion en kits de armadura imprimibles: el modelo acompania a los kits de DuckArmor (duckarmor.ai/microduck-armor) para validar que la armadura no degrada la locomocion en pendiente.
- Reproduccion de investigacion en RL: con el comando documentado y el commit `7b94c73b6`, se puede repetir el entrenamiento y obtener una politica comparable para estudios de variabilidad en entrenamiento paralelo con 2048 entornos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta parametros de entrenamiento (tarea, commit, checkpoint, semilla, entornos paralelos), no metricas de recompensa, exito de ascenso ni comparaciones con otras politicas.

## Requisitos de hardware

- Inferencia en robot: el modelo se ejecuta sobre el propio microduck a 50 Hz con el daemon `robotctl`; no se especifican requisitos de computo del robot en la informacion disponible.
- VRAM estimada para inferencia: no disponible; al ser un ONNX de una politica de control con 61 entradas y 14 salidas, la huella previsible es muy reducida, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. El entrenamiento uso 2048 entornos paralelos en GPU (el autor menciona "GPU reinforcement learning"), sin indicar el modelo de GPU.
- Cabe en GPU consumer: no disponible (no se documenta el tamano de la red).
- Opciones de despliegue: `robotctl` (daemon de microduck) como via oficial; inferencia ONNX runtime en general. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: el control opera a 50 Hz (periodo de 20 ms); no se publican cifras de latencia de inferencia por paso.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / acciones | Frecuencia | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| duckarmor-ai/microduck-duckarmor-hill-v1 | Politica RL (ONNX) | 61 / 14 | 50 Hz | Ascenso 8 grados, 4,00 s | no disponible | Hugging Face |
| duckarmor-ai/duckarmor-sprint-v1 | Politica RL (ONNX) | no disponible en la informacion | no disponible | Sprint; base del warm start | no disponible | Referenciada en la model card |
| Otras politicas microduck | Politicas RL | 61 / 14 (interfaz del daemon) | 50 Hz | Variables | no disponible | Repositorio microduck-challenges |

No se dispone de datos de rendimiento comparado entre estas politicas en la informacion proporcionada.

## Limitaciones y advertencias

- La informacion disponible no documenta la licencia: antes de uso comercial o redistribucion hay que contactar con el autor.
- El modelo esta especializado en una unica tarea (ascenso de 8 grados) y no es un controlador generalista de locomocion.
- No se publican metricas de exito, recompensa ni evaluaciones en hardware real: el rendimiento real en el robot no esta verificado en la informacion disponible.
- El entrenamiento no es reproducible bit a bit; los pesos obtenidos al repetir el pipeline seran comparables pero no identicos.
- El repositorio tiene tamano 0.0 GB y 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en comunidad ni de validacion externa.
- No hay informacion sobre aleatorizacion de dominio (friccion, masa, latencia de actuadores), por lo que se desconoce la robustez sim-a-real mas alla de la demostracion prevista.
- Al ser una politica perpetua, requiere un mecanismo de parada explicito por parte del operador o del daemon.
- No aplica sesgo linguistico ni riesgo de alucinacion, pero si existe riesgo de fallo mecanico o de seguridad fisica si la politica se ejecuta en entornos no previstos.

## Enlaces

- Hugging Face: https://huggingface.co/duckarmor-ai/microduck-duckarmor-hill-v1
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Kit de armadura impresa en 3D: https://duckarmor.ai/microduck-armor
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon (referenciada en la model card)

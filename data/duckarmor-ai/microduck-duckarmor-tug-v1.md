# duckarmor-ai/microduck-duckarmor-tug-v1

## Resumen

`duckarmor-ai/microduck-duckarmor-tug-v1` es una politica de aprendizaje por refuerzo (RL policy) entrenada para el robot cuadrupedo Microduck de Pollen Robotics, orientada a la tarea de "tug of war" (juego de tirar de la cuerda). El modelo lo publica el usuario `duckarmor-ai`, que lo describe como una politica "perpetua" (se ejecuta de forma continua hasta recibir orden de parada) con 61 dimensiones de observacion, 14 acciones discretas y una frecuencia de control de 50 Hz.

El artefacto se distribuye en formato ONNX (`policy.onnx`) acompanado de un `manifest.json` conforme al esquema 2 del manifiesto de politicas de microduck. La normalizacion de observaciones esta embebida en el propio fichero ONNX, de modo que el controlador puede alimentar observaciones en bruto sin preprocesado adicional. La carga en robot se realiza con `robotctl policy load <slot> duckarmor-ai/microduck-duckarmor-tug-v1`.

Su relevancia es limitada pero concreta: es un ejemplo reproducible de entrenamiento de politicas RL con `mjlab` (basado en MuJoCo), con hiperparametros y comandos completos para repetir el entrenamiento (2048 entornos, 500 iteraciones, semilla 42). El autor reporta 5 victorias de 5 frente a una politica de referencia y una calificacion local de +47.0 cm. La licencia no esta declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica RL entrenada con mjlab/MuJoCo; se distribuye como grafo ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplica (politica reactiva por paso, sin memoria de contexto declarada) |
| Tipos de cuantizacion | No disponible (exportado en ONNX; no se declaran variantes cuantizadas) |
| Idiomas soportados | No aplica (modelo de control robotico, no de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Entrada / salida | 61-D observacion bruta (normalizador embebido) / 14 acciones |
| Frecuencia de control | 50 Hz |
| Modo de ejecucion | Perpetuo (bucle continuo hasta que el daemon lo detiene) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red (capas, tamaño de hidden, tipo de red). Lo que si se detalla es el procedimiento de entrenamiento: tarea `Mjlab-TugOfWar-MicroDuck`, repositorio `pollen-robotics/microduck-challenges`, rama `main`, commit `7b94c73b6`, checkpoint `250`, semilla `42`, base `mjlab-microduck 0.1.0 @ 1efd853be`, iniciado el 2026-12-30T21:06:37Z. El comando de reproduccion usa 2048 entornos paralelos, 500 iteraciones maximas, logging con TensorBoard y nombre de ejecucion `duckarmor_tug_v1`.

El autor advierte explicitamente de que el entrenamiento RL en GPU no es bit-reproducible entre maquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una politica comparable, no identicos pesos. La politica se enmarca en el flujo de despliegue de microduck: el daemon carga el manifiesto en un slot de politica y ejecuta el bucle de control a 50 Hz, con el normalizador de observaciones integrado en el ONNX.

## Capacidades

- Generacion de trayectorias de control para el cuadrupedo Microduck en la tarea de tug of war (61 observaciones, 14 acciones, 50 Hz).
- Ejecucion perpetua: mantiene la marcha hasta que el daemon la descarga del slot.
- Autocontenida en inferencia: normalizacion de observaciones embebida en `policy.onnx`, sin pipeline de preprocesado externo.
- Carga mediante el CLI del daemon (`robotctl policy load <slot>`).
- Compatibilidad declarada con el esquema 2 de manifiesto de politicas de microduck.
- No dispone de capacidades de lenguaje, vision, tool calling, agentes ni multilingue: es exclusivamente una politica de control motor.

## Casos de uso

- Demostracion de RL en robotica: cargar la politica en un Microduck fisico con `robotctl policy load` y reproducir la tarea de tirar de la cuerda frente a la politica de referencia, aprovechando el reporte de 5/5 victorias.
- Benchmark local de politicas: usarla como baseline en el repositorio `microduck-challenges` para comparar nuevas politicas en la tarea `Mjlab-TugOfWar-MicroDuck`.
- Reproduccion de experimentos: el comando documentado (2048 entornos, 500 iteraciones, semilla 42) permite reproducir el entrenamiento en una maquina propia con `uv sync` y `uv run train`.
- Integracion en simulacion: al ser un ONNX autocontenido, puede ejecutarse en un bucle de simulacion MuJoCo/mjlab sin depender del daemon, inyectando observaciones de 61 dimensiones a 50 Hz.
- Pieza base de curricula o torneos internos: al ser una politica "perpetua" de un solo comportamiento, sirve como oponente fijo en competiciones de politicas cargadas por slots.
- Material de kit hardware: el autor la asocia a kits de armadura imprimibles en 3D para Microduck (enlace `duckarmor.ai/microduck-armor`), por lo que puede documentarse como politica de ejemplo junto al montaje fisico.

## Benchmarks y rendimiento

| Metrica | Valor | Condicion |
|---|---|---|
| Victorias vs. politica de referencia | 5 de 5 | Segun el autor en la model card |
| Calificacion local | +47.0 cm | Segun el autor en la model card |

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y no se declara el tamaño del ONNX.
- GPU recomendadas: no disponibles. Entrenamiento realizado con RL en GPU (mjlab), sin modelo de GPU especificado; inferencia a 50 Hz con 61 entradas y 14 salidas es factible en CPU.
- Cabe en consumer GPU: no hay datos de requisitos; por la naturaleza del modelo (politica reactiva) el despliegue en robot se hace en el propio daemon, no en GPU dedicada.
- Opciones de despliegue: daemon de microduck mediante `robotctl policy load`, ejecucion directa del ONNX (runtime no especificado) y entorno de entrenamiento `microduck-challenges` con `uv`.
- Latencia y throughput estimados: 50 Hz de frecuencia de control (ciclo de 20 ms por paso), un paso de inferencia por tick; no se reportan mediciones de latencia reales.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada / salida | Frecuencia | Licencia | Resultado declarado |
|---|---|---|---|---|---|
| duckarmor-ai/microduck-duckarmor-tug-v1 | Politica RL ONNX para Microduck | 61-D / 14 acciones | 50 Hz | No disponible | 5/5 victorias, +47.0 cm |
| Politica de referencia de `Mjlab-TugOfWar-MicroDuck` | Politica RL del challenge | No disponible | 50 Hz (entorno microduck) | No disponible | Usada como oponente (derrotada) |
| Otras politicas microduck publicadas | Politicas RL para el mismo robot | 61-D / 14 acciones | 50 Hz | No disponible | No disponibles |

No se ha identificado en la informacion proporcionada ninguna otra politica publicada con datos verificables para comparar.

## Limitaciones y advertencias

- Licencia no declarada: el uso comercial o la redistribucion no estan autorizados de forma explicita; hay que consultar con el autor antes de emplearla en produccion.
- Entrenamiento RL no bit-reproducible: el propio autor indica que repetir el entrenamiento da una politica comparable, no los mismos pesos.
- Comportamiento unico: la politica implementa una unica tarea (tug of war) y no se documentan capacidades de transferencia a otras tareas.
- Rendimiento declarado por el autor (5/5 victorias, +47.0 cm) sin protocolo de evaluacion detallado ni resultados de terceros.
- Sin informacion sobre robustez a perturbaciones, cambios de terreno, bateria, desgaste mecanico ni seguridad fisica en robot real.
- El fichero ONNX autocontiene la normalizacion: alimentarlo con observaciones ya normalizadas daria resultados incorrectos.
- "Perpetua" implica que la politica no termina por si misma; hace falta que el daemon o el operador la detenga.
- No hay datos de arquitectura, tamaño de red ni huella de memoria, lo que dificulta auditar requisitos de despliegue.
- Los enlaces externos (`duckarmor.ai`, `github.com/pollen-robotics/microduck-challenges`) se citan tal como aparecen en la model card, sin validacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/duckarmor-ai/microduck-duckarmor-tug-v1
- Repositorio de challenges microduck: https://github.com/pollen-robotics/microduck-challenges
- Robot microduck: https://github.com/pollen-robotics/microduck
- Kits de armadura Microduck: https://duckarmor.ai/microduck-armor
- Documentacion del manifiesto de politicas (referenciada): `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa).

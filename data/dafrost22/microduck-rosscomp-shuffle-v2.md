# dafrost22/microduck-rosscomp-shuffle-v2

## Resumen

`dafrost22/microduck-rosscomp-shuffle-v2` es una politica de control por refuerzo (reinforcement learning) para el robot bioinsipirado de codigo abierto microduck de Pollen Robotics. Se publica como modelo ONNX bajo la libreria `microduck` y ocupa el slot de marcha (`walk`), por lo que se carga directamente en el daemon del robot mediante `robotctl policy load walk`. No es un modelo de lenguaje: es un generador de acciones motoras de tipo perpetuo (actua de forma continua hasta que se le indica lo contrario) que produce una marcha ("shuffle") optimizada para esprints de 2 metros.

El autor, `dafrost22`, lo describe como la version 2 de su "rosscomp shuffle", entrenada a partir de carreras registradas generadas con sus propias politicas autoentrenadas, y anima a que otros usuarios publiquen remixes. El modelo tiene 0 descargas en el momento de la consulta, 1 like y un repositorio de 0.0 GB, lo que indica un artefacto pequeno y experimental dentro del ecosistema microduck.

Su relevancia es acotada pero concreta: demuestra el flujo completo de entrenamiento con refuerzo (repo `pollen-robotics/microduck_rl`) y despliegue embebido via ONNX en un robot real, con normalizador de observaciones integrado en el propio fichero `policy.onnx` y un `manifest.json` conforme al esquema 2 del manifiesto de politicas de microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (politica de reinforcement learning exportada en ONNX; entorno `microduck_rl`) |
| Parametros totales | No disponible (repositorio de 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No aplica (entrada de 61 dimensiones de observacion, salida de 14 acciones a 50 Hz) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (salida motora, no textual) |
| Licencia | No disponible (el autor solo pide referenciar el original y anadir "-remix" en versiones derivadas) |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

Se trata de una politica de control entrenada por aprendizaje por refuerzo y desplegada como modelo ONNX. El espacio de entrada es una observacion de 61 dimensiones y el de salida 14 acciones, ejecutadas a 50 Hz y en modo perpetuo hasta que se emite una orden de parada o cambio. El normalizador de observaciones esta incluido dentro de `policy.onnx`, por lo que la politica recibe observaciones en bruto sin preprocesado externo.

El autor indica que las politicas se autentrenaron y que las carreras utilizadas para generar el comportamiento se registraron a partir de esas politicas propias, dentro del repositorio `pollen-robotics/microduck_rl`. No se han publicado detalles sobre el algoritmo concreto, el presupuesto de entrenamiento, la funcion de recompensa, el curriculum ni el numero de pasos de entorno.

## Capacidades

- Generacion de marcha perpetua ("gait" tipo shuffle) para el slot `walk` del robot microduck.
- Ejecucion de locmocion en tiempo real a 50 Hz con 14 salidas de accion continuas.
- Carga directa en robot mediante `robotctl policy load walk dafrost22/microduck-rosscomp-shuffle-v2`.
- Integracion del normalizador de observaciones en el propio modelo ONNX, sin pipeline de preprocesado adicional.
- Pensada especificamente para carreras cortas (esprint de 2 metros) y comparacion entre politicas de marcha.
- Soporte de remezclas: el autor permite versiones derivadas citando el original y anadiendo "-remix" al nombre.
- No dispone de capacidades linguisticas, de vision ni de tool calling: su dominio es exclusivamente motor.

## Casos de uso

- Despliegue inmediato en robot microduck: cargar la politica en el slot `walk` y ejecutarla como marcha perpetua de base, sin reentrenar, gracias a que el normalizador va embebido en el ONNX.
- Evaluacion comparativa de politicas de marcha: medir tiempo y estabilidad en esprint de 2 metros contra otras variantes del slot `walk` (eligiendo la politica que gane o pierda menos carreras).
- Benchmarking de simulacion para refuerzo: usar la politica como linea base de referencia en el entorno `microduck_rl` antes de entrenar variantes propias.
- Base para remixes: partir de esta version para modificar recompensas o curriculum y publicar una variante con sufijo "-remix", manteniendo la trazabilidad hacia el original.
- Integracion en demos y exposiciones: marcha autonomica continua que se ejecuta hasta recibir una orden de parada, adecuada para demostraciones con tiempo de ejecucion largo.
- Investigacion en locomotion emergente: analizar las trayectorias de la politica de 61 observaciones a 14 acciones para extraer patrones de coordinacion de articulaciones y reutilizarlos en otros controladores.
- Pipelines de robotica en produccion experimental: validar el flujo `manifest.json` (esquema 2) y la carga via `robotctl` como plantilla para futuros despliegues de politicas ONNX en el robot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio ocupa 0.0 GB y la inferencia corresponde a un modelo ONNX pequeno (entrada de 61 valores, salida de 14), por lo que se espera que quepa en el propio robot o en una GPU de gama baja/CPU, aunque el dato no esta publicado.
- GPU recomendadas: no disponibles especificamente para el modelo; el despliegue documentado es en el robot microduck mediante `robotctl`, no en servidores.
- Cabe en GPU de consumo: no disponible (no se indica requisito de GPU; el control es a 50 Hz y sugiere inferencia en tiempo real en hardware embebido).
- Opciones de despliegue: `robotctl policy load walk dafrost22/microduck-rosscomp-shuffle-v2` en el robot; en otros entornos, cualquier runtime compatible con ONNX (por ejemplo, ONNX Runtime) aunque no esta documentado.
- Latencia y throughput: no disponibles; la frecuencia de control fijada por el entorno es 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. El autor menciona variantes de macha ("rosscomp shuffle v2") y remixes, pero no se referencian politicas comparables concretas ni publicaciones con metricas.

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 1 like en el momento de la consulta: falta validacion externa del comportamiento en robot.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial mas alla de la peticion informal del autor de citar el original y anadir "-remix" en las versiones derivadas.
- No hay documentacion sobre sesgos ni sobre robustez ante perturbaciones (terreno irregular, cambios de friccion, empujones), por lo que su uso fuera del entorno de entrenamiento no esta garantizado.
- El comportamiento es perpetuo: sin una orden explicita de parada o cambio de politica, el modelo no cesa de emitir acciones.
- No se han publicado arquitectura del modelo ni presupuesto de entrenamiento, lo que dificulta reproducir el entrenamiento o auditar sus capacidades.
- Especifico para el robot microduck: su espacio de observacion (61-D) y accion (14) lo hace inaplicable a otros robots sin reentrenar.
- El repositorio de 0.0 GB no permite estimar directamente el numero de parametros ni el coste de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/dafrost22/microduck-rosscomp-shuffle-v2
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL referenciado: `pollen-robotics/microduck_rl`
- Documentacion del manifiesto de politicas (esquema 2): `docs/policy-manifest.md` en el repositorio del daemon

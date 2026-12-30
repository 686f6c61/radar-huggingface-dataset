# GinDuck/microduck-sock-heist-6m-daily-1-aq

## Resumen

microduck-sock-heist-6m-daily-1-aq es una politica de control para el robot microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo en el entorno de simulacion `Mjlab-SockHeist6m-MicroDuck` (tarea de locomocion tipo "sock heist" sobre 6 metros). El checkpoint publicado corresponde al paso 430 de una ejecucion "daily-1" lanzada el 15 de diciembre de 2026 con semilla 3 sobre `mjlab-microduck 0.1.0` (commit `1efd853be`).

La politica es perpetua: recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, ejecutandose de forma continua hasta que se le indique lo contrario. Se distribuye como `policy.onnx` con el normalizador de observaciones incluido en el propio grafo, de modo que el consumidor puede alimentar observaciones en crudo. El modelo no genera texto ni tiene parametros de lenguaje: es un controlador de robot compacto, por lo que su relevancia es la de un artefacto de investigacion reproducible en RL aplicado a robotica sim-a-real.

No hay informacion sobre el numero de parametros, licencia ni idiomas soportados en la model card ni en los metadatos de la pagina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo serializada en ONNX (arquitectura de red no disponible; entrenada con mjlab-microduck 0.1.0) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (politica reactiva con ventana de observacion de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (pesos en ONNX, cuantizacion no documentada) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2 del manifiesto de politicas de microduck) |

Frecuencia de control documentada: 50 Hz. Dimension de observacion: 61. Dimension de accion: 14.

## Arquitectura y entrenamiento

El artefacto es una politica de RL para el robot microduck, entrenada en el entorno `Mjlab-SockHeist6m-MicroDuck`, una tarea de locomocion de aproximadamente 6 metros ("sock-heist walker"). La model card no especifica la topologia de la red (capas, activaciones ni numero de unidades); solo confirma que la politica se serializa en ONNX y que el normalizador de observaciones esta integrado en `policy.onnx`, por lo que las observaciones deben suministrarse sin preprocesar.

Los detalles de entrenamiento documentados son: rama `daily-1`, commit `32c69bc64` del repositorio `microduck-challenges`, checkpoint 430, semilla 3, base `mjlab-microduck 0.1.0 @ 1efd853be`, inicio el 15 de diciembre de 2026 a las 07:43:15 UTC. La reproduccion usa 4096 entornos en paralelo y un maximo de 600 iteraciones del agente. El propio autor advierte que el entrenamiento con RL en GPU no es bit-reproducible entre maquinas: con el mismo codigo, `uv.lock`, comando y semilla se obtiene una politica comparable, no los mismos pesos. No se documentan datos de tokens, composicion de dataset, ni uso de RLHF o DPO, ya que no es un modelo de lenguaje.

## Capacidades

- Generacion de una marcha (gait) continua para el robot microduck, con ejecucion perpetua hasta que se descargue la politica.
- Control en tiempo real a 50 Hz con 61 entradas de observacion y 14 salidas de accion.
- Descubrimiento de politica ("policy slot") en el daemon del robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-aq`.
- Normalizacion de observaciones embebida en el modelo: acepta observaciones en crudo.
- Distribucion portable en ONNX, ejecutable en el daemon del robot y reproducible en simulacion.
- No tiene capacidades de texto, codigo, matematicas, vision, audio ni tool calling.

## Casos de uso

- Marcha en el robot microduck real: cargar la politica en un slot con `robotctl policy load` para que el robot ejecute el patron de locomocion aprendido. Es adecuado porque el manifiesto y el ONNX estan preparados para el daemon oficial.
- Participacion en las carreras y copas de Arena del programa microduck: el checkpoint pertenece a la rama `daily-1` del entrenamiento de la tarea sock-heist, pensada para competir en ese circuito.
- Reproduccion de experimentos de RL: clonar `microduck-challenges`, hacer checkout del commit `32c69bc64`, ejecutar `uv sync` y lanzar el entrenamiento con `--agent.seed 3` para validar que la configuracion produce una politica comparable.
- Fine-tuning o continuacion del entrenamiento: partir de esta configuracion (4096 entornos, 600 iteraciones, semilla 3) y variar semilla o presupuesto para comparar estabilidad del entrenamiento.
- Evaluacion sim-to-real en laboratorio: usar la politica en el simulador mjlab contra el entorno `Mjlab-SockHeist6m-MicroDuck` antes de desplegar en hardware, midiendo la distancia recorrida (el autor reporta aproximadamente 10 s sobre 6 m).
- Integracion en pipelines de investigacion: al ser un ONNX autocontenido con normalizador incluido, se puede cargar con runtime ONNX en scripts de analisis de trayectorias o de comparacion entre politicas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra de rendimiento documentada por el autor es la descripcion cualitativa del entrenamiento, "about 10 s over 6 m" para la tarea sock-heist, sin mas metricas (recompensa, exito, velocidad media, tasa de caida) ni comparaciones.

## Requisitos de hardware

- Inferencia: el modelo es un ONNX compacto (repo de 0.0 GB segun la pagina); no hay cifras de VRAM publicadas, pero se espera ejecucion en CPU del robot o de un PC modesto.
- GPU recomendadas para inferencia: no disponible; el despliegue real se realiza sobre el daemon del robot microduck con `robotctl`.
- Cabida en GPU de consumo: no disponible en la documentacion; por el formato ONNX y la ausencia de parametros de lenguaje, es previsible que no requiera GPU dedicada, aunque no se documenta.
- Despliegue: daemon `robotctl` del proyecto microduck (slot de politica), conocimiento estandar de runtime ONNX, y simulacion mediante `mjlab-microduck 0.1.0`.
- Entrenamiento: se ejecuto con 4096 entornos en paralelo (`--env.scene.num-envs 4096`), lo que implica GPU de clase servidor; no se especifica modelo ni memoria.
- Latencia y throughput: control a 50 Hz (20 ms por paso) documentado en la model card; no se publican tiempos de inferencia del ONNX ni throughput del entrenamiento.

## Comparativa con modelos similares

| Modelo | Tipo | Dimension de observacion / accion | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-sock-heist-6m-daily-1-aq | Politica de RL para microduck, ONNX | 61 / 14 | 50 Hz | no disponible | repo de Hugging Face de GinDuck |
| Otras politicas de la rama `daily-1` y del programa microduck-challenges | Politicas de RL para microduck, mismo formato | 61 / 14 | 50 Hz | no disponible | repositorio `microduck-challenges` (checkpoints) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos objetivos de comparacion de rendimiento entre estas politicas en la informacion proporcionada.

## Limitaciones y advertencias

- No se especifica licencia ni terminos de uso comercial: conviene contactar con el autor antes de reutilizar el modelo en produccion.
- El entrenamiento no es bit-reproducible: la misma semilla y configuracion no garantizan pesos identicos, solo una politica comparable.
- La arquitectura de la red no esta documentada, lo que limita el analisis y la modificacion del modelo.
- La unica metrica publicada es una descripcion aproximada ("about 10 s over 6 m"); no hay medidas formales de exito, tasa de caida ni robustez.
- Al ser una politica de RL sim-to-real, puede degradarse con condiciones fisicas no representadas en el simulador (suelo, desgaste, carga).
- No es un modelo de lenguaje: no esperar capacidades de texto, codigo ni razonamiento multimodal.
- El despliegue requiere el daemon microduck y respetar el manifiesto de politica de esquema 2; no se describe compatibilidad con otros robots.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-aq
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges (rama `daily-1`, commit `32c69bc64`)
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del daemon microduck
- Aplicacion QuackPack para seguir las carreras Arena: https://www.imundo.ch/quackpack/

# GinDuck/microduck-sock-heist-6m-daily-1-ap

## Resumen

`microduck-sock-heist-6m-daily-1-ap` es una policy de control para el robot microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo con el simulador mjlab. Forma parte de la serie "GinDuck daily-1" y corresponde al checkpoint 420 de una tanda de entrenamiento iniciada el 15 de diciembre de 2026 con semilla 3. El objetivo de la tarea (`Mjlab-SockHeist6m-MicroDuck`) es que el robot camine 6 metros en aproximadamente 10 segundos.

La policy es perpetua: se ejecuta en bucle hasta que se le indica lo contrario, y se carga como un slot de policy en el daemon del robot mediante `robotctl`. El modelo se distribuye en formato ONNX con el normalizador de observaciones integrado en `policy.onnx`, por lo que se le pueden pasar observaciones en bruto. La observacion tiene 61 dimensiones, la accion 14 dimensiones y el control se ejecuta a 50 Hz.

Su relevancia es acotada: es un artefacto de experimentacion diaria en robotica de bajo coste, con 0 descargas y 0 likes en el momento de la consulta, y el propio repositorio ocupa 0,0 GB en Hugging Face, por lo que los pesos no estan disponibles en el hub en este momento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Policy de control entrenada con RL sobre el simulador mjlab (detalle de red no disponible) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (policy de control; ventana de observacion de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | No disponible (distribucion en ONNX) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` conforme al esquema 2 del manifiesto de microduck |

## Arquitectura y entrenamiento

La model card no describe la topologia interna de la red: solo indica que se trata de una policy perpetua que mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz. El entrenamiento se realizo con aprendizaje por refuerzo en mjlab (`mjlab-microduck 0.1.0 @ 1efd853be`), usando el entorno `Mjlab-SockHeist6m-MicroDuck` de `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`.

La configuracion registrada es: 4096 entornos en paralelo, un maximo de 600 iteraciones del agente, semilla 3 y registro en TensorBoard con nombre de ejecucion `daily-1`. El autor advierte de que el entrenamiento con RL sobre GPU no es reproducible bit a bit entre maquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una policy comparable, no los mismos pesos. No se informa sobre volumen de datos de entrenamiento, composicion del dataset, ni sobre tecnicas de ajuste como RLHF o DPO (no aplicables a una policy de robotica).

## Capacidades

- Locomocion cuadrupeda: genera una marcha que recorre 6 metros en aproximadamente 10 segundos en la tarea `SockHeist6m`.
- Ejecucion continua: policy "perpetua", pensada para correr indefinidamente hasta que se descarga del slot.
- Control en tiempo real a 50 Hz con observaciones brutas de 61 dimensiones y 14 salidas de accion.
- Normalizacion de observaciones integrada en el grafo ONNX, sin preprocesado externo.
- Carga en robot mediante el daemon `robotctl` (slot de policy) y manifiesto versionado en esquema 2.
- No dispone de generacion de texto, razonamiento simbolico, codigo, matematicas, vision, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Demostracion de locomotion learning en robotica educativa: se carga la policy en un microduck fisico y se ejecuta la marcha para ilustrar el resultado de un entrenamiento RL extremo a extremo en simulacion.
- Comparativa de checkpoints en una misma tanda: al ser el checkpoint 420 de `daily-1` con semilla 3, sirve como punto de control para medir la evolucion de la distancia recorrida y la estabilidad de la marcha frente a checkpoints anteriores o posteriores.
- Reproduccion experimental en investigacion: el comando `train` documentado permite reentrenar desde el commit `32c69bc64` y obtener una policy estadisticamente comparable para estudios de robustez entre semillas.
- Benchmark interno de simuladores: la tarea `SockHeist6m` con 4096 entornos paralelos puede usarse para comparar el rendimiento del simulador mjlab frente a otros entornos de entrenamiento de cuadrupedos.
- Integracion en carreras y competiciones de la Arena: la model card menciona carreras y copas seguidas mediante la aplicacion QuackPack, por lo que la policy encaja como participante automatizado en ese formato de competicion.
- Pruebas de despliegue embebido de ONNX: el paquete `policy.onnx` + `manifest.json` sirve para validar el pipeline de carga de slots del daemon `robotctl` en un robot real con control a 50 Hz.
- Base para aprendizaje por imitacion: usarse como policy maestra para generar trayectorias de referencia que luego alimenten un entrenamiento por imitacion o destilacion en un modelo mas pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento declarado es cualitativo y de tarea: aproximadamente 10 segundos para recorrer 6 metros en `SockHeist6m`. La model card no incluye tabla de recompensas, tasa de exito ni comparacion con checkpoints previos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; la model card no indica el numero de parametros y el repositorio de Hugging Face ocupa 0,0 GB.
- GPU recomendadas: no disponible. El entrenamiento registrado se hizo con 4096 entornos en paralelo, lo que exige una GPU de clase servidor (A100/H100 o similar), pero no se especifica el hardware exacto.
- Encaje en GPU de consumo: no se puede confirmar sin datos de tamano del modelo.
- Opciones de despliegue: el fabricante documenta despliegue en robot real mediante el daemon `robotctl` (`sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-ap`). El runtime es `onnx`; el soporte de vLLM, llama.cpp, Ollama o TGI no aplica a una policy de control como esta.
- Latencia y throughput: no disponibles; el unico dato temporal es el ciclo de control a 50 Hz (20 ms por paso).

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras policies o checkpoints de microduck con los que comparar parametros, contexto, rendimiento, licencia ni disponibilidad. El unico punto de comparacion referenciado es la propia serie `GinDuck daily-1` (misma rama y mismo entorno de entrenamiento), de la que no se aportan metricas.

## Limitaciones y advertencias

- Los pesos no parecen estar publicados en el hub en el momento de la consulta: el tamano del repositorio es de 0,0 GB y no se detalla la lista de ficheros.
- No hay informacion sobre la licencia, por lo que no puede asumirse permiso para uso comercial ni redistribucion.
- La policy esta especializada en una unica tarea (`SockHeist6m`) y en un unico robot (microduck); no es transferible a otros morfologias sin reentrenamiento.
- Al ser un modelo de RL entrenado en simulacion, su transferencia al robot fisico puede degradarse respecto al entorno simulado, y la model card no informa de metricas sim-a-real.
- El conocimiento del checkpoint esta fechado el 2026-12-15 y corresponde al checkpoint 420; no hay garantia de que sea el mejor de la tanda.
- El entrenamiento no es reproducible bit a bit, por lo que los pesos exactos no se pueden regenerar de forma determinista.
- Riesgo de alucinacion y sesgos linguisticos: no aplica, ya que no es un modelo de lenguaje ni genera texto.
- No se informa de limites de seguridad fisica, paradas de emergencia ni comportamiento ante perturbaciones; cualquier uso en robot real requiere limites de par y supervision externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-ap
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicacion QuackPack (competiciones): https://www.imundo.ch/quackpack/

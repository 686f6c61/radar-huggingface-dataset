# GinDuck/microduck-gin-sock-r28

## Resumen

`GinDuck/microduck-gin-sock-r28` (tambien denominado "QuackPack Sock r28") es una politica de control por refuerzo, orientada a robotica, para el robot bipedo de bajo coste microduck desarrollado por Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, de modo que funciona como una marcha continua ("perpetua") que se ejecuta hasta que se recibe una orden de parada.

Resulta relevante porque el entrenamiento se ha hecho en simulacion dentro del repositorio `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`) y se distribuye ya exportado a ONNX junto con un `manifest.json` conforme al esquema 2 del manifiesto de politicas del demonio de microduck. Segun la model card, la semilla 3 mejora respecto a la referencia `DenRakEiw sockrates-v19` (4.275 s), mientras que las semillas 1, 2, 4 y 5 reproducen `jrubiosainz relay103` sin cambios.

No se dispone de informacion publica sobre parametros, arquitectura interna de la red ni licencia; el repositorio aparece con un tamano de 0.0 GB y sin descargas registradas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (politica de reinforcement learning exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (politica de control por observaciones de 61 dimensiones a 50 Hz) |
| Tipos de cuantizacion | no disponible (exportacion ONNX; el normalizador de observaciones esta integrado en `policy.onnx`) |
| Idiomas soportados | no aplica / no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) junto con `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la topologia de red ni el numero de parametros. Se sabe que es una politica de reinforcement learning con 61 entradas de observacion y 14 salidas de accion, ejecutandose a 50 Hz, y que el normalizador de observaciones esta embebido en el propio archivo `policy.onnx`, por lo que debe alimentarse con observaciones crudas.

El entrenamiento se realizo en el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, a partir de un checkout con cambios sin confirmar. Segun la model card, el modelo parte de `DenRakEiw sockrates-v19` y mejora la semilla 3 hasta 4.275 s, mientras que las semillas 1, 2, 4 y 5 reproducen tal cual `jrubiosainz relay103`. No se documentan presupuesto de entrenamiento, recompensa, algoritmo de RL ni datos de entrenamiento adicionales. El modelo es de simulacion exclusivamente.

## Capacidades

- Generacion de una marcha perpetua para el robot microduck: la politica se ejecuta de forma continua hasta recibir una orden contraria.
- Control a 50 Hz con 14 acciones a partir de 61 dimensiones de observacion.
- Carga directa en una ranura de politica del robot mediante el comando `sudo robotctl policy load <slot> GinDuck/microduck-gin-sock-r28`.
- Compatibilidad con `manifest.json` segun el esquema 2 del repositorio del demonio de microduck.
- Inferencia mediante ONNX con normalizacion de observaciones integrada (no requiere preprocesado externo).
- No se han documentado capacidades de lenguaje, vision, tool calling, agentes ni multilingues.

## Casos de uso

- Despliegue en el robot microduck fisico: se carga la politica en una ranura con `robotctl policy load` y se alimenta `policy.onnx` con las observaciones crudas a 50 Hz para obtener una marcha persistente. Es adecuado por su formato ONNX y su encaje directo en el esquema de manifiesto 2.
- Investigacion en locomotion con RL: sirve como linea base o punto de partida frente a `DenRakEiw sockrates-v19` y `jrubiosainz relay103`, dado que la model card documenta las semillas y el tiempo obtenido (4.275 s).
- Evaluacion comparativa de politicas en simulacion: al cargarse en el mismo bucle de control (61 observaciones, 14 acciones, 50 Hz), permite comparar gaitas y semillas en condiciones homogeneas.
- Integracion en pruebas automatizadas del demonio `robotctl`: su `manifest.json` conforme al esquema 2 permite validar el flujo de carga de politicas en CI sin necesitar hardware real.
- Seguimiento de competiciones y carreras: el autor referencia el seguimiento de carreras y copas de la Arena en iPhone mediante QuackPack (https://www.imundo.ch/quackpack/), escenario donde una marcha perpetua y estable tiene sentido.
- Prototipado rapido con inferencia ONNX en entornos sin dependencias de entrenamiento: el normalizador integrado simplifica el pipeline de ejecucion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica documentada es el tiempo de 4.275 s de la semilla 3, descrito en la model card como "faster" respecto a una busqueda propia a partir de `DenRakEiw sockrates-v19`; no se especifica la metrica exacta ni el protocolo.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamano del repositorio es de 0.0 GB y no se publican parametros, por lo que no puede calcularse el consumo de memoria.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: inferencia ONNX mediante `policy.onnx` (runtime ONNX) y carga en robot a traves de `robotctl policy load <slot> GinDuck/microduck-gin-sock-r28`; se requiere `manifest.json` (esquema 2). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: la frecuencia de control es de 50 Hz (20 ms por paso); no se publican latencias ni throughput medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Contexto o frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-gin-sock-r28 | Politica RL ONNX (simulacion) | 61 / 14 | 50 Hz | no disponible | Hugging Face (0 descargas, 0 likes) |
| DenRakEiw sockrates-v19 | Politica RL (referencia citada) | no disponible | no disponible | no disponible | citada en la model card |
| jrubiosainz relay103 | Politica RL (referencia citada) | no disponible | no disponible | no disponible | citada en la model card |

No se dispone de datos comparativos de parametros, rendimiento ni licencia para los modelos de referencia.

## Limitaciones y advertencias

- Entrenada exclusivamente en simulacion ("Simulation only"); no hay evidencia documentada de transferencia al robot fisico.
- La licencia no esta disponible, por lo que no puede confirmarse el uso comercial.
- No se documentan sesgos, riesgos de alucinacion ni limitaciones de contexto o idioma porque no es un modelo de lenguaje.
- El entrenamiento se exporto desde un checkout con cambios sin confirmar en la rama `talent-3` (commit `debcfcae0`), lo que reduce la reproducibilidad exacta.
- Solo la semilla 3 reporta mejora (4.275 s); las semillas 1, 2, 4 y 5 reproducen `jrubiosainz relay103` sin cambios, de modo que el alcance de la mejora es limitado.
- Es una gaita perpetua: no incluye comportamiento de parada propio mas alla de la orden externa.
- El repositorio no registra descargas ni likes, y los datos de arquitectura y parametros no estan publicados.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-sock-r28
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentacion del manifiesto: `docs/policy-manifest.md` en el repositorio del demonio
- QuackPack (seguimiento de carreras y copas): https://www.imundo.ch/quackpack/

# GinDuck/microduck-gin-hill-r12271400

## Resumen

QuackPack Hill r27d es una política de control para el robot bípedo microduck de Pollen Robotics, publicada por el usuario GinDuck bajo el formato de librería `microduck` y exportada a ONNX. Recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el objetivo de ejecutar una marcha perpetua ("hasta que se le indique lo contrario") que se carga directamente en una ranura de política del robot.

Se trata de un modelo de refuerzo (reinforcement learning) para robótica, no de un modelo de lenguaje: el repositorio pesa 0.0 GB, no tiene descargas ni likes y fue creado el 27 de diciembre de 2026. Según la model card, es una política de simulación que recombina ejecuciones públicas de `jrubiosainz` semilla a semilla, entrenada sobre el repositorio `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`).

Su relevancia es acotada: sirve como ejemplo de política de locomoción de bajo coste computacional, exportable a ONNX y desplegable en el robot real mediante el demonio `robotctl`, pero no dispone de documentación sobre arquitectura de red, datos de entrenamiento ni métricas de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de reinforcement learning exportada a ONNX; arquitectura de red no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (politica de control a 50 Hz; observacion de 61 dimensiones) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en `policy.onnx`; no se detallan opciones de cuantizacion) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con el esquema 2 del manifiesto de politicas de microduck |

## Arquitectura y entrenamiento

No se detalla la arquitectura de la red neuronal en la informacion disponible. La model card indica que la politica opera con 61 dimensiones de observacion y 14 de accion a 50 Hz, y que el normalizador de observaciones esta integrado en `policy.onnx`, por lo que se deben alimentar observaciones en bruto. El manifiesto `manifest.json` sigue el esquema 2 descrito en `docs/policy-manifest.md` dentro del repositorio del demonio.

El entrenamiento se realizo con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, a partir de un checkout con cambios sin confirmar. La model card describe el resultado como una "recombinacion" de ejecuciones publicas de `jrubiosainz` semilla a semilla, y etiqueta explicitamente el modelo como "simulation only". No se informa del numero de pasos de entorno, la funcion de recompensa, el algoritmo de RL ni si se aplico alguna fase de ajuste en hardware real.

## Capacidades

- Generacion de una marcha perpetua para el robot microduck: la politica se ejecuta de forma continua hasta que se interrumpe o se sustituye.
- Control de locomocion a 50 Hz con observaciones de 61 dimensiones y 14 acciones.
- Normalizacion de observaciones incluida en el modelo ONNX, lo que simplifica la integracion al alimentar observaciones sin procesar.
- Carga en caliente en el robot mediante el comando `sudo robotctl policy load <slot> GinDuck/microduck-gin-hill-r12271400`.
- Ejecucion en inferencia ONNX, sin requisito de framework de entrenamiento en el dispositivo.
- No soporta tool calling, agentes, razonamiento multi-paso, vision ni audio.
- Soporte multilingue no disponible (no es un modelo de lenguaje).

## Casos de uso

- Validacion de locomocion en simulacion: cargar la politica en el bucle de simulacion del robot microduck y comparar la estabilidad de la marcha frente a otras politicas del mismo repositorio, gracias a que la observacion y la accion tienen dimensiones fijas conocidas.
- Despliegue rapido en el robot fisico: usar `robotctl policy load` para asignar la politica a una ranura y evaluar en banco si la marcha simulada transfiere al hardware, sabiendo que la card advierte que es solo de simulacion.
- Banco de pruebas de controladores: integrar `policy.onnx` en un pipeline de evaluacion automatizada que mida deriva, velocidad y consumo a 50 Hz con observaciones sinteticas.
- Investigacion sobre recombinacion de politicas: servir de base para reproducir el metodo de combinacion semilla a semilla descrito en la card, usando el identificador de ejecucion `r12271400` como referencia.
- Participacion en comparativas tipo Arena: la card menciona carreras y copas seguidas desde la aplicacion QuackPack, por lo que la politica puede someterse a pruebas comparativas entre politicas de la misma familia.
- Educacion y demostracion de RL aplicado a robotica: un modelo pequeno en ONNX, con manifiesto estandarizado y libreria propia, resulta adecuado para mostrar el ciclo completo de observacion, accion y carga en un robot de bajo coste.
- Integracion en el demonio del robot para pruebas de regresion: almacenar la politica en una ranura concreta y automatizar pruebas de arranque y parada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repositorio es de 0.0 GB y una politica de 61 observaciones y 14 acciones suele requerir muy poca memoria, pero no hay cifras publicadas.
- GPU recomendadas: no disponibles. La carga mediante `robotctl policy load` sugiere ejecucion en el propio dispositivo del robot.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: runtime ONNX en el demonio `robotctl` del robot microduck; no se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; la politica esta pensada para operar a 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observacion / accion | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QuackPack Hill r27d (GinDuck/microduck-gin-hill-r12271400) | Politica RL para microduck | 61 / 14 a 50 Hz | ONNX + manifest.json | no disponible | Repositorio HF sin descargas |
| Politicas publicas de `jrubiosainz` citadas en la card | Politicas RL para microduck (base de la recombinacion) | no disponible | no disponible | no disponible | no disponible |
| Otras politicas del reparto `microduck_rl` (pollen-robotics) | Politicas RL para microduck | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo para establecer diferencias cuantitativas entre estas politicas.

## Limitaciones y advertencias

- La model card indica de forma explicita "Simulation only": no hay evidencia publicada de que la marcha funcione en el robot fisico.
- Arquitectura de red, numero de parametros y datos de entrenamiento no documentados, lo que impide estimar coste, robustez o capacidad de generalizacion.
- Entrenada a partir de un checkout con cambios sin confirmar (commit `debcfcae0`, rama `talent-3`), lo que limita la reproducibilidad exacta del experimento.
- Licencia no disponible: no se puede asumir uso comercial ni redistribucion sin consultar al autor.
- Idiomas no disponibles: la ficha no aplica al modelo, pero el campo aparece vacio en el repositorio.
- Sin descargas ni validacion de la comunidad (0 descargas, 0 likes), por lo que no existe retroalimentacion publica sobre su fiabilidad.
- La carga en el robot requiere permisos de superusuario (`sudo robotctl policy load`), un riesgo operativo a tener en cuenta en produccion.
- Riesgo de alucinacion: no aplica a una politica de control; el riesgo equivalente es una accion incorrecta del actuador, agravado por la falta de metricas de seguridad.
- Dependencia del esquema 2 del manifiesto de politicas de microduck: cambios en el demonio pueden romper la compatibilidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/GinDuck/microduck-gin-hill-r12271400
- Proyecto microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento citado: `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`
- Documentacion del manifiesto de politicas: `docs/policy-manifest.md` en el repositorio del demonio
- Aplicacion QuackPack citada por el autor: https://www.imundo.ch/quackpack/
- Paper, blog, demo y repositorio adicionales: no disponibles

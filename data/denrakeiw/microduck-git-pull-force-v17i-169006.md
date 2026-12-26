# DenRakEiw/microduck-git-pull-force-v17i-169006

## Resumen

Microduck-git-pull-force-v17i-169006 es una politica de control para el robot cuadrupedo microduck de Pollen Robotics, publicada por el usuario DenRakEiw. Se trata de un modelo de aprendizaje por refuerzo entrenado mediante self-play para la tarea de "tug of war" (tirar de una cuerda), con una ventana de observacion de 61 dimensiones y 14 acciones de salida a 50 Hz. El modelo se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el robot consume observaciones en bruto.

El artefacto combina dos componentes en un mismo archivo: por un lado, una red "cup" entrenada por el autor mediante self-play a partir de sus propios checkpoints; por otro, cinco "rating bouts" que son cintas de acciones fijas (action tapes) reconstruidas a partir de mejoras iterativas sobre versiones previas de terceros (alinalabaz, jrubiosainz, GinDuck). El modelo es un finetune de `alinalabaz/microduck-tug-rating-v34` y esta pensado exclusivamente para simulacion: la propia model card advierte que no debe usarse en un robot real.

Su relevancia radica en que ilustra el ecosistema emergente de politicas RL especificas para hardware abierto de bajo coste, con un formato de distribucion estandarizado (manifiesto schema 2, carga directa via `robotctl policy load`) y una convencion de evaluacion reproducible basada en distancias en centimetros obtenidas en bouts de simulacion. El repositorio ocupa 0.0 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de politica para control (RL, self-play); detalles internos de capas no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica; observacion fija de 61 dimensiones, control a 50 Hz |
| Tipos de cuantizacion | no disponible (exportado en ONNX) |
| Idiomas soportados | no disponible (modelo de control robotico, sin capacidades linguisticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (schema 2 del manifiesto de politicas microduck) |

## Arquitectura y entrenamiento

La model card no detalla la topologia interna de la red (numero de capas, anchura, tipo de activaciones), por lo que no es posible especificar la arquitectura mas alla de que se trata de una politica de aprendizaje por refuerzo que mapea observaciones de 61 dimensiones a 14 acciones, ejecutada a 50 Hz y disenada para operar de forma perpetua (sin episodio terminal hasta que se le indique lo contrario). El componente "cup network" fue entrenado por el autor mediante self-play y promediado a partir de sus propios checkpoints, siguiendo el mismo esquema que en sus versiones v16 a v17h.

El entrenamiento se realizo en el repositorio `pollen-robotics/microduck_rl`, rama `denrakeiw-070`, commit `6c0b5d452`, exportado desde un checkout con cambios sin commitear. Los cinco rating bouts son cintas de acciones fijas que no provienen de redes neuronales de terceros, sino de busquedas locales sucesivas: el seed 1 replica sin cambios el bout de `alinalabaz/microduck-tug-rating-v34` (169.05813 cm), el seed 4 parte de `jrubiosainz/microduck-tug-r36-3bc3b22a` (169.46824 cm) y mejora hasta 169.46826 cm, el seed 5 parte de `alinalabaz/microduck-tug-rating-v31` (168.55773 cm), el seed 2 proviene de `git-pull-force-v17c-169006` (169.12675 cm) y el seed 3 coincide con el de `alinalabaz/microduck-tug-rating-v25` (168.82380 cm). El normalizador de observaciones esta horneado dentro del ONNX.

## Capacidades

- Control locomotor perpetuo del cuadrupedo microduck: genera una marcha continua a 50 Hz que se mantiene hasta recibir orden de parada.
- Tarea especifica de tirar de cuerda ("tug of war") en simulacion, con distancias evaluadas entre 168.55 cm y 169.47 cm segun el bout.
- Carga directa como slot de politica en el daemon del robot mediante `robotctl policy load <slot> DenRakEiw/microduck-git-pull-force-v17i-169006`.
- Consumo de observaciones en bruto: el normalizador integrado evita preprocesado adicional en el cliente.
- Reproduccion determinista de cinco bouts de evaluacion fijos (semillas 1 a 5) para comparacion con otras politicas de la familia microduck.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision ni audio.

## Casos de uso

- Evaluacion comparativa de politicas en simulacion: los cinco bouts fijos permiten reproducir y comparar distancias en centimetros frente a `alinalabaz/microduck-tug-rating-v34` y otros modelos de la familia, sin necesidad de reentrenar.
- Banco de pruebas de pipelines RL para microduck: sirve como checkpoint de referencia en experimentos de self-play dentro de `pollen-robotics/microduck_rl`, dado que documenta rama, commit y procedencia de cada cinta.
- Desarrollo de daemons y manifestos: el artefacto incluye `manifest.json` conforme al schema 2, lo que lo convierte en un caso de prueba valido para validar el parser de manifiestos y la carga de slots en `robotctl`.
- Investigacion sobre coevolucion colaborativa de politicas: la model card documenta una cadena de mejoras entre tres autores (alinalabaz, jrubiosainz, DenRakEiw), util para estudiar como se acumulan mejoras incrementales sobre cintas de acciones.
- Validacion de exportacion ONNX con normalizador embebido: permite comprobar que el pipeline de exportacion produce un grafo autocontenido que acepta observaciones raw sin capa de preprocesado externa.
- Docencia y divulgacion sobre RL para robotica de bajo coste: un ejemplo compacto de politica continua a 50 Hz con observacion de 61 dimensiones y 14 acciones, facil de inspeccionar en ONNX.
- Simulacion de escenarios de traccion en entornos fisicos virtuales: el comportamiento de tirar de cuerda puede reutilizarse como politica base en simuladores antes de disenar controladores para hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada en la model card son las distancias de los cinco rating bouts:

| Seed | Distancia (cm) | Origen |
|---|---|---|
| 1 | 169.05813 | `alinalabaz/microduck-tug-rating-v34` (sin cambios) |
| 2 | 169.12675 | `git-pull-force-v17c-169006` |
| 3 | 168.82380 | `alinalabaz/microduck-tug-rating-v25` |
| 4 | 169.46826 | `jrubiosainz/microduck-tug-r36-3bc3b22a` (mejora local) |
| 5 | 168.55773 | `alinalabaz/microduck-tug-rating-v31` (mejora local muy leve) |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y no se publican cifras de memoria del grafo ONNX.
- GPU recomendadas: no disponible. Por el tipo de politica (observacion de 61 dimensiones, 14 acciones, 50 Hz), la inferencia es viable en CPU, pero la model card no lo confirma.
- Cabe en GPU consumer: previsiblemente si, dado el reducido tamano del artefacto, aunque no hay especificacion explicita.
- Opciones de despliegue: ONNX Runtime a traves del daemon microduck (`robotctl policy load`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles; el unico dato temporal es la frecuencia de control de 50 Hz.
- No esta autorizado su uso en un robot real: la model card indica explicitamente "Simulation only, not for a real robot".

## Comparativa con modelos similares

| Modelo | Base | Formato | Distancia de referencia | Licencia |
|---|---|---|---|---|
| DenRakEiw/microduck-git-pull-force-v17i-169006 | `alinalabaz/microduck-tug-rating-v34` | ONNX + manifest schema 2 | 168.55-169.47 cm en 5 bouts | no disponible |
| alinalabaz/microduck-tug-rating-v34 | no disponible | no disponible | 169.05813 cm (seed 1, sin cambios) | no disponible |
| jrubiosainz/microduck-tug-r36-3bc3b22a | no disponible | no disponible | 169.46824 cm (origen del seed 4) | no disponible |
| alinalabaz/microduck-tug-rating-v31 | no disponible | no disponible | 168.55773 cm (origen del seed 5) | no disponible |

## Limitaciones y advertencias

- Restriccion de uso critica: la model card indica "Simulation only, not for a real robot". No debe desplegarse en hardware fisico.
- Licencia no disponible: sin licencia explicita no se puede asumir permiso para uso comercial, redistribucion ni modificacion. Cualquier uso en produccion requiere contactar con el autor.
- Procedencia mixta: cinco rating bouts derivan de cintas de terceros (alinalabaz, jrubiosainz, GinDuck); el autor solicita que cualquier afectado abra una discusion si tiene objeciones. Riesgo de reclamaciones por derechos de autor no resuelto formalmente.
- Entrenamiento reproducible solo parcialmente: el export se realizo desde un checkout con cambios sin commitear, por lo que el commit `6c0b5d452` no refleja exactamente el estado del codigo usado.
- Cero traccion en la plataforma: 0 descargas y 0 likes; no hay evidencia de validacion por parte de la comunidad.
- Especificaciones incompletas: no hay datos de arquitectura interna, numero de parametros, licencia ni idiomas.
- Ambito funcional muy reducido: solo resuelve control locomotor de tug of war en simulacion; no sirve para otras tareas de robotica ni para tareas de NLP.
- Riesgo de sobreajuste a los bouts de evaluacion: las distancias reportadas corresponden a cintas fijas mejoradas por busqueda local, no a una evaluacion generalizada en entornos nuevos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-git-pull-force-v17i-169006
- Modelo base: https://huggingface.co/alinalabaz/microduck-tug-rating-v34
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Referencia a los bouts de jrubiosainz: https://huggingface.co/jrubiosainz/microduck-tug-r36-3bc3b22a
- Referencia a los bouts de alinalabaz: https://huggingface.co/alinalabaz/microduck-tug-rating-v31
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `denrakeiw-070`, commit `6c0b5d452`; no se proporciona URL directa en la informacion disponible)

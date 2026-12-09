# GinDuck/microduck-sock-heist-6m-run-1031-1310-d

## Resumen

microduck-sock-heist-6m-run-1031-1310-d es una politica de control entrenada por refuerzo (reinforcement learning) para el robot cuadrupedo microduck de Pollen Robotics. No es un modelo de lenguaje ni un modelo generativo de proposito general, sino una politica de locomocion y manipulacion que se ejecuta en bucle cerrado sobre el robot fisico a 50 Hz. El autor, GinDuck, la describe como su primer checkpoint exitoso en la tarea "sock heist", en la que el robot debe acercarse lentamente a un calcetin y agarrarlo sin ser detectado.

El modelo se distribuye como un archivo ONNX autocontenido (`policy.onnx`) con el normalizador de observaciones integrado, acompanado de un `manifest.json` conforme al esquema 2 del manifiesto de politicas de microduck. La interfaz es de 61 dimensiones de observacion y 14 acciones, y la politica es perpetua: se ejecuta de forma continua hasta que el daemon la descarga del slot de politica correspondiente.

Su relevancia es acotada pero concreta: sirve como ejemplo reproducible de un pipeline completo de entrenamiento con RL (mjlab, 4096 entornos paralelos, 1000 iteraciones, semilla fija) sobre un robot de bajo coste, y como artefacto listo para desplegar mediante `robotctl`. No hay informacion sobre licencia, idiomas ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de control entrenada por refuerzo (RL); arquitectura de red no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (politica reactiva de bucle cerrado, sin contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX, presumiblemente FP32) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de politica | perpetua (bucle continuo hasta descarga) |
| Tamano del repo | 0.0 GB |

## Arquitectura y entrenamiento

La model card no detalla la topologia de la red neuronal de la politica. Lo que si se documenta es el procedimiento de entrenamiento: se uso el framework mjlab (version `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el repositorio `pollen-robotics/microduck-challenges`, rama `main`, commit `a9cdfdd03`. El entrenamiento se ejecuto con 4096 entornos paralelos, 1000 iteraciones maximas y semilla 1, con logging a TensorBoard bajo el nombre de run `run-1031-1310`. El checkpoint publicado corresponde a la iteracion 700.

La tarea se identifica como `Mjlab-SockHeist6m-MicroDuck` y el autor indica que entreno con "la receta plain de Pollen". El modelo no es reproducible bit a bit: el propio autor advierte que repetir el entrenamiento con el mismo codigo, `uv.lock`, comando y semilla produce una politica comparable, no los mismos pesos, porque el RL en GPU no es determinista entre maquinas. El normalizador de observaciones va embebido en el ONNX, de modo que el consumidor debe alimentar observaciones en crudo.

## Capacidades

- Locomocion y control de cuerpo completo del cuadrupedo microduck a 50 Hz.
- Ejecucion de la tarea "sock heist": aproximacion al objetivo y agarre del calcetin.
- Politica perpetua: mantiene el comportamiento de forma continua hasta que se descarga del slot.
- Entrada de 61 dimensiones de observacion y salida de 14 dimensiones de accion.
- Normalizacion de observaciones integrada en el grafo ONNX.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni capacidades de agente.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Demostracion de referencia en robotica de bajo coste: sirve para validar la cadena completa de despliegue (`robotctl policy load <slot> ...`) en un microduck fisico antes de entrenar politicas propias.
- Prueba de regresion del daemon de politicas: al ser una politica perpetua con manifest de esquema 2, permite verificar la carga, el cambio de slot y la descarga en el daemon.
- Punto de partida para fine-tuning o comparacion: el comando de reproduccion documentado permite reentrenar con otra semilla y comparar curvas en TensorBoard frente al checkpoint 700.
- Evaluacion de robustez de agarre: el autor reporta exito en las cinco pruebas realizadas sin ser detectado, lo que permite usarla como linea base de fiabilidad en la tarea de agarre.
- Docencia y divulgacion: ejemplo reproducible de RL con entornos masivamente paralelos (4096) y semilla fija para explicar el flujo mjlab.
- Integracion en pruebas de CI del repositorio `microduck-challenges`: usar el checkpoint como artefacto fijo para validar que los cambios en el codigo de evaluacion no rompen la inferencia ONNX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar en la informacion disponible. El unico dato de rendimiento reportado por el autor es cualitativo: la politica completo con exito el agarre del calcetin en las cinco pruebas realizadas, con una velocidad de aproximacion descrita como lenta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de un ONNX de una politica de control de dimensiones 61 a 14, la huella deberia ser muy reducida, pero no se publica el numero de parametros ni el tamano del archivo.
- GPU recomendadas: no disponible. La inferencia de una politica de este tipo suele ejecutarse en CPU o en GPUs integradas del propio robot.
- Compatibilidad con GPU de consumo: no disponible; no se especifica.
- Opciones de despliegue: ONNX Runtime a traves del daemon microduck y el comando `robotctl policy load <slot> <repo>`.
- Latencia y throughput: no disponibles; el unico requisito documentado es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otras politicas de microduck con las que comparar parametros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No se especifica licencia, por lo que el uso comercial queda sin autorizacion explicita y debe consultarse con el autor.
- El propio autor describe el comportamiento como lento; no es adecuada para tareas que requieran rapidez.
- La validacion se limita a cinco pruebas del autor; no hay evaluacion estadistica publicada ni conjunto de test independiente.
- El entrenamiento no es reproducible bit a bit: los pesos no pueden regenerarse de forma identica.
- Al ser una politica reactiva de bucle cerrado, no mantiene contexto ni memoria de largo plazo mas alla del estado del robot.
- No hay informacion sobre sesgos, alucinacion ni comportamiento fuera de distribucion; en robotica esto se traduce en riesgo de fallo ante condiciones no vistas durante el entrenamiento.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin senales de validacion por parte de la comunidad.
- Depende de la version del daemon y del esquema 2 del manifiesto; cambios de esquema pueden romper la carga.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-run-1031-1310-d
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Enlace externo mencionado por el autor (QuackPack): https://www.imundo.ch/quackpack/

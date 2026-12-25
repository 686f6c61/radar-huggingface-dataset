# dashi/microduck-training

## Resumen

`dashi/microduck-training` es un repositorio de checkpoints de entrenamiento de politicas de aprendizaje por refuerzo para el robot MicroDuck de Pollen Robotics, generados con el framework `microduck_rl` sobre `mjlab` (MuJoCo) y `rsl-rl`. No se trata de un modelo de lenguaje: es un artefacto de entrenamiento que contiene pesos, normalizadores, estado del optimizador y contador de pasos de curriculum de una politica RL entrenada para la tarea `Mjlab-BackRoll-Flat-MicroDuck`.

Su proposito es permitir reanudar o inicializar en caliente (warm-start) el entrenamiento de politicas RL, no la inferencia directa. Las politicas desplegables se exportan a ONNX y residen en repositorios separados; este repositorio registra a que ONNX se exporto cada bundle.

El repositorio tiene un tamano de 0.0 GB, 0 descargas y 0 likes en el momento de la consulta, y fue creado el 2026-12-24. Es relevante unicamente para desarrolladores que entrenan politicas de control para el robot MicroDuck con el pipeline de Pollen Robotics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politica de aprendizaje por refuerzo (rsl_rl) para simulacion MuJoCo/mjlab |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | no disponible |
| Formato de pesos | `.pt` (checkpoint rsl_rl con pesos, normalizadores, optimizador y contador de curriculum) |

## Arquitectura y entrenamiento

El artefacto corresponde a checkpoints de entrenamiento de politicas de control por refuerzo generados con `rsl-rl` sobre el entorno de simulacion `mjlab` (basado en MuJoCo). Cada bundle contiene el estado completo de entrenamiento: pesos de la politica, normalizadores de observaciones, estado del optimizador y contador de pasos del curriculum, lo que permite reanudar el entrenamiento exactamente donde se dejo o usarlo como inicializacion en caliente.

La tarea registrada es `Mjlab-BackRoll-Flat-MicroDuck`, orientada al robot MicroDuck de Pollen Robotics. El bundle documentado es `microduck_backroll/local-0b4f9c9525_1999`, exportado a la politica ONNX `dashi/microduck-backroll/policy.onnx` y generado con el commit `5b46fc9f0` del repositorio de codigo. Los checkpoints se publican mediante el comando `uv run share-training`, documentado en `docs/training_checkpoints.md` del repositorio de codigo. No se dispone de informacion sobre numero de pasos de entrenamiento, hiperparametros, funcion de recompensa ni detalles de la arquitectura de red de la politica.

## Capacidades

- Entrenamiento y reanudacion de politicas de control por refuerzo para el robot MicroDuck.
- Warm-start de nuevos entrenamientos a partir de checkpoints existentes mediante `--init-checkpoint`.
- Exportacion de politicas a ONNX para despliegue (los ONNX viven en repositorios separados).
- Trazabilidad entre checkpoint y politica ONNX exportada mediante la tabla de bundles.
- Gestion de curriculum de entrenamiento (contador de pasos incluido en el bundle).
- No es un modelo de lenguaje: no genera texto, no soporta tool calling, no tiene capacidades multilingues ni de vision.

## Casos de uso

- Reanudar un entrenamiento interrumpido: cargar `hf://dashi/microduck-training/bundles/microduck_backroll/local-0b4f9c9525_1999` con `uv run train <task> --init-checkpoint` para continuar desde el paso 1999 sin perder el estado del optimizador ni el curriculum.
- Warm-start de una tarea relacionada: inicializar el entrenamiento de una nueva variante de la tarea BackRoll con los pesos de esta politica para acelerar la convergencia.
- Reproducibilidad de experimentos: el bundle incluye normalizadores y contador de curriculum, lo que permite reproducir exactamente el estado de entrenamiento en otra maquina.
- Auditoria de la cadena checkpoint-ONNX: la tabla de bundles vincula cada checkpoint con el ONNX exportado y el commit de codigo, util para trazabilidad en produccion robotica.
- Fine-tuning de la politica: partir de estos pesos para ajustar el comportamiento del MicroDuck en condiciones de simulacion ligeramente distintas (por ejemplo, friccion o masa modificadas).
- Base para comparativas de algoritmos RL: usar este checkpoint como referencia al evaluar variantes de `rsl-rl` o de recompensas en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio no contiene una politica desplegable, sino checkpoints de entrenamiento. La inferencia se realiza con el ONNX exportado en `dashi/microduck-backroll/policy.onnx`.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el entrenamiento se ejecuta con `uv run train` del repositorio `pollen-robotics/microduck_rl`; el despliegue usa el ONNX exportado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion disponible; se trata de un checkpoint RL especifico del robot MicroDuck y no de un modelo de lenguaje o vision con alternativas directas conocidas.

## Limitaciones y advertencias

- No es un modelo de inferencia: contiene checkpoints de entrenamiento (`.pt` con optimizador y curriculum), no pesos listos para desplegar. Para ejecutar la politica hay que usar el ONNX exportado.
- Licencia no disponible: no se indica licencia en el repositorio, lo que impide confirmar si el uso comercial esta permitido. Conviene consultar el repositorio de codigo `pollen-robotics/microduck_rl` antes de usarlo en produccion.
- Tamano del repositorio de 0.0 GB y 0 descargas: el artefacto puede estar incompleto o no haber sido validado por la comunidad.
- Especifico de una tarea y un robot: la politica esta entrenada para `Mjlab-BackRoll-Flat-MicroDuck`; no es transferible a otras tareas sin reentrenamiento.
- Dependencia de version de codigo: el bundle esta asociado al commit `5b46fc9f0`; cambios en el repositorio de codigo pueden romper la compatibilidad al cargarlo.
- Sin datos de rendimiento: no hay metricas publicadas de exito de la tarea ni de robustez en simulacion o en el robot real.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/dashi/microduck-training
- Repositorio de codigo: https://github.com/pollen-robotics/microduck_rl
- Politica ONNX exportada: `dashi/microduck-backroll/policy.onnx` (repositorio separado en Hugging Face)
- Bundle documentado: `bundles/microduck_backroll/local-0b4f9c9525_1999`

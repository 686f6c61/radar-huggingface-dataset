# DenRakEiw/microduck-songkran-duck-tug10

## Resumen

microduck-songkran-duck-tug10 es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo de código abierto microduck de Pollen Robotics. El modelo resuelve una tarea concreta de locomoción y forcejeo denominada Mjlab-TugOfWar-MicroDuck, en la que el robot debe mantener una posición y ejercer tracción contra un oponente dentro de un entorno simulado. Se distribuye como un fichero ONNX autocontenido que se carga directamente en una ranura de política del demonio `robotctl` del robot.

La política es perpetua: una vez cargada, se ejecuta de forma continua hasta que se le indique lo contrario, actuando como una marcha o comportamiento motor preentrenado. El modelo consume observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, con el normalizador de observaciones integrado en el propio fichero ONNX, de modo que la entrada son observaciones en bruto.

Por su naturaleza, no es un modelo de lenguaje ni un modelo generativo de propósito general: es un controlador reactivo específico de tarea, entrenado con el framework mjlab y exportado desde el repositorio microduck-challenges. Su relevancia es la de un ejemplo reproducible de entrenamiento de políticas robóticas con GPU y despliegue en hardware real mediante un pipeline estandarizado de manifiesto y carga de políticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal para control robótico (red feed-forward exportada a ONNX); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX, presumiblemente FP32) |
| Idiomas soportados | no aplica (modelo de control motor, sin entrada de texto) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La política se entrena con aprendizaje por refuerzo en el simulador mjlab, sobre la tarea Mjlab-TugOfWar-MicroDuck del repositorio microduck-challenges (rama `denrakeiw-070`, commit `6c0b5d452`). El entrenamiento parte de la base `mjlab-microduck 0.1.0 @ 1efd853be` y se reanuda desde el checkpoint `model_15300.pt` de una ejecución previa, guardando el resultado final en el checkpoint `17200`. Se usaron 2048 entornos en paralelo, un máximo de 2500 iteraciones y semilla 50, con registro en TensorBoard.

El proceso incorpora un currículo de pesos por etapas para la tasa de acción, el sesgo de pose de cabeza y el rango del centro de masas, además de un oponente de entrenamiento (sparring) cargado desde una política ONNX `titan-v1` con mezcla 0.7/0.3 respecto a una referencia y un retardo de inicio de 3 iteraciones. La función de recompensa combina términos de tracción (back-pull), seguimiento de velocidad lineal, seguimiento de pose de cabeza, mantenimiento de rumbo, margen de foso, veredicto de marcador y penalizaciones por explosión fuera del área. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetirlo con la misma semilla produce una política comparable, no idéntica.

## Capacidades

- Control motor continuo del robot microduck a 50 Hz con 14 acciones y observaciones de 61 dimensiones.
- Comportamiento de forcejeo (tug of war): mantener tracción y posición frente a un oponente en el entorno Mjlab.
- Política perpetua: se ejecuta indefinidamente hasta que se detiene o se sustituye por otra.
- Normalización de observaciones integrada en el ONNX, permitiendo alimentar observaciones en bruto.
- Carga y despliegue mediante el comando `robotctl policy load <slot>` sobre hardware real.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, visión ni audio.

## Casos de uso

- Investigación en aprendizaje por refuerzo robótico: sirve como política de referencia para comparar algoritmos, recompensas y currículos en la tarea TugOfWar con microduck.
- Despliegue en el robot físico: carga directa en una ranura de política con `robotctl` para ejecutar el comportamiento de forcejeo en el microduck real.
- Base para fine-tuning o reentrenamiento: el manifiesto y el comando de reproducción permiten reanudar desde checkpoints y ajustar pesos de recompensa para obtener variantes.
- Evaluación de pipelines de simulación a realidad: útil para medir la transferencia de políticas entrenadas en mjlab al hardware de Pollen Robotics.
- Docencia y demostraciones: ejemplo completo y reproducible de un flujo de entrenamiento con GPU, exportación ONNX y despliegue en un cuadrúpedo de bajo coste.
- Pruebas de integración del demonio robotctl: valida el esquema 2 del manifiesto de políticas y la carga de políticas perpetuas en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el fichero es un ONNX de política compacta y el repositorio ocupa 0.0 GB, por lo que cabe holgadamente en cualquier GPU consumer. Cifra exacta no disponible.
- GPU recomendadas: cualquier GPU moderna es suficiente para inferencia; para reentrenamiento se emplearon 2048 entornos en paralelo, lo que requiere GPU de datacenter (A100, H100 o similar).
- Cabe en GPU consumer: sí, tanto para inferencia como, presumiblemente, para entrenamiento a menor escala.
- Opciones de despliegue: ONNX Runtime a través del demonio `robotctl` del microduck; también es posible cargarlo en cualquier runtime compatible con ONNX.
- Latencia y throughput: no disponibles; el control opera a 50 Hz, por lo que la inferencia debe completarse dentro de cada periodo de 20 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Tarea | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-songkran-duck-tug10 | Política RL para microduck | TugOfWar | ONNX | no disponible | Hugging Face |
| Política sparring titan-v1 | Política RL para microduck | Oponente de entrenamiento | ONNX | no disponible | Referenciada en la model card |
| Otras políticas del repo microduck-challenges | Políticas RL para microduck | Varias tareas | ONNX | según repositorio | GitHub |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de tarea: solo ejecuta el comportamiento de forcejeo entrenado; no generaliza a otras tareas ni a otros robots.
- Sin información de licencia: no se puede confirmar el uso comercial; debe consultarse al autor antes de cualquier despliegue productivo.
- Entrenamiento no bit-reproducible: repetir el comando con la misma semilla produce pesos distintos, lo que complica la auditoría exacta del comportamiento.
- Exportado desde un checkout con cambios sin confirmar, lo que puede introducir discrepancias respecto al commit declarado.
- Riesgo de comportamiento inseguro en hardware real: al ser una política perpetua de forcejeo, debe supervisarse su ejecución y disponer de parada de emergencia.
- Sin datos publicados de benchmarks, robustez ante perturbaciones ni tasas de éxito en el robot físico.
- Sin soporte de texto, idiomas ni interacción; no aplica el análisis de sesgos lingüísticos, pero sí posibles sesgos del simulador hacia condiciones concretas de fricción, masa o retardo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug10
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio (no se proporciona URL directa)

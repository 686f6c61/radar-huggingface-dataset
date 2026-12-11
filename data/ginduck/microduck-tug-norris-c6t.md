# GinDuck/microduck-tug-norris-c6t

## Resumen

Tug Norris es una política de control por refuerzo (reinforcement learning) para el robot cuadrúpedo microduck de Pollen Robotics, empaquetada en formato ONNX y distribuida a través de la librería `microduck`. No es un modelo de lenguaje: es un controlador de locomoción que mapea observaciones de 61 dimensiones a 14 acciones de actuadores a 50 Hz, pensado para ejecutarse como una "marcha" (gait) perpetua cargada en una ranura de política del daemon del robot.

El modelo lo publica GinDuck como un *weight blend* (mezcla de pesos) del trabajo de DenRakEiw: un 90 % de `microduck-songkran-duck-tug13` y un 10 % de `songkran-duck-tug12`. Según la model card, toda la habilidad de arrastre (tug) procede del trabajo original de DenRakEiw, y la aportación de GinDuck es la mezcla de pesos y una tabla de clasificación asociada a competiciones de la Arena.

Su relevancia es de nicho: sirve para competiciones de robots microduck y experimentación con políticas de RL destiladas a ONNX para despliegue en hardware real. El repositorio es de tamaño 0.0 GB, con 0 descargas y 0 likes en el momento de la consulta, y no declara licencia ni idiomas. Se desconoce la arquitectura interna de la red más allá de su interfaz de observación/acción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para control motor (detalles internos no disponibles); exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye como `policy.onnx`) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (capas, dimensión oculta, tipo de red). Lo que sí se especifica es la interfaz: 61 dimensiones de observación de entrada y 14 acciones de salida, ejecutadas a 50 Hz como política perpetua (se mantiene activa hasta que se le indique lo contrario). El normalizador de observaciones está integrado dentro de `policy.onnx`, de modo que el robot debe alimentar observaciones en bruto.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, rama `talent-3`, commit `debcfcae0`, y según la model card el export se hizo desde un checkout con cambios sin confirmar. El modelo es un finetune/mezcla sobre `DenRakEiw/microduck-songkran-duck-tug13`: concretamente un blend de pesos al 90 % de `tug13` y 10 % de `tug12`. No se documentan número de tokens (no aplica), composición del dataset, ni si hubo RLHF/DPO (tampoco aplica); se trata de aprendizaje por refuerzo para locomoción.

## Capacidades

- Control de locomoción del robot microduck mediante política de RL perpetua a 50 Hz.
- Habilidad específica de "tug" (arrastre), heredada del modelo base de DenRakEiw.
- Entrada de observaciones en bruto de 61 dimensiones con normalización integrada en el ONNX.
- Salida de 14 acciones de actuadores.
- Carga en una ranura de política del daemon mediante `robotctl policy load`.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Competiciones de la Arena de microduck: cargar la política en una ranura y dejar que el robot ejecute la marcha de arrastre de forma continua durante una carrera o copa, tal como propone el autor con la app QuackPack.
- Evaluación comparativa de políticas: usar Tug Norris como referencia en la tabla de clasificación de GinDuck frente a otras marchas del mismo robot.
- Despliegue en hardware real: cargar `policy.onnx` en el daemon del microduck mediante `robotctl` para pruebas de locomoción en banco.
- Investigación en mezcla de pesos: estudiar cómo un blend 90/10 de dos políticas de RL afecta al comportamiento de arrastre frente a cada componente por separado.
- Pruebas de integración del pipeline ONNX: validar el manifiesto de esquema 2 y la normalización embebida en un flujo de despliegue de políticas.
- Demostraciones educativas: ilustrar el ciclo completo de entrenamiento con `microduck_rl`, export a ONNX y ejecución en robot para talleres de robótica y RL.
- Prototipado de controladores de bajo nivel: servir de base para experimentar con variaciones de la marcha antes de entrenar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo se ejecuta como política de control en el propio robot o en un host conectado, no como modelo generativo.
- GPU recomendadas: no disponible; no se especifica requisito de GPU para la inferencia de la política.
- ¿Cabe en GPU de consumo? No disponible; por la naturaleza del artefacto (ONNX de política de control de un robot de pequeñas dimensiones) es probable que la inferencia sea ligera, pero no hay datos que lo confirmen.
- Opciones de despliegue: daemon de microduck con `robotctl policy load <slot> GinDuck/microduck-tug-norris-c6t`; ejecución del `policy.onnx` mediante runtime ONNX.
- Latencia y throughput: no disponibles; la política está diseñada para ejecutarse a 50 Hz, pero no se publican cifras de latencia ni de rendimiento.

## Comparativa con modelos similares

| Modelo | Relación | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GinDuck/microduck-tug-norris-c6t | Modelo analizado | no disponible | no aplica | no disponible | Hugging Face (0 descargas) |
| DenRakEiw/microduck-songkran-duck-tug13 | Modelo base (90 % del blend) | no disponible | no aplica | no disponible | Hugging Face |
| DenRakEiw/microduck-songkran-duck-tug12 | Componente del blend (10 %) | no disponible | no aplica | no disponible | Hugging Face |

No se dispone de datos de rendimiento ni de especificaciones internas de las alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes.
- Específico del robot microduck: la interfaz de 61 observaciones y 14 acciones no es portable a otro hardware sin adaptación.
- Licencia no declarada: no se puede asumir uso comercial ni redistribución; conviene contactar con el autor antes de usarlo en producción.
- El blend depende enteramente del trabajo de DenRakEiw; la calidad de la habilidad de arrastre es la del modelo base, no una mejora atribuible a esta mezcla.
- El export se realizó desde un checkout con cambios sin confirmar, lo que reduce la reproducibilidad del artefacto.
- Sin descargas ni likes ni benchmarks publicados: no hay evidencia externa de rendimiento.
- Al ser una política perpetua, no tiene mecanismo de parada propio más allá de la gestión del daemon; requiere supervisión en hardware real.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas porque no aplican a este tipo de modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-tug-norris-c6t
- Modelo base: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug13
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- App QuackPack (Arena en iPhone): https://www.imundo.ch/quackpack/

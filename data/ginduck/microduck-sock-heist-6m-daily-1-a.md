# GinDuck/microduck-sock-heist-6m-daily-1-a

## Resumen

`microduck-sock-heist-6m-daily-1-a` es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo resuelve una tarea concreta de locomoción: recorrer aproximadamente 6 metros en unos 10 segundos (de ahí el sufijo "6m" del identificador), con una política perpetua que se ejecuta de forma continua hasta que se le indica lo contrario. Lo publica el usuario GinDuck como parte de una serie de checkpoints diarios ("daily-1", checkpoint 10) asociada a las competiciones Arena del ecosistema microduck.

El artefacto se distribuye como un archivo ONNX (`policy.onnx`) con el normalizador de observaciones ya embebido, de modo que el robot puede alimentarse directamente con observaciones en bruto. La política opera a 50 Hz, consume observaciones de 61 dimensiones y emite 14 acciones. El repositorio ocupa 0,0 GB según Hugging Face, lo que es coherente con un modelo de control de tamaño muy reducido, aunque no se especifica el número de parámetros.

Su relevancia es acotada pero clara: demuestra el flujo completo de entrenamiento y despliegue de políticas de locomoción en el robot microduck, con reproducibilidad documentada (commit, semilla, comando de entrenamiento) y una interfaz de carga directa en el robot mediante `robotctl`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo para control robótico (arquitectura de red no especificada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control; observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La model card no describe la arquitectura de la red neuronal (capas, tamaño de capas ocultas ni función de activación). Lo que sí se documenta es el entorno y el procedimiento de entrenamiento: la tarea es `Mjlab-SockHeist6m-MicroDuck`, dentro del repositorio `pollen-robotics/microduck-challenges`, rama `daily-1`, commit `32c69bc64`. El entrenamiento se realizó con la base `mjlab-microduck 0.1.0 @ 1efd853be`, con 4096 entornos paralelos, un máximo de 600 iteraciones del agente, semilla 3 y registro en TensorBoard. El checkpoint publicado es el número 10, iniciado el 2026-12-15.

La política es "perpetua": no tiene condición de terminación propia y se ejecuta como un patrón de marcha cargado en una ranura de política del robot. El normalizador de observaciones está integrado en el propio ONNX, lo que simplifica el despliegue. La reproducibilidad es aproximada: con el mismo código, `uv.lock`, comando y semilla se obtiene una política comparable, pero no pesos idénticos, porque el entrenamiento con RL en GPU no es bit-reproducible entre máquinas.

## Capacidades

- Locomoción del robot microduck: genera una marcha continua a 50 Hz a partir de observaciones de 61 dimensiones y 14 acciones.
- Ejecución perpetua: la política corre de forma indefinida hasta que se descarga o se sustituye en su ranura.
- Despliegue directo en robot mediante `robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-a`.
- Observaciones en bruto: el normalizador va embebido en `policy.onnx`, sin preprocesado externo.
- Tarea específica de desplazamiento: recorrido de aproximadamente 6 metros en unos 10 segundos en el entorno de entrenamiento.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades de agente ni multilingüismo; es exclusivamente una política de control motor.

## Casos de uso

- Competiciones Arena de microduck: la política está pensada para participar en las carreras y copas del ecosistema Arena; se carga en una ranura y el robot ejecuta la marcha durante la prueba.
- Investigación en aprendizaje por refuerzo para robótica: sirve como punto de partida reproducible (commit, semilla y comando documentados) para comparar variantes de entrenamiento en la tarea `Mjlab-SockHeist6m-MicroDuck`.
- Evaluación de gaitas en simulación y robot real: al distribuirse en ONNX con normalizador embebido, permite medir la transferencia de la política entrenada en `mjlab-microduck` al robot físico con el mismo artefacto.
- Desarrollo de infraestructura de despliegue de políticas: el `manifest.json` con esquema 2 y la carga vía `robotctl` lo convierten en un caso de prueba para integrar políticas en el daemon del robot.
- Línea base para ajuste fino o continuación del entrenamiento: el checkpoint 10 de la serie `daily-1` puede usarse como referencia de rendimiento (unos 10 s para 6 m) frente a checkpoints posteriores o con otras semillas.
- Demostraciones y divulgación: la política se puede ejecutar en el robot para mostrar el resultado del entrenamiento diario, con seguimiento de las carreras desde la aplicación QuackPack en iPhone.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento documentado es cualitativo y específico de la tarea: aproximadamente 10 segundos para recorrer unos 6 metros en el entorno de entrenamiento (`Mjlab-SockHeist6m-MicroDuck`), en el checkpoint 10 con semilla 3.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,0 GB y la política está pensada para ejecutarse en el propio robot, por lo que la huella es mínima.
- GPU recomendadas: no aplica para inferencia (ejecución en el robot vía `robotctl`); para reentrenar, la model card indica 4096 entornos paralelos en GPU, pero no especifica modelo de GPU ni memoria necesaria.
- Cabe en GPU de consumo: sí, previsiblemente cualquier GPU de consumo puede ejecutar un ONNX de este tamaño, aunque no se documenta.
- Opciones de despliegue: `robotctl policy load` en el robot microduck; el artefacto ONNX también puede ejecutarse con cualquier runtime compatible con ONNX (no se documentan integraciones concretas como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo).
- Latencia y throughput: la política opera a 50 Hz (periodo de 20 ms por paso); no se publican mediciones de latencia real en el robot.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros modelos comparables de la misma serie (`daily-1` u otras semillas) ni políticas alternativas para microduck con datos que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si se permite el uso comercial; conviene consultar al autor antes de reutilizarla en productos.
- Tarea muy específica: la política está entrenada para `Mjlab-SockHeist6m-MicroDuck` y no se garantiza su comportamiento en otros entornos, terrenos o condiciones distintas de las de entrenamiento.
- Reproducibilidad limitada: el propio autor advierte de que el entrenamiento en GPU no es bit-reproducible; repetir el comando produce una política comparable, no los mismos pesos.
- Sin datos de arquitectura ni de parámetros: no se puede auditar el tamaño de la red ni estimar su coste computacional a partir de la model card.
- Sin benchmarks publicados: el único dato de rendimiento es el tiempo aproximado de recorrido en entrenamiento; no hay métricas de robustez, estabilidad ni tasa de éxito.
- Riesgo de sobreajuste al simulador: no se documenta validación en el robot físico ni métricas de transferencia sim-to-real.
- Sin soporte multilingüe ni de texto: no debe interpretarse como un modelo de lenguaje; su pipeline es `robotics`.
- Enlaces externos de terceros: la model card incluye una URL a `imundo.ch/quackpack` para seguir las carreras; es un enlace promocional del autor y no forma parte del artefacto del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-a
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (seguimiento de carreras): https://www.imundo.ch/quackpack/

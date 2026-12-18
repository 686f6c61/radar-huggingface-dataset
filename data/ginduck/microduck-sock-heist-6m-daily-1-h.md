# GinDuck/microduck-sock-heist-6m-daily-1-h

## Resumen

microduck-sock-heist-6m-daily-1-h es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No es un modelo de lenguaje: se trata de un controlador reactivo que mapea una observación de 61 dimensiones a 14 acciones a 50 Hz, ejecutado como política perpetua (sin condición de terminación) cargada en una ranura del daemon `robotctl`.

El checkpoint 80 de la variante `daily-1` (semilla 3) corresponde a un entrenamiento con 4096 entornos paralelos y 600 iteraciones máximas sobre la tarea `Mjlab-SockHeist6m-MicroDuck`, que según el autor logra recorrer unos 6 m en aproximadamente 10 s. La política se distribuye en formato ONNX con el normalizador de observaciones ya integrado en `policy.onnx`, de modo que el robot puede alimentar observaciones en bruto.

Su relevancia es acotada pero concreta: ejemplifica el flujo de trabajo de entrenamiento y despliegue de políticas de locomoción para robótica de bajo coste, con reproducibilidad documentada (commit, semilla, `uv.lock`) y un formato de manifiesto versionado (schema 2) que facilita la carga directa en hardware.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control para locomoción (no se detalla la topología de la red; no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (política reactiva; observación de 61 dimensiones por paso a 50 Hz) |
| Tipos de cuantizacion | no disponible (distribución en ONNX) |
| Idiomas soportados | no aplica (modelo de robótica) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` (schema 2) |

## Arquitectura y entrenamiento

La política se entrenó con aprendizaje por refuerzo en simulación usando el entorno `Mjlab-SockHeist6m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges`, sobre la base `mjlab-microduck 0.1.0` (commit `1efd853be`). El entrenamiento se ejecutó en la rama `daily-1`, commit `32c69bc64`, con semilla 3, 4096 entornos paralelos y un máximo de 600 iteraciones del agente; el artefacto publicado es el checkpoint 80. La topología interna de la red, el número de parámetros y la composición exacta del conjunto de datos no se detallan en la model card.

La interfaz es fija: 61 dimensiones de observación de entrada y 14 acciones de salida a 50 Hz, con el normalizador de observaciones embebido en el propio ONNX. La política es perpetua, es decir, no tiene condición de fin y se mantiene activa hasta que se le indique lo contrario. El autor advierte de que el entrenamiento con GPU no es bit-reproducible entre máquinas: repetir el comando con el mismo código, `uv.lock` y semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción cuadrúpeda reactiva para el robot microduck de Pollen Robotics.
- Ejecución perpetua como política cargada en una ranura del daemon `robotctl`.
- Consumo de observaciones en bruto (61-D) gracias al normalizador integrado en `policy.onnx`.
- Salida de 14 acciones a 50 Hz.
- No dispone de generación de texto, razonamiento, código, visión, audio, tool calling, soporte de agentes ni capacidades multilingües.

## Casos de uso

- Despliegue directo en el robot microduck: cargar la política con `sudo robotctl policy load <slot> GinDuck/microduck-sock-heist-6m-daily-1-h` para obtener una marcha funcional sin reentrenar.
- Evaluación comparativa de políticas en la tarea SockHeist6m: sirve como referencia de checkpoint 80 (semilla 3) frente a otros checkpoints de la misma serie `daily-1`.
- Investigación en aprendizaje por refuerzo para robótica: el repositorio y los parámetros de entrenamiento permiten reproducir el pipeline con `uv sync` y `uv run train` para estudiar sensibilidad a semilla y a número de iteraciones.
- Integración en competiciones o carreras de robots: la política perpetua y el formato de manifiesto schema 2 encajan con flujos de carga rápida entre rondas.
- Base para ajuste fino o destilación: al estar en ONNX con observaciones normalizadas internamente, puede servir como punto de partida para entrenar variantes con otras recompensas o condiciones de escena.
- Validación de infraestructura de despliegue: útil para probar la cadena `robotctl` y el cargador de manifiestos en un entorno controlado antes de desplegar políticas más complejas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento aportado por el autor es cualitativo y aproximado: unos 6 m recorridos en aproximadamente 10 s en la tarea sock-heist, sin métricas de robustez, consumo energético ni comparación con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la política está en ONNX, por lo que la huella debería ser pequeña, pero no se publica el número de parámetros.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible; por el formato ONNX y el tamaño del repositorio es plausible su ejecución en CPU o en hardware embebido, pero no se confirma en la información disponible.
- Opciones de despliegue: daemon `robotctl` del robot microduck (carga de política por ranura); ejecución de ONNX en el propio robot o en un runtime compatible con ONNX.
- Latencia y throughput estimados: no disponibles; la frecuencia de control nominal es de 50 Hz (periodo de 20 ms).

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otras políticas de la serie `daily-1` ni políticas de locomoción comparables con datos de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Licencia no especificada: no se indica si se permite uso comercial o redistribución; conviene contactar con el autor antes de utilizarla en producción.
- Entrenamiento en simulación: no se documenta el grado de transferencia sim-a-real ni la robustez ante perturbaciones, terrenos distintos o fallos de sensores.
- Reproducibilidad limitada: el propio autor indica que el entrenamiento con GPU no es bit-reproducible entre máquinas; los pesos publicados no se pueden regenerar de forma idéntica.
- Rendimiento anecdótico: el dato de 6 m en unos 10 s no viene acompañado de metodología, número de ensayos ni varianza.
- Especificidad de hardware: la política está atada a la interfaz de 61-D de observación y 14 acciones del microduck; no es portable a otros robots sin reentrenamiento.
- Sin datos de sesgo ni de alucinación por no ser un modelo de lenguaje, pero tampoco se documentan modos de fallo de la marcha.
- Documentación mínima: sin número de parámetros, arquitectura de red ni licencia, la evaluación técnica queda limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-daily-1-h
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack del autor: https://www.imundo.ch/quackpack/
- Documentación del manifiesto de políticas (referenciada en la model card): `docs/policy-manifest.md` en el repositorio del daemon

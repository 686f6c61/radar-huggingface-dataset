# larabarros/microduck-sprint-primeira

## Resumen

microduck-sprint-primeira es una política de control entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck, desarrollado por Pollen Robotics. El modelo recibe observaciones de 61 dimensiones y produce 14 acciones a una frecuencia de 50 Hz, generando una marcha perpetua que se ejecuta de forma continua hasta que se le indica lo contrario. Está diseñado para cargarse directamente en una ranura de política del robot mediante el comando `robotctl policy load`.

El modelo se publica en formato ONNX con el normalizador de observaciones integrado en el propio fichero `policy.onnx`, de modo que la política acepta observaciones sin procesar. Se distribuye junto a un `manifest.json` que sigue el esquema 2 del manifiesto de políticas de microduck. Su relevancia radica en que permite desplegar una habilidad de locomoción entrenada en simulación directamente sobre el hardware del robot sin necesidad de reentrenar ni de preprocesar observaciones en el cliente.

La información disponible sobre el modelo es muy limitada: el repositorio ocupa 0.0 GB, no se declara licencia ni idiomas, y la model card se centra en las instrucciones de despliegue y reproducción del entrenamiento. No se proporcionan datos sobre arquitectura de red, número de parámetros ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo en formato ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control robótico, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y `manifest.json` (esquema 2) |

## Arquitectura y entrenamiento

La arquitectura de red de la política no se detalla en la información disponible. Se sabe que es una política de aprendizaje por refuerzo entrenada con el framework mjlab (versión `mjlab-microduck 0.1.0 @ 1efd853be`), un entorno de simulación basado en MuJoCo para el robot microduck. La política mapea observaciones de 61 dimensiones a 14 acciones a 50 Hz, y su comportamiento es perpetuo: genera una marcha continua sin condición de terminación explícita.

El entrenamiento se realizó sobre la tarea `Mjlab-Sprint2m-MicroDuck` del repositorio `pollen-robotics/microduck-challenges` (rama `main`, commit `5cee942d8`), con 4096 entornos paralelos, un máximo de 3000 iteraciones del agente, semilla 1 y checkpoint 1500. El entrenamiento comenzó el 2026-12-15T00:26:53Z y utilizó TensorBoard como logger con el nombre de ejecución `primeira`. El autor advierte que el entrenamiento por refuerzo en GPU no es reproducible bit a bit entre máquinas, por lo que repetir el proceso produce una política comparable pero no idéntica.

## Capacidades

- Locomoción perpetua del robot cuadrúpedo microduck: genera una marcha continua a 50 Hz a partir de observaciones de 61 dimensiones.
- Control de 14 acciones: la política produce directamente las consignas de actuación del robot.
- Normalización integrada: el normalizador de observaciones está embebido en `policy.onnx`, por lo que acepta observaciones sin procesar.
- Carga en ranura de política: se integra en el daemon del robot mediante `robotctl policy load <slot> larabarros/microduck-sprint-primeira`.
- Despliegue en hardware real: diseñada para ejecutarse en el robot microduck, no para inferencia en servidor.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No dispone de capacidades de generación de texto, razonamiento, código, visión, tool calling ni multilingüismo, al no ser un modelo de lenguaje.

## Casos de uso

- Locomoción autónoma del microduck: cargar la política en una ranura del robot para que ejecute una marcha continua mientras el daemon le envíe observaciones a 50 Hz; es adecuada porque el normalizador está integrado y no requiere preprocesado en el cliente.
- Demostraciones de robótica en investigación: usar la política como referencia de comportamiento entrenado en simulación para comparar con otras políticas del mismo repositorio de desafíos; su reproducibilidad documentada (commit, semilla, checkpoint) facilita la comparación.
- Pruebas de integración del daemon `robotctl`: validar el flujo de carga de políticas, el esquema 2 del manifiesto y la ejecución a 50 Hz en un robot físico o simulado.
- Benchmark de políticas de locomoción: servir como política base para medir velocidad, estabilidad o consumo en el robot frente a otras políticas entrenadas con la misma tarea y semilla.
- Educación y prototipado en robótica: ilustrar el ciclo completo simulación-entrenamiento-despliegue con un comando de carga y un fichero ONNX, sin necesidad de infraestructura de inferencia compleja.
- Reproducción de experimentos de RL: reentrenar la tarea `Mjlab-Sprint2m-MicroDuck` con el comando documentado para estudiar la variabilidad entre ejecuciones y comparar la política resultante con la publicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0.0 GB y la política se ejecuta en el propio robot microduck, no en una GPU de servidor.
- GPU recomendadas: no aplica para inferencia; el entrenamiento se realizó con 4096 entornos paralelos, lo que requiere una GPU con capacidad suficiente para simulación masiva, aunque no se especifica el modelo.
- Cabe en consumer GPU: la inferencia se ejecuta en el hardware del robot; el entrenamiento con 4096 entornos paralelos probablemente requiere una GPU de gama alta, sin datos concretos.
- Opciones de despliegue: daemon del robot microduck mediante `robotctl policy load <slot> larabarros/microduck-sprint-primeira`; formato ONNX para ejecución con runtime ONNX.
- Latencia y throughput estimados: no disponibles; la política está diseñada para ejecutarse a 50 Hz (periodo de 20 ms por paso de control).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la información proporcionada. El repositorio `pollen-robotics/microduck-challenges` contiene otras políticas de la misma categoría, pero no se detallan sus características en la información disponible.

## Limitaciones y advertencias

- Información muy escasa: no se declara licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- No se especifica la arquitectura de red ni el número de parámetros, lo que dificulta evaluar su complejidad y requisitos de cómputo.
- El entrenamiento por refuerzo en GPU no es reproducible bit a bit: repetir el entrenamiento produce una política comparable pero no idéntica, lo que afecta a la reproducibilidad exacta de resultados.
- La política es perpetua y no tiene condición de terminación explícita: debe gestionarse externamente cuándo detener la marcha.
- Depende del hardware y del entorno de simulación específicos del microduck; no es transferible a otros robots sin reentrenamiento.
- No se han publicado benchmarks ni métricas de rendimiento (velocidad, estabilidad, consumo), por lo que no hay evidencia cuantitativa de su calidad en hardware real.
- El modelo se publica con 0 descargas y 0 likes en el momento de la consulta, sin historial de uso que respalde su fiabilidad.
- No es un modelo de lenguaje: no soporta texto, visión, tool calling ni capacidades multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/larabarros/microduck-sprint-primeira
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de desafíos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (no se proporciona URL directa)

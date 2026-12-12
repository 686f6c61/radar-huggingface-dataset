# GinDuck/microduck-sock-heist-6m-run-1031-1310-f

## Resumen

microduck-sock-heist-6m-run-1031-1310-f es un checkpoint de política de control para el robot cuadrúpedo microduck, desarrollado por el usuario GinDuck y publicado en Hugging Face. Se trata de una política de aprendizaje por refuerzo entrenada con el entorno Mjlab-SockHeist6m-MicroDuck, cuyo objetivo es que el robot ejecute una marcha que le permita alcanzar y agarrar un calcetín (sock heist) sin ser detectado, según describe el autor en la model card.

El modelo no es un modelo de lenguaje ni un sistema generativo de propósito general: es una política perpetua (perpetual policy) que se ejecuta en bucle hasta que se le indique lo contrario y que se carga en una ranura de política del robot. Recibe observaciones de 61 dimensiones y emite 14 acciones a 50 Hz, lo que lo sitúa en el ámbito de la robótica de locomoción y manipulación con refuerzo.

La relevancia de esta ficha es limitada fuera del ecosistema microduck, ya que se trata de un artefacto de entrenamiento experimental con cero descargas y cero likes en el momento de la consulta, sin licencia declarada ni idiomas especificados. El repositorio ocupa 0.0 GB según la información disponible, y el formato de pesos principal es ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo (no se especifica la arquitectura interna de la red) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json |
| Dimension de observacion | 61 |
| Dimension de accion | 14 |
| Frecuencia de control | 50 Hz |
| Tipo de politica | perpetua (se ejecuta hasta que se le indique lo contrario) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de la red neuronal; únicamente indica que se trata de una política de refuerzo cargada en una ranura de política del robot microduck, con observaciones de 61 dimensiones y 14 acciones a 50 Hz. El normalizador de observaciones está integrado en el propio fichero policy.onnx, por lo que se deben alimentar observaciones en bruto. El manifiesto sigue el esquema 2 del manifiesto de políticas de microduck, documentado en docs/policy-manifest.md del repositorio del daemon.

El entrenamiento se realizó con el entorno Mjlab-SockHeist6m-MicroDuck del repositorio pollen-robotics/microduck-challenges, en la rama main, commit a9cdfdd03, con la receta plain de Pollen. Los parámetros registrados son: checkpoint 500, semilla 1, base mjlab-microduck 0.1.0 @ 1efd853be, inicio el 2026-10-31T12:15:21Z y 4096 entornos paralelos con un máximo de 1000 iteraciones del agente. El autor advierte que el entrenamiento no es reproducible bit a bit entre máquinas: repetir el mismo comando con la misma semilla produce una política comparable, no los mismos pesos.

## Capacidades

- Locomoción y control de un robot cuadrúpedo microduck mediante política de refuerzo.
- Ejecución de una marcha perpetua que se mantiene activa hasta recibir una orden de parada.
- Ejecución de la tarea sock heist: aproximación y agarre de un calcetín, según la descripción del autor.
- Operación a 50 Hz con observaciones en bruto (normalización integrada en el ONNX).
- Carga en una ranura de política del robot mediante el comando robotctl policy load.
- No dispone de tool calling, function calling, razonamiento multi-paso, capacidades multilingües ni modo thinking: no es un modelo de lenguaje.

## Casos de uso

- Investigación en aprendizaje por refuerzo para robótica: sirve como checkpoint de referencia para reproducir el entorno Mjlab-SockHeist6m-MicroDuck y comparar políticas entrenadas con la misma receta.
- Demostración de locomoción cuadrúpeda: permite ejecutar una marcha estable en el microduck para validar el pipeline de control a 50 Hz y la integración del ONNX con el daemon.
- Pruebas de agarre y manipulación: el escenario de sock heist se puede usar para evaluar la robustez de la política ante variaciones del entorno en las cinco ejecuciones de prueba mencionadas por el autor.
- Docencia y divulgación: un checkpoint pequeño y de código abierto resulta útil para mostrar el ciclo completo de entrenamiento con 4096 entornos paralelos y despliegue en hardware real.
- Integración en el ecosistema QuackPack: el autor enlaza la app QuackPack para seguir carreras y competiciones, por lo que el modelo puede servir como participante en dichas pruebas.
- Validación de pipelines de despliegue: sirve para probar el comando robotctl policy load y el esquema 2 del manifiesto de políticas en un robot microduck real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica que la política agarró el calcetín sin ser detectada en las cinco ejecuciones de prueba del autor, sin métricas cuantitativas de éxito, latencia ni recompensa.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser una política de control en ONNX para un robot microduck, el modelo se ejecuta en el propio robot o en un equipo conectado, no requiere GPU de gran tamaño.
- GPU recomendadas: no disponibles. No se especifica ningún requisito de GPU para la inferencia.
- Compatibilidad con GPU de consumo: no disponible; el despliegue descrito es en el robot mediante robotctl.
- Opciones de despliegue: robotctl policy load (comando oficial indicado en la model card), con policy.onnx y manifest.json según el esquema 2.
- Latencia y throughput: no disponibles; la frecuencia de control es de 50 Hz según la model card.

## Comparativa con modelos similares

No disponible. No se conocen en la información proporcionada otros checkpoints de política para microduck con los que comparar parámetros, contexto, rendimiento, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia no declarada: no se especifican condiciones de uso comercial ni restricciones, lo que impide evaluar su viabilidad en producción.
- Idiomas no disponibles: al no ser un modelo de lenguaje, esta limitación no aplica, pero la ausencia de metadatos dificulta su catalogación.
- Reproducibilidad limitada: el autor advierte que el entrenamiento no es bit a bit reproducible entre máquinas; la misma semilla produce políticas comparables, no idénticas.
- Rendimiento validado solo en cinco ejecuciones de prueba del autor, sin métricas públicas de tasa de éxito.
- Marcha descrita como "un poco lenta" por el propio autor, lo que puede limitar su uso en tareas que requieran velocidad.
- Sin datos sobre sesgos, alucinación o limitaciones de contexto: no aplican en el sentido habitual de los modelos de lenguaje, pero tampoco se documentan limitaciones de robustez ante cambios de entorno.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-sock-heist-6m-run-1031-1310-f
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos de entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- App QuackPack: https://www.imundo.ch/quackpack/

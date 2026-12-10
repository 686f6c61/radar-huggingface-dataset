# apirrone/new_velstand_test

## Resumen

new_velstand_test es una política de control motriz para el robot cuadrúpedo microduck, desarrollado por Pollen Robotics. No es un modelo de lenguaje: se trata de un policy entrenado mediante aprendizaje por refuerzo que genera comandos de locomoción a 50 Hz a partir de observaciones del robot, empaquetado en formato ONNX y distribuido a través de la librería microduck para su carga directa en el robot.

El modelo recibe un vector de observación de 61 dimensiones y emite 14 acciones de control, configurándose como una política perpetua que se ejecuta de forma continua hasta que se le indique lo contrario. Su relevancia es práctica y acotada: permite desplegar una marcha (gait) concreta en una ranura de política del daemon del robot mediante un único comando, sin necesidad de reentrenar ni de preprocesar observaciones, ya que el normalizador está integrado en el propio fichero ONNX.

La información publicada es muy escasa: el repositorio tiene un tamaño de 0,0 GB, no declara licencia ni idiomas, y la model card se limita a instrucciones de despliegue y a metadatos de entrenamiento (rama protective_fall del repositorio pollen-robotics/microduck_rl). No se dispone de datos sobre arquitectura de red, número de parámetros ni resultados de evaluación.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (política de aprendizaje por refuerzo exportada a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (política de control, no modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (exportación ONNX; el normalizador de observaciones está integrado en policy.onnx) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) y manifest.json con esquema 2 del manifiesto de políticas de microduck |

## Arquitectura y entrenamiento

La arquitectura interna de la red no está documentada en la información disponible. Por el pipeline declarado (robotics) y las etiquetas (reinforcement-learning, onnx), se trata de una política entrenada con RL y exportada a ONNX para inferencia en el robot. La interfaz está bien definida: observación de 61 dimensiones, 14 acciones y frecuencia de control de 50 Hz, con ejecución perpetua. El normalizador de observaciones está embebido en el modelo, de modo que la política consume observaciones en bruto.

El entrenamiento se realizó en el repositorio pollen-robotics/microduck_rl, rama protective_fall, commit d3edc1fa1, y el export se generó desde un checkout con cambios sin confirmar, lo que introduce incertidumbre sobre la reproducibilidad exacta del artefacto. No se especifican número de pasos de entrenamiento, algoritmo de RL, función de recompensa ni composición del entorno de simulación.

## Capacidades

- Locomoción cuadrúpeda continua: genera 14 acciones de control a 50 Hz a partir de 61 observaciones.
- Ejecución perpetua: la política se mantiene activa hasta que se detiene explícitamente.
- Despliegue directo en robot: carga en una ranura de política mediante robotctl policy load.
- Preprocesamiento integrado: el normalizador de observaciones está incluido en policy.onnx, por lo que se alimentan observaciones sin tratar.
- Compatibilidad con el manifiesto de políticas de microduck (esquema 2).
- No dispone de generación de texto, tool calling, capacidades multimodales ni soporte multilingüe.

## Casos de uso

- Despliegue de una marcha concreta en microduck: cargar la política en una ranura con robotctl y ejecutar el gait en el robot físico para pruebas de locomoción.
- Evaluación comparativa de políticas: al ocupar una ranura independiente, permite alternar entre esta política y otras marchas para comparar comportamiento en el mismo hardware.
- Pruebas de robustez ante caídas: la rama de entrenamiento (protective_fall) sugiere un enfoque en protección durante caídas; útil para validar comportamiento del robot en perturbaciones.
- Investigación en RL aplicado a robótica: sirve como artefacto de referencia para estudiar el pipeline de entrenamiento y exportación de microduck_rl.
- Integración en el daemon del robot: el formato manifest.json con esquema 2 facilita su gestión automatizada junto al resto de políticas.
- Validación de la interfaz observación-acción: útil para comprobar el correcto funcionamiento del pipeline de 61 observaciones y 14 acciones a 50 Hz antes de desplegar políticas propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el tamaño del repositorio es de 0,0 GB y la política se ejecuta en el propio robot, por lo que la inferencia es de baja exigencia.
- GPU recomendadas: no disponible; el despliegue previsto es en el hardware del microduck, no en GPU de servidor.
- Compatibilidad con GPU de consumo: no confirmada; el formato ONNX permite ejecución en CPU, pero no se documentan requisitos.
- Opciones de despliegue: daemon de microduck con robotctl (comando robotctl policy load <slot> apirrone/new_velstand_test); inferencia ONNX.
- Latencia y throughput: no disponibles; la frecuencia de control objetivo es de 50 Hz.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| apirrone/new_velstand_test | Política RL para microduck | 61 | 14 | 50 Hz | no disponible | Hugging Face |
| Otras políticas de microduck | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre políticas comparables del mismo ecosistema ni de sus métricas, por lo que la comparación cuantitativa no es posible.

## Limitaciones y advertencias

- Información muy escasa: sin licencia declarada, sin idiomas, sin arquitectura ni parámetros documentados.
- Reproducibilidad comprometida: el export se realizó desde un checkout con cambios sin confirmar en la rama protective_fall.
- Específica del hardware: diseñada exclusivamente para microduck; no es reutilizable en otros robots sin reentrenamiento.
- Sin evaluación publicada: no hay benchmarks ni métricas de rendimiento que permitan valorar su calidad frente a alternativas.
- Uso comercial incierto: la ausencia de licencia impide asumir permisos de uso, modificación o redistribución.
- Sin capacidades de lenguaje ni multimodales: no debe emplearse fuera del ámbito de control motriz.
- Riesgo de comportamiento no deseado en condiciones no cubiertas por el entrenamiento, especialmente en escenarios de caída no representados en la simulación.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/apirrone/new_velstand_test
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento: pollen-robotics/microduck_rl (rama protective_fall, commit d3edc1fa1)

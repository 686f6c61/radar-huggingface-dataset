# DenRakEiw/microduck-songkran-duck-tug8

## Resumen

microduck-songkran-duck-tug8 es una política de control para el robot cuadrúpedo microduck de Pollen Robotics, entrenada mediante aprendizaje por refuerzo para la tarea de tirar de la cuerda (Tug of War). El modelo se distribuye como un archivo ONNX exportado desde el framework de entrenamiento mjlab, con la normalización de observaciones integrada en el propio grafo, de modo que la política consume observaciones en bruto del robot. No se trata de un modelo de lenguaje ni de un modelo generativo de propósito general: es un controlador de locomoción y manipulación específico para un hardware concreto.

La política es de tipo perpetuo, es decir, se ejecuta de forma continua hasta que el daemon del robot la detiene, y opera a 50 Hz con un espacio de observación de 61 dimensiones y 14 acciones. El entrenamiento se realizó con 2048 entornos paralelos, un currículo de recompensas y un oponente sparring parcialmente controlado por otra política (titan-v1) con mezcla 0,7/0,3 frente a una referencia. El checkpoint exportado corresponde a la iteración 15300 de un entrenamiento con semilla 48.

Su relevancia es acotada pero clara: sirve como ejemplo reproducible de un pipeline completo de RL para robótica (entorno de simulación, currículo, exportación a ONNX y despliegue en hardware) dentro del ecosistema microduck-challenges, y como política de referencia para la tarea Tug of War. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y no se declara licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de aprendizaje por refuerzo exportada a ONNX (red neuronal; topología no detallada en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye ONNX en precisión original) |
| Idiomas soportados | no aplica (modelo de robótica, no lingüístico) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) y manifiesto `manifest.json` (schema 2 del manifiesto de políticas microduck) |

## Arquitectura y entrenamiento

La política se entrenó con mjlab (versión base `mjlab-microduck 0.1.0 @ 1efd853be`) sobre el repositorio `microduck-challenges`, rama `denrakeiw-070`, commit `6c0b5d452`. El entorno es `Mjlab-TugOfWar-MicroDuck`, con 2048 entornos paralelos, 2500 iteraciones máximas y un currículo por etapas que ajusta pesos de recompensa (velocidad de acción, sesgo de pose de cabeza, rango de centro de masa) y parámetros de terminación. El entrenamiento partió de un checkpoint previo (`model_12900.pt` del run `2026-11-20_21-12-06_tw30b-cup`) y se reanudó hasta el checkpoint 15300, con semilla 48.

El diseño de recompensas combina términos de seguimiento de velocidad lineal, pose de cabeza, mantenimiento de rumbo, tirón hacia atrás (back-pull), margen de foso (pit-margin) y veredicto de marcador (marker-verdict, peso 50), con penalizaciones por explosión fuera del entorno (-100) y un coeficiente de entropía de 0,006. El oponente durante el entrenamiento es una mezcla de una política ONNX externa (`titan-v1`) con peso 0,7 y una referencia con peso 0,3, con retardo de inicio de 3 iteraciones y spread 3. La normalización de observaciones está integrada en `policy.onnx`, por lo que el despliegue no requiere preprocesado adicional. El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: misma semilla y mismo código producen una política comparable, no idéntica.

## Capacidades

- Control de locomoción del robot microduck a 50 Hz con 61 observaciones de entrada y 14 acciones de salida.
- Ejecución de una política perpetua: se mantiene activa hasta que el daemon la descarga o la sustituye.
- Tarea específica de Tug of War: tirar de la cuerda, mantener tracción y gestionar el margen respecto al foso.
- Consumo de observaciones en bruto: la normalización va incluida en el grafo ONNX.
- Integración con el daemon del robot mediante `robotctl policy load <slot> <repo>`.
- Sin capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso: es un controlador motor, no un modelo fundacional.

## Casos de uso

- Despliegue directo en el robot microduck: cargar la política en una ranura con `sudo robotctl policy load <slot> DenRakEiw/microduck-songkran-duck-tug8` y ejecutar la tarea Tug of War sin preprocesado adicional, gracias a la normalización integrada en el ONNX.
- Referencia para el desarrollo de políticas propias: sirve como línea base contra la que comparar políticas entrenadas por terceros en el entorno `Mjlab-TugOfWar-MicroDuck`, usando el mismo esquema de manifiesto y el mismo pipeline de exportación.
- Reproducción de experimentos de RL: el comando de entrenamiento documentado permite regenerar una política comparable (no idéntica) y validar configuraciones de currículo, recompensas y oponente.
- Docencia y divulgación de RL aplicado a robótica: el pipeline completo (simulación, currículo, sparring, exportación ONNX, despliegue) es un ejemplo cerrado y reproducible para cursos o talleres.
- Investigación en entrenamiento con oponentes: el uso de una mezcla 0,7/0,3 entre política externa y referencia es un patrón reutilizable para estudiar curricula adversariales en tareas físicas.
- Pruebas de integración del daemon microduck: la política perpetua y el manifiesto schema 2 permiten validar la carga, el cambio de ranura y la ejecución continua en el robot o en simulador.
- Benchmark interno de controladores: comparar la política con otras del mismo repositorio de desafíos para evaluar robustez ante variaciones de recompensa y de oponente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa final, tasa de éxito en Tug of War ni comparaciones numéricas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repositorio es de 0,0 GB y la topología de la red no se detalla, por lo que no se puede estimar con rigor. Por la naturaleza de la tarea (observación de 61 dimensiones, 14 acciones, 50 Hz), es previsible que el modelo sea muy pequeño, pero no se confirma en la información.
- GPU recomendadas: no disponible. Para el entrenamiento, el comando documentado usa 2048 entornos paralelos, lo que en la práctica requiere una GPU de datacenter (A100, H100 o similar); no se especifica el hardware exacto empleado.
- Cabe en GPU de consumo: no confirmado. Dada la escala aparente del modelo, es plausible en GPUs de consumo, pero no hay dato que lo respalde.
- Opciones de despliegue: el runtime previsto es el daemon microduck mediante `robotctl`; el artefacto es ONNX, por lo que también podría ejecutarse con ONNX Runtime en otros entornos, aunque no se documenta.
- Latencia y throughput: no disponibles. La política opera a 50 Hz, pero no se publican latencias medidas.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones / acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-songkran-duck-tug8 | Política RL ONNX para microduck | 61 / 14 | 50 Hz | no disponible | Hugging Face (0 descargas) |
| titan-v1 (referenciada en el entrenamiento) | Política RL usada como oponente sparring | no disponible | no disponible | no disponible | Referenciada en la model card, sin enlace |
| Otras políticas del repo microduck-challenges | Políticas RL para microduck | no disponible | no disponible | no disponible | GitHub pollen-robotics/microduck-challenges |

No se dispone de datos de rendimiento comparables entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Modelo específico de hardware y tarea: solo tiene sentido sobre el robot microduck y en el entorno Tug of War; no es transferible a otros robots ni a tareas generales.
- Licencia no declarada: no se indica licencia, por lo que el uso comercial queda sin autorización explícita y requiere contactar con el autor.
- Reproducibilidad limitada: el propio autor advierte que el entrenamiento no es bit-reproducible entre máquinas; misma semilla produce políticas comparables, no idénticas.
- Exportación desde un checkout con cambios sin commitear: el artefacto no corresponde exactamente al commit documentado, lo que dificulta la auditoría del entrenamiento.
- Sin métricas publicadas: no hay benchmarks, tasas de éxito ni curvas de recompensa que permitan evaluar la calidad de la política antes de desplegarla.
- Riesgo de sobreajuste al oponente de entrenamiento: la política se entrenó contra una mezcla concreta de titan-v1 y referencia; su comportamiento frente a otros oponentes no está caracterizado.
- Sin información sobre sesgos, alucinación o multilingüismo: no aplica en el sentido habitual, pero tampoco se documentan fallos de control, oscilaciones o comportamientos inseguros en el robot.
- Madurez baja: 0 descargas y 0 likes, sin validación comunitaria ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug8
- Repositorio microduck (hardware y daemon): https://github.com/pollen-robotics/microduck
- Repositorio de desafíos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Commit de entrenamiento: `6c0b5d452` en la rama `denrakeiw-070` del repositorio anterior
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del daemon (ruta citada en la model card, sin URL directa)

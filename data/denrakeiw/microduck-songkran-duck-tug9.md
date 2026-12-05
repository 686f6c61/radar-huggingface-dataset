# DenRakEiw/microduck-songkran-duck-tug9

## Resumen

microduck-songkran-duck-tug9 es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. No se trata de un modelo de lenguaje, sino de un controlador neuronal exportado a ONNX que mapea observaciones de 61 dimensiones a 14 acciones de control a 50 Hz, diseñado específicamente para la tarea Mjlab-TugOfWar-MicroDuck (un escenario de tira y afloja simulado). El modelo ha sido publicado por el usuario DenRakEiw en Hugging Face con fecha de creación de diciembre de 2026.

La política es de tipo "perpetuo": una vez cargada en una ranura de política del daemon robotctl, se ejecuta de forma continua hasta que se le indique lo contrario, comportándose como una marcha o gait predefinida. El normalizador de observaciones está integrado directamente en el fichero policy.onnx, de modo que el robot puede alimentar observaciones en bruto sin preprocesamiento adicional. El manifiesto manifest.json sigue el esquema 2 del manifiesto de políticas de microduck.

La relevancia de esta ficha es limitada fuera del ecosistema microduck: se trata de un artefacto de investigación en robótica con refuerzo, sin datos publicados de benchmarks, sin licencia declarada y sin información sobre idiomas o cuantizaciones. Para desarrolladores e investigadores interesados en políticas de control para robots de bajo coste, el modelo sirve como ejemplo reproducible de un pipeline de entrenamiento con mjlab y del formato de distribución de políticas del daemon microduck.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política neuronal de control (reinforcement learning), exportada a ONNX; topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible (exportación ONNX; no se documentan cuantizaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (policy.onnx) + manifest.json (esquema 2) |

## Arquitectura y entrenamiento

La política se ha entrenado con aprendizaje por refuerzo en el entorno Mjlab-TugOfWar-MicroDuck, perteneciente al repositorio microduck-challenges de Pollen Robotics (rama denrakeiw-070, commit 6c0b5d452). El entrenamiento partió de la base mjlab-microduck 0.1.0 (commit 1efd853be), con checkpoint 16100 y semilla 52, iniciado el 2026-12-05T02:17:39Z. La arquitectura interna de la red no se detalla en la model card; solo se especifica la interfaz: 61 dimensiones de observación, 14 acciones y frecuencia de 50 Hz.

El proceso de entrenamiento utilizó 2048 entornos paralelos, un máximo de 2500 iteraciones y un coeficiente de entropía ajustado a 0.006 (con valores intermedios de 0.001 en fases previas). Se aplicó un currículo con pesos por etapas para la tasa de acción, el sesgo de pose de cabeza y los rangos de centro de masa, además de un oponente ONNX (titan-v1) con mezcla 0.7/0.3 y retardo progresivo. Las recompensas incluyen términos de settle-gap (10.0), back-pull (2.0), track-linear-velocity (1.0), head-pose-tracking (0.8), heading-hold (0.4), pit-margin-reward (2.0) y marker-verdict (50.0), con penalizaciones por exploded-out (-100.0). El autor advierte que el entrenamiento no es bit-reproducible entre máquinas: repetirlo con el mismo código y semilla produce una política comparable, no idéntica.

## Capacidades

- Control locomotor de un robot cuadrúpedo microduck en la tarea de tira y afloja simulada.
- Política perpetua: se ejecuta de forma continua hasta que el daemon la descarga o la sustituye.
- Interfaz de observación en bruto: el normalizador está embebido en policy.onnx, sin necesidad de preprocesado externo.
- Salida de 14 acciones de control a 50 Hz, compatible con el daemon robotctl.
- Carga en ranura de política mediante el comando `robotctl policy load`.
- Comportamiento de marcha (gait) preentrenado, listo para desplegar en el robot físico.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en robótica con refuerzo: servir como política de referencia para comparar variantes de entrenamiento en la tarea TugOfWar del ecosistema microduck, aprovechando la reproducibilidad documentada (commit, semilla, comando exacto).
- Despliegue en el robot microduck físico: cargar la política en una ranura mediante robotctl para que el robot ejecute la marcha de tira y afloja de forma continua en demostraciones o experimentos de laboratorio.
- Docencia y formación: usar el pipeline completo (clonar microduck-challenges, uv sync, uv run train) como ejemplo práctico de entrenamiento RL con mjlab y exportación a ONNX.
- Benchmarking interno de políticas: comparar esta política con otras del mismo repositorio (por ejemplo, políticas de sparring como titan-v1) usando el mismo entorno y las mismas métricas de recompensa.
- Pruebas de integración del daemon robotctl: validar el esquema 2 del manifiesto de políticas y el flujo de carga en ranuras en entornos de desarrollo.
- Experimentación con oponentes sintéticos: reutilizar la configuración de oponente ONNX con mezcla de políticas para entrenar políticas adversarias en escenarios de competición simulada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de recompensa final, tasas de éxito ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser una política de control de pequeña dimensión (61 entradas, 14 salidas) y exportada a ONNX, la huella es presumiblemente muy reducida, pero no se documenta.
- GPU recomendadas: no disponible. El entrenamiento se realizó con 2048 entornos paralelos, lo que sugiere el uso de GPU de datacenter, pero no se especifica el modelo.
- Compatibilidad con GPU de consumo: no confirmada; la inferencia ONNX de una política de este tamaño probablemente quepa en cualquier GPU de consumo o incluso en CPU, pero no hay datos publicados.
- Opciones de despliegue: daemon robotctl del ecosistema microduck (comando `robotctl policy load`); runtime ONNX estándar.
- Latencia y throughput: no disponibles; la política opera a 50 Hz en el robot, pero no se documentan tiempos de inferencia medidos.

## Comparativa con modelos similares

| Modelo | Tipo | Observaciones | Acciones | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| microduck-songkran-duck-tug9 | Política RL (ONNX) | 61-D | 14 | 50 Hz | no disponible | Hugging Face |
| titan-v1 (referencia en la model card) | Política RL (ONNX) | no disponible | no disponible | no disponible | no disponible | Usada como oponente en entrenamiento |
| Otras políticas de microduck-challenges | Políticas RL | no disponible | no disponible | no disponible | no disponible | Repositorio GitHub |

No se dispone de datos suficientes para una comparación cuantitativa con alternativas de la misma categoría. Las únicas referencias cruzadas son las políticas del propio ecosistema microduck mencionadas en la configuración de entrenamiento.

## Limitaciones y advertencias

- Específica de una tarea: entrenada únicamente para Mjlab-TugOfWar-MicroDuck; no es una política generalista ni transferible sin reentrenamiento.
- Sin licencia declarada: no se especifican términos de uso comercial, redistribución ni modificación; debe contactarse con el autor antes de cualquier uso en producción.
- Sin datos de benchmarks ni métricas de rendimiento: no es posible evaluar su calidad relativa frente a otras políticas.
- Reproducibilidad limitada: el autor advierte que el entrenamiento no es bit-reproducible entre máquinas; los pesos exactos no pueden regenerarse.
- Exportada desde un checkout con cambios sin commitear: el código exacto de exportación no está totalmente versionado, lo que puede afectar a la reproducibilidad estricta.
- Sin información sobre sesgos, alucinación o limitaciones de contexto: no aplica en el sentido de modelos de lenguaje, pero tampoco se documentan fallos de control, límites de estabilidad ni condiciones de fallo del robot.
- Dependencia del ecosistema microduck: solo es utilizable con el daemon robotctl y el robot microduck; no es un artefacto portable a otras plataformas sin adaptación.

## Enlaces

- Hugging Face: https://huggingface.co/DenRakEiw/microduck-songkran-duck-tug9
- Repositorio microduck: https://github.com/pollen-robotics/microduck
- Repositorio microduck-challenges: https://github.com/pollen-robotics/microduck-challenges
- Documentación del manifiesto de políticas (referenciada en la model card): docs/policy-manifest.md en el repositorio del daemon (no se proporciona URL directa)

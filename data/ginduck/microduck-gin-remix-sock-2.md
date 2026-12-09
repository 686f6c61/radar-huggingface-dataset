# GinDuck/microduck-gin-remix-sock-2

## Resumen

microduck-gin-remix-sock-2 es una política de control robótico entrenada mediante aprendizaje por refuerzo para el robot cuadrúpedo microduck de Pollen Robotics. El modelo lo publica el usuario GinDuck en Hugging Face y se distribuye como un archivo ONNX autocontenido que se carga directamente en una ranura de política del demonio de control del robot. No es un modelo de lenguaje: es un controlador de locomoción que transforma observaciones de 61 dimensiones en 14 acciones de actuación a 50 Hz.

La política es de tipo "perpetuo": una vez cargada, ejecuta una marcha de forma continua hasta que se le indique lo contrario. Se trata de un remix que combina semillas de entrenamiento de dos proyectos previos de la comunidad (sock-heist-composite-v9 de rumezhak y sock-heist-6m-v5 de lphatnguyen), sobre la red del propio GinDuck denominada sock-heist continue-2. El resultado es una política híbrida que hereda comportamientos de varias fuentes.

El interés de esta ficha es limitado para el público general de modelos de IA, pero resulta relevante como ejemplo de ecosistema de políticas de RL compartidas para robótica de bajo coste. El modelo está marcado explícitamente como "simulation only" (solo simulación), lo que restringe su uso a entornos simulados y no a despliegue físico sin validación adicional. El repositorio ocupa 0.0 GB según los metadatos, aunque el archivo ONNX debe existir para que la carga funcione.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de política para RL (detalles internos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; observación de 61 dimensiones por paso) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; normalizador de observaciones integrado) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`), con `manifest.json` según esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red (número de capas, tipo de capas, función de activación ni tamaño). Lo que sí se especifica es la interfaz: entrada de 61 dimensiones de observación y salida de 14 acciones, ejecutadas a 50 Hz. El normalizador de observaciones está integrado en el propio archivo `policy.onnx`, de modo que el consumidor debe alimentar observaciones en bruto sin preprocesar.

El entrenamiento se realizó con el repositorio `pollen-robotics/microduck_rl`, en la rama `talent-3` y el commit `debcfcae0`. La política es un remix: las semillas 1 a 4 reproducen el entrenamiento de `sock-heist-composite-v9` de rumezhak, la semilla 5 reproduce `sock-heist-6m-v5` de lphatnguyen, y la red de base es `sock-heist continue-2` de GinDuck. No se especifican el número total de pasos de entrenamiento, la composición del dataset de simulación, ni si se aplicaron técnicas de RLHF, DPO u otras variantes de ajuste. Tampoco se indica qué simulador se empleó (aunque el contexto de microduck sugiere MuJoCo u otro motor físico compatible con el repositorio de RL de Pollen Robotics).

## Capacidades

- Locomoción continua: ejecuta una marcha perpetua sobre el robot microduck hasta recibir una orden de parada o sustitución de política.
- Control a 50 Hz: genera 14 acciones por ciclo a esa frecuencia, adecuado para control en tiempo real de actuadores.
- Interfaz de observación en bruto: acepta las 61 dimensiones de observación sin normalización externa, ya que el normalizador está embebido en el ONNX.
- Carga en ranura de política: se integra con el comando `robotctl policy load <slot> GinDuck/microduck-gin-remix-sock-2`.
- Herencia de comportamientos: al ser un remix de varias semillas y proyectos, combina rasgos de locomoción de distintas fuentes de entrenamiento.
- Sin capacidades de lenguaje, visión, tool calling, agentes ni razonamiento multi-paso: no es un modelo de propósito general.

## Casos de uso

- Investigación en locomoción de cuadrúpedos de bajo coste: cargar la política en el simulador de microduck para estudiar la marcha resultante de la mezcla de semillas y comparar con las políticas originales de rumezhak y lphatnguyen.
- Benchmarking de políticas de RL en la Microduck Arena: la política puede evaluarse en la clasificación de la arena (visible en la app QuackPack) para medir su rendimiento frente a otras políticas de la comunidad.
- Reproducción de experimentos: al estar documentados el repositorio, la rama y el commit de entrenamiento, sirve para reproducir el pipeline de `microduck_rl` y verificar la receta de remix.
- Educación en robótica y RL: útil como ejemplo práctico de cómo se empaqueta una política entrenada en ONNX con manifiesto y normalizador integrado para su despliegue en un robot real o simulado.
- Pruebas de integración del demonio de control: sirve para validar el flujo `robotctl policy load` y el esquema 2 del manifiesto de políticas en entornos de desarrollo.
- Base para futuros remixes: al combinar semillas de varios proyectos, puede emplearse como punto de partida para entrenamientos adicionales o para estudiar la transferencia entre políticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del archivo ONNX no se especifica (el repositorio figura como 0.0 GB en los metadatos, lo que sugiere un modelo muy pequeño, probablemente de pocos megabytes).
- GPU recomendadas: no disponible. Dado el carácter de política de RL para un robot de bajo coste, es probable que la inferencia en CPU sea suficiente, pero no se confirma en la información.
- ¿Cabe en GPU de consumo? No disponible con certeza; por el tamaño típico de políticas de RL para microduck, es muy probable que sí, pero no se aporta dato.
- Opciones de despliegue: ONNX Runtime (formato nativo), demonio `robotctl` de microduck con carga en ranura de política, y el repositorio `pollen-robotics/microduck_rl` para entrenamiento y evaluación.
- Latencia y throughput: no disponibles; se conoce la frecuencia de control de 50 Hz (periodo de 20 ms por ciclo), que marca el requisito temporal máximo para la inferencia.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada/Salida | Frecuencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microduck-gin-remix-sock-2 (GinDuck) | Política RL remix | 61 obs / 14 acciones | 50 Hz | no disponible | Hugging Face |
| sock-heist-composite-v9 (rumezhak) | Política RL (fuente de semillas 1-4) | no disponible | no disponible | no disponible | Referenciada en la model card |
| sock-heist-6m-v5 (lphatnguyen) | Política RL (fuente de semilla 5) | no disponible | no disponible | no disponible | Referenciada en la model card |
| sock-heist continue-2 (GinDuck) | Política RL (red base) | no disponible | no disponible | no disponible | Referenciada en la model card |

No se dispone de datos de rendimiento comparativo entre estas políticas en la información proporcionada.

## Limitaciones y advertencias

- Solo simulación: la model card indica explícitamente "Simulation only", por lo que no debe desplegarse en un robot físico sin validación previa.
- Licencia no disponible: no se especifica licencia, lo que impide determinar si el uso comercial está permitido; conviene contactar con el autor antes de cualquier uso en producción.
- Idiomas no aplicables: al no ser un modelo de lenguaje, no hay soporte multilingüe ni riesgo de sesgos lingüísticos, pero tampoco capacidades de texto.
- Sin información sobre sesgos: no se documentan sesgos de comportamiento (por ejemplo, asimetrías de marcha) ni condiciones de fallo de la política.
- Riesgo de sobreajuste al simulador: al ser una política entrenada en simulación, puede sufrir la brecha sim-to-real habitual en robótica.
- Trazabilidad limitada: se conoce el commit de entrenamiento, pero no los hiperparámetros, el número de pasos ni la composición exacta de las semillas, lo que dificulta la reproducibilidad completa.
- Repositorio de tamaño 0.0 GB: los metadatos no reflejan el tamaño real del ONNX; conviene verificar la integridad del archivo antes de cargarlo en el robot.
- Sin benchmarks publicados: no hay métricas de rendimiento que permitan comparar objetivamente con otras políticas.

## Enlaces

- Hugging Face: https://huggingface.co/GinDuck/microduck-gin-remix-sock-2
- Repositorio microduck (Pollen Robotics): https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (rama `talent-3`, commit `debcfcae0`)
- Documentación del manifiesto de políticas: `docs/policy-manifest.md` en el repositorio del demonio
- App QuackPack (Microduck Arena): https://www.imundo.ch/quackpack/
- Política fuente sock-heist-composite-v9 (rumezhak): no disponible como enlace directo en la información proporcionada
- Política fuente sock-heist-6m-v5 (lphatnguyen): no disponible como enlace directo en la información proporcionada

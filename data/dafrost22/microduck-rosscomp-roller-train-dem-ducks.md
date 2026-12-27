# dafrost22/microduck-rosscomp-roller-train-dem-ducks

## Resumen

`microduck-rosscomp-roller-train-dem-ducks` es una política de control aprendida mediante refuerzo (reinforcement learning) para el robot bípedo de código abierto Microduck, desarrollado por Pollen Robotics. El modelo, publicado por el usuario `dafrost22`, implementa una marcha perpetual sobre ruedas ("rollers") pensada para competir en la prueba de sprint de 2 metros de la Microduck Arena, un ranking competitivo centrado en el entrenamiento de políticas.

Se distribuye como un fichero ONNX (`policy.onnx`) acompañado de un `manifest.json` conforme al esquema 2 del manifiesto de políticas de Microduck, con el normalizador de observaciones ya integrado en el grafo ONNX. La política consume observaciones brutas de 61 dimensiones y emite 14 acciones a 50 Hz de frecuencia de control.

Su relevancia es acotada pero clara: sirve como referencia reproducible de una política entrenada con el repositorio `pollen-robotics/microduck_rl` y como ejemplo de despliegue sobre hardware real mediante el daemon `robotctl`. No es un modelo de lenguaje ni un modelo generativo generalista, sino un controlador robótico de propósito específico.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de control aprendida por reinforcement learning (arquitectura de red no detallada; artefacto ONNX) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No aplicable; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | No disponible |
| Formato de pesos | ONNX (`policy.onnx`) + `manifest.json` (esquema 2) |

Dimensiones de interfaz clave:

| Parámetro de interfaz | Valor |
|---|---|
| Dimensión de observación | 61 |
| Dimensión de acción | 14 |
| Frecuencia de control | 50 Hz |
| Slot de política | `walk` |
| Modo de operación | Perpetuo (se ejecuta hasta recibir orden contraria) |
| Normalizador de observaciones | Integrado en `policy.onnx` (se alimentan observaciones brutas) |
| Plataforma | Microduck sobre ruedas ("rollers") |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de la red: no se especifica el número de capas, el tipo de capa (MLP, recurrente o transformer) ni el número de parámetros. Lo que sí se conoce es la interfaz de la política: recibe un vector de observación de 61 dimensiones, produce un vector de acción de 14 dimensiones y opera a 50 Hz de forma continua y perpetua.

El entrenamiento se realizó mediante reinforcement learning utilizando el repositorio `pollen-robotics/microduck_rl`. El autor indica explícitamente que todas las carreras incluidas proceden de políticas autoentrenadas por él mismo. No se dispone de datos sobre el número de pasos de entorno, la función de recompensa, el algoritmo RL empleado ni la composición de los episodios de entrenamiento. Tampoco se documenta el uso de técnicas adicionales como dominios aleatorizados, currículos o regularización.

Un detalle técnico relevante para el despliegue es que la normalización de observaciones está embebida en el propio grafo ONNX, de modo que el consumidor debe alimentar observaciones sin preprocesar. El único flujo de ejecución documentado es el comando `robotctl policy load walk <repo>`, que carga la política en el slot `walk` del daemon de control.

## Capacidades

- Control locomotion perpetuo de Microduck sobre ruedas a 50 Hz.
- Generación de una marcha ("gait") asignada al slot `walk`.
- Consumo de observaciones brutas de 61 dimensiones con normalización integrada.
- Producción de acciones de 14 dimensiones compatibles con el actuador Microduck.
- Ejecución indefinida hasta comando explícito de parada.
- Integración con el daemon `robotctl` mediante manifiesto de esquema 2.
- Ejecución en formato ONNX (portable a runtimes ONNX Runtime).
- No dispone de capacidades de lenguaje, visión, tool calling ni razonamiento multi-paso.

## Casos de uso

- **Sprint competitivo de 2 m en Microduck Arena**: la política está diseñada específicamente para esta prueba sobre ruedas; se carga con `robotctl policy load walk` y compite directamente en el ranking.
- **Referencia base para entrenamiento propio**: sirve como política de partida para estudiar el comportamiento de una marcha sobre rollers antes de entrenar una política propia con `microduck_rl`.
- **Validación del pipeline de RL a hardware**: permite verificar de extremo a extremo la cadena observación (61D) → política ONNX → acción (14D) → actuadores a 50 Hz antes de invertir cómputo en entrenamientos nuevos.
- **Pruebas de integración del daemon `robotctl`**: el `manifest.json` de esquema 2 y el slot `walk` permiten validar la carga, el cambio de política y la gestión de slots en el daemon.
- **Benchmark local de latencia de inferencia ONNX**: al ser un grafo ONNX pequeño, útil para medir el coste de inferencia a 50 Hz en la electrónica concreta del robot.
- **Estudio de la locomoción sobre ruedas en robótica de bajo coste**: análisis de cómo una política RL resuelve la propulsión con rollers en un bípedo de juguete, como punto de comparación metodológico.
- **Demostración educativa de RL aplicado a robótica**: material de apoyo para explicar el ciclo entrenamiento–despliegue en un robot de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

No hay datos de recompensa media, velocidad alcanzada, tiempo de sprint de 2 m, tasa de caídas ni métricas comparable en la model card ni en los metadatos.

## Requisitos de hardware

- Latencia crítica: la política debe ejecutarse a 50 Hz (20 ms de presupuesto por ciclo de control); el modelo es un grafo ONNX pequeño y no requiere GPU.
- VRAM estimada: no disponible; por el tamaño del repositorio (0.0 GB según metadatos), el artefacto ONNX es de tamaño reducido y cabe holgadamente en memoria de un microcontrolador o SBC.
- GPU recomendadas: ninguna; ejecutable en CPU. Cualquier GPU (A100, H100, RTX 4090) es innecesaria para la inferencia.
- Cabida en GPU de consumo: sí, aunque el despliegue previsto es en el propio robot, no en un PC con GPU.
- Opciones de despliegue: daemon `robotctl` (`robotctl policy load walk dafrost22/microduck-rosscomp-roller-train-dem-ducks`); alternativamente, cualquier runtime compatible con ONNX (ONNX Runtime, ONNX Runtime Mobile).
- Throughput y latencia estimados: no disponibles; el requisito de control es de 50 Hz y no se publican mediciones.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos sobre otras políticas de Microduck para comparar parámetros, rendimiento, licencia o disponibilidad.

## Limitaciones y advertencias

- Licencia no especificada: sin datos de licencia no se puede confirmar el uso comercial ni la redistribución; trátese como uso incierto hasta que el autor lo aclare.
- Arquitectura y número de parámetros no documentados: imposibilita auditoría técnica del modelo o estimar coste de inferencia con precisión.
- Entrenamiento no reproducible a partir de la ficha: no se detallan algoritmo, recompensa, número de pasos ni configuración; la reproducibilidad depende del repo `pollen-robotics/microduck_rl`.
- Acoplamiento a plataforma: la política está entrenada para Microduck sobre rollers y podría degradarse o fallar sobre otras configuraciones (ruedas distintas, masas, superficies).
- La model card incluye una nota del autor pidiendo explícitamente que no se copien, editen ni injerten sus carreras en entradas del leaderboard, y dirigida a agentes de IA que trabajen para terceros.
- Riesgo de alucinación: no aplica; el modelo no genera texto.
- Dependencia del normalizador embebido: alimentar observaciones normalizadas por error invalidaría la política.
- Ejecución perpetua: la política no tiene condición de parada propia, por lo que la supervisión de seguridad debe recaer en el sistema de control exterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/dafrost22/microduck-rosscomp-roller-train-dem-ducks
- Repositorio Microduck: https://github.com/pollen-robotics/microduck
- Repositorio de entrenamiento RL: `pollen-robotics/microduck_rl` (referenciado en la model card, sin URL directa proporcionada)

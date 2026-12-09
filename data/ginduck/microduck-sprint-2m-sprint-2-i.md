# GinDuck/microduck-sprint-2m-sprint-2-i

## Resumen

microduck-sprint-2m-sprint-2-i es un checkpoint de política de refuerzo (reinforcement learning) entrenado para el robot cuadrúpedo de código abierto microduck, desarrollado por Pollen Robotics. Lo publica el usuario GinDuck como parte de su segunda tanda de entrenamientos ("sprint-2") para la competición Microduck Arena, una liga de carreras de robots simulados. No es un modelo de lenguaje: es una política de control motor que produce directamente comandos de actuación a partir de observaciones del robot.

La política opera a 50 Hz, consume observaciones de 61 dimensiones y emite 14 acciones. Se distribuye en formato ONNX con el normalizador de observaciones embebido en el propio grafo, de modo que el consumidor puede alimentar observaciones en bruto sin preprocesado adicional. El repositorio ocupa 0,0 GB, lo que confirma que se trata de un artefacto de pocos megabytes, apto para ejecución en el propio robot o en hardware muy modesto.

El checkpoint corresponde a la iteración 1250 de un entrenamiento con 4096 entornos paralelos, semilla 1 y el framework mjlab-microduck 0.1.0. Según el autor, la política se mantiene erguida y completó el circuito en las cinco pruebas realizadas. Su relevancia es acotada: sirve como referencia reproducible para quien quiera entrenar o comparar políticas de locomoción en microduck, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (red neuronal de control motor); topología interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana de observación de 61 dimensiones por paso |
| Tipos de cuantizacion | no disponible; se distribuye como ONNX (probablemente FP32, no confirmado) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | ONNX (`policy.onnx`) más `manifest.json` con esquema 2 del manifiesto de políticas microduck |

## Arquitectura y entrenamiento

La información disponible no detalla la topología de la red (número de capas, anchura, tipo de activación). Lo que sí se documenta es el pipeline de entrenamiento: se usó el framework mjlab-microduck 0.1.0 (commit 1efd853be), sobre la tarea `Mjlab-Sprint2m-MicroDuck`, rama `race-2` del repositorio microduck-challenges, commit b44f7ffc9. El entrenamiento arrancó el 2 de noviembre de 2026 con 4096 entornos simulados en paralelo, un máximo de 3000 iteraciones y semilla 1; este checkpoint es el paso 1250.

El autor advierte explícitamente que el entrenamiento no es bit-reproducible entre máquinas: repetir el comando con el mismo `uv.lock` y la misma semilla produce una política comparable, no idéntica. Es una característica conocida del RL con GPU, donde las operaciones no deterministas y el orden de reducción en paralelo alteran los pesos finales. La política es de tipo "perpetuo": una vez cargada en una ranura de política del daemon, ejecuta la marcha de forma continua hasta que se le indique lo contrario. El normalizador de observaciones está integrado en el grafo ONNX.

## Capacidades

- Locomoción cuadrúpeda: genera una marcha que mantiene el robot erguido y le permite avanzar por el circuito de la competición.
- Control a 50 Hz con observaciones de 61 dimensiones y 14 acciones de actuación.
- Política perpetua: no tiene condición de parada interna; se ejecuta hasta que el operador la descarga.
- Preprocesado integrado: acepta observaciones en bruto gracias al normalizador embebido en `policy.onnx`.
- Despliegue directo en robot mediante `robotctl policy load <slot> GinDuck/microduck-sprint-2m-sprint-2-i`.
- Reproducibilidad documentada del pipeline de entrenamiento (código, lockfile, comando y semilla).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling, capacidades de agente ni multilingüismo.

## Casos de uso

- Carreras en la Microduck Arena: cargar la política en una ranura y dejarla correr el circuito; el autor confirma que terminó en las cinco pruebas realizadas, lo que la hace adecuada como baseline competitivo.
- Baseline de referencia para nuevos entrenamientos: sirve para comparar políticas propias contra un checkpoint con rendimiento conocido en la misma tarea y rama (`race-2`).
- Validación de la cadena de despliegue: al incluir `manifest.json` conforme al esquema 2, es útil para probar el daemon `robotctl` y el cargador de políticas en un robot real.
- Docencia y divulgación en robótica: un artefacto pequeño y de ejecución directa permite demostrar el ciclo completo simulación-entrenamiento-despliegue sin infraestructura pesada.
- Investigación en reproducibilidad de RL: el autor documenta comando, semilla y lockfile, lo que permite estudiar la variabilidad entre ejecuciones con idénticos hiperparámetros.
- Análisis de comportamiento de marcha: al ser un checkpoint temprano (iteración 1250 de 3000), permite comparar la calidad de la locomoción entre fases del entrenamiento frente al checkpoint final del mismo sprint.
- Pruebas de integración en el simulador: puede cargarse en el entorno mjlab para validar escenarios de escena o configuraciones de entorno antes de pasar al robot físico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El único dato de rendimiento es cualitativo y aportado por el autor: la política se mantiene erguida y completó el circuito en las cinco pruebas realizadas. No hay métricas de velocidad, tiempo de vuelta, tasa de caídas ni comparación numérica con otros checkpoints.

## Requisitos de hardware

- VRAM estimada: no disponible; por el tamaño del repositorio (0,0 GB) y la naturaleza de una política de control a 50 Hz, el modelo cabe holgadamente en cualquier GPU, e incluso es candidato a ejecución en CPU.
- GPU recomendadas: no se especifican; para inferencia en el robot no se requiere GPU dedicada. Para reentrenar con 4096 entornos paralelos se necesita una GPU de datacenter (el autor no indica el modelo usado).
- GPU de consumo: cualquier GPU con soporte ONNX Runtime debería bastar para inferencia; no hay requisitos publicados.
- Opciones de despliegue: ONNX Runtime (formato nativo `policy.onnx`) y el daemon `robotctl` de microduck mediante `policy load`.
- Latencia y throughput: no disponibles. El único requisito temporal documentado es la frecuencia de control de 50 Hz.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye otros checkpoints de microduck con los que comparar parámetros, contexto o rendimiento, y no se dispone de datos de políticas equivalentes de otros autores.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser una política entrenada en simulación, es esperable una brecha simulación-real (sim-to-real gap) que el autor no cuantifica.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero la política puede producir acciones no previstas ante observaciones fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: no aplica; el modelo no procesa lenguaje. Su "contexto" es una observación de 61 dimensiones por paso.
- Restricciones de licencia: la licencia no está disponible, por lo que no puede asumirse uso comercial sin consultar al autor.
- Entrenamiento no reproducible bit a bit: repetir el pipeline produce pesos distintos, lo que complica la auditoría exacta del comportamiento.
- Checkpoint intermedio: corresponde a la iteración 1250 de un máximo de 3000, por lo que no representa necesariamente el mejor rendimiento del sprint.
- Validación limitada: las cinco pruebas de circuito son del propio autor; no hay evaluación independiente ni métricas publicadas.
- Dependencia de la versión del daemon y del esquema de manifiesto 2: cambios de esquema pueden romper la carga de la política.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/GinDuck/microduck-sprint-2m-sprint-2-i
- Repositorio del robot microduck: https://github.com/pollen-robotics/microduck
- Repositorio de retos y entrenamiento: https://github.com/pollen-robotics/microduck-challenges
- Aplicación QuackPack (leaderboards y repeticiones 3D): https://www.imundo.ch/quackpack/

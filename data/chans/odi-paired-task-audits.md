# chans/odi-paired-task-audits

## Resumen

`chans/odi-paired-task-audits` es un repositorio de artefactos (checkpoints, actores ONNX y binarios compilados en INT8) que acompaña al póster del taller NeurIPS 2026 Workshop on On-Device Intelligence, titulado "Same Policy, Different Artifacts: Paired Task Audits for On-Device Neural Control". No es un modelo de lenguaje, sino un conjunto de políticas de aprendizaje por refuerzo entrenadas con SAC (Stable-Baselines3 2.8.0) sobre la tarea FetchReach de Gymnasium-Robotics, destinadas a auditorías de control neuronal en dispositivo.

El repositorio incluye 18 checkpoints SAC entrenados (50.000 pasos de entorno cada uno, salvo un checkpoint de humo de 1.032 pasos), sus actores ONNX deterministas y artefactos INT8 compilados para Edge TPU (`.tflite`) y Hailo (`.hef`, `.har`), variando el conjunto de calibración empleado. Su relevancia reside en que permite reproducir comparativas entre artefactos derivados de la misma política, un problema poco cubierto en la literatura de despliegue en hardware especializado.

La política usa un actor y críticos con dos capas ocultas de 256 unidades y activación ReLU, con observación de 13 valores y acción de 4 valores. El tamaño del repositorio es de 0,1 GB y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Actor-crítico SAC (Stable-Baselines3 2.8.0), MLP con dos capas ocultas de 256 unidades y ReLU |
| Parametros totales | No disponible (no se indica el recuento; el repositorio pesa 0,1 GB en total) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (política de RL; observación de 13 valores, acción de 4) |
| Tipos de cuantizacion | INT8 completo (Edge TPU `.tflite`), Hailo `.hef`/`.har`; ONNX en FP32 |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.zip` (checkpoint SB3), `.onnx` (opset 17), `.tflite`, `.hef`, `.har` |

## Arquitectura y entrenamiento

Se trata de un agente SAC (Soft Actor-Critic) de Stable-Baselines3 2.8.0 sobre PyTorch 2.12.0 y Python 3.12.3, entrenado en CPU. El actor y los dos críticos comparten una arquitectura MLP con dos capas ocultas de 256 unidades y activación ReLU. La observación tiene 13 valores y la acción 4 valores, correspondientes a la tarea FetchReach de Gymnasium-Robotics (los checkpoints de `fresh_policy_decision_v1` registran el identificador `FetchReachDense-v4` y los ajustes completos en el campo `aep_training_contract`).

Cada checkpoint se entrenó durante 50.000 pasos de entorno (el archivo de humo, 1.032 pasos) y corresponde al checkpoint final, no al mejor observado. Cada archivo `.zip` contiene los pesos de la política, los tres estados de optimizador y los metadatos de SB3, sin búfer de repetición. El actor ONNX es determinista, con la capa `tanh` final, exportado con opset 17, entrada `observation` de forma `[1, 13]` y salida `action` de forma `[1, 4]`, con operadores `Gemm`, `Relu`, `Tanh`, `Add`, `Mul` y `Constant`. Los artefactos INT8 se compilan con el compilador de Hailo Dataflow y para Edge TPU, variando el conjunto de calibración (hasta ocho variantes en E20 y tres por semilla en E23).

## Capacidades

- Control continuo de un agente robótico en la tarea FetchReach (observación de 13 valores, acción de 4 valores).
- Inferencia determinista mediante el actor ONNX exportado (sin muestreo estocástico).
- Ejecución en hardware especializado: Edge TPU (`.tflite` INT8) y Hailo (`.hef`).
- Auditoría comparativa de artefactos: permite evaluar el efecto del conjunto de calibración sobre el rendimiento de la política compilada.
- Carga directa con Stable-Baselines3 (`SAC.load`) y ejecución con ONNX Runtime.
- No dispone de generación de texto, razonamiento, código, visión, tool calling, capacidades multilingües ni modo de pensamiento.

## Casos de uso

- Auditoría de calibración en Edge TPU: comparar las ocho variantes de calibración de E20 (`episode_head`, `episode_tail`, `even_episodes`, `odd_episodes`, `fixed_random`, `phase_early`, `phase_middle`, `phase_late`) para medir cómo afecta cada conjunto al rendimiento de la política INT8 en la tarea FetchReach.
- Validación cruzada entre semillas: usar los ocho checkpoints de E23 (semillas 9510 a 9517) y sus tres conjuntos de calibración para estudiar la variabilidad del rendimiento entre políticas entrenadas de forma independiente.
- Despliegue en Hailo: emplear los `.hef` y `.har` compilados para integrar la política en un acelerador Hailo y reproducir el flujo de compilación del compilador Dataflow.
- Reproducción de resultados del póster: cargar los checkpoints con `SAC.load` y los actores ONNX con ONNX Runtime para replicar las mediciones publicadas en el taller ODI.
- Integración en pipelines de robótica simulada: ejecutar el actor ONNX sobre observaciones de 13 valores en un bucle de control con Gymnasium-Robotics (`FetchReachDense-v4`).
- Pruebas de humo en CI: utilizar el checkpoint de 1.032 pasos y los dos `.hef` de `smoke_bundle_v1` como pruebas rápidas de carga e inferencia en los tests del proyecto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; el actor es un MLP de dos capas de 256 unidades con entrada de 13 valores y salida de 4, por lo que cabe holgadamente en cualquier GPU consumer y también en CPU.
- GPU recomendadas: no se especifican; el entrenamiento se realizó en CPU. Para inferencia basta con CPU o con aceleradores Edge TPU/Hailo.
- Cabe en GPU consumer: sí, en cualquier GPU consumer moderna (el modelo es de tamaño muy reducido).
- Opciones de despliegue: Stable-Baselines3 (`SAC.load`), ONNX Runtime (opset 17), Edge TPU (`.tflite` INT8), Hailo Dataflow Compiler (`.hef`).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la información disponible; se trata de un repositorio de políticas SAC para una tarea concreta de Gymnasium-Robotics, sin alternativas de referencia indicadas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, visión ni tool calling.
- La tarea es específica (FetchReach de Gymnasium-Robotics) con observación de 13 valores y acción de 4; no es transferible a otras tareas sin reentrenamiento.
- Los checkpoints corresponden al estado final del entrenamiento, no al mejor observado, por lo que su rendimiento puede no ser óptimo.
- El archivo de humo de 1.032 pasos no es una política entrenada y solo sirve para pruebas.
- Cada `.har` registra la ruta absoluta de la máquina de compilación a su ONNX de origen, lo que puede afectar a la reproducibilidad en otras máquinas.
- Los artefactos INT8 dependen del conjunto de calibración empleado; el rendimiento puede variar entre variantes.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- No se dispone de información sobre sesgos, alucinación ni cobertura idiomática (no aplica a este tipo de modelo).

## Enlaces

- Hugging Face: https://huggingface.co/chans/odi-paired-task-audits
- Paper y revisiones (OpenReview): https://openreview.net/forum?id=gvQyNdXzRc
- Página del proyecto: https://kcsgoodboy.github.io/projects/paired-task-audits-on-device/
- Código y registros (GitHub): https://github.com/goodboychan/odi-paired-task-audits

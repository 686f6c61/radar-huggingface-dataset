# ChenyuanC/MemorybeforeGoal

## Resumen

MemorybeforeGoal es una colección de checkpoints de modelos visión-lenguaje-acción (VLA) para robótica humanoide, publicada por Chenyuan Chen y colaboradores (Ran Ding, Lechen Zhang, Zewen He, Yoshihiko Nakamura) en el repositorio ChenyuanC/MemorybeforeGoal. Acompaña al artículo *Memory before Goal: Role of Pre-History Memory for Humanoid Loco-Manipulation* (arXiv:2610.31166) y su objetivo es estudiar cómo la memoria del pre-historial de observaciones mejora la manipulación locomotora en humanoides.

El artefacto principal es WholeBodyMem, un modelo construido sobre el backbone Psi0 (USC-PSI-Lab/psi-model), que a su vez se apoya en Qwen3-VL-2B. El repositorio incluye también los checkpoints del baseline Psi0 ajustado por tarea, lo que permite reproducir las comparaciones del paper. Los checkpoints están organizados por tarea en tres familias: `memory` (tareas de memoria como BlinkPad, TouchPad, LitLamp o ShellGame), `simple` (las 14 tareas SIMPLE, de T1_XMovePick a T14_BendPick) y `real` (tareas reales en el humanoide Unitree G1: TrashBag, RememberChip, CafeA-C, ChipCart).

La relevancia actual es doble: por un lado aborda un problema abierto en VLA para humanoides, la integración de memoria temporal en políticas de cuerpo completo; por otro, publica checkpoints y datasets bajo licencia Apache 2.0, lo que facilita su reutilización en investigación y prototipos. El repo pesa 330,1 GB, lo que refleja la acumulación de múltiples checkpoints por tarea más que un único modelo de gran tamaño.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VLA (visión-lenguaje-acción) basada en Psi0, con backbone Qwen3-VL-2B y componente de memoria de pre-historial (WholeBodyMem); detalles internos completos no disponibles |
| Parámetros totales | no disponible (el backbone es Qwen3-VL-2B; el total del modelo VLA no se especifica) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo orientado a instrucciones y percepción visual en robótica) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería lerobot) |
| Tamaño del repositorio | 330,1 GB (múltiples checkpoints por tarea) |
| Modelo base | USC-PSI-Lab/psi-model (Qwen3-VL-2B) |
| Plataforma robótica objetivo | Unitree G1 (humanoide) |

## Arquitectura y entrenamiento

La arquitectura es un modelo visión-lenguaje-acción que parte de Psi0, cuyo backbone es Qwen3-VL-2B. Sobre esa base, WholeBodyMem incorpora un mecanismo de memoria del pre-historial de observaciones que, según la premisa del paper, condiciona la política de manipulación locomotora con información de estados anteriores en lugar de depender únicamente del objetivo actual. El repositorio no detalla la implementación interna de ese módulo de memoria ni el número exacto de capas o dimensiones del cabezal de acción.

El entrenamiento combina datos simulados y reales. Los datasets simulados son HuMeGo-Sim-BlinkPad, TouchPad, FlashPad, LitLamp, HideMug y ShellGame; los reales son HuMeGo-Real-TrashBag, RememberChip, CafeA, CafeB, CafeC y ChipCart, además del dataset base USC-PSI-Lab/psi-data. Los checkpoints se publican como ajustes finos por tarea (fine-tuning per task) tanto para WholeBodyMem como para el baseline Psi0. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta de las trayectorias ni si se emplearon técnicas de RLHF o DPO; tampoco hay datos sobre decodificación especulativa o atención lineal.

## Capacidades

- Percepción visual y comprensión de lenguaje para generar acciones motoras en un humanoide (visión-lenguaje-acción).
- Manipulación locomotora de cuerpo completo: el modelo produce políticas que coordinan desplazamiento y manipulación en el Unitree G1.
- Memoria de pre-historial: uso de observaciones pasadas para resolver tareas que dependen de estados previos (por ejemplo, recordar la posición de un objeto o el estado de un interruptor).
- Ejecución de tareas de memoria específicas: BlinkPad, TouchPad, FlashPad, LitLamp, HideMug y ShellGame.
- Ejecución de las 14 tareas SIMPLE (T1_XMovePick a T14_BendPick), que cubren habilidades locomotoras y de picking.
- Ejecución de tareas reales en entorno de cafetería y manipulación de objetos (CafeA, CafeB, CafeC, ChipCart, TrashBag, RememberChip).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad de lenguaje general; el razonamiento multi-paso se manifiesta solo en la ejecución de políticas con memoria.
- Capacidades multilingües: no disponible.
- Capacidades especiales (thinking mode, visión, audio): visión integrada en el pipeline VLA; no se documentan thinking mode ni audio.

## Casos de uso

- Investigación en memoria para VLA: utilizar los checkpoints `wholebodymem/memory/*` para reproducir los experimentos de la Tabla III del paper y analizar cómo el pre-historial mejora el éxito en tareas dependientes de estado previo.
- Benchmark de manipulación locomotora en simulación: emplear los checkpoints `wholebodymem/simple/*` sobre las 14 tareas SIMPLE para comparar políticas de cuerpo completo en un conjunto estandarizado.
- Despliegue en Unitree G1 real: usar los checkpoints `wholebodymem/real/*` (CafeA-C, ChipCart, TrashBag, RememberChip) como punto de partida para tareas de manipulación en entornos de servicio.
- Baseline para nuevas arquitecturas: los checkpoints `baselines/psi0/*` permiten medir la ganancia de cualquier propuesta frente a Psi0 ajustado por tarea en las mismas condiciones.
- Automatización de tareas de recogida y clasificación: la tarea ChipCart y TrashBag sirven como referencia para pipelines de recogida de objetos en almacén o limpieza.
- Evaluación de robustez de políticas con memoria: comparar el rendimiento en tareas de memoria (ShellGame, HideMug) frente a tareas simples para cuantificar la contribución del módulo de memoria.
- Formación y prototipado en robótica: al estar bajo Apache 2.0, los checkpoints pueden integrarse en cursos, laboratorios y pruebas internas de integración con lerobot.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio remite a las Tablas I, III y V del paper (arXiv:2610.31166) para los resultados de las tareas SIMPLE, de memoria y reales, respectivamente, pero los valores numéricos no se incluyen en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, el backbone Qwen3-VL-2B en precisión completa requiere del orden de 4-6 GB solo para los pesos del backbone, a lo que hay que sumar el cabezal de acción y el módulo de memoria; el total exacto no se documenta.
- GPU recomendadas: no disponibles. Para un VLA de este tamaño, una GPU con 16-24 GB (RTX 4090, A5000, L4) sería suficiente para inferencia en FP16/BF16; para entrenamiento o ajuste fino se recomiendan A100 o H100.
- ¿Cabe en GPU de consumo? Probablemente sí en GPUs de 16 GB o más con cuantización o precisión reducida, pero no hay confirmación en la información disponible.
- Opciones de despliegue: la librería declarada es lerobot; el código de inferencia, entrenamiento y despliegue está en github.com/crystalccy1/MemoryBeforeGoal. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI para este modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Memoria temporal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MemorybeforeGoal (WholeBodyMem) | no disponible (backbone Qwen3-VL-2B) | no disponible | Sí, pre-historial explícito | Apache 2.0 | Hugging Face + código |
| Psi0 (USC-PSI-Lab/psi-model) | no disponible (backbone Qwen3-VL-2B) | no disponible | No documentada | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B | 2B | no disponible en esta ficha | No aplica (modelo VLM) | Apache 2.0 | Hugging Face |

La comparación directa con otros VLA para humanoides (por ejemplo, familias basadas en RT-2 o OpenVLA) no está disponible en la información proporcionada; no se aportan datos de rendimiento que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo; al ser un modelo robótico, los sesgos relevantes serían los de los datasets de demostración, no analizados en la model card.
- Riesgo de alucinación en la generación de lenguaje: no evaluado; el foco del modelo es la acción motora, pero el backbone VLM puede producir texto no verificado.
- Limitaciones de contexto e idioma: no se especifican la ventana de contexto ni los idiomas soportados.
- Los checkpoints son ajustes finos por tarea: no hay un modelo único generalista; es necesario seleccionar el checkpoint correspondiente a cada tarea, lo que complica el despliegue en producción.
- El tamaño del repositorio (330,1 GB) implica costes de almacenamiento y descarga considerables; conviene descargar solo las carpetas necesarias con `--include`.
- El modelo está diseñado para el Unitree G1 y para entornos de simulación y cafetería concretos; la transferencia a otros robots o entornos no está validada en la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Psi0 y de Qwen3-VL-2B; conviene revisar las licencias de los datasets empleados.
- No hay métricas publicadas de latencia ni de tasa de éxito en la model card; cualquier afirmación de rendimiento en producción debe validarse contra el paper y con pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ChenyuanC/MemorybeforeGoal
- Modelo base Psi0: https://huggingface.co/USC-PSI-Lab/psi-model
- Código: https://github.com/crystalccy1/MemoryBeforeGoal
- Paper: https://arxiv.org/abs/2610.31166
- Colección de datasets HuMeGo: https://huggingface.co/collections/ChenyuanC/humego-6ada5cbea74d4cc678c91c68

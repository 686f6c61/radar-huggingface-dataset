# Jinyu220/GazeSpike-WAM

## Resumen

GazeSpike-WAM (Spiking Gaze-Gated Dual-Object World-Action Model) es un modelo de política visuomotora para manipulación robótica bimanual, desarrollado por Jinyu Zou (usuario Jinyu220 en Hugging Face), con código disponible en el repositorio GitHub JinyuZou/GazeSpike-WAM. El modelo combina un world model con una política de acción, empleando redes neuronales de picos (spiking neural networks, SNN) y un mecanismo de "gaze gating" de doble objeto, junto con flow matching para la generación de acciones. Está diseñado específicamente para el benchmark AV-ALOHA de manipulación bimanual con visión activa.

El repositorio de Hugging Face contiene los checkpoints preentrenados oficiales para las seis tareas del benchmark AV-ALOHA: cube_transfer, pour_test_tube, thread_needle, slot_insertion, hook_package y peg_insertion. Cada checkpoint ocupa aproximadamente 692 MB e incluye los pesos EMA ya aplicados en el `trainable_state_dict`, mientras que el backbone congelado DINOv2-B/14 se carga automáticamente en tiempo de ejecución. Los checkpoints están pensados para ser usados directamente con el script `scripts/eval.py` del repositorio de código.

La relevancia del modelo radica en su enfoque híbrido: integra un world model con SNN para la predicción de dinámica, visión activa mediante gaze gating y una política de acción basada en flow matching, todo orientado a tareas de manipulación bimanual con cámaras de muñeca. El modelo reporta resultados de evaluación en tres regímenes (in-distribution, OOD con distractores y OOD con iluminación variable) sobre 50 rollouts por régimen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | World-Action Model con Spiking Neural Network (SNN), gaze-gated dual-object, flow matching para acciones; backbone visual DINOv2-B/14 congelado |
| Parametros totales | no disponible (checkpoint de ~692 MB con pesos EMA aplicados; el backbone DINOv2-B/14 se carga por separado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en PyTorch float, sin variantes cuantizadas publicadas) |
| Idiomas soportados | no aplica (modelo visuomotor, no lingüístico) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`checkpoint.pt` + `config.json`) |

## Arquitectura y entrenamiento

GazeSpike-WAM es un modelo world-action que combina un world model basado en redes neuronales de picos (SNN) con una política visuomotora. La arquitectura incorpora un mecanismo de "gaze gating" de doble objeto que permite al modelo atender selectivamente a objetos relevantes en la escena, y emplea flow matching para generar trayectorias de acción continuas. El backbone visual es DINOv2-B/14, que se mantiene congelado y se carga automáticamente en tiempo de ejecución. Los checkpoints publicados incluyen los pesos EMA (exponential moving average) ya integrados en el `trainable_state_dict`.

El entrenamiento se realizó sobre las seis tareas del benchmark AV-ALOHA en simulación (cube_transfer, pour_test_tube, thread_needle, slot_insertion, hook_package y peg_insertion), usando los datasets iantc104/av_aloha_sim_* correspondientes. Los checkpoints disponibles corresponden a los pasos 25.000 y 30.000 de entrenamiento según la tarea. La model card menciona un componente de "Closed-Loop SNN WM Skip" con resultados de ablación, lo que sugiere que el world model de SNN se evalúa en modo closed-loop con saltos (skip) en la predicción. No se dispone de información detallada sobre el número total de tokens de entrenamiento, la composición exacta del dataset ni si se empleó RLHF o DPO (no aplicable en este dominio).

## Capacidades

- Manipulación robótica bimanual: ejecuta políticas visuomotoras para tareas de transferencia de cubos, vertido en tubo de ensayo, enhebrado de aguja, inserción de piezas en ranuras, empaquetado con gancho e inserción de clavijas.
- Visión activa: el mecanismo de gaze gating permite atender selectivamente a objetos relevantes, relevante para escenarios con múltiples objetos o distractores.
- World modeling: predice la dinámica del entorno mediante un world model basado en SNN, evaluado en modo closed-loop.
- Robustez a condiciones OOD: evaluación específica frente a distractores visuales y cambios de iluminación.
- Generación de acciones continuas mediante flow matching.
- No soporta tool calling, function calling, agentes multi-step lingüísticos ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general, audio ni otras capacidades fuera del dominio visuomotor robótico.

## Casos de uso

- Manipulación bimanual en simulación: el modelo ejecuta políticas para las seis tareas AV-ALOHA, permitiendo evaluar y comparar algoritmos de imitación en un benchmark estandarizado con 50 rollouts por régimen.
- Investigación en world models con SNN: sirve como referencia para estudiar la eficacia de redes de picos en la predicción de dinámica y su impacto en el rendimiento de políticas visuomotoras (ablación "Closed-Loop SNN WM Skip").
- Estudio de visión activa: el gaze gating de doble objeto permite investigar cómo la atención selectiva mejora la robustez frente a distractores en escenas con múltiples objetos.
- Evaluación de robustez OOD: los checkpoints permiten reproducir los regímenes OOD-Distractors y OOD-Lighting, útil para medir la generalización de políticas ante cambios de iluminación y objetos distractores.
- Benchmarking de políticas visuomotoras: al estar integrado con `scripts/eval.py`, se puede usar como baseline frente a otras políticas en las mismas tareas AV-ALOHA.
- Desarrollo de pipelines de evaluación closed-loop: el formato de checkpoints (con EMA aplicado y DINOv2 cargado en runtime) facilita la integración en pipelines de evaluación reproducibles con MuJoCo (MUJOCO_GL=egl).
- Transferencia a robótica real (potencial): aunque los checkpoints son de simulación, el enfoque de world-action model con visión activa es relevante para experimentos de sim-to-real, si bien no se reportan resultados en hardware real en la información disponible.

## Benchmarks y rendimiento

Resultados de la model card (50 rollouts por régimen, `start_seed=42`):

| Tarea | ID @ 30k | OOD-Distractors @ 30k | OOD-Lighting @ 30k | Best ID | Best OOD-Distractors | Closed-Loop SNN WM Skip |
|---|---:|---:|---:|---:|---:|---:|
| cube_transfer | 100.0% | 80.0% | 96.0% | 100.0% | 80.0% | 71.5% – 75.4% |
| pour_test_tube | 74.0% | 38.0% | 14.0% | 76.0% (@25k) | 38.0% | 63.1% – 69.5% |
| thread_needle | 82.0% | 78.0% | 54.0% | 82.0% | 78.0% | 63.4% – 66.0% |
| slot_insertion | 70.0% | 66.0% | 46.0% | 70.0% | 66.0% | 61.6% – 65.1% |
| hook_package | 56.0% | 40.0% | 16.0% | 56.0% | 56.0% (@25k) | 69.2% – 72.2% |
| peg_insertion | 22.0% | 30.0% | 20.0% | 26.0% (@25k) | 30.0% | 71.9% – 74.4% |
| Media 6 tareas | 67.3% | 55.3% | 41.0% | 68.3% | 58.0% | 68.3% |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint ocupa ~692 MB por tarea, más el backbone DINOv2-B/14 (~86 M de parámetros) cargado en runtime. La VRAM total depende del tamaño de las imágenes y del batch, no especificado.
- GPU recomendadas: no disponible en la información proporcionada. La evaluación se ejecuta con `--gpu 0` y `MUJOCO_GL=egl`, lo que sugiere una GPU con soporte EGL para renderizado MuJoCo.
- ¿Cabe en GPU consumer? No confirmado; dado el tamaño del checkpoint (~692 MB) y el backbone DINOv2-B/14, es plausible que quepa en GPUs consumer con suficiente VRAM, pero no se aportan datos concretos.
- Opciones de despliegue: PyTorch con el repositorio GazeSpike-WAM (`pip install -e .`), evaluación mediante `scripts/eval.py` con MuJoCo. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este dominio).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos de comparación con otros modelos en la información proporcionada. El modelo está orientado al benchmark AV-ALOHA, y la model card no incluye comparaciones con políticas alternativas. Los únicos datos comparativos internos son las ablaciones de "Closed-Loop SNN WM Skip" frente al rendimiento completo, ya recogidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Modelo de dominio específico: solo es aplicable a manipulación robótica bimanual en las seis tareas AV-ALOHA; no es un modelo de lenguaje ni de propósito general.
- Entrenado en simulación: los checkpoints corresponden a entornos simulados (AV-ALOHA sim); no se reportan resultados en robots reales, por lo que el rendimiento sim-to-real es desconocido.
- Rendimiento desigual entre tareas: la precisión ID varía desde 100% en cube_transfer hasta 22% en peg_insertion, lo que indica que algunas tareas están lejos de ser resueltas.
- Degradación severa en OOD-Lighting: la media cae del 67.3% (ID) al 41.0% (OOD-Lighting), con casos extremos como pour_test_tube (14%) y hook_package (16%).
- Número limitado de checkpoints: solo se publican los pasos 25.000 y 30.000 según la tarea, lo que limita el análisis de curvas de entrenamiento.
- Sin información sobre sesgos: al ser un modelo visuomotor, los sesgos relevantes serían de percepción visual (iluminación, oclusión, distractores), ya evidenciados por la caída en OOD.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el world model puede generar predicciones de dinámica inexactas en escenarios fuera de distribución.
- Licencia MIT: permite uso comercial y modificación, pero el backbone DINOv2-B/14 tiene su propia licencia (no especificada en la información disponible) que debe verificarse por separado.
- Dependencia de MuJoCo y EGL: la evaluación requiere configuración específica (`MUJOCO_GL=egl`), lo que puede complicar el despliegue en entornos sin soporte gráfico.

## Enlaces

- Hugging Face: https://huggingface.co/Jinyu220/GazeSpike-WAM
- Repositorio de código: https://github.com/JinyuZou/GazeSpike-WAM
- Dataset cube_transfer: https://huggingface.co/datasets/iantc104/av_aloha_sim_cube_transfer
- Dataset pour_test_tube: https://huggingface.co/datasets/iantc104/av_aloha_sim_pour_test_tube
- Dataset thread_needle: https://huggingface.co/datasets/iantc104/av_aloha_sim_thread_needle
- Dataset slot_insertion: https://huggingface.co/datasets/iantc104/av_aloha_sim_slot_insertion
- Dataset hook_package: https://huggingface.co/datasets/iantc104/av_aloha_sim_hook_package
- Dataset peg_insertion: https://huggingface.co/datasets/iantc104/av_aloha_sim_peg_insertion

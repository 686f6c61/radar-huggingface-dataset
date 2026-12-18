# ksaraaaaa/cup-stacking-dp-iter2

## Resumen

`ksaraaaaa/cup-stacking-dp-iter2` es un modelo de política de difusión (Diffusion Policy) para robótica, entrenado con la librería LeRobot de Hugging Face para la tarea de apilado de vasos (cup stacking) en un entorno de simulación Isaac Lab. Lo desarrolla el usuario `ksaraaaaa` como parte de un proyecto de curso de Physical AI 2026 (Group 3), y el repositorio incluye no solo los pesos del modelo sino también los checkpoints intermedios, los registros de entrenamiento, los rollouts de evaluación en Isaac Sim y los datos de verificación de cobertura del dataset.

El modelo emplea una arquitectura de difusión DDPM con un backbone visual ResNet-18 y un total de 266,8 millones de parámetros, entrenado sobre 402 episodios y 311.550 fotogramas del dataset `Raymond0330/cup_stacking_iter2`. Se entrenó durante 100.000 pasos en una única RTX 4090 (24 GB de VRAM) en algo menos de 11,5 horas, con un loss final de 0,001. El checkpoint `080000` alcanza una tasa de éxito del 70,0% (35/50 episodios) en evaluación con un solo entorno, lo que lo convierte en el punto de convergencia óptimo de esta iteración.

Su relevancia es acotada pero clara: es un ejemplo reproducible y bien documentado de un pipeline completo de aprendizaje por imitación para manipulación robótica, con trazabilidad de checkpoints, análisis de fallos por entorno y verificación de cobertura de datos. Resulta útil para investigadores que quieran replicar o auditar un flujo de trabajo de Diffusion Policy en LeRobot/Isaac Lab.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Policy (DDPM) con backbone visual ResNet-18; LeRobot `diffusion` |
| Parametros totales | 266,8 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de robótica; horizonte de acción de 16 pasos, 2 pasos de observación) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (librería `lerobot`); repo de 5,3 GB con checkpoints de 020k a 100k |

## Arquitectura y entrenamiento

El modelo es una Diffusion Policy clásica: un DDPM con 100 pasos de difusión que predice secuencias de acción de horizonte 16 a partir de 2 pasos de observación, ejecutando 8 pasos de acción por inferencia. El backbone visual es una ResNet-18 que procesa las observaciones de cámara del entorno. Los hiperparámetros principales son: batch size 32, 100.000 pasos de entrenamiento, optimizador Adam con learning rate 1e-4, betas [0,95, 0,999], weight decay 1e-6, grad clip 10,0 y scheduler coseno con 500 pasos de warmup. Se entrenó con `use_amp=false` y `PYTORCH_CUDA_ALLOC_CONF=expandable_segments:True` para evitar fragmentación de memoria en la RTX 4090.

El entrenamiento se realizó sobre el dataset `Raymond0330/cup_stacking_iter2` (versión fijada en `807daaba2547110d732870ba279e9cc955392179`), compuesto por 402 episodios y 311.550 fotogramas. El loss descendió de 0,638 en el paso 200 a 0,001 en el paso 100.000 (10,27 épocas), con una velocidad estable de ~2,45 pasos por segundo. No se documenta uso de RLHF, DPO ni técnicas de refuerzo; es aprendizaje por imitación puro supervisado sobre demostraciones. Como innovación destacable, el repositorio incluye un análisis sistemático de la discrepancia de evaluación con `num_envs=4` (sesgo hacia `env_0`) que motivó repetir todas las evaluaciones con `num_envs=1` como referencia formal.

## Capacidades

- Control robótico de manipulación para la tarea específica de apilado de vasos (cup stacking) en simulación Isaac Lab.
- Aprendizaje por imitación a partir de demostraciones visuales: predice secuencias de acción de horizonte 16 usando observaciones de cámara.
- Generación de trayectorias de acción multimodales mediante difusión (DDPM con 100 pasos), lo que permite capturar la multimodalidad de las demostraciones.
- No dispone de generación de texto, razonamiento, código, matemáticas ni capacidades multilingües.
- No soporta tool calling, function calling ni razonamiento multi-paso en el sentido de agentes LLM.
- Capacidad especial: checkpoints intermedios cada 20.000 pasos con evaluación de rollout documentada, lo que permite seleccionar el punto de convergencia óptimo (080000).

## Casos de uso

- Investigación en aprendizaje por imitación robótica: el modelo sirve como referencia reproducible para estudiar curvas de convergencia de Diffusion Policy en tareas de manipulación, gracias a los logs de loss, grad norm y learning rate por paso.
- Benchmark de pipelines LeRobot + Isaac Lab: permite validar la integración entre la librería LeRobot y el simulador Isaac Sim con renderizado headless y Vulkan, usando los scripts y logs incluidos en el repositorio.
- Análisis de sesgo de evaluación en entornos paralelos: el repositorio documenta el fenómeno de concentración de éxitos en `env_0` con `num_envs=4`, útil como caso de estudio metodológico para diseñar evaluaciones fiables en simulación.
- Selección de checkpoints en producción simulada: la tabla de éxito por checkpoint (0% en 020k, 48% en 040k, 50% en 060k, 70% en 080k, 58% en 100k) permite ilustrar estrategias de early stopping y selección de modelo en tareas de robótica.
- Verificación de cobertura de datasets: el repositorio incluye datos de verificación (`stores/cup_stacking_iter2/`) con cobertura 9/9 en `object_pose` e `image_augmentation` y 50/50 en distribución, aplicable como plantilla para auditar la calidad de datasets de demostración.
- Docencia y proyectos de curso: el material (pesos, logs, rollouts JSONL, configuración de entrenamiento) está pensado para ser reutilizado en cursos de Physical AI o robótica, permitiendo a estudiantes reproducir el entrenamiento completo en una sola GPU consumer.

## Benchmarks y rendimiento

Los únicos datos de rendimiento disponibles son los rollouts de evaluación en Isaac Sim con `num_envs=1`, `eval_rounds=50`, `seed=42`:

| Checkpoint | Éxitos / total | Tasa de éxito |
|---|---:|---:|
| 020000 | 0 / 50 | 0,0% |
| 040000 | 24 / 50 | 48,0% |
| 060000 | 25 / 50 | 50,0% |
| 080000 | 35 / 50 | 70,0% |
| 100000 | 29 / 50 | 58,0% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no es un modelo de lenguaje. Tampoco hay comparación con otros modelos de Diffusion Policy en la información proporcionada.

## Requisitos de hardware

- Entrenamiento: una NVIDIA GeForce RTX 4090 (24 GB de VRAM) durante 11 h 23 min 39 s para 100.000 pasos, con `use_amp=false` y `expandable_segments:True` para evitar OOM por fragmentación.
- Inferencia: no se especifica VRAM exacta de inferencia; el modelo tiene 266,8 M de parámetros (≈1,07 GB en fp32, ≈0,53 GB en fp16), por lo que cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: RTX 4090 para entrenamiento; para inferencia en simulación, cualquier GPU con soporte Vulkan y suficiente VRAM para Isaac Sim (no se detalla el mínimo).
- Cabe en GPU consumer: sí, el entrenamiento completo se realizó en una RTX 4090.
- Opciones de despliegue: LeRobot (`lerobot`), con evaluación mediante Isaac Sim headless + Vulkan (`--enable_cameras --headless`). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: entrenamiento a ~2,45 pasos/s; no se documenta latencia de inferencia ni throughput de rollout.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. No obstante, por categoría (Diffusion Policy para manipulación robótica en LeRobot), las alternativas habituales serían otras políticas de LeRobot (ACT, TDMPC, VQ-BeT) y variantes de Diffusion Policy de otros proyectos; no obstante, no hay datos de rendimiento de esas alternativas en la información disponible para establecer una comparación cuantitativa.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ksaraaaaa/cup-stacking-dp-iter2` | 266,8 M | No aplica | 70,0% éxito (080000, num_envs=1) | No disponible | Hugging Face |
| Alternativas de LeRobot (ACT, TDMPC, etc.) | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Tarea extremadamente específica: el modelo solo está entrenado para apilar vasos en el entorno de simulación Isaac Lab; no generaliza a otras tareas de manipulación sin reentrenamiento.
- Licencia no disponible: no se especifica licencia, por lo que el uso comercial y la redistribución deben tratarse con cautela hasta que el autor la declare.
- Sin capacidades de lenguaje: no es un modelo de texto; no debe evaluarse con benchmarks de LLM ni usarse para tareas de NLP.
- Riesgo de sobreajuste al entorno de simulación: los resultados (70% de éxito) se obtienen en simulación con `seed=42` y `num_envs=1`; no hay evidencia de transferencia a robot real (sim-to-real no documentado).
- Sensibilidad al checkpoint: el rendimiento no es monótono con el entrenamiento (70% en 080k frente a 58% en 100k), por lo que usar el checkpoint final sin selección previa puede degradar el resultado.
- Sesgo de evaluación con entornos paralelos: con `num_envs=4` los éxitos se concentran en `env_0`, lo que infravalora el rendimiento real; cualquier evaluación debe hacerse con `num_envs=1` o corregir el sesgo.
- Dependencia de Isaac Sim y Vulkan: la evaluación requiere un stack gráfico específico (headless + Vulkan), lo que limita la portabilidad del pipeline.
- Repositorio de 5,3 GB: incluye múltiples checkpoints y logs, lo que puede ser pesado para descarga y almacenamiento.
- Documentación mayoritariamente en chino tradicional: puede dificultar la adopción por parte de equipos que no lean ese idioma.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ksaraaaaa/cup-stacking-dp-iter2
- Dataset de entrenamiento: https://huggingface.co/datasets/Raymond0330/cup_stacking_iter2
- Registro de entrenamiento en W&B: https://wandb.ai/pai-group3/physical-ai26-course-project-group3/runs/6y87r9bc
- Repositorio de LeRobot: https://github.com/huggingface/lerobot
- Isaac Lab (NVIDIA): https://github.com/isaac-sim/IsaacLab

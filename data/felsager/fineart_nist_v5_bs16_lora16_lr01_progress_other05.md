# felsager/fineart_nist_v5_bs16_lora16_lr01_progress_other05

## Resumen

FineART-VLA es una política robótica de extremo a extremo desarrollada por Scale AI y Hugging Face que extiende el modelo π₀.₅ con una cabeza de lenguaje entrenada. El modelo predice en lenguaje su siguiente subtarea (System 2) y la ejecuta mediante un experto de acciones con flow matching (System 1), empleando *knowledge insulation* para proteger el VLM preentrenado. Se entrenó con *mid-training* sobre el dataset bimanual FineART, densamente anotado con subtareas.

El checkpoint concreto `fineart_nist_v5_bs16_lora16_lr01_progress_other05` es un ajuste fino de `lerobot/pi05_base` realizado por el usuario felsager sobre el dataset `felsager/isaac_nist_v5`, orientado a tareas de ensamblaje mecánico (engranajes y clavijas) con un robot `ur5e_hand_e` y dos cámaras (top y wrist). Es relevante porque muestra la aplicación práctica del paradigma VLA (Vision-Language-Action) jerárquico a tareas industriales de precisión, con un pipeline reproducible mediante LeRobot.

El modelo tiene 4.163.020.561 parámetros y un tamaño de repositorio de 192 GB, lo que refleja los checkpoints intermedios del entrenamiento. Está publicado bajo licencia Gemma y su uso principal es la inferencia y el entrenamiento de políticas robóticas con LeRobot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (Vision-Language-Action) jerárquica: VLM extendido con cabeza de lenguaje (System 2) y experto de acciones con flow matching (System 1) |
| Parametros totales | 4.163.020.561 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

FineART-VLA se construye sobre π₀.₅ y añade una cabeza de lenguaje entrenada que predice el siguiente subtarea en texto (System 2), mientras que un experto de acciones basado en flow matching ejecuta el movimiento (System 1). La técnica de *knowledge insulation* protege el VLM preentrenado durante el ajuste, evitando el olvido catastrófico de las capacidades lingüísticas y visuales. El modelo se sometió a *mid-training* sobre el dataset bimanual FineART, con anotaciones densas de subtareas.

Este checkpoint concreto se ajustó desde `lerobot/pi05_base` durante 30.000 pasos con batch size 16, optimizador AdamW, learning rate 5e-05 y semilla 0, usando LeRobot 0.6.2. El dataset de entrenamiento `felsager/isaac_nist_v5` contiene 2.300 episodios y 1.816.651 frames a 30 FPS, con cinco tareas de ensamblaje: engranaje mediano, clavija cuadrada grande, clavija redonda grande, engranaje grande y engranaje pequeño. El nombre del checkpoint sugiere el uso de LoRA con rango 16 y una ponderación de 0,05 para la pérdida de progreso/subtarea.

## Capacidades

- Predicción del siguiente subtarea en lenguaje (System 2) y ejecución motora con flow matching (System 1).
- Control robótico de extremo a extremo a partir de observaciones visuales (cámaras top y wrist) y estado proprioceptivo de 10 dimensiones.
- Generación de acciones de 10 dimensiones para el robot `ur5e_hand_e`.
- Ejecución de tareas de ensamblaje mecánico: engranajes de varios tamaños y clavijas cuadradas y redondas.
- Soporte de *mid-training* y ajuste fino con LeRobot.
- Capacidades multilingües: no disponible.
- Tool calling / function calling: no disponible (no aplica a política robótica).
- Modo thinking explícito: no disponible.

## Casos de uso

- Ensamblaje industrial automatizado: el modelo ejecuta tareas de inserción de engranajes y clavijas con un UR5e, usando las cámaras top y wrist para localizar las piezas y el estado proprioceptivo para controlar la mano. Es adecuado porque fue entrenado específicamente sobre 2.300 episodios de estas cinco tareas.
- Benchmarking de políticas VLA en entornos simulados: el dataset `isaac_nist_v5` (nombre que sugiere generación en NVIDIA Isaac) permite evaluar la transferencia de políticas entrenadas en simulación a robots reales.
- Investigación en VLA jerárquicos: el modelo sirve como referencia para estudiar la separación System 2 (planificación en lenguaje) y System 1 (control motor) con *knowledge insulation*.
- Ajuste fino con LoRA para nuevas tareas: el checkpoint (con `lora16` en el nombre) puede servir como punto de partida para adaptar la política a tareas de ensamblaje adicionales con pocos datos.
- Automatización de líneas de montaje de precisión: la combinación de dos vistas (top y wrist) y control de 10 dimensiones es adecuada para tareas que requieren alineación fina de piezas.
- Docencia y reproducción de pipelines LeRobot: el modelo incluye comandos `lerobot-rollout` y `lerobot-train` listos para usar, lo que facilita reproducir el flujo completo de imitación robótica.
- Evaluación de robustez a cambios de posición, iluminación o distractores: el modelo puede desplegarse en el robot `ur5e_hand_e` para medir tasas de éxito bajo condiciones variables (aunque el autor no ha publicado resultados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente: "No evaluation results have been provided for this policy yet."

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 4.163 millones de parámetros, una estimación orientativa en FP16 sería de aproximadamente 8-9 GB de pesos, más el estado del experto de acciones y los buffers de observación; en cuantización de 8 bits rondaría los 4-5 GB, pero son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponible. El entrenamiento se realizó con `--policy.device=cuda` y batch size 16, lo que sugiere al menos una GPU con suficiente VRAM para el modelo completo más activaciones; no se especifica el modelo de GPU.
- ¿Cabe en consumer GPU? No disponible. Por el tamaño de parámetros, es plausible en GPUs de 16-24 GB en cuantización, pero no hay confirmación.
- Opciones de despliegue: LeRobot (`lerobot-rollout` con `--strategy.type=base`), que es el único método documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a políticas robóticas).
- Latencia y throughput estimados: no disponible. El control se ejecuta a 30 FPS según el dataset, pero no se publica latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fineart_nist_v5_bs16_lora16_lr01_progress_other05 | 4.163.020.561 | no disponible | sin evaluación publicada | gemma | Hugging Face (6 descargas) |
| lerobot/pi05_base | no disponible | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| FineART-VLA (modelo original de Scale AI y Hugging Face) | no disponible | no disponible | no disponible | no disponible | referenciado en la model card |

No se dispone de datos suficientes para comparar parámetros, contexto, rendimiento y licencia de las alternativas; la única comparación directa es que este checkpoint deriva de `lerobot/pi05_base` mediante ajuste fino.

## Limitaciones y advertencias

- No se han publicado resultados de evaluación: no hay tasas de éxito en robot real para ninguna de las cinco tareas.
- El modelo está especializado en un robot concreto (`ur5e_hand_e`) y dos cámaras (top y wrist); no se garantiza su funcionamiento con otra configuración.
- El dataset de entrenamiento contiene solo cinco tareas de ensamblaje; la generalización a otras tareas no está demostrada.
- Riesgo de sobreajuste al entorno del dataset `isaac_nist_v5` (posiblemente simulado); la transferencia a condiciones reales no está verificada.
- Licencia Gemma: existen restricciones de uso comercial y obligaciones de atribución que deben revisarse antes de desplegar en producción.
- El repositorio ocupa 192 GB, lo que puede dificultar la descarga y el almacenamiento; incluye probablemente checkpoints intermedios.
- Con solo 6 descargas y 0 likes, el modelo tiene muy poca validación por parte de la comunidad.
- No se especifican sesgos conocidos ni limitaciones de idioma (los idiomas no están disponibles).
- El nombre del checkpoint sugiere una configuración LoRA concreta; no se documenta si los pesos son completos o adaptadores, lo que afecta a cómo debe cargarse.
- No hay información sobre latencia, throughput ni requisitos de VRAM, lo que complica la planificación de despliegue.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/felsager/fineart_nist_v5_bs16_lora16_lr01_progress_other05
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Dataset de entrenamiento: https://huggingface.co/datasets/felsager/isaac_nist_v5
- Visualizador del dataset: https://huggingface.co/spaces/lerobot/visualize_dataset?path=felsager/isaac_nist_v5
- Guía de FineART-VLA en LeRobot: https://huggingface.co/docs/lerobot/main/en/fineart_vla
- Documentación de LeRobot: https://huggingface.co/docs/lerobot/index
- Instalación de LeRobot: https://huggingface.co/docs/lerobot/main/en/installation
- Guía de hardware: https://huggingface.co/docs/lerobot/main/en/hardware_guide
- Grabación de datos y entrenamiento: https://huggingface.co/docs/lerobot/en/il_robots
- Cheat-sheet de CLI: https://huggingface.co/docs/lerobot/main/en/cheat-sheet
- Documentación de inferencia/rollout: https://huggingface.co/docs/lerobot/main/en/inference
- Repositorio LeRobot: https://github.com/huggingface/lerobot

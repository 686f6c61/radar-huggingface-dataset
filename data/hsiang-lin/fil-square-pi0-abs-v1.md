# Hsiang-Lin/fil-square-pi0-abs-v1

## Resumen

fil-square-pi0-abs-v1 es un ajuste fino mediante LoRA del modelo base `lerobot/pi0_base`, un modelo vision-language-action (VLA) construido sobre PaliGemma, para la tarea Square del simulador robomimic. En esta tarea, un brazo Franka Panda simulado debe recoger una tuerca cuadrada y colocarla sobre una clavija cuadrada. El modelo fue entrenado por el usuario Hsiang-Lin con 180 demostraciones de humanos expertos (proficient-human, ph) que incluyen imágenes RGB y propiocepción, y predice objetivos absolutos del efector final en lugar de acciones delta.

El modelo forma parte de un portafolio de aprendizaje de imitación denominado franka-imitation-learning. Su relevancia radica en que demuestra un flujo completo de ajuste fino con LoRA de un VLA de gran tamano (basado en PaliGemma de 3B parámetros) sobre datos de robótica simulada, con una evaluación rigurosa de la tasa de éxito en bucle cerrado y un análisis de latencia de inferencia en una RTX 4090. Se distribuye bajo licencia Gemma y con un tamano de repositorio de 15,1 GB.

El checkpoint seleccionado es `checkpoints/006000/pretrained_model`, correspondiente al commit `8c56b7853d22876b32f122a75f51b25534c7e85a`. Alcanza una tasa de éxito de 43/50 en el conjunto de evaluación con semilla de reinicio 1, con un intervalo de confianza del 95% de Wilson del 74–93%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en PaliGemma (transformer multimodal con action expert), ajustada con LoRA |
| Parametros totales | no disponible (el modelo base PaliGemma tiene aproximadamente 3B; el adaptador LoRA no se detalla en numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (el prompt de tarea esta en ingles) |
| Licencia | gemma |
| Formato de pesos | safetensors (libreria lerobot) |

## Arquitectura y entrenamiento

El modelo parte de `lerobot/pi0_base` en el commit `6e245399ad403ccf02b8112b73cfdc2633068f38`, que a su vez se construye sobre PaliGemma (`google/paligemma-3b-pt-224`). La arquitectura es un VLA que combina una torre de visión, un proyector multimodal y un modelo de lenguaje Gemma junto con un action expert. El ajuste fino aplica LoRA con r=32, alpha=32 y dropout 0 sobre las proyecciones q/k/v/o y gate/up/down de ambas pilas Gemma (el modelo de lenguaje PaliGemma y el action expert). Se entrenan en su totalidad la torre de visión, el proyector multimodal, las proyecciones de estado y acción, y el MLP de tiempo de acción.

El entrenamiento usa 180 episodios de demostraciones ph del dataset `Hsiang-Lin/square-ph-image84-abs` (commit `e121c62baa83d1c342e6d58a2832f5afbea38a72`), con 20 episodios reservados para la pérdida. La optimización emplea AdamW (beta 0.9/0.95, weight decay 1e-10, gradient clip 1.0), learning rate 2.5e-5 con decaimiento coseno hasta 2.5e-6 tras 1k pasos de warm-up, batch 32, 6k pasos (unas 7 épocas), bf16 y gradient checkpointing, con semilla de entrenamiento 0. Se ejecutó en una NVIDIA A40 en RunPod, con 8,3 segundos por paso y unas 13,9 horas en total. El modelo predice acciones absolutas del efector final en el marco del mundo: posición (3), rotación 6-D (6) y pinza -1/1 (1), con un chunk de 50 acciones del que se ejecutan 8.

## Capacidades

- Generación de acciones robóticas de manipulación: predice objetivos absolutos del efector final (posición, rotación 6-D y apertura de pinza) para la tarea de ensamblaje Square.
- Percepción visual multimodal: procesa dos cámaras (`observation.images.agentview` y `observation.images.eye_in_hand`) en formato uint8 84×84×3, redimensionadas a 224×224 por la política.
- Integración de propiocepción: consume un vector de estado de 9 dimensiones (posición del efector final, cuaternión xyzw y posiciones de las articulaciones de la pinza).
- Condicionamiento por prompt de tarea: acepta la instrucción textual "Pick up the square nut and place it onto the square peg."
- Generación de trayectorias por flow matching: produce chunks de 50 acciones con un número configurable de pasos de Euler (10 por defecto, 1 posible).
- Ajuste eficiente mediante LoRA/PEFT: el adaptador permite cargar el modelo base y aplicar el ajuste sin reentrenar todos los pesos.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento general ni multilingüismo.

## Casos de uso

- Investigación en aprendizaje de imitación: el modelo sirve como referencia reproducible para comparar políticas VLA frente a ACT o Diffusion Policy en la tarea Square, con evaluaciones emparejadas y semillas controladas.
- Evaluación de ajuste fino con LoRA en robótica: permite estudiar cómo un adaptador de bajo rango sobre un VLA de 3B modifica el comportamiento en una tarea de manipulación concreta, midiendo éxito en bucle cerrado.
- Benchmark de latencia de inferencia: con 105 ms por chunk de 50 acciones (LoRA fusionado, 10 pasos de Euler) en una RTX 4090, es útil para analizar requisitos de control a 20 Hz en simulación.
- Estudio de selección de checkpoints: el modelo documenta que el checkpoint de menor pérdida de flow matching (2k) es peor en éxito que el de 6k, lo que lo convierte en un caso práctico para investigar métricas de selección en políticas robóticas.
- Base para transferencia a otras tareas de ensamblaje: al predecir acciones absolutas con controlador OSC, puede adaptarse a tareas similares de robomimic que requieran el mismo espacio de acciones.
- Docencia y formación en VLA: sirve como ejemplo completo de pipeline (dataset, entrenamiento, evaluación, latencia) para cursos o tutoriales sobre modelos vision-language-action en robótica simulada.

## Benchmarks y rendimiento

Evaluación en bucle cerrado en robosuite 1.5.1 / MuJoCo 3.2.7, horizonte de 400 pasos (20 Hz), 8 acciones ejecutadas por chunk de 50, 50 episodios por semilla.

| Evaluación | Éxitos | IC 95% Wilson |
|---|---|---|
| Selección, semilla de reinicio 0 (paso 6k, 10 pasos de Euler) | 47/50 | 84–98% |
| Informe, semilla de reinicio 1 (10 pasos de Euler) | 43/50 | 74–93% |
| Informe, semilla de reinicio 1 (1 paso de Euler) | 43/50 | 74–93% |

Curva de selección con semilla 0: 22, 36, 41, 44 y 47 éxitos en 2k, 3k, 4k, 5k y 6k respectivamente. La pérdida de flow matching en validación es mínima en 2k (0,148) y sube a 0,331 en 6k, mientras el éxito aumenta; el checkpoint de mínima pérdida es el peor (2k vs 6k: 1 vs 26 discordantes, McNemar exacto p = 4e-7). Con 1 vs 10 pasos de Euler en el conjunto de informe: 6 vs 6 discordantes, p = 1, sin evidencia de diferencia.

Latencia de inferencia (RTX 4090, batch 1, mediana por chunk de 50 acciones):

| Pasos de Euler | Eager (LoRA sin fusionar) | LoRA fusionado |
|---|---|---|
| 10 | 181 ms | 105 ms |
| 1 | 59 ms | 38 ms |

La fusión del LoRA cambia las acciones ejecutadas como máximo en 0,044 (tolerancia 0,05). `torch.compile` fue más rápido pero cambió las acciones hasta 0,074, por lo que no se recomienda sin comprobación por rollouts.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo base PaliGemma de aproximadamente 3B parámetros en bf16 requiere del orden de 6–8 GB solo para pesos, más overhead de activaciones y del action expert.
- GPU recomendadas: NVIDIA A40 para entrenamiento (documentado, 8,3 s por paso); RTX 4090 para inferencia (latencia medida: 105 ms por chunk con LoRA fusionado y 10 pasos de Euler).
- Cabe en GPU de consumo: sí, una RTX 4090 se usó para medir latencia; no se documentan pruebas en GPUs de gama menor.
- Opciones de despliegue: LeRobot 0.7.0 con PyTorch (política pi0); no se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: 105 ms por chunk de 50 acciones con LoRA fusionado y 10 pasos de Euler; 38 ms con 1 paso de Euler. La fusión del adaptador reduce la latencia de 181 ms a 105 ms (10 pasos) y de 59 ms a 38 ms (1 paso).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Éxito en Square (semilla 1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fil-square-pi0-abs-v1 | no disponible (base ~3B) | no disponible | 43/50 (74–93% IC) | gemma | Hugging Face |
| ACT (política del mismo proyecto) | no disponible | no disponible | 47/50 | no disponible | Proyecto franka-imitation-learning |
| Diffusion Policy (absolute, mismo proyecto) | no disponible | no disponible | 47/50 | no disponible | Proyecto franka-imitation-learning |

La comparación pareada indica que pi0 frente a ACT y Diffusion Policy presenta 3 vs 7 discordantes (p = 0,34), sin evidencia de diferencia. No se dispone de datos de otros VLA comparables en la información proporcionada.

## Limitaciones y advertencias

- Una sola semilla de entrenamiento; las tasas de éxito provienen de 50 episodios por semilla, por lo que los intervalos son amplios.
- Evaluado únicamente en la tarea Square ph, en simulación y con el evaluador del repositorio del proyecto.
- El checkpoint se eligió con la semilla de reinicio 0; la semilla 1 es la única estimación insesgada.
- La torre de visión se entrenó con renders de 84×84; no se espera transferencia a cámaras reales.
- Las acciones absolutas requieren el controlador OSC con `input_type=absolute`; con el controlador delta por defecto la política falla sin emitir error.
- La latencia se midió en una sola RTX 4090 con el pi0 de PyTorch de LeRobot, no en un robot real.
- El dataset de entrenamiento es privado porque deriva de datos de robomimic Square ph sin licencia de redistribución; debe reconstruirse desde los archivos públicos de robomimic.
- Licencia Gemma: el uso está sujeto a los Términos de Uso de Gemma y a las restricciones de la Sección 3.2 y a la Política de Uso Prohibido de Gemma.
- Riesgo de alucinación y sesgos: no documentados específicamente; al ser un modelo de acción en simulación, el riesgo principal es el fallo silencioso ante configuraciones de controlador incorrectas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hsiang-Lin/fil-square-pi0-abs-v1
- Repositorio del proyecto: https://github.com/Hsiang-LinC/franka-imitation-learning
- Reproducir los datasets: https://github.com/Hsiang-LinC/franka-imitation-learning#reproduce-the-datasets
- Términos de uso de Gemma: https://gemma.ai/resources/terms
- Política de uso prohibido de Gemma: https://gemma.ai/resources/prohibited_use_policy
- Modelo base: https://huggingface.co/lerobot/pi0_base
- PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224

# Hsiang-Lin/fil-square-act-v1-c08

## Resumen

ACT (Action Chunking Transformer) es una política de imitación entrenada para la tarea Square de robomimic, un entorno simulado donde un brazo Franka Panda debe recoger una tuerca cuadrada y colocarla sobre una clavija. El modelo lo publica el autor independiente Hsiang-Lin como parte de su portafolio de aprendizaje por imitación franka-imitation-learning, y está empaquetado en formato LeRobot 0.7.0 para su uso directo con esa librería.

No se trata de un modelo de lenguaje, sino de un modelo de control robótico que mapea observaciones visuales (dos cámaras RGB de 84×84 píxeles) y propioceptivas (posición del efector final, cuaternión de orientación y posiciones de la pinza) a comandos de acción de 7 dimensiones en el espacio OSC_POSE de robosuite. La arquitectura combina un backbone ResNet18 preentrenado en ImageNet con un transformer y una CVAE que modela la variabilidad de las demostraciones, generando predicciones en bloques (chunks) de 8 acciones.

El checkpoint seleccionado (tag 100000) alcanza 47/50 episodios exitosos en el conjunto de evaluación con semilla 1, un resultado competitivo dentro del benchmark robomimic Square con datos de humano proficiente (ph). Su relevancia radica en ser un artefacto reproducible y documentado de aprendizaje por imitación en robótica, con instrucciones explícitas para reconstruir el dataset y evaluar la política.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer) con backbone ResNet18 y CVAE |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (política de control; ventana de observación por paso) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precisión completa) |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato LeRobot) |

## Arquitectura y entrenamiento

El modelo es una política ACT con backbone ResNet18 inicializado con pesos de ImageNet, dimensión de características 512, y una CVAE con peso KL de 10. Emplea chunk size 8 (predice 8 acciones por inferencia) y desactiva el ensamblado temporal (temporal ensembling off). Las observaciones incluyen dos imágenes uint8 de 84×84×3 (agentview y eye_in_hand) y un vector de estado de 9 dimensiones; las salidas son comandos delta de 7 dimensiones en el espacio OSC_POSE (3 de posición, 3 de eje-ángulo, 1 de pinza con valores −1/1).

El entrenamiento se realizó sobre 180 episodios de demostraciones de humano proficiente (ph) del dataset robomimic Square, con estadísticas de normalización calculadas únicamente sobre esos datos. La optimización usó batch de 8, learning rate de 1e-5 (también en el backbone), 100 000 actualizaciones y semilla de entrenamiento 0. Se ejecutó en una RTX 4090 de RunPod con CPU AMD EPYC 7282, entrenando tres tamaños de chunk de forma concurrente en una sola GPU en aproximadamente 2 h 10 min. No se menciona uso de RLHF ni DPO; es aprendizaje por imitación supervisado puro.

## Capacidades

- Control robótico de manipulación: recoger una tuerca cuadrada y colocarla sobre una clavija en simulación robosuite/MuJoCo.
- Percepción visual multimodal: procesa dos vistas RGB (agentview y eye_in_hand) de 84×84 píxeles.
- Fusión de visión y propiocepción: integra imágenes con posición del efector final, cuaternión y posiciones de pinza.
- Predicción en bloques: genera 8 acciones por inferencia (chunk size 8) para reducir el error de compounding.
- Modelado de variabilidad con CVAE: captura la multimodalidad de las demostraciones humanas.
- Evaluación reproducible: incluye curvas de selección por checkpoint y protocolo de evaluación con semillas fijas.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Evaluación de algoritmos de imitación: sirve como referencia reproducible para comparar variantes de ACT (distintos chunk sizes) en la tarea Square, con protocolo de semillas y métricas Wilson documentadas.
- Investigación en manipulación robótica simulada: permite estudiar el efecto del chunk size en la tasa de éxito cerrada, comparando este checkpoint (c08) con los repositorios c20 y c40.
- Baseline para transferencia sim-to-real: al estar entrenado en robosuite, puede usarse como punto de partida para experimentos de adaptación de dominio en un Franka Panda real.
- Docencia y formación en robótica: su pipeline LeRobot completo y sus scripts de evaluación permiten a estudiantes reproducir el entrenamiento en una sola GPU consumer.
- Desarrollo de pipelines de evaluación: el script jobs/eval_square_policy.sh y el run report asociado sirven de plantilla para montar evaluaciones cerradas con estados iniciales fijos.
- Estudio de selección de checkpoints: la curva de selección (35, 39, 42, 45, 47 éxitos a 20k–100k) permite analizar la relación entre pasos de entrenamiento y rendimiento para calibrar presupuestos de cómputo.

## Benchmarks y rendimiento

| Evaluación | Éxitos | Wilson 95% |
|---|---|---|
| Selección, semilla de reset 0 (step 100k) | 47/50 | 84–98% |
| Informe, semilla de reset 1 (uso único) | 47/50 | 84–98% |

Curva de selección con semilla 0: 35, 39, 42, 45 y 47 éxitos a 20k, 40k, 60k, 80k y 100k actualizaciones respectivamente. Los repositorios con chunk sizes 20 y 40 (fil-square-act-v1-c20 y -c40) alcanzaron máximos de 42 y 44 éxitos en semilla 0, por debajo de los 47 de este checkpoint con chunk size 8. La evaluación se realizó en robosuite 1.5.1 / MuJoCo 3.2.7, horizonte de 400 pasos a 20 Hz, 8 acciones ejecutadas por predicción, 50 episodios por semilla y los mismos estados iniciales para todas las políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo ocupa 3,1 GB e incluye pesos safetensors de precisión completa, por lo que se estima un consumo moderado (inferior a 4 GB en FP32), aunque el dato no está confirmado.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM debería bastar para inferencia; el entrenamiento se realizó en una RTX 4090.
- Cabe en GPU consumer: sí, previsiblemente en RTX 3060, RTX 4060, RTX 4070 y superiores; no confirmado por el autor.
- Opciones de despliegue: LeRobot 0.7.0 (librería nativa), con evaluación mediante jobs/eval_square_policy.sh del repositorio del proyecto; requiere robosuite 1.5.1 y MuJoCo 3.2.7 para simulación.
- Latencia y throughput: no disponibles. El entorno corre a 20 Hz con 8 acciones por predicción, lo que implica una frecuencia de inferencia efectiva de 2,5 Hz por paso de política.

## Comparativa con modelos similares

| Modelo | Arquitectura | Chunk size | Éxitos (semilla 0) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| fil-square-act-v1-c08 (este) | ACT, ResNet18, CVAE | 8 | 47/50 | MIT | Hugging Face |
| fil-square-act-v1-c20 | ACT, ResNet18, CVAE | 20 | 42/50 | MIT | Hugging Face |
| fil-square-act-v1-c40 | ACT, ResNet18, CVAE | 40 | 44/50 | MIT | Hugging Face |

No se dispone de datos de benchmarks frente a políticas externas (por ejemplo, Diffusion Policy u otros modelos de robomimic) en la información proporcionada.

## Limitaciones y advertencias

- Un solo seed de entrenamiento: las tasas de éxito proceden de 50 episodios por semilla, por lo que los intervalos de confianza son amplios (84–98%).
- Solo probado en Square ph, en simulación, con el evaluador del repositorio del proyecto; no hay validación en entorno real ni en otras tareas.
- El checkpoint se eligió sobre la semilla de reset 0; la semilla 1 es la única estimación no sesgada del rendimiento.
- El dataset de entrenamiento es privado por restricciones de licencia del robomimic Square ph original (sin licencia de redistribución); debe reconstruirse desde los ficheros públicos de robomimic.
- Riesgo de sobreajuste al entorno simulado y a los estados iniciales de evaluación; la generalización a perturbaciones no está documentada.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, código ni multilingües, y no debe evaluarse con benchmarks de NLP.
- Licencia MIT permite uso comercial del artefacto, pero el dataset subyacente tiene restricciones que impiden su redistribución.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Hsiang-Lin/fil-square-act-v1-c08
- Repositorio del proyecto: https://github.com/Hsiang-LinC/franka-imitation-learning
- Instrucciones para reproducir datasets: https://github.com/Hsiang-LinC/franka-imitation-learning#reproduce-the-datasets
- Run report: https://huggingface.co/Hsiang-Lin/fil-square-act-runs
- Dataset (privado): https://huggingface.co/datasets/Hsiang-Lin/square-ph-image84
- Repositorio chunk size 20: https://huggingface.co/Hsiang-Lin/fil-square-act-v1-c20
- Repositorio chunk size 40: https://huggingface.co/Hsiang-Lin/fil-square-act-v1-c40

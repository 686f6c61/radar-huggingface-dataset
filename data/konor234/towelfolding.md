# konor234/TowelFolding

## Resumen

TowelFolding es una política robótica de manipulación bimanual entrenada con el algoritmo ACT (Action Chunking with Transformers) sobre la librería LeRobot de Hugging Face. La desarrolla el usuario konor234 y resuelve una tarea muy concreta: el plegado en dos etapas de una toalla de 300 × 300 mm mediante dos brazos ROBOTIS OMX-F dispuestos con una separación de 270 mm entre ejes de base. No es un modelo de lenguaje, sino un controlador de acciones que mapea observaciones visuales y de estado articular a comandos de 12 grados de libertad.

El modelo tiene 51.629.708 parámetros (unos 51,6 M) y emplea un backbone visual ResNet-18 con un transformer de 4 capas de encoder y 1 de decoder, además de un VAE con dimensión latente 32 para el chunking de acciones. Trabaja a 15 Hz, con chunks de 50 acciones y una única observación por paso. El repositorio ocupa 0,2 GB y los pesos están en formato safetensors.

Su relevancia es acotada pero clara: es un ejemplo de política ACT bimanual verificada en hardware físico real, con un pipeline de preprocesado de acciones documentado (suavizado Butterworth de fase cero, recorte de límites articulares) y métricas de evaluación offline sobre episodios reservados. Resulta útil para quienes investigan manipulación bimanual con LeRobot o quieren replicar el flujo de entrenamiento y despliegue en brazos OMX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking with Transformers), backbone ResNet-18, dim_model 512, 4 capas encoder, 1 capa decoder, VAE latent_dim 32 |
| Parametros totales | 51.629.708 (51,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de contexto; usa n_obs_steps=1 y chunk_size=50) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería lerobot) |

## Arquitectura y entrenamiento

La arquitectura es ACT, un transformer que predice secuencias de acciones (chunks) a partir de observaciones. El backbone visual es ResNet-18, que procesa dos cámaras RGB de 240 × 320 píxeles (vista superior y vista lateral). El estado de observación y la acción tienen forma [12] en radianes, correspondientes a 5 articulaciones por brazo más una articulación de pinza por brazo, en el orden documentado (left_joint1 a left_joint5, left_gripper_joint_1, right_joint1 a right_joint5, right_gripper_joint_1). La normalización es MEAN_STD para visual, estado y acción.

El entrenamiento se realizó con 19 demostraciones de teleoperación real (6.583 fotogramas a 15 fps, seleccionadas de 27 episodios; los episodios 25 y 26 se reservaron para evaluación). El preprocesado incluyó recorte de límites articulares y corrección de prensión/desplazamiento hacia dentro de la mano izquierda, además de un suavizado Butterworth de segundo orden de fase cero con corte a 2,5 Hz aplicado solo a las articulaciones 1–5 de los brazos (no a las pinzas), lo que redujo la aceleración media un 38,84% y el jerk medio un 72,14%. El ajuste fino partió del checkpoint base `act_towel_half2_ft`, con 8.000 pasos, batch_size 8, AdamW (lr 1e-5, weight_decay 1e-4) y aumentos de imagen (ColorJitter, SharpnessJitter, RandomAffine). La pérdida final de entrenamiento fue 0,077.

## Capacidades

- Control bimanual de plegado de toalla en dos etapas (media doblada) sobre dos brazos OMX-F.
- Predicción de chunks de 50 acciones a 15 Hz con una sola observación por paso.
- Fusión de dos vistas de cámara (superior y lateral) para guiar la manipulación.
- Salida de 12 grados de libertad en radianes (5 articulaciones + pinza por brazo).
- Verificado en hardware físico real, no solo en simulación.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es una política de control motor.
- No dispone de modo thinking, visión general, audio ni generación de texto.

## Casos de uso

- Plegado automatizado de toallas en entornos de laboratorio: la política ejecuta la secuencia de media doblada en dos etapas sobre una toalla de 300 × 300 mm, adecuada para experimentos de manipulación bimanual reproducible.
- Investigación en manipulación bimanual con LeRobot: sirve como checkpoint de referencia para comparar arquitecturas ACT, estudiar el efecto del suavizado de acciones o reproducir el pipeline de entrenamiento.
- Despliegue en brazos ROBOTIS OMX-F: integrable mediante ROS 2 o Cyclo siguiendo el repositorio del proyecto, con gating de comandos y retorno seguro a la posición inicial.
- Base para ajuste fino en tareas de plegado similares: al partir de un checkpoint ya entrenado en media doblada, permite adaptar la política a otras telas o tamaños con pocas demostraciones adicionales.
- Evaluación de robustez ante variaciones visuales: los aumentos de imagen empleados en entrenamiento permiten probar la política bajo cambios de iluminación o ángulo de cámara.
- Docencia y prototipado de robótica de manipulación: su tamaño reducido (51,6 M de parámetros, repo de 0,2 GB) facilita la experimentación en equipos modestos.
- Análisis de estabilidad de control: las métricas de sesgo hacia dentro y apertura de pinza en puntos de prensión permiten estudiar la calidad del agarre antes de desplegar en producción.

## Benchmarks y rendimiento

Evaluación offline sobre los episodios reservados 25 y 26 (593 fotogramas, seed 0):

| Metrica | Valor |
|---|---:|
| MAE de articulaciones del brazo | 7,87° |
| MAE de left_joint1 | 5,40° |
| MAE de pinza | 0,073 rad |
| Sesgo hacia dentro de la mano izquierda en puntos de prensión (mean_inw_L) | +7,1 mm |
| Sesgo medio del chunk de 50 pasos hacia dentro (mean_chunk_avg_inw_L) | +4,9 mm |
| Apertura máxima media de pinza en prensión izquierda | +27,4° |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible. Las cifras anteriores son métricas de error de imitación sobre datos reservados, no benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 51,6 M de parámetros y dos cámaras de 240 × 320, la huella es reducida y cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; una RTX 3060 o superior es suficiente para inferencia a 15 Hz. Para entrenamiento, se recomienda una GPU con 8 GB o más.
- Cabe en GPU de consumo: sí, previsiblemente en la mayoría de tarjetas modernas (RTX 20xx en adelante).
- Opciones de despliegue: LeRobot (carga directa con `ACTPolicy.from_pretrained`), ROS 2 o Cyclo según el repositorio del proyecto. No se documentan vLLM, llama.cpp ni Ollama, que no aplican a este tipo de modelo.
- Latencia y throughput: control a 15 Hz (periodo de 66,7 ms); no se publican cifras de latencia por paso ni throughput.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia cualitativa, otras políticas ACT de LeRobot comparten arquitectura y rango de parámetros, pero no se aportan datos concretos de comparación (parámetros, contexto, rendimiento, licencia) que permitan una tabla rigurosa. Se indica, por tanto, "no disponible".

## Limitaciones y advertencias

- Tarea extremadamente específica: solo plegado en dos etapas de una toalla de 300 × 300 mm con dos brazos OMX-F a 270 mm de separación; no generaliza a otras tareas ni configuraciones sin reentrenamiento.
- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de cualquier despliegue productivo.
- Dataset pequeño: 19 demostraciones y 6.583 fotogramas; riesgo de sobreajuste y de baja robustez ante cambios de iluminación, textura de la toalla o posición inicial.
- Métricas de error no triviales: MAE de 7,87° en articulaciones y sesgo hacia dentro de +7,1 mm en puntos de prensión indican desviaciones que pueden afectar a la precisión del agarre.
- Sin idiomas ni texto: no es aplicable a tareas de lenguaje, razonamiento o generación; no debe evaluarse con benchmarks de NLP.
- Dependencia de hardware concreto: requiere brazos ROBOTIS OMX-F y dos cámaras calibradas (superior y lateral); el orden de articulaciones y la normalización deben respetarse estrictamente.
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe riesgo de acciones fuera de límites si no se aplica el recorte y el gating documentados.
- Sin datos de cuantización ni de despliegue en GPU de consumo verificados en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/konor234/TowelFolding
- Repositorio del proyecto: https://github.com/konor123/omx-dual-arm
- LeRobot (librería): https://github.com/huggingface/lerobot

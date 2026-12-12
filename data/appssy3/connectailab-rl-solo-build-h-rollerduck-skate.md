# appssy3/connectailab-rl-solo-build-H-RollerDuck-Skate

## Resumen

RollerDuck-Skate es un modelo de política de refuerzo (reinforcement learning) entrenado para controlar un robot bípedo de 14 grados de libertad (14-DoF) equipado con patines de ruedas pasivas. Lo desarrolla ConnectAI Lab dentro de su serie SoloBuild, y su propósito es que el robot aprenda a deslizarse y desplazarse aprovechando la baja fricción de las ruedas y el momento de inercia, en lugar de caminar. El entrenamiento se realizó con el algoritmo PPO sobre el simulador físico MuJoCo, acumulando 43 millones de pasos de simulación.

El modelo no es un modelo de lenguaje ni un transformer generativo: es una política neuronal compacta que mapea un estado de observación de 14 dimensiones (correspondiente a los 14 actuadores) a un vector de pares (torques) de acción, ejecutada a 50 Hz (ciclo de control de 0,02 s). Se distribuye en formato ONNX para inferencia en tiempo real, junto con una variante de "crouching" que baja el centro de gravedad para mejorar el cornering y la estabilidad a alta velocidad.

Su relevancia es acotada y de nicho: demuestra un caso de ingeniería de recompensas específica para locomoción sobre ruedas pasivas, un dominio poco habitual frente a la locomoción bípeda convencional. La model card reporta una tasa de caídas del 0 % tras el entrenamiento, aunque no se han publicado métricas cuantitativas de velocidad, consumo energético ni comparaciones con otras políticas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Política de reinforcement learning (PPO); arquitectura de red neuronal no especificada en la model card |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX float32 según el ejemplo de inferencia) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | MIT (según la model card); el campo de licencia del repositorio HF figura como no disponible |
| Formato de pesos | ONNX (`roller.onnx`, `roller_crouch.onnx`); repositorio etiquetado como pytorch |

## Arquitectura y entrenamiento

La política se entrena con PPO en MuJoCo sobre el robot RollerDuck, un bípedo de 14 servomotores con patines de ruedas pasivas en las plantas de los pies. El modelado físico distingue dos regímenes de fricción: resistencia a la rodadura muy baja en el eje longitudinal y agarre de canto (edge grip) en el eje lateral, lo que permite deslizar hacia delante pero limita el deslizamiento lateral. El bucle de control opera a 50 Hz y corrige en tiempo real las desviaciones de ángulo de pelvis, rodilla y tobillo.

La innovación principal está en la ingeniería de recompensas, específica para patinaje: una función que combina un término de velocidad de deslizamiento (con recompensa exponencial al aumentar la inercia de avance manteniendo el contacto con el suelo), una penalización por caída, una penalización por velocidad lateral y un término de postura basado en el coseno del ángulo del torso. Se entrenaron simultáneamente dos variantes, una de marcha normal y otra en cuclillas (`roller_crouch.onnx`) para reducir el centro de gravedad. La model card menciona que en la generación inicial el agente cayó 447 veces en 9 pasos, dato que ilustra la dificultad del problema; no se detalla la composición del dataset de entrenamiento ni si hubo fases de ajuste fino adicionales.

## Capacidades

- Control de locomoción bípeda sobre ruedas pasivas: genera pares de acción para 14 servomotores a partir de observaciones de 14 dimensiones.
- Deslizamiento y planeo (gliding): mantiene el contacto con el suelo y aprovecha la inercia para desplazarse sin levantar los pies.
- Control de equilibrio y centro de gravedad: corrige la postura del torso y evita vuelcos, con una tasa de caídas reportada del 0 %.
- Modo de cuclillas (crouching): variante entrenada para bajar el centro de gravedad, orientada a cornering y alta velocidad.
- Detección y compensación de microdeslizamientos en tiempo real a 50 Hz.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.

## Casos de uso

- Investigación en locomoción con ruedas pasivas: sirve como política de referencia para estudiar cómo un bípedo aprende a deslizarse en lugar de caminar, comparando regímenes de fricción y recompensas.
- Prototipado de robots de reparto o mensajería sobre superficies lisas: la política de deslizamiento permite desplazamientos más rápidos y con menor coste energético que la marcha, adecuada para almacenes o pasillos con suelo uniforme.
- Validación de pipelines de simulación a realidad (sim-to-real): el ONNX exportado puede desplegarse en el controlador del robot físico para probar la transferencia de la política entrenada en MuJoCo.
- Benchmark de ingeniería de recompensas: el término de recompensa de deslizamiento documentado permite reproducir y comparar variantes de funciones de recompensa en otros robots con patines.
- Educación y divulgación en robótica: el modelo y el vídeo de replay (`replay.mp4`) sirven como material didáctico para explicar PPO, fricción y control de equilibrio.
- Control de bajo nivel en tiempo real: al ser una política ONNX ligera, puede ejecutarse en el bucle de control del robot a 50 Hz sin infraestructura de GPU dedicada, integrándose en el firmware de control.
- Pruebas de robustez frente a perturbaciones: la variante de cuclillas permite evaluar la estabilidad en giros y cambios de dirección a velocidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card únicamente reporta datos cualitativos y de entrenamiento: 43 000 000 pasos de simulación, una tasa de caídas del 0 % al final del entrenamiento y 447 caídas en 9 pasos durante la exploración inicial. No hay cifras de velocidad de desplazamiento, consumo energético, error de seguimiento ni comparaciones con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de una política ONNX de tamaño no especificado (repositorio de 0,0 GB), es presumiblemente muy reducida, pero no hay cifras publicadas.
- GPU recomendadas: no disponible. El ejemplo de la model card usa `onnxruntime` en CPU, lo que sugiere que la inferencia no requiere GPU.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño del repositorio, aunque no se confirma con datos.
- Opciones de despliegue: ONNX Runtime (Python), según el quickstart de la model card; también podría exportarse a otros runtimes ONNX, pero no se documenta.
- Latencia y throughput estimados: no disponibles; el único dato es la frecuencia del bucle de control, 50 Hz (0,02 s por ciclo).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada políticas comparables de locomoción bípeda sobre patines de ruedas con las que establecer una comparación de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- La model card no documenta sesgos, pero al ser una política entrenada en simulación, puede presentar un gap de sim-to-real no cuantificado.
- Riesgo de fallo fuera de distribución: el comportamiento ante terrenos irregulares, pendientes o perturbaciones externas no está evaluado.
- El dato de licencia es contradictorio: la model card indica MIT, pero el campo de licencia del repositorio de Hugging Face figura como no disponible; conviene verificar antes de un uso comercial.
- No hay información sobre el dataset de entrenamiento, la arquitectura exacta de la red ni el número de parámetros, lo que dificulta la reproducibilidad.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de validación por parte de la comunidad.
- La información está redactada mayoritariamente en coreano; la documentación en inglés es limitada.
- No es un modelo de lenguaje: no debe evaluarse con métricas de NLP ni usarse para tareas de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/appssy3/connectailab-rl-solo-build-H-RollerDuck-Skate
- Hub del desarrollador (SOLO BUILD-H): https://appssy3-art.github.io/solo-build-studio/
- Canal de YouTube (SoloBuild): https://www.youtube.com/@solobuild.studio

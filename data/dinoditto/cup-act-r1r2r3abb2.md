# DinoDitto/cup-act-r1r2r3abb2

## Resumen

cup-act-r1r2r3abb2 es una política de imitación basada en ACT (Action Chunking Transformer) para la tarea de apilado de vasos (cup stacking) con un brazo robótico Franka Panda simulado en Isaac Sim. Lo desarrolla DinoDitto como proyecto de curso de Physical AI (TAICA) sobre aprendizaje robótico a partir de retroalimentación de evaluación, y se publica en el Hub de Hugging Face dentro de la librería LeRobot.

El modelo transforma observaciones multimodales (cámaras frontal y de muñeca a 480×640, más un vector de estado del robot de 9 dimensiones) en acciones continuas de 8 dimensiones (7 posiciones articulares y el gripper). Se entrenó durante 100.000 pasos con un chunk de acciones de 100 y semilla 42, sobre 148 episodios que combinan demostraciones de máquina de estados con segmentos de intervención experta de dos iteraciones de una variante de HG-DAgger con gating automático.

Su relevancia es acotada pero concreta: es un ejemplo reproducible de pipeline completo de aprendizaje por imitación con correcciones humanas en bucle, con código, dataset y script de evaluación públicos, y con una tasa de éxito declarada del 92% (46/50 episodios) en el entorno de evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ACT (Action Chunking Transformer), política de imitación visuomotora |
| Parametros totales | 51.673.736 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje; ventana de observación por paso) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de robótica, sin capacidades lingüísticas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería LeRobot) |

## Arquitectura y entrenamiento

ACT es una política de imitación que combina un codificador visual con un transformer que predice un chunk de acciones futuras en lugar de una sola acción por paso. En esta implementación las entradas son dos cámaras (frontal y de muñeca, 480×640) y un estado del robot de 9 dimensiones; la salida es un vector de acción de 8 dimensiones (7 posiciones de articulación del Franka Panda más la apertura del gripper). El entrenamiento se realizó con LeRobot durante 100.000 pasos, con chunk size 100 y semilla 42; el checkpoint publicado corresponde al paso 100.000.

Los datos de entrenamiento son 148 episodios del dataset DinoDitto/cup-stacking-r1r2r3abb2, que mezclan demostraciones generadas por una máquina de estados con segmentos de toma de control por parte de un experto procedentes de dos iteraciones de una variante de HG-DAgger con gating automático. Es decir, el modelo se entrena con aprendizaje por imitación aumentado con correcciones humanas selectivas, no con RL puro. No se detalla en la información disponible el número de tokens, la composición exacta del dataset ni si hubo etapas adicionales de ajuste.

## Capacidades

- Generación de acciones continuas de 8 dimensiones para control articular de un Franka Panda en simulación.
- Percepción visuomotora a partir de dos cámaras simultáneas (frontal y de muñeca) a resolución 480×640.
- Predicción de chunks de acciones (chunk size 100), lo que reduce el error de acumulación típico de políticas paso a paso.
- Ejecución de la tarea específica de apilado de vasos en Isaac Sim.
- Aprendizaje por imitación con correcciones expertas (HG-DAgger con gating automático) integrado en el pipeline de datos.
- No dispone de tool calling, ni de capacidades de agente, ni de razonamiento multi-paso en lenguaje natural, ni de procesamiento de audio o texto.

## Casos de uso

- Evaluación reproducible de políticas de imitación: el repositorio incluye el script `eval/cup_stacking_eval.py`, de modo que un investigador puede reproducir la tasa de éxito declarada (46/50, 92%) con semilla 42 y comparar variantes de ACT bajo las mismas condiciones.
- Línea base para experimentos de HG-DAgger: al estar entrenado con dos iteraciones de correcciones expertas con gating automático, sirve como punto de partida para medir cuánto mejora el rendimiento al añadir iteraciones adicionales de intervención humana.
- Estudio de chunking en políticas visuomotoras: con chunk size 100 fijado, es un caso concreto para analizar el compromiso entre frecuencia de replanificación, latencia de control y suavidad de trayectorias en tareas de manipulación.
- Prototipado de tareas de manipulación en Isaac Sim: el pipeline (dataset + entrenamiento LeRobot + evaluación) se puede trasladar a otras tareas de apilado o ensamblaje cambiando el dataset y manteniendo la misma configuración de ACT.
- Docencia y formación en robótica: al ser un proyecto de curso con código, dataset y checkpoint públicos, permite a estudiantes recorrer el ciclo completo de recogida de datos, entrenamiento y evaluación sin infraestructura propietaria.
- Análisis de robustez ante variaciones de cámara y estado: al recibir dos vistas y un vector de estado de 9 dimensiones, se pueden perturbar estas entradas para estudiar la sensibilidad de la política antes de desplegarla en hardware real.

## Benchmarks y rendimiento

| Metrica | Valor | Condiciones |
|---|---|---|
| Tasa de éxito en evaluación | 46/50 episodios (92%) | Script `eval/cup_stacking_eval.py`, semilla 42 |
| Pasos de entrenamiento | 100.000 | Chunk size 100, semilla 42 |
| Episodios de entrenamiento | 148 | Máquina de estados + HG-DAgger (2 iteraciones) |

No se han publicado resultados de benchmarks adicionales (tipo MMLU, HumanEval o GSM8K, que no aplican a este tipo de modelo) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 51,7 millones de parámetros y pesos en safetensors, el modelo es pequeño en términos de memoria de parámetros, pero el coste real depende de los codificadores visuales y del renderizado del entorno Isaac Sim.
- GPU recomendadas: no disponible. Para entrenamiento e inferencia en Isaac Sim se requiere una GPU con soporte de simulación física y gráficos; no se especifica modelo concreto.
- Cabe en GPU de consumo: no disponible como dato confirmado; el tamaño de parámetros es compatible con GPUs de consumo, pero la simulación Isaac Sim es el factor limitante.
- Opciones de despliegue: librería LeRobot (formato safetensors); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas robóticas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| cup-act-r1r2r3abb2 (este) | 51,7 M | no aplica | 92% (46/50) en cup stacking | no disponible | Hugging Face + GitHub |
| ACT original (Zhao et al.) | no disponible | no aplica | no disponible | no disponible | paper + código público |
| Políticas basadas en difusión (Diffusion Policy) | no disponible | no aplica | no disponible | no disponible | paper + código público |
| Otras políticas LeRobot | no disponible | no aplica | no disponible | no disponible | Hugging Face (librería LeRobot) |

No se dispone en la información proporcionada de cifras comparativas homogéneas (misma tarea, mismo entorno, mismo protocolo de evaluación) frente a ACT original, Diffusion Policy u otras políticas de LeRobot.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para la tarea de apilado de vasos en Isaac Sim con un Franka Panda; no generaliza a otras tareas ni a hardware real sin reentrenamiento o ajuste.
- La tasa de éxito del 92% corresponde a un único protocolo de evaluación (script público, semilla 42, 50 episodios); no hay datos de robustez ante cambios de iluminación, texturas, posiciones iniciales o dominio sim-a-real.
- La licencia no está declarada en el Hub, por lo que el uso comercial queda sin marco legal claro hasta que el autor la especifique.
- No se documentan sesgos, pero al ser un modelo de imitación hereda los sesgos y modos de fallo de las demostraciones y de las correcciones expertas del dataset.
- El riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de acciones fuera de distribución cuando las observaciones se alejan de las vistas en entrenamiento.
- El checkpoint publicado corresponde al paso 100.000; no se informa de curvas de entrenamiento ni de si existen checkpoints intermedios para comparar.
- El proyecto es un trabajo de curso, sin proceso de revisión por pares ni validación independiente de los resultados declarados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/DinoDitto/cup-act-r1r2r3abb2
- Dataset de entrenamiento: https://huggingface.co/datasets/DinoDitto/cup-stacking-r1r2r3abb2
- Código del proyecto: https://github.com/DinoDitto/physical-ai26-course-project

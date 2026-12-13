# aia-k5-t005-grasp-transfer/franka-shelf-rgbd-smolvla-010000

## Resumen

`franka-shelf-rgbd-smolvla-010000` es un checkpoint de política robótica basado en SmolVLA, entrenado para que un brazo Franka FR3 realice tareas de recogida de objetos en una estantería (shelf picking) dentro del simulador Isaac Sim. Lo publica el equipo `aia-k5-t005-grasp-transfer` (equipo T005 del programa AI20K) como parte del proyecto GraspTransfer, y sigue el formato de la librería LeRobot de Hugging Face. El checkpoint corresponde al paso de entrenamiento 10.000 y consume como entrada un vector de estado de 8 dimensiones junto con tres cámaras (frontal, muñeca y profundidad de muñeca), produciendo una acción de 8 dimensiones.

El modelo tiene 450.046.176 parámetros (unos 450 M) y un tamaño de repositorio de 0,9 GB en safetensors. La relevancia de esta ficha es doble: por un lado documenta un artefacto de investigación de robótica de manipulación con entrada multimodal RGB-D; por otro, es un caso claro de checkpoint con metadatos incompletos, ya que el `config.json` y los ficheros `policy_*.json` no se conservaron del entrenamiento original y fueron reconstruidos a partir de otro checkpoint del mismo proyecto, con supuestos explícitos sobre resolución de cámara y longitud de chunk de acción.

La model card está redactada en vietnamita y advierte de que el repositorio fuente solo contenía los pesos (`model.safetensors`) y el normalizador. No se conserva `train_config.json`, por lo que se desconocen el dataset exacto, los hiperparámetros y la composición de los datos de entrenamiento. Todo ello condiciona la reproducibilidad y la evaluación del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SmolVLA (vision-language-action), política de imitación sobre LeRobot |
| Parametros totales | 450.046.176 (aprox. 450 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (política de acción con chunk de 50 pasos según supuesto de reconstrucción) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de robótica, no de lenguaje) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Entrada | estado 8-D; cámaras front, wrist, wrist_depth (3×240×320 asumido) |
| Salida | acción 8-D |
| Paso de entrenamiento | 10.000 |
| Librería | lerobot |
| Tamaño del repo | 0,9 GB |

## Arquitectura y entrenamiento

SmolVLA es una arquitectura de visión-lenguaje-acción (VLA) de tipo transformer que combina un codificador visual con un modelo de lenguaje pequeño y una cabeza de acción, entrenada mediante imitación (behavior cloning) sobre demostraciones. En este checkpoint concreto, la política recibe un vector de estado de 8 dimensiones y tres flujos de imagen: cámara frontal, cámara de muñeca y mapa de profundidad de muñeca. La salida es una acción de 8 dimensiones, presumiblemente posición y orientación del efector más apertura de pinza, aunque la model card no detalla el desglose exacto.

El entrenamiento se realizó en Isaac Sim sobre un brazo Franka FR3 en una tarea de shelf picking, hasta el paso 10.000. No hay información sobre el número de demostraciones, la composición del dataset, el uso de RLHF o DPO (poco habitual en políticas de imitación) ni los hiperparámetros. El `config.json` y los `policy_*.json` fueron reconstruidos desde el checkpoint `franka-shelf-smolvla-pool-pair` (paso 040000), asumiendo que todos los tensores comparten nombre y forma, que la cámara `wrist_depth` tiene resolución 3×240×320 y que el chunk de acción es de 50 pasos. Estas son hipótesis del autor, no datos verificados del entrenamiento original.

## Capacidades

- Control de manipulación robótica: genera acciones de 8 dimensiones para un brazo Franka FR3 en tareas de recogida en estantería.
- Percepción multimodal RGB-D: integra cámara frontal, cámara de muñeca y profundidad de muñeca como entrada.
- Política de imitación entrenada en simulación (Isaac Sim) sobre una tarea concreta de shelf picking.
- Ejecución por chunks de acción (50 pasos según el supuesto de reconstrucción), lo que permite control a frecuencia reducida.
- No soporta tool calling ni function calling: es una política de acción, no un modelo de lenguaje conversacional.
- No soporta agentes multi-paso en el sentido de LLM; su "razonamiento" es la política de control entrenada.
- Capacidades multilingües: no aplica.
- Capacidades especiales: entrada de profundidad (wrist_depth), que no está presente en el checkpoint de referencia del que se reconstruyó la configuración.

## Casos de uso

- Recogida de objetos en estanterías en simulación: el modelo está entrenado específicamente para shelf picking con Franka FR3 en Isaac Sim, por lo que su uso directo es la evaluación y reproducción de esa tarea en el simulador.
- Punto de partida para fine-tuning: al ser un checkpoint intermedio (paso 10.000) de un proyecto mayor, puede servir como inicialización para entrenar variantes de la tarea con más datos o dominios distintos.
- Investigación en aprendizaje por imitación: útil para estudiar el efecto de entradas de profundidad (wrist_depth) frente a RGB puro en políticas VLA pequeñas.
- Benchmark interno de manipulación: permite comparar el rendimiento de SmolVLA a 450 M de parámetros frente a otras políticas (ACT, Diffusion Policy) en la misma tarea simulada.
- Transferencia sim-to-real experimental: con las cautelas debidas, podría evaluarse su robustez en un Franka real, aunque no hay evidencia publicada de ello.
- Docencia y divulgación: ejemplo didáctico de pipeline LeRobot completo (dataset, entrenamiento, checkpoint, normalizador) para cursos de robótica con aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito, métricas de error de posición ni comparaciones cuantitativas con otras políticas.

## Requisitos de hardware

- VRAM estimada para inferencia: con 450 M de parámetros en fp32, los pesos ocupan aproximadamente 1,8 GB; en fp16, unos 0,9 GB. A ello hay que sumar el codificador visual y los buffers de las tres cámaras (3×240×320 por flujo).
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM debería bastar para inferencia en fp16; una RTX 3060, RTX 4060 o RTX 4090 son opciones razonables.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: LeRobot (librería nativa), PyTorch con safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, que no aplican a políticas de acción.
- Latencia y throughput: no disponibles. Dependen del hardware, de la resolución de las cámaras y del chunk de acción asumido (50 pasos).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| franka-shelf-rgbd-smolvla-010000 | 450 M | estado 8-D + RGB + profundidad | shelf picking Franka FR3 | no disponible | Hugging Face (LeRobot) |
| SmolVLA base (Hugging Face) | ~450 M | visión + lenguaje + estado | VLA generalista | no disponible en esta ficha | Hugging Face |
| ACT (Action Chunking Transformer) | variable, típicamente <100 M | RGB + estado | manipulación por imitación | habitualmente MIT/Apache | LeRobot |
| Diffusion Policy | variable | RGB + estado | manipulación por imitación | habitualmente MIT | repos públicos |

La comparación cuantitativa de rendimiento no está disponible porque este checkpoint no publica métricas. Las alternativas se citan por categoría (políticas de imitación para manipulación), no por resultados medidos en la misma tarea.

## Limitaciones y advertencias

- Licencia no disponible: no se puede asumir uso comercial sin consultar al autor; el riesgo legal es alto para producción.
- Configuración reconstruida: el `config.json` y los `policy_*.json` no son los originales, sino una reconstrucción con supuestos (resolución 3×240×320 y chunk de 50). Si estos supuestos son incorrectos, la inferencia puede fallar o degradarse.
- Sin `train_config.json`: se desconocen dataset, hiperparámetros y número de demostraciones, lo que impide reproducir el entrenamiento.
- Entrenado solo en simulación (Isaac Sim): no hay evidencia de transferencia a un Franka real; el gap sim-to-real puede ser significativo.
- Tarea muy específica (shelf picking): no es un modelo generalista; su uso fuera de esa tarea requerirá fine-tuning.
- Riesgo de sobreajuste al entorno simulado: cambios de iluminación, texturas o posiciones de cámara pueden degradar el rendimiento.
- Sin benchmarks publicados: no se puede comparar objetivamente con otras políticas.
- Model card en vietnamita: puede dificultar la revisión por parte de equipos hispanohablantes; conviene traducir y verificar los supuestos antes de usarlo.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria; trátese como artefacto de investigación.

## Enlaces

- Hugging Face: https://huggingface.co/aia-k5-t005-grasp-transfer/franka-shelf-rgbd-smolvla-010000
- Pesos fuente: https://huggingface.co/aia-k5-t005-grasp-transfer/a100-raw-weights (commit `71697f14`, carpeta `franka-shelf-rgbd-smolvla-20261210/010000`)
- Checkpoint de referencia para reconstrucción: https://huggingface.co/aia-k5-t005-grasp-transfer/franka-shelf-smolvla-pool-pair (paso 040000)
- LeRobot (librería): https://github.com/huggingface/lerobot
- SmolVLA (modelo base): https://huggingface.co/lerobot/smolvla_base
- Isaac Sim (NVIDIA): https://developer.nvidia.com/isaac-sim

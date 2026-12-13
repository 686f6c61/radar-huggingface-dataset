# Jinyan0924/qwen_robotics_nav_policy

## Resumen

qwen_robotics_nav_policy es una política de navegación visual-lenguaje-acción (VLA) publicada en Hugging Face por el usuario Jinyan0924. El modelo recibe como entrada las últimas imágenes de la cámara frontal de un robot y un objetivo de navegación (coordenadas o instrucción en lenguaje natural) y devuelve los siguientes 2 m de trayectoria como 8 waypoints en el plano. Está construido sobre Qwen2.5-VL-3B-Instruct mediante adaptadores LoRA y una cabeza de regresión de acciones, y se entrena por imitación sobre datos abiertos de navegación.

El repositorio contiene dos líneas de trabajo diferenciadas. La primera es un baseline de política de navegación (`e1_all_sqrt`) basado en Qwen2.5-VL-3B con LoRA de rango 16 y una cabeza MLP de 9,7 M de parámetros, entrenado sobre 1,11 M de fotogramas (79 horas) procedentes de EgoWalk, HSSD, RoboSense y CODa. La segunda es un modelo de preentrenamiento de predicción de fotograma final (`ff3_lora4b_dedup`), construido sobre Qwen3.5-4B-Base con LoRA de rango 32, que predice movimiento a partir de fotogramas pasados y un fotograma 5 s en el futuro.

Es relevante ahora porque ejemplifica el patrón de adaptación de modelos VLM generales a tareas robóticas concretas mediante LoRA y cabezas de acción, con publicación transparente de checkpoints intermedios y resultados negativos. El autor advierte explícitamente de que se trata de un primer entrenamiento inacabado, solo para investigación y no probado en seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLM transformer (Qwen2.5-VL-3B-Instruct) con LoRA y cabeza de regresión MLP; variante de predicción sobre Qwen3.5-4B-Base |
| Parametros totales | 3B (modelo base Qwen2.5-VL-3B-Instruct); variante ff3 sobre Qwen3.5-4B-Base |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (prompts de entrenamiento en inglés) |
| Licencia | qwen-research (uso solo de investigación, no comercial) |
| Formato de pesos | safetensors (adaptadores LoRA), head.pt (cabeza de acción), config.json |

## Arquitectura y entrenamiento

La política principal parte de Qwen2.5-VL-3B-Instruct con el codificador visual congelado. Se entrenan únicamente adaptadores LoRA de rango 16 (alpha 32) sobre las proyecciones de atención y MLP del modelo de lenguaje, con 29,9 M de parámetros, más una cabeza de regresión de 9,7 M de parámetros que produce 8 waypoints (x, y) espaciados 0,25 m. El objetivo es de imitación: regresar la trayectoria grabada a partir de hasta 6 imágenes de cámara frontal separadas 1 s, posiciones pasadas opcionales y un prompt con el objetivo. Los datos suman 1,11 M de fotogramas y 79 horas: EgoWalk (905 k fotogramas de personas caminando), HSSD (159 k, casas simuladas), RoboSense (26 k) y CODa (20 k), con muestreo proporcional a la raíz cuadrada del tamaño de cada fuente (aproximadamente 58/24/10/8 %). La optimización usa AdamW, batch 16, learning rate 1e-4 para LoRA y 3e-4 para la cabeza, 500 pasos de warm-up y decaimiento coseno sobre 69.400 pasos, en una H100 a unos 4,8 s por paso.

La variante de predicción de fotograma final (`ff3_lora4b_dedup`) usa Qwen3.5-4B-Base con LoRA de rango 32 y cabeza MLP, entrenada sobre 49.391 muestras de movimiento deduplicadas del dataset qwen_robotics_nav_pretrain_dedup. Su entrada son 5 fotogramas pasados a 1 Hz, el fotograma actual y el fotograma 5 s en el futuro, más una frase indicando quién lleva la cámara (humano o robot); su salida son 10 posiciones a 0,5 s. Requiere el fotograma futuro, por lo que es un modelo de preentrenamiento o predicción, no una política embarcada. El autor documenta que el baseline `e1_all_sqrt` tomaba el objetivo de un canal numérico lateral e ignoraba el texto del prompt, por lo que se conserva solo como referencia.

## Capacidades

- Generación de trayectorias de navegación: devuelve 8 waypoints (x, y) en metros a partir de imágenes de cámara frontal.
- Interpretación de objetivos numéricos (x, y) en el marco del robot y de instrucciones en lenguaje natural (por ejemplo, "Walk to the glass door on the left").
- Procesamiento de secuencias visuales: hasta 6 imágenes separadas 1 s, redimensionadas a unos 336 x 336 píxeles de área.
- Uso opcional de posiciones pasadas del robot como entrada adicional.
- Predicción de movimiento futuro en la variante ff3: 10 posiciones a 0,5 s a partir de fotogramas pasados y un fotograma futuro.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; los prompts de entrenamiento están en inglés.
- Modo de razonamiento explícito (thinking): no disponible.

## Casos de uso

- Navegación de robots lentos en interiores: la política convierte la vista frontal y un objetivo en una trayectoria de 2 m, adecuada para robots humanoides o plataformas de marcha lenta que replanifican cada segundo.
- Investigación en aprendizaje por imitación para robótica: sirve como punto de partida reproducible con LoRA sobre un VLM de 3B y datos abiertos, útil para comparar estrategias de adaptación.
- Reentrenamiento y ajuste fino: los adaptadores LoRA y la cabeza de acción permiten experimentar con nuevos datasets de navegación sin reentrenar el modelo base completo.
- Evaluación de políticas en simulación: el checkpoint se puede puntuar sobre la suite de evaluación del proyecto para medir error de trayectoria antes de desplegar en hardware.
- Preentrenamiento de representaciones de movimiento: la variante ff3 aprende dinámica a partir de fotogramas pasados y futuros, útil para inicializar políticas de navegación posteriores.
- Docencia y divulgación técnica: el repositorio documenta conversión de datos, entrenamiento y evaluación, lo que facilita explicar el flujo completo de una política VLA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona que el baseline colisiona con frecuencia en casas desordenadas y que la evaluación de la tarea de fotograma final está incluida en el repositorio, pero no se proporcionan cifras concretas.

## Requisitos de hardware

- VRAM estimada para inferencia: unos 16 GB de memoria GPU según la model card para el baseline de 3B con LoRA.
- GPU recomendadas: H100 para entrenamiento (4,8 s por paso); para inferencia se requiere una GPU con al menos 16 GB.
- Cabe en GPU de consumo: no confirmado; una RTX 4090 (24 GB) cumpliría el requisito de memoria indicado, aunque no está verificado por el autor.
- Opciones de despliegue: el proyecto usa su propio código (`vla.infer`, `vla.predict_suite`, `NavigationPipeline`) y no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles; solo se indica el tiempo de entrenamiento por paso.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen_robotics_nav_policy | 3B (base) + LoRA | no disponible | Navegación VLA | qwen-research (no comercial) | Hugging Face, código en GitHub |
| Qwen2.5-VL-3B-Instruct | 3B | no disponible en esta ficha | VLM general | qwen-research | Hugging Face |
| Qwen3.5-4B-Base | 4B | no disponible en esta ficha | LLM base | no disponible en esta ficha | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo inacabado: el baseline se detuvo en el paso 12.000 de 69.400 y la variante ff3 en el paso 4.325; los checkpoints son intermedios.
- El baseline `e1_all_sqrt` ignora el texto del prompt y toma el objetivo de un canal numérico lateral, lo que limita su uso con instrucciones en lenguaje natural.
- Colisiones frecuentes en casas desordenadas según la propia model card.
- No probado en seguridad: el autor advierte de no ejecutarlo en un robot cerca de personas.
- Licencia qwen-research: uso solo de investigación, no comercial.
- Idiomas soportados no disponibles; los prompts de entrenamiento están en inglés.
- Riesgo de alucinación y de generalización limitada fuera de los entornos de entrenamiento (EgoWalk, HSSD, RoboSense, CODa).
- La variante ff3 requiere el fotograma futuro, por lo que no es apta para inferencia en tiempo real a bordo.
- Los checkpoints se cargan con el código del proyecto, no con peft de forma aislada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Jinyan0924/qwen_robotics_nav_policy
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct/blob/main/LICENSE
- Repositorio de código, datos y evaluación: https://github.com/naomili0924/qwen_robotics_open_dataset
- Dataset de preentrenamiento deduplicado: https://huggingface.co/datasets/Jinyan0924/qwen_robotics_nav_pretrain_dedup
- Dataset EgoWalk: https://huggingface.co/datasets/Jinyan0924/qwen_robotics_open_dataset_egowalk
- Dataset HSSD de escenarios de navegación: https://huggingface.co/datasets/Jinyan0924/habitat_hssd_pointgoal_nav_scenarios
- Dataset RoboSense: https://huggingface.co/datasets/Jinyan0924/qwen_robotics_open_dataset_robosense
- Dataset principal: https://huggingface.co/datasets/Jinyan0924/qwen_robotics_open_dataset

# MISLab-MiiSLab/gr00t_grasp-fan_Le-010-5_10k_LoRA

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base NVIDIA GR00T-N1.7-3B, un modelo fundacional de vision-lenguaje-accion (VLA) orientado a robótica. El adaptador ha sido publicado por el grupo MISLab-MiiSLab y su nombre sugiere un ajuste fino para una tarea concreta de agarre (grasp) de un objeto tipo ventilador, con un conjunto de datos de aproximadamente 10 000 muestras. No se trata de un modelo completo, sino de un conjunto de pesos de bajo rango que deben cargarse junto con el modelo base para funcionar.

El interés de esta ficha es limitado pero relevante en el contexto del ecosistema de robótica open source: demuestra el patrón habitual de especialización de modelos VLA mediante PEFT, donde un modelo generalista de 3B parámetros se adapta a una tarea de manipulación concreta sin reentrenar todos los pesos. El adaptador ocupa 0,8 GB, lo que es coherente con un LoRA de rango moderado sobre un modelo de 3B.

La model card está prácticamente vacía (todos los campos marcados como "[More Information Needed]"), por lo que la mayor parte de las especificaciones técnicas, datos de entrenamiento y evaluación no están disponibles. La información que se puede aportar se deriva de los metadatos del repositorio y del conocimiento público del modelo base NVIDIA GR00T-N1.7-3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre NVIDIA GR00T-N1.7-3B (modelo VLA basado en transformer) |
| Parametros totales | No disponible para el adaptador; modelo base de 3B parámetros (según nombre del checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantización depende del modelo base) |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | peft 0.21.0 |
| Tamano del repo | 0,8 GB |
| Modelo base | nvidia/GR00T-N1.7-3B (referenciado por ruta local en los tags) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango insertadas en las capas del modelo base NVIDIA GR00T-N1.7-3B. El modelo base es un VLA de NVIDIA diseñado para control robótico: recibe observaciones visuales e instrucciones en lenguaje natural y produce acciones motoras. El nombre del repositorio indica un ajuste fino sobre una tarea de agarre ("grasp") de un objeto tipo ventilador ("fan"), con un dataset de aproximadamente 10 000 episodios o muestras y una configuración de rango/alpha que el identificador "Le-010-5" parece codificar, aunque no se detalla.

No hay información publicada sobre hiperparámetros de entrenamiento (learning rate, rango del LoRA, alpha, dropout, número de épocas), composición del dataset, ni si se emplearon técnicas de RLHF o DPO. La model card no documenta el procedimiento de entrenamiento ni las versiones de software más allá de PEFT 0.21.0. Tampoco se especifica si el adaptador cubre solo las capas de atención o también las MLP, ni si se entrenó con precisión mixta bf16 o fp16.

## Capacidades

- Control robótico de manipulación: el adaptador está especializado en una tarea de agarre concreta sobre el modelo base GR00T, por lo que hereda la capacidad del modelo base de mapear observaciones visuales y consignas de lenguaje a acciones motoras.
- Percepción visual-lenguaje-acción: al estar construido sobre un VLA, el sistema completo puede procesar imágenes de cámara y texto para generar comandos de actuación.
- Especialización en tarea: el ajuste LoRA está orientado a un escenario específico (agarre de un ventilador), lo que reduce la generalidad frente al modelo base.
- No se documentan capacidades de generación de texto, código, matemáticas ni tool calling, ya que el modelo base es un VLA y no un LLM conversacional.
- Soporte multilingüe: no disponible.
- Modo thinking, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Manipulación robótica de objetos específicos: el adaptador se puede cargar sobre GR00T-N1.7-3B para que un brazo robótico ejecute la tarea de agarre de un ventilador en un entorno controlado, reutilizando el modelo base y solo los pesos LoRA.
- Investigación en aprendizaje por imitación: sirve como ejemplo reproducible de cómo especializar un VLA de 3B con un dataset de 10 000 muestras y PEFT, útil para comparar estrategias de ajuste fino en robótica.
- Prototipado rápido en laboratorio: al ocupar solo 0,8 GB, el adaptador se puede versionar y distribuir con facilidad entre estaciones de trabajo que ya tengan el modelo base descargado.
- Evaluación de transferencia de tareas: permite estudiar cuánto del comportamiento del modelo base se conserva tras un ajuste LoRA de bajo rango en una tarea de grasping.
- Despliegue en entornos con recursos limitados: al no requerir reentrenar el modelo completo, se puede integrar en pipelines de inferencia que ya sirvan GR00T-N1.7-3B.
- Docencia y formación: como ejemplo de flujo PEFT aplicado a robótica, con un artefacto pequeño y un modelo base público de NVIDIA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa 0,8 GB en safetensors, pero la inferencia requiere cargar el modelo base GR00T-N1.7-3B completo.
- VRAM estimada: no disponible para el modelo base en la información proporcionada; un modelo de 3B parámetros en bf16 requiere del orden de 6-8 GB solo para pesos, más memoria para activaciones y observaciones visuales.
- GPU recomendadas: no disponible. Por el tamaño del modelo base, es plausible que quepa en GPUs consumer de gama alta (RTX 3090/4090 con 24 GB), pero no se confirma en la documentación.
- Opciones de despliegue: PEFT 0.21.0 es la librería declarada; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que además no son el entorno habitual para modelos VLA.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| gr00t_grasp-fan_Le-010-5_10k_LoRA (este) | Adaptador sobre 3B | No disponible | No disponible | Hugging Face, 0 descargas | LoRA especializado en grasping |
| NVIDIA GR00T-N1.7-3B | 3B | No disponible | No disponible en esta ficha | Hugging Face (nvidia) | Modelo base VLA generalista |
| Alternativas VLA open source (p. ej. OpenVLA) | ~7B (tipico) | No disponible | No disponible en esta ficha | Hugging Face | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de datos de rendimiento comparativo verificables para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Model card vacía: todos los campos de la documentación del autor están sin rellenar, lo que impide verificar el procedimiento de entrenamiento, los datos y la evaluación.
- Licencia no especificada: no se puede confirmar si el uso comercial está permitido; además, la licencia del adaptador no puede ser más permisiva que la del modelo base NVIDIA GR00T, que debe consultarse por separado.
- Especialización estrecha: el adaptador está entrenado para una tarea concreta (agarre de un ventilador); no se debe esperar generalización a otros objetos o escenarios.
- Dependencia del modelo base: los tags referencian una ruta local del autor, no un identificador público de Hugging Face; es necesario localizar y descargar nvidia/GR00T-N1.7-3B por separado.
- Sin métricas de éxito: no hay datos de tasa de éxito del agarre ni de robustez ante variaciones de iluminación, posición u oclusión.
- Riesgo de sobreajuste: con 10 000 muestras y un LoRA de bajo rango, es probable que el adaptador se ajuste a las condiciones del dataset de entrenamiento.
- Sin información sobre sesgos: no se documentan sesgos demográficos, de percepción ni de comportamiento motor.
- Repositorio sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validación por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/gr00t_grasp-fan_Le-010-5_10k_LoRA
- Modelo base referenciado: nvidia/GR00T-N1.7-3B (identificador público en Hugging Face; la ruta exacta del snapshot figura en los tags del repositorio)
- Paper de referencia de LoRA citado en los tags: https://arxiv.org/abs/1910.09700 (Lacoste et al., 2019, Machine Learning Impact calculator; citado en la model card)
- Librería PEFT: https://github.com/huggingface/peft
- Calculadora de impacto medioambiental: https://mlco2.github.io/impact

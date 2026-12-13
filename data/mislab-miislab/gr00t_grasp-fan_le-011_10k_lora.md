# MISLab-MiiSLab/gr00t_grasp-fan_Le-011_10k_LoRA

## Resumen

Este repositorio contiene un adaptador LoRA (Low-Rank Adaptation) entrenado sobre el modelo base NVIDIA GR00T-N1.7-3B, un modelo de vision-lenguaje-accion (VLA) orientado a robótica y control de robots. El adaptador ha sido publicado por el grupo MISLab-MiiSLab y su nombre sugiere un ajuste fino para una tarea concreta de agarre (grasp) sobre un objeto tipo ventilador (fan) en un entorno etiquetado como Le-011, con un conjunto de entrenamiento de aproximadamente 10 000 muestras.

El artefacto no es un modelo completo: es un conjunto de pesos PEFT que debe cargarse junto con el modelo base GR00T-N1.7-3B para funcionar. El tamaño del repositorio (0,8 GB) es coherente con un adaptador LoRA de rango moderado sobre un modelo de 3 000 millones de parámetros, no con los pesos completos del modelo.

La relevancia de esta ficha es limitada: la model card está prácticamente vacía (plantilla por defecto sin rellenar), no se especifican licencia, idiomas, datos de entrenamiento ni resultados de evaluación. Se trata, por tanto, de un artefacto de investigación interno con documentación mínima, útil únicamente como referencia para quien quiera reproducir o reutilizar un ajuste LoRA sobre GR00T.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre modelo base NVIDIA GR00T-N1.7-3B (VLA, vision-lenguaje-accion) |
| Parametros totales | no disponible (el adaptador ocupa 0,8 GB; el modelo base tiene 3B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en safetensors; el modelo base admite las cuantizaciones que soporte GR00T) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Version de PEFT | 0.21.0 |
| Tamano del repositorio | 0,8 GB |
| Modelo base | nvidia/GR00T-N1.7-3B (referenciado por ruta local en el campo base_model) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA, es decir, un conjunto de matrices de bajo rango inyectadas en las capas del modelo base que se entrenan mientras los pesos originales permanecen congelados. El modelo base es NVIDIA GR00T-N1.7-3B, un modelo de visión-lenguaje-acción de 3 000 millones de parámetros diseñado para generar acciones motoras a partir de observaciones visuales e instrucciones en lenguaje natural. La combinación de un backbone de lenguaje/visión con una cabeza de acción es la arquitectura típica de los modelos VLA para robótica.

No se dispone de información sobre el procedimiento de entrenamiento: la model card no indica número de tokens, composición del dataset, hiperparámetros (rango LoRA, alpha, tasa de aprendizaje, precisión mixta) ni si hubo etapas de RLHF o DPO. El nombre del repositorio sugiere un ajuste sobre una tarea de agarre con aproximadamente 10 000 muestras, pero este dato no está confirmado en la documentación. Tampoco se documentan innovaciones técnicas específicas del adaptador.

## Capacidades

- Control de robots mediante políticas de visión-lenguaje-acción heredadas del modelo base GR00T-N1.7-3B.
- Generación de acciones de agarre (grasp) especializadas para la tarea concreta del ajuste, presumiblemente sobre un objeto tipo ventilador.
- Percepción visual e interpretación de instrucciones en lenguaje natural, según las capacidades del modelo base.
- No se documentan capacidades de tool calling, agentes multi-paso, razonamiento explícito ni modo thinking.
- Capacidades multilingües: no disponibles.
- No se documentan capacidades de audio ni de visión más allá de lo que herede del modelo base.

## Casos de uso

- Investigación en manipulación robótica: el adaptador puede cargarse sobre GR00T-N1.7-3B para reproducir experimentos de agarre en un entorno controlado y comparar el efecto del ajuste fino frente al modelo base sin adaptar.
- Prototipado de políticas de agarre específicas: sirve como punto de partida para entrenar variantes sobre objetos similares, reutilizando el adaptador como inicialización en lugar de partir de cero.
- Evaluación de técnicas LoRA en modelos VLA: al ser un adaptador pequeño (0,8 GB), permite estudiar el impacto del rango y de los datos de ajuste en tareas de control sin necesidad de reentrenar el modelo completo.
- Automatización de tareas de pick-and-place en laboratorio: si el ajuste funciona según lo esperado, podría integrarse en un pipeline de percepción-acción para recoger objetos tipo ventilador en una celda robotizada.
- Docencia y formación: útil como ejemplo práctico de ajuste PEFT sobre un modelo de robótica para cursos de aprendizaje automático aplicado.
- Reproducibilidad de experimentos internos: al publicarse los pesos del adaptador, otros grupos pueden verificar resultados del laboratorio autor siempre que dispongan del modelo base y del entorno de simulación o robot original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El adaptador en sí ocupa 0,8 GB y puede almacenarse en cualquier disco; la VRAM necesaria la determina el modelo base GR00T-N1.7-3B.
- Para el modelo base de 3B parámetros en precisión bf16 se estiman del orden de 6-8 GB de VRAM solo para pesos, más memoria para activaciones y observaciones visuales; en cuantización de 8 bits podría reducirse a unos 4-5 GB, y en 4 bits a unos 2-3 GB (estimaciones orientativas, no confirmadas por el autor).
- GPU recomendadas: A100 o H100 para entrenamiento e inferencia de referencia; RTX 4090 (24 GB) debería ser suficiente para inferencia del modelo base en bf16; GPUs consumer de 8-12 GB podrían funcionar solo con cuantización agresiva.
- Opciones de despliegue: carga mediante la librería PEFT (versión 0.21.0 documentada) junto con el modelo base; no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gr00t_grasp-fan_Le-011_10k_LoRA (este) | adaptador sobre 3B | no disponible | LoRA sobre VLA | no disponible | Hugging Face, 0 descargas |
| NVIDIA GR00T-N1.7-3B (base) | 3B | no disponible | VLA | no disponible en esta ficha | Hugging Face (nvidia) |
| OpenVLA | 7B | no disponible | VLA | no disponible en esta ficha | Hugging Face |
| Otros adaptadores LoRA sobre GR00T | variable | no disponible | LoRA | variable | Hugging Face |

La comparación es limitada porque no se dispone de datos de rendimiento ni de licencia del artefacto evaluado. La alternativa más directa es el propio modelo base sin adaptador, que permitiría medir la ganancia del ajuste fino en la tarea de agarre.

## Limitaciones y advertencias

- La model card está sin completar: no hay información sobre licencia, uso previsto, datos de entrenamiento ni evaluación, lo que impide determinar si el uso comercial está permitido.
- Al ser un adaptador LoRA, no es utilizable de forma autónoma: requiere el modelo base GR00T-N1.7-3B, cuya licencia y condiciones de uso deben verificarse por separado.
- El campo base_model apunta a una ruta local del autor (/home/miislab-server10/...), lo que puede dificultar la carga automática y exige indicar manualmente el identificador del modelo base.
- Especialización muy estrecha: el nombre sugiere un ajuste para una única tarea de agarre sobre un objeto concreto; el rendimiento fuera de ese dominio es desconocido y probablemente degradado.
- Sin datos de evaluación, no es posible descartar sobreajuste al conjunto de 10 000 muestras ni estimar la tasa de éxito real en el robot.
- Riesgo de alucinación y sesgos: no evaluados; en modelos VLA el fallo se manifiesta como acciones incorrectas o inseguras, no solo como texto erróneo.
- No se documentan limitaciones de contexto ni de idioma, pero tampoco se garantiza soporte multilingüe.
- Para producción robótica se recomienda validación exhaustiva en simulación y en entorno real antes de cualquier despliegue.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/MISLab-MiiSLab/gr00t_grasp-fan_Le-011_10k_LoRA
- Paper de LoRA (referenciado en los tags): https://arxiv.org/abs/1910.09700
- Modelo base NVIDIA GR00T-N1.7-3B: https://huggingface.co/nvidia/GR00T-N1.7-3B (identificador inferido del campo base_model; no confirmado en la información proporcionada)
- Calculadora de impacto ambiental citada en la model card: https://mlco2.github.io/impact

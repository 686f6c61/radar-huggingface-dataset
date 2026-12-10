# HLDKNotFound/SMART-Med-Qwen3-VL-2B-Reward

## Resumen

SMART-Med-Qwen3-VL-2B-Reward es un adaptador LoRA de tipo reward model (modelo juez) construido sobre el modelo multimodal Qwen/Qwen3-VL-2B-Instruct. Lo desarrolla el usuario HLDKNotFound dentro del proyecto "smart-med" y su funcion es evaluar la calidad de respuestas candidatas en tareas de VQA medica (preguntas y respuestas sobre imagenes medicas). Recibe como entrada una imagen medica, una pregunta y una respuesta candidata, y devuelve tres puntuaciones enteras de 1 a 5 correspondientes a logicidad, correccion factual y fidelidad a la imagen.

El modelo se ha entrenado mediante SFT con LoRA sobre las anotaciones de calidad de respuestas del conjunto MedVR-3K. Su proposito practico es actuar como juez congelado dentro de un bucle de RL (GRPO) para el ajuste de modelos medicos, empleando el plugin de recompensas `medical_vqa_rewards.py`, que normaliza las puntuaciones y las pondera con pesos 0.3/0.5/0.2.

Es relevante porque ejemplifica el patron de usar un modelo pequeno (2B) como evaluador especializado en un dominio de alto riesgo como la imagen medica, lo que reduce el coste computacional del RL frente a usar un juez de gran tamano. Ahora bien, la informacion publicada es muy escasa: no hay licencia declarada, ni idiomas, ni benchmarks, ni resultados de evaluacion del propio juez.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Qwen3-VL-2B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | 2B en el modelo base; numero de parametros del adaptador no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye aparte |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Qwen/Qwen3-VL-2B-Instruct |
| Tipo de modelo | Reward model / juez de calidad de respuestas |
| Dataset de entrenamiento | MedVR-3K (anotaciones de calidad de respuestas) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) con LoRA sobre Qwen3-VL-2B-Instruct, un transformer multimodal que procesa imagenes y texto. El adaptador modifica el comportamiento del modelo base para convertirlo en un juez: dada una terna (imagen medica, pregunta, respuesta candidata), genera una salida con el formato `<answer>logic|factual|image</answer>`, donde cada campo es una puntuacion entera entre 1 y 5. La etiqueta "logic" evalua la coherencia del razonamiento, "factual" la correccion de los hechos medicos y "image" la fidelidad de la respuesta respecto a la imagen.

El entrenamiento se realizo sobre las anotaciones de calidad del conjunto MedVR-3K. La model card remite a `smart_med_training_config.json` para conocer las epocas, revisiones y ajustes exactos, pero ese fichero no forma parte de la informacion proporcionada, por lo que los hiperparametros concretos (rango del LoRA, alpha, learning rate, numero de pasos) no estan disponibles. No se menciona el uso de RLHF ni DPO en esta fase; el propio autor advierte que la perdida de entrenamiento por si sola no demuestra la calidad del juez ni reproduce los resultados de GRPO aguas abajo.

## Capacidades

- Evaluacion de calidad de respuestas medicas multimodales: puntua logicidad, correccion factual y fidelidad a la imagen en escala 1-5.
- Procesamiento conjunto de imagen y texto (hereda la torre visual de Qwen3-VL-2B-Instruct).
- Generacion de salida estructurada con el formato `<answer>logic|factual|image</answer>`.
- Uso como juez congelado en bucles de RL (GRPO) mediante el plugin `medical_vqa_rewards.py`.
- Normalizacion y ponderacion de puntuaciones por parte del plugin (pesos 0.3/0.5/0.2).
- Capacidades generales del modelo base (generacion de texto, razonamiento, vision) potencialmente preservadas, aunque el adaptador esta especializado en la tarea de juicio.
- Soporte de tool calling, agentes, audio o thinking mode: no disponible en la informacion proporcionada.

## Casos de uso

- Entrenamiento por RL de modelos medicos de VQA: el adaptador actua como funcion de recompensa congelada en GRPO, puntuando las respuestas generadas por el modelo en entrenamiento y guiando la optimizacion con las tres dimensiones de calidad.
- Filtrado de datos sinteticos medicos: antes de incorporar respuestas generadas a un dataset de entrenamiento, el juez puntua cada candidata y se descartan las que obtienen valores bajos en factualidad o fidelidad a la imagen.
- Evaluacion automatica de sistemas de VQA medica: comparar distintas versiones de un modelo o pipeline midiendo la distribucion de puntuaciones logic/factual/image sobre un conjunto de validacion.
- Control de calidad en asistentes clinicos de segunda opinion: usar el juez como capa de verificacion que marque respuestas potencialmente inconsistentes con la imagen antes de mostrarlas a un profesional.
- Investigacion en reward models de dominio: servir de punto de partida para estudiar el efecto de jueces pequenos (2B) frente a jueces grandes en tareas de razonamiento visual medico.
- Seleccion de mejores respuestas (best-of-N): generar varias respuestas candidatas y elegir la de mayor puntuacion agregada segun los pesos del plugin, reduciendo el coste frente a revision manual.
- Ajuste de modelos de imagen medica en entornos con recursos limitados: al ser un juez de 2B, el coste de inferencia del bucle de RL es mucho menor que con un juez de decenas de miles de millones de parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de acuerdo con anotadores humanos, correlacion con juicios de expertos ni resultados de GRPO reproducidos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; para un modelo base de 2B en precision fp16 se situaria en torno a 5-6 GB, y en cuantizacion de 8 bits o 4 bits podria reducirse a 2-4 GB, pero son estimaciones generales y no datos publicados para este adaptador.
- GPU recomendadas: no disponible. Por tamano del modelo base, una GPU consumer de gama media-alta (por ejemplo, RTX 3060 de 12 GB o superior) seria suficiente en principio, pero no hay confirmacion del autor.
- Cabe en GPU consumer: probablemente si, dado el tamano de 2B del modelo base; sin confirmacion oficial.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar Qwen3-VL-2B-Instruct y aplicar el adaptador con la libreria `peft`; el despliegue con vLLM, llama.cpp, Ollama o TGI no esta documentado en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de reward modeling medico multimodal ni datos de rendimiento que permitan una comparacion rigurosa.

## Limitaciones y advertencias

- Licencia no declarada: no se puede asumir uso comercial permitido; es imprescindible contactar con el autor o revisar el repositorio antes de usarlo en produccion.
- Idiomas no declarados: se desconoce si el juez funciona correctamente en castellano o solo en ingles.
- El propio autor advierte que la perdida de entrenamiento no demuestra la calidad del juez ni reproduce los resultados de GRPO aguas abajo; falta validacion independiente.
- Riesgo de alucinacion y de puntuaciones poco calibradas: al ser un modelo de 2B ajustado con LoRA, puede asignar puntuaciones altas a respuestas incorrectas o inconsistentes con la imagen.
- Dominio de alto riesgo: las puntuaciones no sustituyen la revision de un profesional sanitario; no debe usarse como unico filtro en decisiones clinicas.
- Dependencia de un plugin externo (`medical_vqa_rewards.py`) y de un esquema de pesos fijo (0.3/0.5/0.2) que condiciona la interpretacion de las puntuaciones.
- Popularidad nula en el momento de la consulta (0 descargas, 0 likes) y fecha de creacion futura respecto al momento de redaccion, lo que sugiere un artefacto de investigacion sin validacion de la comunidad.
- Sin informacion sobre sesgos demograficos en imagenes medicas ni sobre el equilibrio del dataset MedVR-3K.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/HLDKNotFound/SMART-Med-Qwen3-VL-2B-Reward
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Configuracion de entrenamiento (`smart_med_training_config.json`): referenciada en la model card, no incluida en la informacion disponible.
- Plugin de recompensas (`medical_vqa_rewards.py`): referenciado en la model card, no incluido en la informacion disponible.
- Dataset MedVR-3K: referenciado en la model card, sin enlace disponible.

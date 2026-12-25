# devhyun6318/Carrot_VLA

## Resumen

Carrot_VLA es un modelo de vision-language-action (VLA) orientado a robótica, publicado en Hugging Face por devhyun6318. Se construye como un adaptador LoRA sobre el modelo base allenai/Molmo2-ER, un modelo multimodal de AllenAI, y está entrenado específicamente para tareas de manipulación robótica evaluadas en el benchmark LIBERO. El objetivo es traducir instrucciones en lenguaje natural y observaciones visuales en acciones de control para robots manipuladores.

Con 50 descargas y ningún like en el momento de la consulta, se trata de un modelo muy reciente (creado en diciembre de 2026) y de nicho, con acceso restringido: requiere aceptar condiciones en Hugging Face antes de descargarlo. El repositorio ocupa 17,7 GB, coherente con los pesos del modelo base multimodal sobre el que se aplica el adaptador, y se distribuye con licencia Apache 2.0.

Su relevancia radica en que demuestra la aplicación de fine-tuning eficiente (LoRA) sobre un VLM grande para el dominio VLA, un área en la que la mayoría de los modelos públicos son específicos y de menor tamaño; sin embargo, la información pública disponible sobre arquitectura interna y datos de entrenamiento es muy limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en allenai/Molmo2-ER con adaptadores LoRA |
| Parametros totales | no disponible (recuento de parametros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria PyTorch) |

## Arquitectura y entrenamiento

El modelo se presenta como un adaptador LoRA sobre allenai/Molmo2-ER, un modelo multimodal de AllenAI que combina un codificador visual con un modelo de lenguaje. Carrot_VLA hereda esa arquitectura vision-language y añade capacidades de predicción de acciones para robótica, entrenadas sobre el benchmark LIBERO, orientado a manipulación en entornos de escritorio simulado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF o DPO, ni sobre innovaciones técnicas específicas como decodificación especulativa o atención lineal. Los metadatos indican únicamente el uso de LoRA como método de adaptación y la referencia al modelo base Molmo2-ER.

## Capacidades

- Comprensión de instrucciones en lenguaje natural combinada con observaciones visuales (vision-language).
- Predicción de acciones robóticas (vision-language-action) para control de manipuladores.
- Evaluación orientada a tareas del benchmark LIBERO (manipulación en simulación).
- Adaptación mediante LoRA sobre un VLM base, lo que permite ajustes específicos de dominio sin reentrenar el modelo completo.
- Capacidades multimodales heredadas del modelo base Molmo2-ER (no detalladas en la información disponible).
- Soporte de tool calling, agentes, razonamiento multi-paso y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Control de brazos robóticos en simulación: el modelo traduce una instrucción (por ejemplo, "coloca el objeto en el cajón") y la imagen de la escena en acciones para el manipulador, aprovechando su entrenamiento sobre LIBERO.
- Investigación en VLA con fine-tuning eficiente: sirve como referencia para aplicar LoRA sobre un VLM grande y evaluar el coste/beneficio frente a entrenar un VLA desde cero.
- Benchmarking de manipulación: útil para reproducir o comparar resultados en las tareas LIBERO, dado que el modelo está etiquetado explícitamente con ese benchmark.
- Prototipado de asistentes robóticos de escritorio: tareas de pick-and-place en entornos simulados antes de trasladar políticas a hardware real.
- Evaluación de adaptadores LoRA multioltipo: el repositorio permite estudiar cómo un adaptador sobre Molmo2-ER preserva o modifica las capacidades vision-language del modelo base.
- Educación y divulgación: ejemplo práctico de pipeline completo (modelo base, adaptador LoRA, dataset LIBERO, evaluación) para cursos de robótica y aprendizaje profundo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el recuento de parámetros no está verificado y la información pública no permite estimarla con rigor).
- GPU recomendadas: no disponible en la información proporcionada; el tamaño del repositorio (17,7 GB) sugiere pesos de un VLM de varios miles de millones de parámetros, lo que habitualmente requiere GPUs de gama alta (A100/H100) o cuantización para consumo.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan opciones específicas; al ser un modelo PyTorch con safetensors y adaptadores LoRA, cabría esperar despliegue con bibliotecas de inferencia PyTorch, pero no está confirmado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Carrot_VLA | VLA (LoRA sobre Molmo2-ER), benchmark LIBERO | no disponible | Apache 2.0 | Gated en Hugging Face |
| AllenAI Molmo2-ER (modelo base) | VLM | no disponible | no disponible | Público en Hugging Face |
| Otros VLA públicos (p. ej. basados en LLaVA/PaliGemma) | VLA específicos de robótica | no disponible | variable | variable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Acceso restringido (gated): es necesario aceptar las condiciones en Hugging Face para descargar el modelo.
- Información pública muy escasa: no hay detalles sobre arquitectura interna, datos de entrenamiento ni evaluación, lo que dificulta validar su comportamiento en producción.
- Entrenado sobre LIBERO: su generalización a entornos reales o a tareas fuera de ese benchmark no está documentada y es probable que sea limitada.
- Riesgo de alucinación y errores en la predicción de acciones inherente a los modelos VLA; no consta validación en hardware físico.
- Sesgos: no disponible en la información proporcionada.
- Idiomas soportados: no disponible; la cobertura multilingüe de las instrucciones no está confirmada.
- Licencia Apache 2.0 permite uso comercial, pero al derivar de Molmo2-ER conviene revisar las condiciones del modelo base antes de desplegarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/devhyun6318/Carrot_VLA
- Modelo base: https://huggingface.co/allenai/Molmo2-ER

# jinzijie-bupt/whose-gain-qwen7b-grpo-qf-s2

## Resumen

`whose-gain-qwen7b-grpo-qf-s2` es un ajuste fino completo (full fine-tune) de Qwen2.5-VL-7B-Instruct desarrollado por jinzijie-bupt como parte del experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve una tarea concreta: el anclaje temporal de eventos en video (video temporal grounding), es decir, localizar el intervalo de tiempo exacto de un evento descrito en lenguaje natural dentro de un video.

El modelo se entrena con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas basadas en IoU y en el formato de la respuesta. Su interes no es tanto el rendimiento absoluto como la pregunta experimental que aborda: si el orden de los elementos de entrada (video primero frente a consulta primero) cambia la precision del anclaje, y si el entrenamiento con un orden especifico modifica esa dependencia. El checkpoint publicado corresponde a la variante entrenada con la consulta primero (seed 2).

Arquitectonicamente hereda el diseno de Qwen2.5-VL-7B-Instruct (transformer multimodal vision-language con unos 8.292 millones de parametros) y se distribuye en safetensors con licencia Apache 2.0. Por su naturaleza de checkpoint de investigacion, su uso esperado es la reproduccion de resultados y la investigacion en grounding temporal, no el despliegue generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal vision-language (Qwen2.5-VL, vision encoder + LLM decoder) |
| Parametros totales | 8.292.166.656 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens de prompt maximo en entrenamiento; longitud de contexto completa no disponible |
| Tipos de cuantizacion | no disponible (checkpoint en BF16; no se publican variantes cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 16,6 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-VL-7B-Instruct, un transformer multimodal que combina un codificador visual con un decodificador de lenguaje y procesa video mediante muestreo de fotogramas (2 fps en la evaluacion), con metadatos explicitos de fps, numero total de fotogramas, duracion e indices de fotograma. No se introducen cambios arquitectonicos respecto al modelo base: se trata de un ajuste fino completo de todos los pesos.

El entrenamiento usa GRPO con recompensas de IoU y de formato de respuesta, ocho generaciones por prompt, beta 0,04, tasa de aprendizaje 1e-6, longitud maxima de prompt de 8.192 tokens y longitud maxima de finalizacion de 64 tokens. Los datos se muestrean con semilla 20261125 desde 2.500 consultas de entrenamiento de Charades-STA. Se entrena una epoca en cuatro GPU con un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de ocho), en BF16, con FlashAttention 2 y gradient checkpointing. La variante publicada corresponde al orden "consulta primero" con semilla de orden 2.

## Capacidades

- Anclaje temporal de eventos en video: devuelve los tiempos de inicio y fin (en segundos, con dos decimales) del evento descrito, en el formato `start time to end time` dentro de etiquetas `<answer>`.
- Comprension imagen-texto y video-texto heredada de Qwen2.5-VL (pipeline `video-text-to-text`, tipo `qwen2_5_vl`).
- Razonamiento guiado por prompt con plantilla especifica de grounding y etiquetas think del modelo base.
- Procesamiento de video con muestreo de fotogramas configurable (fps, total_pixels, min_pixels, max_frames).
- Generacion determinista recomendada (`do_sample=False`) para reproducir la evaluacion.
- Soporte de tool calling / function calling: no disponible (no se documenta en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (fuera del alcance del ajuste).
- Capacidades multilingues: no disponible.
- Capacidades especiales: ninguna adicional documentada; el checkpoint esta especializado en grounding temporal.

## Casos de uso

- Recuperacion de momentos en archivos de video: dado un video y una consulta textual, el modelo localiza el intervalo exacto del evento, util para indexacion y busqueda semantica en plataformas de video.
- Anotacion asistida de datasets de grounding: el modelo puede preetiquetar intervalos temporales sobre Charades-STA u otros corpus similares, reduciendo el coste de anotacion manual antes de revision humana.
- Investigacion en protocolos de evaluacion: el checkpoint permite reproducir el experimento de orden de entrada (video primero frente a consulta primero) y comparar el efecto del orden en R@0.5 con el parser extendido y el original.
- Analisis de clips deportivos o de vigilancia: localizar el momento exacto de un evento descrito ("el jugador lanza a puerta") para generar resumenes o recortes automaticos.
- Moderacion y revision de contenido audiovisual: identificar el tramo temporal donde ocurre un evento descrito para revision humana focalizada, con la advertencia de que el modelo no es un clasificador de seguridad.
- Linea base para experimentos de RL: servir como referencia entrenada con GRPO (recompensas IoU + formato) al comparar metodos de grounding temporal en el mismo conjunto Charades-STA.
- Evaluacion de robustez al orden de entrada: medir la sensibilidad del modelo a la disposicion de los elementos del prompt, relevante para disenar plantillas de inferencia estables.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video primero | 62,0 | 49,3 | 49,3 |
| Consulta primero | 67,5 | 67,5 | 67,5 |

El modelo fue entrenado con el orden "consulta primero", y en ese orden obtiene 67,5 de R@0.5 tanto con el parser extendido como con el original. Con el orden inverso (video primero) la precision cae a 62,0 (lenient) y 49,3 (strict/original). No se publican comparativas con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16-17 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda al menos 24 GB para video con muchos fotogramas.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A6000 para inferencia comoda; en consumer, RTX 4090 (24 GB) es el minimo practico en BF16.
- Cabe en consumer GPU: si en RTX 4090 con BF16 y configuracion de fotogramas moderada; en GPUs de 16 GB requeriria cuantizacion, no publicada por el autor.
- Opciones de despliegue: vLLM 0.11.0 (usado en la evaluacion), Transformers 5.13.0 con PyTorch 2.12.1, qwen-vl-utils, decord y accelerate; endpoints compatibles con text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponibles. El coste depende fuertemente del numero de fotogramas muestreados (2 fps, `max_frames=768`, `total_pixels=2809856` en el ejemplo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | R@0.5 Charades-STA | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-qf-s2 | 8,29 B | 8.192 (prompt de entrenamiento) | 67,5 (consulta primero) / 62,0 (video primero) | Apache 2.0 | Hugging Face |
| Qwen2.5-VL-7B-Instruct (modelo base) | 8,29 B | no disponible en la informacion | no disponible | Apache 2.0 | Hugging Face |
| Alternativas de grounding temporal | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado en la informacion disponible resultados de otros modelos comparables sobre el mismo protocolo de evaluacion.

## Limitaciones y advertencias

- Checkpoint de investigacion: disenado para reproducir un experimento concreto de orden de entrada, no como modelo generalista de produccion.
- Fuerte dependencia del orden de entrada: con el orden de test invertido al de entrenamiento, R@0.5 cae de 67,5 a 62,0 (lenient) o 49,3 (strict), por lo que la plantilla de inferencia debe respetar el orden consulta primero.
- Entrenado sobre Charades-STA (dominio de actividades cotidianas en interiores): la generalizacion a otros dominios de video no esta documentada.
- Riesgo de alucinacion en los intervalos temporales: el modelo puede devolver marcas de tiempo plausibles pero incorrectas; se recomienda validacion o post-procesado.
- Formato de salida rigido: requiere la plantilla exacta y etiquetas `<answer>`; desviaciones del formato degradan la evaluacion.
- Idiomas soportados no documentados: no hay garantia de rendimiento en castellano ni en otros idiomas distintos del ingles de las consultas de entrenamiento.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base Qwen2.5-VL-7B-Instruct.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y los datos de entrenamiento (Charades-STA) tienen sus propias condiciones que deben verificarse.
- Stack de inferencia muy especifico (Transformers 5.13.0, PyTorch 2.12.1, vLLM 0.11.0): versiones distintas pueden alterar los resultados.
- Solo 21 descargas y 0 likes en el Hub: sin validacion comunitaria ni mantenimiento documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-qf-s2
- Articulo (arXiv): https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

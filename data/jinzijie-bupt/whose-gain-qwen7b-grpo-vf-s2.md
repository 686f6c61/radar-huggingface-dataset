# jinzijie-bupt/whose-gain-qwen7b-grpo-vf-s2

## Resumen

`whose-gain-qwen7b-grpo-vf-s2` es un ajuste fino completo de Qwen2.5-VL-7B-Instruct desarrollado por jinzijie-bupt (Zijie Jin y colaboradores) para el experimento de orden de entrada del articulo *Whose Gain Is It? Separating Protocol from Method in Video Temporal Grounding* (arXiv:2612.34834). El modelo resuelve una pregunta metodologica concreta: si el orden en que se presentan el video y la consulta textual al modelo afecta a la precision del anclaje temporal de eventos (video temporal grounding), y si el entrenamiento con un orden fijo modifica esa dependencia.

El repositorio contiene los pesos completos en BF16 (8.292.166.656 parametros, ~16,6 GB) y se distribuye con licencia Apache 2.0. El entrenamiento se realizo con GRPO (Group Relative Policy Optimization) sobre 2.500 consultas de entrenamiento de Charades-STA, con recompensas de IoU y de formato de respuesta, y con el video siempre en primer lugar. El resultado principal es una dependencia fuerte del orden: con el video primero se obtiene un R@0.5 de 69,0, mientras que invirtiendo el orden (consulta primero) cae a 40,4.

Es relevante ahora porque documenta que parte de las ganancias atribuidas a metodos de RL para grounding pueden deberse a artefactos de protocolo (orden de entrada, parser de evaluacion) y no al metodo en si, algo critico para quien compare modelos de video grounding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal tipo Qwen2.5-VL (vision encoder + LLM decoder) |
| Parametros totales | 8.292.166.656 (~8,3 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el entrenamiento uso maximo de prompt de 8.192 tokens y maximo de completion de 64 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponibles (heredados de Qwen2.5-VL-7B-Instruct, no declarados en la ficha) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Qwen2.5-VL-7B-Instruct, un modelo vision-lenguaje con encoder visual y decoder de lenguaje, adaptado aqui a la tarea de video-text-to-text con anclaje temporal. Los pesos se guardan en BF16 y el pipeline declarado en el Hub es `video-text-to-text`.

El entrenamiento usa GRPO con dos recompensas (IoU entre el intervalo predicho y el de referencia, y formato de respuesta), ocho generaciones por prompt, beta 0,04, learning rate 1e-6, longitud maxima de prompt de 8.192 tokens y de completion de 64 tokens. Los datos se muestrearon con semilla 20261125 de 2.500 consultas de entrenamiento de Charades-STA. El orden de entrenamiento fue "video primero" con semilla de orden 2. Se realizo una epoca en cuatro GPU, un ejemplo por dispositivo y dos pasos de acumulacion de gradiente (batch efectivo de ocho), en BF16 con FlashAttention 2 y gradient checkpointing. La innovacion destacable no es arquitectonica sino metodologica: el modelo se usa como sonda para separar el efecto del protocolo (orden de entrada y parser de evaluacion) del efecto del metodo de RL.

## Capacidades

- Anclaje temporal de eventos en video: devuelve inicio y fin en segundos con dos decimales dentro de etiquetas `<answer>`.
- Generacion de texto multimodal a partir de video y consulta textual en lenguaje natural.
- Razonamiento sobre intervalos temporales con recompensa de IoU durante el entrenamiento.
- Procesamiento de video muestreado a 2 fps con metadatos explicitos de frames (`fps`, `total_num_frames`, `duration`, `frames_indices`).
- Soporte de plantillas de chat de Qwen2.5-VL mediante `apply_chat_template`.
- Capacidad de invertir el orden de los items de contenido (video primero o consulta primero) para probar sensibilidad al protocolo.
- Capacidades generales heredadas de Qwen2.5-VL-7B-Instruct (vision-lenguaje, instrucciones): no detalladas en la model card.
- Tool calling y modo thinking: no disponibles en la informacion proporcionada.

## Casos de uso

- Evaluacion reproducible de video temporal grounding: usar el modelo con el prompt de referencia, vLLM 0.11.0, Transformers 4.57.6 y 2 fps sobre las primeras 1.000 consultas de test de Charades-STA para replicar el R@0.5 de 69,0 con video primero. Es adecuado porque el stack de evaluacion esta documentado de forma exacta.
- Auditoria de protocolos de investigacion: ejecutar el mismo modelo con el orden invertido (consulta primero) para medir la caida a 40,4 y detectar si una comparativa publicada depende del orden de entrada.
- Estudio de parsers de evaluacion: comparar el parser extendido (lenient) frente al parser estricto y al original, ya que la model card reporta las tres columnas, para cuantificar cuanto de una mejora reportada proviene del parser.
- Linea base para nuevos metodos de RL: servir como referencia entrenada con GRPO y semilla fija (20261125) frente a la cual comparar metodos propuestos en grounding, controlando el orden de entrada.
- Localizacion de acciones en clips cortos: en pipelines de analisis de video donde se necesita el intervalo de un evento descrito en texto (por ejemplo, "la persona abre la puerta") con precision de dos decimales.
- Generacion de datos de entrenamiento y evaluacion: usar las respuestas del modelo sobre Charades-STA para construir pares consulta-respuesta y analizar la sensibilidad al orden, apoyandose en el dataset publicado por los autores.
- Analisis de robustez de sistemas multimodales: medir el impacto de reordenar la entrada en un modelo de produccion antes de fijar la plantilla de prompt, ya que la diferencia observada (69,0 frente a 40,4) es de casi 29 puntos.

## Benchmarks y rendimiento

Evaluacion sobre las primeras 1.000 consultas de test de Charades-STA, prompt de referencia, vLLM 0.11.0 con Transformers 4.57.6, 2 fps. R@0.5 en porcentaje.

| Orden de test | Lenient R@0.5 | Strict R@0.5 | Original lenient R@0.5 |
|---|---:|---:|---:|
| Video primero | 69,0 | 69,0 | 69,0 |
| Consulta primero | 40,4 | 40,4 | 40,4 |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) ni comparativas numericas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan unos 16,6 GB, por lo que se necesita aproximadamente 18-20 GB de VRAM contando activaciones y cache KV para video; con cuantizacion a 8 bits o 4 bits (no publicada por el autor) el requisito bajaria, pero no hay datos oficiales.
- GPU recomendadas: el entrenamiento se realizo en cuatro GPU (modelo no especificado en la model card); para inferencia son adecuadas A100 40/80 GB, H100 y L40S.
- GPU de consumo: cabe en RTX 4090 (24 GB) en BF16 con margen ajustado y en GPUs de 24 GB o superiores; en GPUs de 16 GB seria necesario cuantizar, sin receta oficial disponible.
- Opciones de despliegue: vLLM 0.11.0 con Transformers 4.57.6 (stack usado en la evaluacion), Transformers 5.13.0 con PyTorch 2.12.1, `qwen-vl-utils`, `decord` y `accelerate`. El Hub declara `text-generation-inference` y `endpoints_compatible`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| whose-gain-qwen7b-grpo-vf-s2 | ~8,3 B | no disponible (prompt de entrenamiento 8.192) | Ajuste GRPO de Qwen2.5-VL-7B para grounding temporal | Apache 2.0 | Hugging Face (25 descargas) |
| Qwen/Qwen2.5-VL-7B-Instruct | ~8,3 B | no disponible en esta ficha | Modelo base vision-lenguaje generalista | Apache 2.0 | Hugging Face |
| Alternativas de video temporal grounding | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion documentada en la informacion disponible es frente al modelo base Qwen2.5-VL-7B-Instruct, del que deriva por ajuste fino completo; no se aportan metricas del base en Charades-STA en la model card.

## Limitaciones y advertencias

- Sensibilidad extrema al orden de entrada: el rendimiento cae de 69,0 a 40,4 R@0.5 al colocar la consulta antes que el video. Cualquier integracion en produccion debe fijar y validar el orden de los items de contenido.
- El modelo esta especializado en una unica tarea (anclaje temporal en Charades-STA) y su uso fuera de ese dominio no esta evaluado.
- El ajuste se hizo sobre 2.500 consultas de entrenamiento y una epoca, con semilla fija; el riesgo de sobreajuste al conjunto y al formato de prompt de referencia es alto.
- La evaluacion se limita a 1.000 consultas de test de Charades-STA con un stack de versiones muy concreto (vLLM 0.11.0, Transformers 4.57.6, 2 fps); cambiar versiones o fps puede alterar las cifras.
- Riesgo de alucinacion de intervalos temporales: el modelo puede devolver marcas de tiempo plausibles pero incorrectas, especialmente con videos largos o eventos ambiguos.
- Idiomas soportados no declarados; el prompt de referencia esta en ingles.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-VL-7B-Instruct tiene sus propios terminos que conviene revisar.
- Repositorio con muy poca traccion (25 descargas, 0 likes) y creado en diciembre de 2026; no hay evidencia de mantenimiento ni de soporte.
- No se proporcionan recetas de cuantizacion ni pesos GGUF, lo que limita el despliegue en hardware de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jinzijie-bupt/whose-gain-qwen7b-grpo-vf-s2
- Articulo: https://arxiv.org/abs/2612.34834
- Repositorio de codigo y protocolos: https://github.com/jinzijie-bupt/Whose-Gain-Is-It
- Dataset: https://huggingface.co/datasets/jinzijie-bupt/Whose-Gain-Is-It
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct

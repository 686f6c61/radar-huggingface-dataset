# hongzhuyi/CodeAsVAE-Qwen3.5-9B-GRPO

## Resumen

CodeAsVAE-Qwen3.5-9B-GRPO es un modelo multimodal de reconstruccion de video que trata el programa ejecutable como un espacio latente. Lo desarrolla el usuario independiente hongzhuyi sobre el modelo base Qwen/Qwen3.5-9B, y se entrena mediante un curriculum de SFT en tres etapas seguido de aprendizaje por refuerzo GRPO multi-turno. El modelo resuelve un problema muy concreto: dado un conjunto de 16 fotogramas muestreados de un video y un presupuesto de bytes, genera un programa compacto que reconstruye el video con la mayor fidelidad posible bajo esa restriccion de tasa.

La relevancia del modelo es experimental y de investigacion: demuestra que un LLM multimodal de 9B parametros puede actuar como sintetizador de programas para compresion de video, alcanzando un 100% de validez ejecutable, 38,38 dB de PSNR medio (39,50 dB de mediana) y una relacion de compresion de 282,98x sobre clips de validacion no vistos. Ademas, en modo multi-turno con llamadas a herramientas reduce el MSE de fotograma en un 83,7% en una media de 3,98 turnos.

El modelo tiene 9.409.813.744 parametros, se distribuye en safetensors con licencia Apache 2.0 y un tamano de repositorio de 18,8 GB. No es un modelo de proposito general: su entrenamiento esta orientado a la sintesis de programas de reconstruccion de video y a la interaccion con herramientas de interprete.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Qwen3.5-9B |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B, un transformer multimodal con pipeline image-text-to-text, y se ajusta con un curriculum de SFT en tres etapas seguido de GRPO (Group Relative Policy Optimization) multi-turno. La innovacion central es el planteamiento "code-as-VAE": en lugar de un decodificador neuronal tradicional, el espacio latente lo constituye un programa ejecutable que especifica referencias a keyframes (`k`), referencias DAG entre fotogramas (`r`), warps de camara afines (`a`), campos de movimiento por bloques de 16x16 (`m`), desenfoque gaussiano (`s`), ganancia y sesgo de luma (`g`), offsets de luma por bloque (`d`) y reposicion condicional de teselas de textura (`p`).

El entrenamiento combina SFT supervisado con RL GRPO en un bucle interactivo de multiples turnos. En ese bucle el modelo inspecciona el par (reconstruccion actual, fotograma objetivo) e invoca herramientas del interprete (`motion`, `offsets`, `affine`, `blur`, `gain`, `refresh`, `commit`) de forma iterativa. No se especifican en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset.

## Capacidades

- Sintesis de programas de reconstruccion de video en un solo turno (`plan 2`) a partir de 16 fotogramas muestreados y un presupuesto de bytes.
- Generacion de programas con 100% de validez ejecutable segun la model card.
- Reconstruccion con control de tasa: 38,38 dB de PSNR medio y 282,98x de compresion sobre clips no vistos.
- Razonamiento multi-turno con llamadas a herramientas del interprete (`motion`, `offsets`, `affine`, `blur`, `gain`, `refresh`, `commit`).
- Bucle cerrado de refinamiento guiado por residuo: inspeccion de (reconstruccion actual, objetivo) y accion correctiva.
- Reduccion del MSE de fotograma del 83,7% en modo multi-turno.
- Capacidad multimodal de entrada imagen-texto (pipeline image-text-to-text).
- Soporte de tool calling / function calling orientado a las herramientas del interprete de video.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion en compresion de video neuronal: el modelo sirve como banco de pruebas para esquemas de compresion donde el decodificador es un interprete de programas en lugar de una red neuronal, permitiendo medir tasa-distorsion de forma reproducible.
- Prototipado de codecs programables: dado un clip y un presupuesto de bits, se genera un programa `plan 2` que puede ejecutarse en un interprete ligero, util para experimentar con codecs adaptativos sin reentrenar un decodificador.
- Reconstruccion iterativa con presupuesto ajustado: en escenarios donde el presupuesto de bytes es muy restrictivo, el modo multi-turno permite refinar la reconstruccion invocando herramientas hasta agotar el margen de error.
- Evaluacion de agentes multimodales: el bucle multi-turno con inspeccion de residuo y llamadas a herramientas constituye un entorno controlado para estudiar el comportamiento de agentes LLM en tareas de optimizacion visual.
- Generacion de datos sinteticos de entrenamiento para tareas de video: los programas generados pueden usarse como pares (programa, video) para entrenar otros modelos de sintesis de programas.
- Analisis de movimiento y camara: los campos de movimiento por bloques y los warps afines que emite el modelo pueden extraerse para estudiar movimiento en secuencias de video de forma interpretable.
- Docencia e investigacion en RL aplicado a LLM: el pipeline SFT + GRPO con recompensa basada en PSNR/MSE es un ejemplo concreto de entrenamiento por refuerzo con recompensa medible.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Validez ejecutable | 100% | Clips de validacion no vistos |
| PSNR medio | 38,38 dB | `plan 2`, un solo turno |
| PSNR mediana | 39,50 dB | `plan 2`, un solo turno |
| Mejora sobre SFT | +1,01 dB | PSNR |
| Relacion de compresion | 282,98x | Clips de validacion no vistos |
| Reduccion de MSE (multi-turno) | 83,7% (1865,5 -> 145,7) | `traj_multiturn` |
| Bloques macro calientes restantes | 0% | `traj_multiturn` |
| Turnos medios | 3,98 | `traj_multiturn` |

No se han publicado en la informacion disponible resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 19 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- Cuantizacion: no se documentan tipos de cuantizacion en la informacion disponible; si se generan versiones GGUF/AWQ, el modelo de 9B cabria en GPUs consumer de 12-16 GB con cuantizaciones de 4-8 bits, aunque esto no esta verificado por el autor.
- GPU recomendadas: A100 40/80 GB, H100, L40S para produccion; RTX 4090 (24 GB) para inferencia en bf16 ajustada.
- GPU consumer: cabe en RTX 4090 en bf16 con margen limitado; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB requeriria cuantizacion no documentada.
- Opciones de despliegue: transformers (libreria declarada); endpoints_compatible segun los tags del Hub. No se confirma soporte de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles. El modo multi-turno requiere una media de 3,98 turnos con llamadas a herramientas, lo que anade latencia frente al modo de un solo turno.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CodeAsVAE-Qwen3.5-9B-GRPO | 9,41B | no disponible | Reconstruccion de video via sintesis de programas | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-9B (base) | ~9B | no disponible | Multimodal image-text-to-text general | no disponible | Hugging Face |
| Codec neuronal de video tipico (p. ej. VAE aprendido) | variable | no aplica | Compresion/reconstruccion de video | variable | variable |

No se dispone de datos de benchmarks comparables entre estos modelos en la informacion proporcionada. La comparacion con codecs neuronales tradicionales no es directa porque este modelo sustituye el decodificador neuronal por un interprete de programas.

## Limitaciones y advertencias

- Modelo de investigacion altamente especializado: no esta pensado como asistente general ni como modelo de chat; su uso fuera de la reconstruccion de video no esta validado.
- Sesgos conocidos: no documentados en la informacion disponible; al derivar de Qwen3.5-9B puede heredar sesgos del modelo base.
- Riesgo de alucinacion: en este dominio se traduce en programas que no ejecutan o que producen reconstrucciones de baja calidad; la model card reporta 100% de validez ejecutable en validacion, pero no hay garantia fuera de la distribucion de entrenamiento.
- Limitaciones de contexto e idioma: la longitud de contexto y los idiomas soportados no estan documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero deben respetarse las condiciones del modelo base Qwen3.5-9B, cuya licencia no se detalla en la informacion disponible.
- Dependencia de un interprete externo: el modelo emite programas que requieren el interprete con las herramientas `motion`, `offsets`, `affine`, `blur`, `gain`, `refresh` y `commit`; sin el, las salidas no son utiles.
- Madurez: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion independiente de la comunidad.
- Presupuesto de bytes: el rendimiento esta condicionado al presupuesto especificado; los valores de PSNR y compresion reportados corresponden a la configuracion de evaluacion del autor y no son extrapolables a otros presupuestos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/hongzhuyi/CodeAsVAE-Qwen3.5-9B-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Paper, blog, repositorio o demo: no disponibles en la informacion proporcionada.

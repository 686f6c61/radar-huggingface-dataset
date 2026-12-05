# adidukrembzuai/MedChain-R1-9B

## Resumen

MedChain-R1-9B es un modelo de visión-lenguaje de 9.409.813.744 parámetros desarrollado por adidukrembzuai, especializado en *grounding* (localización) secuencial de imágenes médicas. Dado un breve conjunto de imágenes clínicas y una pregunta, el modelo genera primero un razonamiento anclado en la imagen (etiquetas think) y después devuelve una única caja delimitadora en coordenadas de píxel. Está construido sobre Qwen3.5-9B mediante *supervisión de cadena de pensamiento deliberativa* (dCoT-SFT) sobre el corpus de razonamientos MedChain, seguida de un ajuste con GRPO y una recompensa combinada de IoU y formato.

El modelo aborda un problema concreto: los modelos generalistas y médicos de gran tamaño rinden muy mal en tareas de localización comparativa entre imágenes (diferencia registrada, seguimiento de lesiones, consistencia entre vistas). MedChain-R1 introduce una supervisión explícita del razonamiento que obliga al modelo a identificar primero el hallazgo y después localizarlo, lo que según el paper mejora la precisión de localización de forma sustancial frente a modelos previos como MedSeq-Grounder.

Es relevante ahora porque demuestra que la supervisión de razonamiento a escala moderada (9B) puede superar a modelos especializados de mayor tamaño en tareas de grounding médico multimodal, y porque se distribuye con licencia Apache 2.0 junto con el corpus de datos y el benchmark MedSG-Bench, lo que facilita su reproducción y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje transformer (base Qwen3.5-9B), multimodal image-text-to-text |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B, un transformer multimodal de tipo image-text-to-text, y se afina en dos fases. La primera es dCoT-SFT (*deliberative chain-of-thought supervised fine-tuning*) sobre el corpus MedChain, que contiene 182.573 razonamientos filtrados que cubren las 8 tareas de MedSG-Bench y 10 modalidades de imagen. Cada razonamiento se generó en dos pasos: un VLM médico (FlemingVL-38B) redacta un razonamiento tipo *caption*, y un refinador multimodal (Qwen3.5-397B-A17B) reexamina las imágenes, la pregunta y la caja anotada para escribir una explicación condicionada por la caja con razonamiento cruzado explícito entre imágenes. La segunda fase aplica GRPO con una recompensa que combina IoU y formato, aunque según el paper esta fase aporta poco tras el dCoT-SFT (+0,37 mIoU en el modelo de 4B).

La innovación técnica central es la supervisión del razonamiento secuencial: el modelo no responde directamente con la caja, sino que primero escribe una justificación anclada en la imagen y después emite la caja. Los experimentos del paper muestran que forzar una respuesta inmediata reduce el mIoU en 2,9 puntos, y condicionar con un razonamiento de otra tarea lo reduce en 12,2 puntos, lo que evidencia que la calidad y pertinencia del contexto de razonamiento determinan la predicción.

## Capacidades

- Localización de hallazgos médicos en imágenes (radiología, MRI, CT y otras modalidades) mediante cajas delimitadoras en coordenadas de píxel.
- Grounding secuencial sobre múltiples imágenes: comparación de diferencias registradas y no registradas, seguimiento de objetos, consistencia entre vistas y grounding entre modalidades.
- Razonamiento clínico con cadena de pensamiento antes de la respuesta (etiquetas think), con explicaciones condicionadas por la caja anotada.
- Procesamiento multimodal image-text-to-text con soporte de múltiples imágenes de entrada.
- Tareas cubiertas por MedSG-Bench: diferencia registrada (RDG), diferencia no registrada (NRDG), multi-vista (MV), seguimiento de objetos (OT), concepto (VCG), parche (VPG), entre modalidades (CMG) y *referring* (RG).
- Soporte de *tool calling* / *function calling*: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.

## Casos de uso

- Comparación de estudios radiológicos seriados: el modelo recibe dos imágenes del mismo paciente en momentos distintos y localiza el nuevo hallazgo o el cambio de tamaño de una lesión, aprovechando su entrenamiento específico en tareas de diferencia registrada y no registrada.
- Seguimiento de lesiones en MRI o CT: dado un conjunto de cortes o vistas, el modelo identifica y localiza la misma estructura o lesión a lo largo de la secuencia, útil para monitorización de progresión tumoral.
- Segunda lectura asistida en radiología: el modelo genera un razonamiento clínico explícito antes de la caja, lo que permite al radiólogo auditar la lógica de la localización y no solo el resultado.
- Anotación semiautomática de datasets médicos: las cajas predichas con razonamiento asociado pueden servir como preanotaciones para revisión humana en pipelines de etiquetado de imágenes.
- Evaluación de consistencia entre modalidades: para casos con imagen de distinta modalidad (por ejemplo, radiografía y CT), el modelo localiza la correspondencia anatómica o patológica entre ambas.
- Investigación en razonamiento multimodal médico: el corpus MedChain y el benchmark MedSG-Bench permiten reproducir y extender experimentos de supervisión de cadena de pensamiento en grounding.
- Formación y docencia médica: el razonamiento intermedio sirve como material explicativo de cómo se localiza un hallazgo en una imagen concreta.

## Benchmarks y rendimiento

Resultados del paper en MedSG-Bench (9.630 preguntas de test), expresados como mIoU / Acc@0.5 en porcentaje. Se muestran los modelos más relevantes de la tabla.

| Grupo | Modelo | Tamano | Avg. mIoU / Acc@0.5 |
|---|---|---|---|
| General | Qwen2.5-VL | 72B | 13,35 / 6,12 |
| General | InternVL3 | 78B | 6,44 / 2,90 |
| General | LLaVA-OneVision | 72B | 13,21 / 5,18 |
| General | Migician | 7B | 20,29 / 11,39 |
| General | Qwen3.5 (zero-shot) | 27B | 4,42 / 3,15 |
| Medical | HuatuoGPT-Vision | 34B | 8,57 / 2,09 |
| Medical | MedGemma | 27B | 4,94 / 2,14 |
| Medical | MedGRPO-7B-RL | 7B | 6,27 / 2,45 |
| Medical | MedSeq-Grounder | 7B | 72,55 / 79,71 |
| Ours | MedChain-R1 (dCoT-SFT) | 4B | 74,96 / 82,37 |
| Ours | MedChain-R1 (+GRPO) | 4B | 75,32 / 82,89 |
| Ours | MedChain-R1 (dCoT-SFT) | 9B | 76,60 / no disponible |
| Ours | MedChain-R1 (dCoT-SFT) | 27B | 77,24 / no disponible |

El paper indica que el modelo de 27B supera al mejor modelo previo (MedSeq-Grounder) en 4,69 mIoU y 5,49 Acc@0.5. Las ganancias del dCoT-SFT frente a un modelo de 4B solo-respuesta son de +3,56 mIoU de media (IC 95%: 3,13–4,00), con +14,7 a +16,1 en grounding de diferencias y +6,5 en seguimiento de objetos, pero de −2,2 a −3,2 en multi-vista, parche y *referring*. No se han publicado en la información disponible los resultados desglosados por tarea del modelo de 9B.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo pesa 18,8 GB en precisión original (probablemente BF16). En BF16 se necesitan aproximadamente 19 GB solo para pesos, más memoria para el procesador visual y el KV cache; en cuantización de 8 bits rondaría los 10 GB y en 4 bits unos 6 GB, aunque el autor no publica cuantizaciones oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 sin cuantizar; L40S o RTX 6000 Ada (48 GB) también son suficientes para BF16.
- Cabe en GPU de consumo: en cuantización de 4 u 8 bits sí cabría en RTX 4090 (24 GB) y en tarjetas de 16 GB con cuantización agresiva; en BF16 no cabe en 24 GB.
- Opciones de despliegue: transformers (librería declarada); no se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible. El tag *endpoints_compatible* sugiere compatibilidad con endpoints de Hugging Face.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Avg. mIoU / Acc@0.5 (MedSG-Bench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MedChain-R1-9B | 9,4B | no disponible | 76,60 / no disponible | Apache 2.0 | Hugging Face |
| MedSeq-Grounder | 7B | no disponible | 72,55 / 79,71 | no disponible | no disponible |
| MedGemma | 27B | no disponible | 4,94 / 2,14 | no disponible | no disponible |
| Migician | 7B | no disponible | 20,29 / 11,39 | no disponible | no disponible |

MedChain-R1-9B supera a MedSeq-Grounder (7B) en mIoU medio pese a tener un tamaño comparable, y supera ampliamente a modelos generalistas de 72-78B y a modelos médicos de 27-34B en esta tarea específica de grounding. La comparación debe interpretarse con cautela: MedSG-Bench es un benchmark introducido por los propios autores del modelo.

## Limitaciones y advertencias

- El modelo está especializado en grounding de imágenes médicas; su uso fuera de esta tarea (texto general, código, matemáticas) no está validado y probablemente sea deficiente.
- Las ganancias del razonamiento supervisado son dependientes de la tarea: el paper reporta degradaciones de 2,2 a 3,2 mIoU en multi-vista, parche y *referring* frente a un modelo solo-respuesta.
- La calidad de la predicción depende críticamente del contexto de razonamiento; forzar respuestas inmediatas o usar razonamientos de otra tarea degrada el rendimiento (hasta −12,2 mIoU).
- Riesgo de alucinación en el razonamiento clínico: las justificaciones generadas pueden sonar plausibles sin corresponder a la evidencia de la imagen.
- El benchmark de referencia (MedSG-Bench) y el corpus de entrenamiento (MedChain) son obra de los mismos autores, lo que introduce un posible sesgo de evaluación.
- No se dispone de información sobre sesgos demográficos, cobertura idiomática ni robustez ante imágenes de baja calidad o dominios no cubiertos.
- Uso clínico: no debe emplearse como herramienta diagnóstica autónoma; requiere validación externa y supervisión de profesionales sanitarios.
- La licencia Apache 2.0 permite uso comercial, pero el modelo no incluye garantías ni certificaciones regulatorias sanitarias.
- El número de descargas (142) y de *likes* (0) es muy bajo, lo que indica escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/adidukrembzuai/MedChain-R1-9B
- Modelo de 4B: https://huggingface.co/adidukrembzuai/MedChain-R1-4B
- Dataset MedChain-R1-data: https://huggingface.co/datasets/adidukrembzuai/MedChain-R1-data
- Benchmark MedSG-Bench: https://huggingface.co/datasets/MedSG-Bench/MedSG-Bench
- Paper (arXiv): https://arxiv.org/abs/2611.00041
- Repositorio de código: https://github.com/adinathdukre/MedChain-R1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B

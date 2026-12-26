# lyfcan/MedTrace-Next-4B

## Resumen
MedTrace-Next-4B es un modelo de lenguaje y vision (VLM) de 4.660 millones de parametros, ajustado a partir de Qwen/Qwen3.5-4B por el autor lyfcan, orientado a razonamiento sobre imagenes medicas y respuesta a preguntas visuales (VQA). Acepta una pregunta de texto junto con una o varias imagenes y genera una respuesta textual; con un prompt paso a paso puede exponer hallazgos por imagen, observaciones individuales y conclusion.

La familia MedTrace emplea aprendizaje por refuerzo de parametros completos sobre Qwen3.5 y una curacion de datos con recompensas asignadas a nivel de paso verificado. La variante "Next" incorpora curacion de datos centrada en razonamiento y una segunda etapa de RL dirigida. El checkpoint se publica con licencia Apache 2.0 y formato safetensors, y esta pensado para investigacion y evaluacion de benchmarks de razonamiento medico-visual.

Su relevancia actual radica en que combina razonamiento por pasos verificable con un tamano de 4B parametros que puede desplegarse en hardware de consumo, algo poco comun en modelos medicos multimodales. El repositorio ocupa 9,3 GB y las cuantizaciones no estan publicadas oficialmente, aunque el formato de pesos permite derivarlas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model sobre Qwen3.5-4B (transformer con modulo de prediccion multi-token, MTP, y codificador visual) |
| Parametros totales | 4.659.865.088 (4,66 mil millones, incluye codificador visual y modulo MTP) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible oficialmente; el formato safetensors permite derivar cuantizaciones (GGUF, AWQ, GPTQ) con herramientas externas |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo se construye mediante ajuste fino de parametros completos sobre Qwen/Qwen3.5-4B. Incluye un codificador visual (vision encoder) y un modulo de prediccion multi-token (MTP), por lo que los 4,66 mil millones de parametros abarcan lenguaje, vision y prediccion especulativa. No se detalla en la informacion disponible la longitud de contexto ni la composicion exacta del dataset de entrenamiento.

El entrenamiento usa aprendizaje por refuerzo (RL) de parametros completos sobre Qwen3.5. MedTrace-Data mapea anotaciones existentes de imagenes medicas a referencias para pasos individuales de lectura, e incluye preguntas de multiples imagenes, multiples cortes y con base de conocimiento. Durante el entrenamiento, la recompensa de un paso verificado se asigna a los tokens de ese paso, lo que constituye la innovacion principal: supervision a nivel de paso verificable. Las variantes "Next" anaden una curacion de datos orientada a razonamiento y una segunda etapa de RL dirigida.

## Capacidades
- Respuesta a preguntas visuales (VQA) sobre imagenes medicas, con generacion de texto.
- Razonamiento por pasos: con prompts paso a paso genera detalles de examen, observaciones por cada imagen y conclusion.
- Soporte de multiples imagenes y multiples cortes en una misma pregunta.
- Razonamiento con base de conocimiento (knowledge-grounded questions) segun la descripcion del dataset de entrenamiento.
- Modo de razonamiento configurable: el template de chat admite la opcion `enable_thinking=False`, lo que indica soporte de etiquetas think.
- Pipeline conversational con `apply_chat_template` de Transformers.
- Integracion con la libreria transformers (AutoModelForImageTextToText, AutoProcessor).
- No documentado: tool calling, function calling, agentes, vision en tiempo real, audio.

## Casos de uso
- Evaluacion de benchmarks medicos: el modelo puede ejecutarse sobre conjuntos como MedFrameQA, PMC-VQA, SLAKE, PathVQA, VQA-RAD y M3CoTBench en modo directo o paso a paso, reproduciendo los resultados publicados.
- Investigacion en razonamiento por pasos: permite analizar la calidad de las observaciones por imagen y la conclusion, gracias a su entrenamiento con recompensas por paso.
- Analisis de imagenes con multiples cortes: en escenarios donde una pregunta requiere varias imagenes (por ejemplo, series de cortes), el modelo acepta multiples entradas de imagen en el orden referenciado.
- Asistencia en formacion medica como material de investigacion: generar descripciones estructuradas de hallazgos visibles para revision humana en contextos academicos.
- Prototipado de sistemas de triaje visual sobre hardware modesto: con un tamano de 4,66B y licencia Apache 2.0, se puede desplegar en GPUs de consumo para investigacion y pruebas.
- Integracion en pipelines de evaluacion automatica: mediante Transformers, el modelo se puede insertar en scripts de evaluacion offline con decodificacion determinista (`do_sample=False`).
- Investigacion comparativa de modelos medicos: sirve como checkpoint de referencia frente a MedTrace-4B, MedTrace-9B y MedTrace-Next-9B.

## Benchmarks y rendimiento
Resultados reportados en el manuscrito de MedTrace. M3CoTBench informa de F1 de pasos de razonamiento y precision de respuesta con prompts directo y paso a paso; el resto de benchmarks informa de precision de respuesta. El promedio usa la precision directa de M3CoTBench y la de los otros cinco benchmarks.

| Modelo | M3CoTBench F1 | M3CoTBench direct | M3CoTBench step-by-step | MedFrameQA | PMC-VQA | SLAKE | PathVQA | VQA-RAD | Avg. |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| MedTrace-4B | 64,64 | 50,95 | 55,75 | 58,61 | 59,20 | 84,51 | 82,75 | 76,49 | 68,75 |
| MedTrace-Next-4B | 68,10 | 56,54 | 58,11 | 53,84 | 62,60 | 86,20 | 83,55 | 76,89 | 69,94 |
| MedTrace-9B | 65,36 | 59,69 | 57,32 | 62,61 | 61,15 | 85,92 | 84,00 | 80,88 | 72,38 |
| MedTrace-Next-9B | 67,67 | 59,41 | 59,50 | 59,56 | 64,20 | 86,48 | 85,90 | 84,86 | 73,40 |

Respecto a su predecesor MedTrace-4B, MedTrace-Next-4B mejora en M3CoTBench F1 (+3,46), directa (+5,59), paso a paso (+2,36), PMC-VQA (+3,40), SLAKE (+1,69), PathVQA (+0,80) y VQA-RAD (+0,40), pero empeora en MedFrameQA (-4,77). El promedio global sube 1,19 puntos.

## Requisitos de hardware
- Tamano del repo: 9,3 GB en safetensors (precision completa/mixta del checkpoint).
- VRAM estimada para inferencia en precision nativa: no disponible oficialmente; por tamano de pesos, en BF16/FP16 se requiere aproximadamente 10-12 GB de VRAM.
- Cuantizacion a 8 bits: estimacion aproximada de 5-6 GB de VRAM; a 4 bits, aproximadamente 3-4 GB de VRAM (estimaciones no oficiales).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, GPUs de consumo de gama alta (RTX 4080/4090) previsiblemente pueden ejecutar el modelo en precision nativa, y GPUs con memoria superior permitiran mayor margen de batch y ventana de contexto.
- Opciones de despliegue: libreria transformers (AutoModelForImageTextToText y AutoProcessor, `transformers>=5.5.4`, torch, torchvision, accelerate, pillow) con `dtype="auto"` y `device_map="auto"`. No se identifican integraciones oficiales documentadas con vLLM, llama.cpp, Ollama o TGI; al ser safetensors, se pueden derivar conversiones.
- Latencia y throughput: no disponibles. El ejemplo de uso fija `max_new_tokens=512` y `do_sample=False`, sin datos de tiempo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | M3CoTBench direct | Avg. benchmarks medicos | Licencia | Disponibilidad |
| --- | --- | --- | ---: | ---: | --- | --- |
| MedTrace-Next-4B | 4,66B | no disponible | 56,54 | 69,94 | Apache 2.0 | Hugging Face (lyfcan) |
| MedTrace-4B | no detallado (familia 4B) | no disponible | 50,95 | 68,75 | Apache 2.0 | Hugging Face (lyfcan) |
| MedTrace-9B | no detallado (familia 9B) | no disponible | 59,69 | 72,38 | Apache 2.0 | Hugging Face (lyfcan) |
| MedTrace-Next-9B | no detallado (familia 9B) | no disponible | 59,41 | 73,40 | Apache 2.0 | Hugging Face (lyfcan) |

Las variantes de 9B superan a MedTrace-Next-4B en promedio (72,38 y 73,40 frente a 69,94), pero la version 4B es la opcion de menor huella de memoria dentro de la familia. No se proporcionan modelos comparables de otras familias con datos en la informacion disponible.

## Limitaciones y advertencias
- Uso previsto estrictamente para investigacion en razonamiento sobre imagenes medicas y evaluacion de benchmarks; no es un dispositivo medico ni sustituto de diagnostico profesional.
- Riesgo de alucinacion: el propio autor advierte que los checkpoints pueden malinterpretar imagenes individuales o producir conclusiones incorrectas.
- Cobertura parcial de la supervision: durante el entrenamiento cada referencia cubre solo las propiedades soportadas por su anotacion fuente, por lo que los detalles fuera de ese ambito pueden quedar sin verificar; se recomienda validar independientemente las observaciones y respuestas.
- Idiomas soportados: no disponibles; no se garantiza cobertura multilingue.
- Longitud de contexto: no disponible; no se debe asumir una ventana amplia.
- Licencia Apache 2.0: permite uso comercial segun los terminos del propio texto de licencia, pero el modelo se distribuye con aviso de uso investigador y sin garantias de idoneidad clinica.
- No hay datos publicados sobre sesgos, ni sobre comportamiento fuera de dominios medicos.
- Los benchmarks reportados provienen del manuscrito de los autores; no hay verificacion independiente en la informacion disponible.

## Enlaces
- [Hugging Face: lyfcan/MedTrace-Next-4B](https://huggingface.co/lyfcan/MedTrace-Next-4B)
- [Modelo base: Qwen/Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B)
- [Checkpoint MedTrace-4B](https://huggingface.co/lyfcan/MedTrace-4B)
- [Checkpoint MedTrace-9B](https://huggingface.co/lyfcan/MedTrace-9B)
- [Checkpoint MedTrace-Next-9B](https://huggingface.co/lyfcan/MedTrace-Next-9B)
- [Web del proyecto MedTrace](https://csyifan.github.io/medtrace/)
- [Codigo en GitHub](https://github.com/csyifan/medtrace)
- [Paper arXiv 2612.36561](https://arxiv.org/abs/2612.36561)
- [Licencia Qwen3.5-4B](https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE)

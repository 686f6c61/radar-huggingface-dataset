# csshivamverma54/uniguru-qwen2.5-7b-edu

## Resumen

UniGuru Qwen 2.5 7B Instruct es un adaptador LoRA (QLoRA) de ajuste fino supervisado (SFT) construido sobre `unsloth/Qwen2.5-7B-Instruct-bnb-4bit`, que a su vez deriva de `Qwen/Qwen2.5-7B-Instruct`. Lo desarrolla el usuario de Hugging Face `csshivamverma54` y está orientado a inteligencia artificial educativa multidominio, con especial énfasis en el currículo NCERT (India), historia antigua y medieval, la Constitución de la India y programación en Python. El repositorio contiene únicamente los pesos del adaptador (0,5 GB), no el modelo completo.

El checkpoint publicado corresponde a un punto intermedio de la etapa 1 (`checkpoint-13300` de 16.400 pasos, es decir, el 81,10 % de una época, con pérdida de entrenamiento de 0,6867). Se trata, por tanto, de un artefacto en estado de desarrollo y no de un modelo final. El adaptador se ha entrenado con QLoRA de rango 16 sobre módulos de atención y MLP, con enmascaramiento de pérdida solo en la respuesta y una longitud máxima de secuencia de 2.048 tokens.

Su relevancia actual es acotada: es un ejemplo típico de ajuste fino comunitario de bajo coste sobre Qwen2.5, útil para quien quiera reproducir o continuar un pipeline educativo multilingüe (inglés, maratí, hindi) con `peft` y Unsloth. No obstante, su estado intermedio, su escasa validación publicada y su limitada tracción (74 descargas, 1 like) desaconsejan su uso en producción sin una evaluación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-7B-Instruct) + adaptador QLoRA |
| Parametros totales | 7B en el modelo base; el adaptador LoRA ocupa 0,5 GB en el repositorio |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens (longitud máxima de secuencia usada en el entrenamiento) |
| Tipos de cuantizacion | Base entrenado en 4-bit NF4 con doble cuantizacion; pesos del adaptador en safetensors; el modelo base puede cuantizarse a GGUF/AWQ/GPTQ por separado |
| Idiomas soportados | Ingles (en), marati (mr), hindi (hi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-7B-Instruct, un transformer decoder-only con atención de consultas agrupadas (GQA), RoPE y SwiGLU en las capas MLP. El ajuste se realizó con QLoRA: cuantización 4-bit NF4 con doble cuantización, precisión de cálculo en bfloat16, rango `r=16`, `lora_alpha=16` y `bias="none"`. Los módulos objetivo son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj`, es decir, toda la atención y el bloque MLP.

El entrenamiento parte de un calentamiento (`warm-start`) desde `qwen2.5-7b-indic-squad-mr-remediated` (3.000 pasos) y continúa en la etapa 1 de `qwen25_multidomain_v002`. El conjunto de datos de la etapa 1 consta de 131.195 muestras de entrenamiento y 11.253 de validación en formato ChatML, con esta composición: NCERT STEM y humanidades (70.000), repetición ancla en maratí (15.000), CodeAlpaca (15.000), instrucciones de Python (10.000), informática y programación curada (9.997), historia antigua y medieval (6.094), historia de la India en hindi (3.468), Constitución de la India (933) y cultura y ciencia (703). Se aplica enmascaramiento de pérdida solo sobre la respuesta del asistente (entre las etiquetas de turno de ChatML). El optimizador es `paged_adamw_8bit` con programación coseno, `warmup_ratio=0.03` y tasa de aprendizaje `8e-5`. En el checkpoint publicado, la pérdida es 0,6867, la norma del gradiente 0,6757 y la tasa de aprendizaje 6,89e-6.

No se documenta ninguna innovación arquitectónica propia: el valor del modelo reside en la curación del corpus educativo y en el pipeline de ajuste eficiente con Unsloth, no en cambios estructurales sobre Qwen2.5.

## Capacidades

- Generación de texto conversacional en inglés, maratí e hindi, con formato ChatML y plantilla de chat de Qwen.
- Explicación de conceptos STEM y humanidades alineados con el currículo NCERT indio.
- Razonamiento sobre historia antigua y medieval, historia de la India y Constitución de la India.
- Generación de código en Python y respuesta a instrucciones de programación (procedentes de CodeAlpaca y del conjunto de Python).
- Soporte de conversaciones multi-turno mediante la plantilla de chat del modelo base.
- Capacidad de razonamiento general heredada de Qwen2.5-7B-Instruct, incluyendo matemáticas y código, aunque no se ha medido su degradación tras el ajuste.
- No se documenta soporte específico de tool calling, function calling ni modo de razonamiento explícito (thinking) en la model card; cualquier capacidad de este tipo provendría del modelo base y no está validada en el adaptador.

## Casos de uso

- Tutor educativo en inglés para STEM y humanidades: el adaptador se ha entrenado con 70.000 muestras NCERT, por lo que puede responder preguntas de física, química, biología o matemáticas con el registro y la terminología del currículo indio, usando la plantilla de chat y `temperature=0.3`.
- Asistente de historia y educación cívica: con 6.094 muestras de historia antigua y medieval, 3.468 de historia de la India en hindi y 933 de la Constitución india, es adecuado para generar resúmenes, preguntas de examen y explicaciones contextualizadas para estudiantes indios.
- Apoyo a la enseñanza en maratí e hindi: el corpus incluye 15.000 muestras ancla en maratí y 3.468 en hindi, lo que permite construir un asistente que responda en esos idiomas a preguntas formuladas en inglés o en la lengua local.
- Generación de ejercicios de programación en Python: las 10.000 instrucciones de Python y las 15.000 muestras de CodeAlpaca permiten producir enunciados, soluciones y explicaciones de código para cursos introductorios.
- Base para un sistema RAG educativo: las etiquetas del repositorio incluyen `rag`; el adaptador puede integrarse como generador en un pipeline de recuperación sobre apuntes y libros de texto, limitando las respuestas al contexto recuperado dentro de la ventana de 2.048 tokens.
- Prototipado e investigación sobre ajuste eficiente: sirve como punto de partida reproducible para estudiar el efecto de QLoRA con `r=16` sobre Qwen2.5 en dominios educativos y multilingües, o para continuar el entrenamiento desde el checkpoint 13.300.
- Filtrado y anotación de material educativo: puede emplearse para clasificar, resumir o reescribir fragmentos de libros de texto antes de incorporarlos a un corpus mayor, siempre con revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de entrenamiento en el checkpoint 13.300: pérdida 0,6867, norma del gradiente 0,6757 y tasa de aprendizaje 6,89e-6, sin evaluación en MMLU, HumanEval, GSM8K ni conjuntos multilingües.

## Requisitos de hardware

- El adaptador en sí ocupa 0,5 GB; el coste real corresponde al modelo base Qwen2.5-7B-Instruct.
- VRAM estimada para inferencia en bfloat16: aproximadamente 15-16 GB para los pesos, más overhead de activaciones y caché KV; en la práctica, 16-20 GB.
- VRAM estimada con cuantización 4-bit (GPTQ/AWQ/NF4): alrededor de 5-6 GB de pesos, con un total práctico de 8-10 GB según longitud de contexto.
- GPU recomendadas: A100 40/80 GB o H100 para servicio de alta concurrencia; L40S, A10G o RTX 4090 (24 GB) para despliegue en bfloat16 de una sola instancia.
- Cabe en GPU de consumo: sí, con cuantización 4-bit en RTX 3090/4090 (24 GB) o incluso en RTX 4070 Ti Super (16 GB) con contexto reducido; en bfloat16 requiere 24 GB o más.
- Opciones de despliegue: `transformers` + `peft` (como indica la model card), vLLM o TGI fusionando previamente el adaptador con el modelo base, llama.cpp/Ollama tras convertir a GGUF, y Unsloth para entrenamiento o inferencia optimizada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| UniGuru Qwen 2.5 7B Edu (este) | 7B + LoRA r=16 | 2.048 (entrenamiento) | Apache 2.0 | Adaptador PEFT, 74 descargas | Checkpoint intermedio (81,1 % de la época 1) |
| Qwen2.5-7B-Instruct | 7B | 32.768 nativo (hasta 131.072 con YaRN) | Apache 2.0 | Modelo completo en Hugging Face | Base del adaptador; contexto muy superior y evaluación publicada |
| Qwen2.5-7B (base) | 7B | 32.768 | Apache 2.0 | Modelo completo | Sin ajuste conversacional; requiere SFT propio |
| Llama 3.1 8B Instruct | 8B | 128.000 | Llama 3.1 Community License | Modelo completo | Licencia con restricciones de uso comercial y de nombre |

El adaptador no aporta ventajas medibles frente a su propio modelo base salvo la especialización temática en contenido educativo indio y en maratí/hindi; a cambio, reduce la ventana efectiva a 2.048 tokens y carece de evaluaciones comparativas publicadas.

## Limitaciones y advertencias

- Es un checkpoint intermedio (`checkpoint-13300` de 16.400 pasos, pérdida 0,6867): el entrenamiento no ha concluido y el modelo puede presentar comportamiento inestable o incoherencias.
- No se han publicado evaluaciones de calidad, seguridad ni de regresión respecto al modelo base; se desconoce cuánto se ha degradado el razonamiento general, el código o las matemáticas de Qwen2.5.
- La longitud de contexto efectiva del ajuste es de 2.048 tokens, muy inferior a los 32.768 tokens nativos de Qwen2.5-7B-Instruct; las respuestas o prompts más largos pueden degradarse.
- Riesgo de alucinación en contenidos factuales (historia, Constitución de la India, ciencia): no hay verificación de fuentes ni mecanismo de citación, y el corpus de entrenamiento no está auditado públicamente.
- Sesgos potenciales derivados del corpus NCERT y de las fuentes históricas indias seleccionadas; no se documenta ningún proceso de mitigación.
- Cobertura lingüística limitada a inglés, maratí e hindi; el rendimiento en otras lenguas no está evaluado y probablemente sea deficiente.
- La licencia Apache 2.0 del adaptador es permisiva, pero el uso comercial exige verificar también la licencia del modelo base y de los datos de entrenamiento, cuya procedencia no se detalla.
- El adaptador solo funciona junto con el modelo base `unsloth/Qwen2.5-7B-Instruct-bnb-4bit` (o su equivalente en precisión completa); no es un modelo autónomo.
- No se documenta soporte de tool calling ni de agentes; no debe asumirse que estas capacidades del modelo base se conserven tras el ajuste.
- El repositorio tiene muy poca tracción (74 descargas, 1 like) y un único autor; no hay mantenimiento ni soporte garantizado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/csshivamverma54/uniguru-qwen2.5-7b-edu
- Modelo base (Unsloth, 4-bit): https://huggingface.co/unsloth/Qwen2.5-7B-Instruct-bnb-4bit
- Modelo original Qwen2.5-7B-Instruct: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Repositorio Qwen2.5: https://github.com/QwenLM/Qwen2.5
- PEFT: https://github.com/huggingface/peft
- Unsloth: https://github.com/unslothai/unsloth
- Paper de Qwen2.5: https://arxiv.org/abs/2412.15115
- Paper de LoRA: https://arxiv.org/abs/2106.09685
- Paper de QLoRA: https://arxiv.org/abs/2305.14314

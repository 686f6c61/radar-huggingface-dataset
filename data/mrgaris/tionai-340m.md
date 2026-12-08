# MrGaris/TionAI-340M

## Resumen

TionAI-340M es un modelo de lenguaje de tipo base (continuador de texto) entrenado desde cero por el desarrollador independiente MrGaris sobre textos en ucraniano. Utiliza la arquitectura GPT-2 con aproximadamente 336 millones de parámetros reales (etiquetado comercialmente como 340M) y está publicado en formato safetensors compatible con la librería transformers. Su propósito es la generación de texto en ucraniano, no la conversación ni la respuesta a preguntas.

El modelo se entrena sobre el subconjunto `ukr_Cyrl` del dataset FineWeb2-HQ-Plus, filtrando el top-10% de calidad. Según la model card, el entrenamiento se encuentra en el paso 30.000 de 50.000, con una pérdida de entrenamiento de aproximadamente 2,93 y una pérdida de validación de aproximadamente 2,76, lo que indica que es un checkpoint intermedio y no un modelo finalizado.

Su relevancia radica en ser un esfuerzo de entrenamiento desde cero para un idioma con recursos limitados como el ucraniano, con una arquitectura sencilla y un tamaño que permite su despliegue en hardware modesto. No obstante, al ser un modelo base sin ajuste por instrucciones, sus aplicaciones prácticas quedan restringidas a tareas de continuación de texto y experimentación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-2 (transformer decoder-only) |
| Parametros totales | 336.128.000 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantización posible vía herramientas externas) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura GPT-2, un transformer decoder-only con atención causal completa, sin innovaciones arquitectónicas adicionales documentadas. No se especifican en la información disponible el número de capas, dimensiones ocultas, cabezas de atención ni la longitud máxima de contexto soportada, aunque por la familia GPT-2 es habitual encontrar ventanas de 1.024 tokens en configuraciones estándar; este dato no se confirma en la model card.

El entrenamiento se realiza desde cero sobre el subconjunto `ukr_Cyrl` del dataset FineWeb2-HQ-Plus, aplicando un filtrado de calidad que retiene el top-10% de los documentos. No se documenta el número total de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron fases de RLHF, DPO o ajuste instructivo. El checkpoint publicado corresponde al paso 30.000 de 50.000, con pérdidas de entrenamiento y validación de aproximadamente 2,93 y 2,76 respectivamente, lo que sugiere que el modelo no ha completado su ciclo de entrenamiento previsto.

## Capacidades

- Generación de texto en ucraniano mediante continuación de un prefijo dado.
- Modelado de lenguaje autoregresivo para experimentación e investigación.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso ni comportamiento de agente.
- No dispone de modo de razonamiento explícito (thinking mode).
- No tiene capacidades de visión, audio ni multimodalidad.
- No está ajustado para seguir instrucciones ni para mantener conversaciones multi-turno.
- Capacidad multilingüe limitada al ucraniano; no se documenta soporte para otros idiomas.

## Casos de uso

- Experimentación académica en modelado de lenguaje para ucraniano: el modelo sirve como base para estudiar dinámicas de entrenamiento desde cero en un idioma con recursos limitados, comparando curvas de pérdida y calidad de generación en distintos checkpoints.
- Generación de texto creativo en ucraniano: dado un prefijo, el modelo puede continuar relatos, descripciones o textos libres, aunque sin control fino sobre el contenido ni coherencia factual.
- Aumento de datos sintéticos para ucraniano: puede emplearse para generar corpus adicionales de texto en ucraniano que sirvan como material de preentrenamiento o augmentación en pipelines de PLN, con revisión humana posterior.
- Investigación sobre filtrado de calidad de datasets: al haberse entrenado sobre el top-10% de FineWeb2-HQ-Plus, permite analizar el impacto del filtrado de calidad en el rendimiento de modelos pequeños.
- Pruebas de infraestructura de despliegue: por su tamaño reducido, es útil para validar pipelines de inferencia con transformers, text-generation-inference o endpoints compatibles antes de escalar a modelos mayores.
- Docencia y formación en NLP: sirve como ejemplo práctico de entrenamiento y despliegue de un modelo GPT-2 desde cero para estudiantes que quieran reproducir el flujo completo con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,3 GB solo para pesos, más overhead de activaciones y caché KV.
- VRAM estimada en fp16/bf16: aproximadamente 0,7 GB para pesos.
- VRAM estimada en cuantización de 8 bits: aproximadamente 0,35 GB para pesos.
- VRAM estimada en cuantización de 4 bits: aproximadamente 0,2 GB para pesos.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; una RTX 3060, RTX 4060 o superior permite inferencia holgada. También funciona en CPU para pruebas.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM en fp16, y en CPU con suficiente RAM.
- Opciones de despliegue: transformers (nativo), text-generation-inference (soportado según tags), llama.cpp y Ollama mediante conversión a GGUF, vLLM si se añade soporte de la arquitectura GPT-2 en la versión correspondiente.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TionAI-340M | 336 M | no disponible | ucraniano | no disponible | Hugging Face |
| GPT-2 small (OpenAI) | 124 M | 1.024 tokens | inglés principalmente | MIT | Hugging Face |
| GPT-2 medium (OpenAI) | 355 M | 1.024 tokens | inglés principalmente | MIT | Hugging Face |
| Rugpt3-small (ai-forever) | 125 M | 1.024 tokens | ruso | no disponible | Hugging Face |

La comparación con GPT-2 medium es la más directa por tamaño (355 M frente a 336 M), aunque TionAI-340M está especializado en ucraniano y entrenado desde cero, mientras que GPT-2 medium es un modelo multilingüe débil entrenado principalmente en inglés. No se dispone de benchmarks comparativos publicados para TionAI-340M que permitan una evaluación cuantitativa frente a estas alternativas.

## Limitaciones y advertencias

- Es un modelo base, no un chatbot: no responde a preguntas ni sigue instrucciones; inventa hechos con facilidad.
- El checkpoint publicado corresponde al paso 30.000 de 50.000, por lo que el entrenamiento no ha finalizado y la calidad puede ser inferior a la de un modelo completado.
- Riesgo elevado de alucinación factual, inherente a los modelos de lenguaje base de pequeño tamaño.
- Sesgos potenciales derivados del corpus FineWeb2-HQ-Plus y del filtrado de calidad aplicado; no se documenta ningún análisis de sesgos.
- Cobertura limitada al ucraniano; no se garantiza un comportamiento correcto en otros idiomas.
- La licencia no está especificada, lo que impide confirmar si se permite el uso comercial; debe contactarse con el autor antes de cualquier despliegue en producción.
- No se documenta la longitud de contexto soportada, lo que dificulta planificar tareas que requieran ventanas largas.
- El tamaño del repositorio (4,7 GB) es notablemente superior al esperado para 336 M de parámetros en fp32 (aproximadamente 1,3 GB), lo que podría indicar la presencia de checkpoints adicionales u otros artefactos en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/MrGaris/TionAI-340M
- Dataset FineWeb2-HQ-Plus (referenciado en la model card): no disponible como enlace directo en la información proporcionada
- Repositorio o paper del autor: no disponible en la información proporcionada

# ChatMED-Project/neuroorch-adapters

## Resumen

neuroorch-adapters es un conjunto de adaptadores LoRA/PEFT publicados por ChatMED-Project que adapta el modelo MedGemma 27B instruct (`google/medgemma-27b-it`) de Google para un flujo de trabajo multiagente orientado al soporte de decisiones en neurología de adultos. No se trata de un modelo completo, sino de un derivado: los pesos base de MedGemma no se redistribuyen aquí, y el repositorio contiene únicamente los adaptadores entrenados junto con, presumiblemente, los scripts asociados. El tamaño del repositorio es de 5,5 GB, coherente con un conjunto de adaptadores LoRA de rango medio sobre un modelo de 27 000 millones de parámetros.

La relevancia del proyecto radica en su enfoque vertical: en lugar de un ajuste genérico de dominio médico, el autor declara explícitamente una adaptación para razonamiento clínico neurológico dentro de una arquitectura de agentes. Esto lo sitúa en la intersección de dos tendencias activas: la especialización de modelos fundacionales médicos mediante PEFT y la orquestación multiagente para tareas de decisión complejas.

La información pública disponible es muy limitada. La model card no especifica el dataset de entrenamiento, hiperparámetros, número de tokens vistos, resultados de evaluación ni la composición exacta de los adaptadores. El repositorio registra cero descargas y cero likes en el momento de la consulta, y fue creado el 28 de noviembre de 2026 con una actualización posterior el 30 de noviembre de 2026. Cualquier dato no presente en la información proporcionada se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA/PEFT sobre MedGemma 27B instruct (transformer decoder-only, base no incluida en el repo) |
| Parametros totales | No disponible para los adaptadores; el modelo base MedGemma 27B tiene 27 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; heredada del modelo base MedGemma 27B, no confirmada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `other` (Health AI Developer Foundations Terms of Use para pesos y adaptadores; Apache 2.0 para el código fuente) |
| Formato de pesos | safetensors (adaptadores PEFT) |

## Arquitectura y entrenamiento

El modelo es un derivado por fine-tuning de `google/medgemma-27b-it` mediante adaptadores LoRA/PEFT. La arquitectura subyacente es la de MedGemma 27B, un transformer decoder-only de la familia Gemma 3 adaptado al dominio médico por Google; los adaptadores modifican un subconjunto de matrices de proyección sin alterar el resto de los pesos. El repositorio no incluye los pesos base, de modo que la inferencia requiere descargar MedGemma 27B por separado y cargar los adaptadores encima.

La model card indica que el ajuste se realizó para "adapt the model for a multi-agent workflow for adult neurology decision support", pero el campo de descripción del dataset y la tarea aparece literalmente como "[briefly describe dataset/task]", es decir, sin rellenar por el autor. No se especifican el número de tokens de entrenamiento, la composición del corpus, la presencia de RLHF/DPO posterior ni hiperparámetros de LoRA (rango, alpha, dropout, módulos objetivo). Tampoco se documenta ninguna innovación técnica adicional más allá del propio ajuste PEFT. El tamaño del repositorio (5,5 GB) sugiere adaptadores de rango relativamente alto o múltiples checkpoints, pero este dato no se confirma en la documentación.

## Capacidades

- Generación de texto y razonamiento clínico en el dominio de la neurología de adultos, según la declaración del autor.
- Soporte de decisiones en un flujo multiagente: el modelo está pensado para operar como uno de los agentes de un sistema mayor, no necesariamente como interfaz única.
- Herencia de las capacidades del modelo base MedGemma 27B (comprensión de texto médico e imagen médica en el modelo original), si bien la model card no confirma qué capacidades del base se preservan tras el ajuste.
- Soporte de tool calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo thinking, visión o audio: no confirmados para este derivado; dependen del modelo base y del alcance del ajuste.

## Casos de uso

- Soporte a la decisión en neurología de adultos: el adaptador se integraría como agente especializado dentro de un sistema multiagente que recibe historia clínica, exploración neurológica y pruebas complementarias, y devuelve hipótesis diagnósticas diferenciales y recomendaciones de siguiente paso. Es el caso declarado por el autor.
- Triaje neurológico en urgencias: el modelo podría clasificar la urgencia de cuadros como cefalea súbita, déficit focal agudo o crisis epiléptica, siempre con revisión humana, aprovechando su ajuste al razonamiento clínico neurológico.
- Generación de resúmenes de historia clínica neurológica: consolidación de notas de evolución, informes de neuroimagen y resultados de EEG en un resumen estructurado para el neurólogo responsable.
- Apoyo a la docencia médica: simulación de casos clínicos neurológicos y generación de preguntas de razonamiento diferencial para residentes, con las cautelas propias de un modelo no validado clínicamente.
- Investigación en procesamiento de lenguaje clínico: uso como componente de un pipeline de extracción de entidades y relaciones en textos neurológicos, evaluando su rendimiento frente al MedGemma base.
- Prototipado de asistentes clínicos multiagente: integración como agente "neurólogo" en arquitecturas de orquestación con otros agentes (radiología, farmacología, laboratorio) para demostrar flujos de decisión colaborativos.
- Segunda opinión estructurada en consulta externa: generación de listas de diagnósticos diferenciales priorizados a partir de la anamnesis, para contraste con el criterio del especialista.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación clínica, exactitud diagnóstica, MMLU médico, MedQA ni comparaciones con el modelo base MedGemma 27B.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para los adaptadores; el modelo base MedGemma 27B en precisión bf16 requiere del orden de 54 GB de VRAM solo para pesos, más overhead de activaciones y caché KV.
- GPU recomendadas para el modelo base: A100 80 GB, H100 80 GB o configuraciones multi-GPU para bf16; para cuantización 8 bits, una A100 40 GB o dos RTX 4090 de 24 GB podrían ser suficientes, aunque este dato no se confirma en la documentación.
- ¿Cabe en GPU de consumo? El modelo base de 27B no cabe en una única GPU de consumo en bf16; con cuantización agresiva (4 bits) podría aproximarse a los 24 GB de una RTX 4090, pero no hay confirmación para este derivado.
- Opciones de despliegue: no especificadas por el autor. Al ser adaptadores PEFT sobre un transformer estándar, serían compatibles en principio con vLLM, TGI, llama.cpp (previa conversión) y Ollama, siempre que se carguen junto al modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| neuroorch-adapters (este) | Adaptadores sobre 27B | No disponible | Neurología de adultos, multiagente | HAI-DEF Terms of Use | Hugging Face, 0 descargas |
| MedGemma 27B it (base) | 27B | No confirmado aquí | Médico general, multimodal | HAI-DEF Terms of Use | Hugging Face, Google |
| Meditron 70B | 70B | 4K–8K típico | Médico general | Llama 2 Community | Hugging Face |
| BioMistral 7B | 7B | 8K típico | Médico general | Apache 2.0 | Hugging Face |

La comparación directa con el modelo base es la más relevante: este derivado no puede evaluarse de forma aislada porque depende de MedGemma 27B, y no se han publicado métricas que demuestren una mejora sobre él en tareas neurológicas.

## Limitaciones y advertencias

- La model card contiene un campo sin rellenar ("[briefly describe dataset/task]"), lo que impide conocer el corpus de entrenamiento y evaluar el riesgo de sobreajuste o contaminación.
- Ausencia total de evaluación publicada: no hay métricas clínicas, de seguridad ni de sesgo, lo que impide recomendar su uso en entornos asistenciales reales.
- Riesgo de alucinación inherente a los modelos de lenguaje médicos, agravado por la falta de validación específica en neurología.
- Licencia restrictiva: los pesos y adaptadores se rigen por los Health AI Developer Foundations Terms of Use y la HAI-DEF Prohibited Use Policy; no se permite un uso que pudiera convertir a Google en fabricante de dispositivo médico. El uso comercial requiere revisión legal expresa.
- El repositorio no incluye los pesos base; el usuario debe obtener MedGemma 27B por su cuenta y cumplir su licencia por separado.
- Idiomas soportados no declarados: no hay garantía de rendimiento en castellano ni en otras lenguas distintas del inglés.
- Contexto no confirmado: no se especifica la ventana efectiva tras el ajuste.
- Cero descargas y cero likes: no existe evidencia de uso comunitario ni de replicación independiente.
- No debe utilizarse como dispositivo médico ni como sustituto del criterio clínico profesional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ChatMED-Project/neuroorch-adapters
- Modelo base MedGemma 27B it: https://huggingface.co/google/medgemma-27b-it
- Health AI Developer Foundations Terms of Use: https://google.com (enlace genérico tal como figura en la model card)
- HAI-DEF Prohibited Use Policy: https://google.com (enlace genérico tal como figura en la model card)
- Licencia Apache 2.0 (código fuente): https://apache.org

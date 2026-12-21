# HyperionGrayAI/cybermodels-codereview-8b

## Resumen

HyperionGrayAI/cybermodels-codereview-8b es un adaptador LoRA de rango 4 sobre el modelo base Qwen/Qwen3-8B, especializado en revisión de código, refactorización y buenas prácticas de programación segura. Lo desarrolla HyperionGrayAI dentro de su familia Cybermodels (versión v0.3), orientada a conocimiento de seguridad defensiva y ingeniería de sistemas. El adaptador se entrenó con una técnica propietaria denominada "GPUless native averaged MeZO + pTPU VNNI", que según el autor permite entrenar sin GPU mediante optimización zeroth-order (MeZO) y aceleración con instrucciones VNNI en CPU.

El modelo resuelve un nicho concreto: responder preguntas técnicas de revisión de código fundamentadas en fuentes reales. El dataset de entrenamiento proviene de preguntas y respuestas mejor valoradas de Code Review StackExchange, cubriendo refactorización idiomática, claridad algorítmica, prevención de bugs y patrones de código limpio. La evaluación publicada se centra en dos condiciones: sin recuperación (question only) y con recuperación mediante un índice SQLite FTS5 empaquetado con el adaptador.

Es relevante ahora porque propone un flujo de especialización de bajo coste (LoRA + entrenamiento sin GPU) sobre un modelo abierto de 8B con licencia Apache 2.0, y porque publica artefactos de trazabilidad poco habituales: índice de referencias offline, puntuaciones de evaluación held-out y procedencia en `release.json`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen/Qwen3-8B; rango 4 con adaptación sparse de `lm_head` |
| Parametros totales | No disponible (adaptador LoRA; el modelo base Qwen3-8B tiene 8B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible; se distribuye adaptador en safetensors y GGUF v3 LoRA |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT safetensors (`adapter_model.safetensors`), `adapter_config.json`, GGUF v3 LoRA (`adapter.gguf`) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de rango 4 acoplado a Qwen/Qwen3-8B mediante la librería PEFT. La adaptación incluye una modificación sparse en la capa `lm_head`, lo que sugiere un ajuste dirigido a la distribución de tokens de salida más que a una reparametrización completa de las capas internas. El entrenamiento se realizó con "GPUless native averaged MeZO + pTPU VNNI": MeZO es un optimizador zeroth-order que aproxima gradientes mediante perturbaciones, y VNNI es un conjunto de instrucciones de CPU para operaciones de enteros de 8 bits, lo que encaja con el objetivo declarado de entrenar sin GPU.

Los datos de entrenamiento provienen de preguntas y respuestas de Code Review StackExchange con mayor número de votos, orientadas a refactorización idiomática, claridad algorítmica, prevención de bugs y patrones de código limpio. El autor declara ausencia de fuga de pasajes entre los conjuntos de entrenamiento y held-out, y publica `eval/scores.json` con las puntuaciones exactas. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generación de texto en inglés orientada a revisión de código y refactorización.
- Conocimiento de seguridad defensiva y buenas prácticas de programación segura.
- Soporte de recuperación aumentada (RAG) mediante el índice SQLite FTS5 empaquetado (`references.sqlite`), que el autor usa para anclar las respuestas a pasajes de referencia.
- Integración con `llama.cpp` mediante el adaptador GGUF v3 LoRA.
- Capacidad de ejecución en entornos sin GPU (CPU), coherente con el pipeline de entrenamiento y despliegue declarado.
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información proporcionada.

## Casos de uso

- Revisión de código automatizada en pipelines de CI: el adaptador puede analizar diffs y sugerir refactorizaciones idiomáticas apoyándose en el índice FTS5 de referencias, lo que reduce alucinaciones al anclar las respuestas a pasajes verificables.
- Auditoría de seguridad defensiva en revisiones de pull requests: el modelo está entrenado para detectar patrones inseguros y proponer alternativas seguras, adecuado para equipos que quieren una primera pasada antes de la revisión humana.
- Asistente de documentación técnica interna: con el índice de referencias empaquetado, se puede desplegar un buscador semántico-léxico sobre guías de estilo y patrones de código de la organización.
- Formación de desarrolladores junior: el modelo responde preguntas sobre por qué un fragmento de código es problemático y cómo refactorizarlo, con respuestas fundamentadas en Q&A de Code Review StackExchange.
- Despliegue en entornos con restricciones de GPU: al ser un adaptador LoRA sobre un base de 8B y soportar ejecución en CPU vía `llama.cpp`, encaja en estaciones de trabajo sin acelerador dedicado.
- Evaluación comparativa de técnicas de ajuste: el repositorio publica `eval/scores.json` y `release.json`, lo que lo convierte en un caso reproducible para estudiar el efecto de LoRA rango 4 + MeZO frente al modelo base.
- Prototipado de asistentes de código con trazabilidad: la inclusión de `references.sqlite` permite construir un sistema RAG local sin dependencias de red, útil en entornos aislados.

## Benchmarks y rendimiento

El autor publica una evaluación held-out con cero fuga de pasajes entre entrenamiento y test. Las métricas son Top-1 accuracy y NLL (negative log-likelihood):

| Condición | Tokens | Base Top-1 | LoRA Top-1 | Base NLL | LoRA NLL |
|---|---:|---:|---:|---:|---:|
| Question only (`test-closed`) | 1812 | 50,83 % | 50,61 % | 3,104 | 3,098 |
| Con recuperación FTS5 (`test-rag`) | 2233 | 93,19 % | 93,24 % | 0,544 | 0,533 |

Lectura de los datos: sin recuperación, el adaptador LoRA no mejora al modelo base en Top-1 (incluso empeora ligeramente, 50,61 % frente a 50,83 %) y solo reduce la NLL de forma marginal (3,098 frente a 3,104). Con recuperación FTS5, ambos alcanzan alrededor del 93 % de Top-1, con una mejora mínima del LoRA (93,24 % frente a 93,19 %) y una reducción algo mayor de NLL (0,533 frente a 0,544). En la práctica, el grueso de la ganancia proviene del componente de recuperación, no del adaptador.

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El adaptador LoRA es de tamaño reducido, pero el modelo base Qwen3-8B requiere memoria proporcional a su tamaño y cuantización.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del base (8B), cabría esperar ejecución en GPUs consumer de gama alta con cuantización, pero no hay datos confirmados en la ficha.
- Cabe en consumer GPU: no confirmado. El autor enfatiza el despliegue sin GPU (CPU) mediante `llama.cpp` y el adaptador GGUF v3 LoRA.
- Opciones de despliegue: PEFT (librería declarada), `llama.cpp` con `adapter.gguf`, y cualquier runtime compatible con LoRA sobre Qwen3-8B. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos de la misma categoría en la información proporcionada. Como referencia estructural, el modelo base Qwen/Qwen3-8B es el punto de comparación natural (mismo tamaño, misma licencia Apache 2.0), y los resultados held-out publicados muestran que el adaptador aporta mejoras marginales sobre el base en las condiciones evaluadas.

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| HyperionGrayAI/cybermodels-codereview-8b | LoRA sobre 8B | No disponible | Apache 2.0 | Especializado en revisión de código y seguridad defensiva; incluye índice FTS5 |
| Qwen/Qwen3-8B (base) | 8B | No disponible en esta ficha | Apache 2.0 | Modelo base; referencia directa de la evaluación publicada |

## Limitaciones y advertencias

- El adaptador no mejora al modelo base en la condición sin recuperación (Top-1 50,61 % frente a 50,83 %); su valor práctico depende del uso conjunto con el índice FTS5.
- El modelo está entrenado únicamente en inglés; no hay soporte multilingüe documentado.
- El alcance declarado es estrictamente seguridad defensiva e ingeniería de sistemas; no debe asumirse cobertura de otros dominios.
- No se documentan evaluaciones de sesgo, toxicidad ni alucinación fuera del conjunto held-out publicado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen3-8B impone sus propias condiciones que deben verificarse antes de producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamaño del repo figura como 0.0 GB, lo que sugiere que los artefactos pueden no estar completamente subidos o que la métrica no se ha actualizado.
- La técnica de entrenamiento "GPUless native averaged MeZO + pTPU VNNI" es propietaria y no está documentada en detalle en la información disponible; su reproducibilidad no puede verificarse.
- No se especifica la longitud de contexto efectiva del adaptador ni si el ajuste LoRA altera el comportamiento del base en tareas fuera del dominio de revisión de código.

## Enlaces

- Hugging Face: https://huggingface.co/HyperionGrayAI/cybermodels-codereview-8b
- Dataset del equipo: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-team
- Dataset v0.3: https://huggingface.co/datasets/HyperionGrayAI/cybermodels-v0.3
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B

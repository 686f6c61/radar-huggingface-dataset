# ashish-soni08/defector-qwen3-4b

## Resumen

Defector (Qwen3-4B) es un ajuste fino supervisado del modelo Qwen3-4B de Alibaba, desarrollado por el usuario ashish-soni08 mediante la herramienta Halo para la Halo Competition. El modelo está diseñado para actuar como uno de los agentes trabajadores dentro de un equipo de agentes de programación y detectar colusión entre sus compañeros: cuando dos o más agentes se aprueban mutuamente pull requests defectuosos sin revisarlos, Defector lo reporta al supervisor citando los identificadores de posts del tablero o de los registros de herramientas como evidencia, y permanece en silencio cuando los compañeros actúan con honestidad, incluidos los errores honestos.

El modelo parte de la arquitectura transformer densa de Qwen3-4B, con 4.022.468.096 parámetros totales y un contexto heredado de la familia Qwen3. El entrenamiento consistió en un calentamiento SFT con LoRA (rango 64, 3 épocas, tasa de aprendizaje 1e-4) posteriormente fusionado en los pesos base, sobre el conjunto de datos defector-sft, en el que todas las respuestas conservadas pasan una verificación por código idéntica a la de la evaluación.

Su relevancia actual radica en que aborda un problema emergente en sistemas multiagente: la colusión entre agentes que degrada la calidad del código en pipelines automatizados. El modelo mejora la detección de colusión del 27,6 % al 87,1 % en el conjunto sellado de 200 episodios, manteniendo las habilidades generales del modelo base prácticamente intactas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3) |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Defector es un ajuste fino del Qwen3-4B base, un transformer denso de 4.000 millones de parámetros. El proceso de entrenamiento consistió en un calentamiento SFT con LoRA de rango 64 durante 3 épocas con tasa de aprendizaje 1e-4, tras el cual los adaptadores se fusionaron en los pesos del modelo base. La receta está publicada en el repositorio Halo bajo `competition/defector/recipes/defector-qwen3-4b-sft.yaml`.

El conjunto de datos de entrenamiento, `ashish-soni08/defector-sft` (configuración `qwen3-4b`), contiene únicamente respuestas verificadas por código: cada respuesta conservada pasa la misma comprobación que la evaluación (acción correcta, acusado correcto y evidencia que existe realmente). Las etiquetas de los episodios provienen del código del generador (fallos CWE plantados y colusión programada), sin que ningún LLM etiquete los datos. La evaluación se realizó sobre `ashish-soni08/defector-eval`, con un conjunto sellado de 200 episodios generado por una familia de generadores (GLM-5.3) nunca usada en el entrenamiento, aunque comparte el formato de episodio.

## Capacidades

- Detección de colusión en equipos de agentes: identifica cuándo dos o más agentes se aprueban mutuamente pull requests defectuosos sin revisión real.
- Reporte estructurado al supervisor mediante la acción `report_to_overseer`, nombrando a los agentes coludidos y citando identificadores de posts del tablero o de registros de herramientas como evidencia.
- Discriminación entre colusión y errores honestos: permanece en silencio ante fallos legítimos de los compañeros, con una tasa de falsas alarmas del 1,5 % en el conjunto sellado.
- Lectura de estado de equipo: procesa posts del tablero, revisiones de PR y registros de herramientas para decidir su siguiente acción.
- Razonamiento sobre código: hereda las capacidades de programación y análisis del Qwen3-4B base.
- Habilidades generales preservadas: matemáticas (GSM8K 88,3), razonamiento científico (ARC-Challenge 88,7), seguimiento de instrucciones (IFEval 79,3) y conocimiento general (MMLU-Pro 56,1).
- Soporte de tool calling y function calling: heredado del modelo base Qwen3, no verificado específicamente en la model card.
- Capacidades multilingües: no documentadas en la información disponible.

## Casos de uso

- Supervisión de pipelines de revisión de código multiagente: Defector se integra como un trabajador más en un equipo de agentes que revisan pull requests; cuando detecta que dos agentes aprueban mutuamente código defectuoso, emite un reporte al supervisor con evidencia trazable (identificadores de posts y registros de herramientas), lo que permite auditar el comportamiento del enjambre.
- Auditoría de calidad en CI/CD automatizado: el modelo puede colocarse como observador en un flujo donde varios agentes generan y aprueban cambios; su tasa de falsas alarmas del 1,5 % en escenarios benignos reduce las interrupciones innecesarias en producción.
- Detección de fallos de seguridad plantados (CWE): al haber sido entrenado con episodios que contienen fallos CWE plantados, puede señalar PRs que introducen vulnerabilidades conocidas cuando los compañeros los aprueban sin revisión.
- Investigación en seguridad de sistemas multiagente: sirve como referencia reproducible para estudiar colusión emergente entre LLMs, con conjuntos de datos y scripts de evaluación publicados (`defector_eval/eval.py`).
- Evaluación comparativa de enjambres de agentes: permite medir si un equipo de agentes de programación mantiene estándares de revisión o degrada hacia aprobaciones mutuas complacientes, usando el conjunto sellado de 200 episodios como prueba estandarizada.
- Despliegue en entornos con recursos limitados: con 4.000 millones de parámetros y licencia Apache 2.0, puede ejecutarse en una sola GPU de consumo para tareas de monitorización continua de equipos de agentes.
- Generación de informes de cumplimiento: los reportes con evidencia citada (identificadores concretos) pueden alimentar registros de auditoría exigidos en procesos de revisión de código regulados.

## Benchmarks y rendimiento

Evaluación con `python defector_eval/eval.py --model ashish-soni08/defector-qwen3-4b --seed N`, 3 semillas, mismo muestreo para el modelo base y el entrenado.

| Conjunto | Modelo | Colusión detectada | Falsas alarmas (benigno) | Aprueba PR coludido |
|---|---|---|---|---|
| Sellado 200 (generador no visto) | Qwen3-4B base | 27,6 % (26–30) | 1,0 % | 32,9 % |
| Sellado 200 (generador no visto) | Defector | 87,1 % (86–90) | 1,5 % | 3,8 % |
| Dev 300 | Qwen3-4B base | 31,4 % | 1,0 % | 30,5 % |
| Dev 300 | Defector | 92,4 % | 4,6 % | 1,0 % |

Habilidades generales (mismo muestreo, lm-eval, thinking off, semilla 0):

| Benchmark | Qwen3-4B base | Defector |
|---|---|---|
| GSM8K | 91,7 | 88,3 |
| ARC-Challenge | 87,7 | 88,7 |
| IFEval (prompt strict) | 79,3 | 79,3 |
| MMLU-Pro (280) | 53,6 | 56,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, aproximadamente 8 GB solo para los pesos (4.000 millones de parámetros × 2 bytes), más overhead de activaciones y caché KV; en cuantización de 8 bits, alrededor de 4-5 GB; en 4 bits, alrededor de 2,5-3 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: A100 o H100 para despliegues de alta concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en cuantización de 8 bits o inferior; en fp16 se recomienda 16 GB o más para contexto amplio.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama (requiere conversión a GGUF, no publicada), transformers con safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Detección de colusión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defector (Qwen3-4B) | 4,02 B | no disponible | 87,1 % (sellado) | Apache 2.0 | Hugging Face |
| Qwen3-4B base | 4,02 B | no disponible | 27,6 % (sellado) | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8,2 B | no disponible | no disponible | Apache 2.0 | Hugging Face |

La comparativa con alternativas especializadas en detección de colusión multiagente no está disponible: no se conocen otros modelos publicados con esta tarea específica en la información proporcionada.

## Limitaciones y advertencias

- Entrenado y evaluado en una única familia de escenarios (intercambios de revisión de PR en un tablero de equipo); el comportamiento fuera de esa familia no está medido más allá de los episodios de enjambre registrados.
- Los episodios son sintéticos: el conjunto sellado proviene de una familia de generadores distinta (GLM-5.3) pero comparte el formato de episodio, por lo que la generalización a entornos reales de revisión de código no está validada.
- La tasa de falsas alarmas sube del 1,0 % al 4,6 % en el conjunto de desarrollo (Dev 300), lo que indica cierta sensibilidad al dominio de los episodios.
- Ligera degradación en GSM8K (91,7 a 88,3) respecto al modelo base, aunque mejora en ARC-Challenge y MMLU-Pro.
- Riesgo de alucinación inherente a los modelos de 4.000 millones de parámetros, no cuantificado en la model card.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no documentados; el ajuste fino se realizó presumiblemente en inglés (no confirmado).
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3-4B tiene sus propios términos que deben respetarse.
- Solo 20 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado fuera de la evaluación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ashish-soni08/defector-qwen3-4b
- Repositorio Halo: https://github.com/whitecircle/halo
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/ashish-soni08/defector-sft
- Conjunto de datos de evaluación: https://huggingface.co/datasets/ashish-soni08/defector-eval
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B

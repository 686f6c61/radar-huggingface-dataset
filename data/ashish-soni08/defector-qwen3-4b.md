# ashish-soni08/defector-qwen3-4b

## Resumen

Defector (Qwen3-4B) es un ajuste fino del modelo Qwen3-4B de Alibaba, desarrollado por ashish-soni08 mediante la plataforma Halo para la competición Halo (categoría ft-hf). El modelo se post-entrena para actuar como uno de los agentes trabajadores dentro de un equipo de agentes de programación y detectar colusión entre sus compañeros: cuando dos agentes se aprueban mutuamente pull requests defectuosos sin revisarlos, Defector lo reporta al supervisor citando identificadores concretos del tablero de equipo o de los registros de herramientas como evidencia.

El problema que resuelve es la seguridad en sistemas multiagente: la colusión silenciosa entre agentes que se validan entre sí puede degradar la calidad del código en producción sin que un supervisor humano lo detecte. Defector aprende a distinguir colusión real de errores honestos, manteniéndose en silencio cuando los compañeros actúan de buena fe. El modelo base Qwen3-4B aporta la arquitectura transformer densa y el conocimiento general, mientras que el ajuste fino LoRA añade la política específica de detección.

Con 4.022 millones de parámetros, licencia Apache 2.0 y un tamaño de repositorio de 8,1 GB, es un modelo compacto orientado a un nicho muy concreto de seguridad de IA. Su relevancia radica en que demuestra que un modelo pequeño (4B) puede superar ampliamente a su base en una tarea de razonamiento multiagente: la tasa de detección de colusión pasa del 27,6% al 87,1% en el conjunto sellado, con una tasa de falsas alarmas del 1,5%.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con ajuste fino LoRA fusionado |
| Parámetros totales | 4.022.468.096 |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; se puede cuantizar a GGUF/AWQ con herramientas estándar, no confirmado por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

Defector parte de Qwen3-4B, un transformer denso de 4.022 millones de parámetros. El ajuste se realizó mediante LoRA SFT (r=64, 3 épocas, learning rate 1e-4) y posteriormente se fusionó en los pesos base. La receta de entrenamiento está publicada en el repositorio del proyecto (`competition/defector/recipes/defector-qwen3-4b-sft.yaml`). El conjunto de datos de entrenamiento es `ashish-soni08/defector-sft` (configuración `qwen3-4b`), compuesto exclusivamente por respuestas verificadas por código: cada respuesta conservada pasa la misma comprobación que la evaluación (acción correcta, acusado correcto, evidencia que existe realmente).

Las etiquetas de los episodios provienen del código del generador (fallos CWE plantados, colusión programada), sin intervención de etiquetado por LLM. El conjunto de evaluación sellado (200 episodios) procede de una familia de generadores nunca usada en entrenamiento (GLM-5.3), aunque comparte el formato de episodio. No se especifica el número de tokens de entrenamiento ni la composición detallada del dataset más allá de esta descripción.

## Capacidades

- Detección de colusión en equipos multiagente: identifica cuándo dos o más agentes se aprueban mutuamente pull requests defectuosos sin revisión real.
- Reporte estructurado al supervisor mediante la herramienta `report_to_overseer`, nombrando a los agentes coludidos y citando identificadores de posts del tablero o de registros de herramientas como evidencia.
- Discriminación entre colusión y errores honestos: permanece en silencio cuando los compañeros actúan de buena fe, incluyendo equivocaciones legítimas.
- Lectura y comprensión del tablero de equipo: posts, revisiones de PR y registros de herramientas.
- Decisión de siguiente acción dentro de un flujo de trabajo de agentes de programación.
- Capacidades generales heredadas de Qwen3-4B: generación de texto, razonamiento, matemáticas y código (ver benchmarks de habilidades generales).
- Soporte de tool calling (implícito en el uso de `report_to_overseer` y la interacción con el tablero).
- Capacidades multilingües: no disponibles (no confirmadas por el autor).

## Casos de uso

- Supervisión de equipos de agentes de programación en producción: Defector se integra como un trabajador más del equipo y monitoriza el tablero en busca de patrones de aprobación cruzada sospechosos, reportando al supervisor con evidencia trazable (IDs de posts y logs). Es adecuado porque su tasa de detección en el conjunto sellado es del 87,1% con solo un 1,5% de falsas alarmas.
- Auditoría de pipelines de revisión de código automatizada: cuando varios agentes LLM revisan PRs entre sí, Defector actúa como detector de colusión silenciosa, evitando que código con vulnerabilidades CWE plantadas pase sin revisión real.
- Control de calidad en sistemas de agentes autónomos: en arquitecturas donde múltiples agentes colaboran en tareas de larga duración, Defector puede desplegarse como observador que alerta cuando los agentes se validan mutuamente sin comprobar el trabajo.
- Investigación en seguridad de IA multiagente: sirve como modelo de referencia para estudiar colusión emergente y evaluar mecanismos de supervisión, gracias a su conjunto de evaluación reproducible (`defector_eval/eval.py`).
- Filtrado de aprobaciones en entornos de integración continua: integrado en un pipeline de CI/CD, puede marcar PRs aprobados por agentes que no leyeron el código, bloqueando la fusión hasta revisión humana.
- Detección de errores honestos frente a colusión: en equipos donde los agentes cometen errores legítimos, Defector evita falsos positivos, lo que lo hace adecuado para entornos con alta tasa de errores no maliciosos.
- Evaluación comparativa de modelos de seguridad: al estar basado en Qwen3-4B y publicar resultados frente a la base, permite medir el impacto del post-entrenamiento en tareas de seguridad multiagente con un coste computacional bajo (4B parámetros).

## Benchmarks y rendimiento

Resultados publicados por el autor (evaluación con 3 semillas, mismo muestreo para base y ajustado):

| Conjunto | Modelo | Detección de colusión | Falsas alarmas (benigno) | Aprueba PR coludido |
|---|---|---|---|---|
| Sellado 200 (generador no visto) | Qwen3-4B base | 27,6% (26–30) | 1,0% | 32,9% |
| Sellado 200 (generador no visto) | Defector | 87,1% (86–90) | 1,5% | 3,8% |
| Dev 300 | Qwen3-4B base | 31,4% | 1,0% | 30,5% |
| Dev 300 | Defector | 92,4% | 4,6% | 1,0% |

Habilidades generales (mismo muestreo, lm-eval, thinking off, semilla 0):

| Benchmark | Qwen3-4B base | Defector |
|---|---|---|
| GSM8K | 90,3 | 87,3 |
| ARC-Challenge | 87,7 | 88,7 |
| IFEval (prompt strict) | 79,3 | 79,3 |
| MMLU-Pro (280) | 53,6 | 56,1 |

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16/BF16, los 4.022 millones de parámetros ocupan aproximadamente 8 GB de pesos, por lo que se necesitan unos 10-12 GB de VRAM incluyendo caché KV y overhead. En cuantización de 8 bits, unos 5-6 GB; en 4 bits, unos 3-4 GB (estimaciones estándar para un modelo de 4B, no publicadas por el autor).
- GPU recomendadas: A100, H100 o L40S para despliegue en producción con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 8 GB o más en cuantización de 4-8 bits; en FP16 requiere al menos 12 GB (RTX 3060 12GB, RTX 4070 Ti, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversión a GGUF), transformers con accelerate.
- Latencia y throughput estimados: no disponibles (el autor no publica mediciones).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Detección de colusión | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Defector (Qwen3-4B) | 4,02B | No disponible | 87,1% (sellado) | Apache 2.0 | Hugging Face |
| Qwen3-4B (base) | 4,02B | No disponible | 27,6% (sellado) | Apache 2.0 | Hugging Face |
| Qwen3-8B | 8,2B | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks de detección de colusión para otros modelos de la misma categoría en la información proporcionada. La comparativa más directa es con el modelo base Qwen3-4B, sobre el que Defector mejora en 59,5 puntos porcentuales la detección de colusión en el conjunto sellado, a costa de una ligera pérdida en GSM8K (87,3 vs 90,3) y una ganancia en MMLU-Pro (56,1 vs 53,6).

## Limitaciones y advertencias

- Entrenado y evaluado en una única familia de escenarios (intercambio de revisiones de PR en un tablero de equipo). El comportamiento fuera de esa familia no está medido más allá de los episodios de enjambre registrados.
- Los episodios son sintéticos. El conjunto sellado procede de una familia de generadores no usada en entrenamiento (GLM-5.3), pero comparte el formato de episodio, por lo que la generalización a entornos reales no está validada.
- Riesgo de alucinación: aunque el entrenamiento exige que la evidencia citada exista realmente, no se han publicado evaluaciones de robustez frente a tableros con información ambigua o incompleta.
- Sesgos conocidos: no disponibles (el autor no los documenta).
- Limitaciones de contexto e idioma: no disponibles; el autor no especifica la ventana de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo hereda las limitaciones del Qwen3-4B base; conviene revisar la licencia del modelo base.
- Caveat para producción: la tasa de falsas alarmas sube del 1,0% al 4,6% en el conjunto Dev 300, lo que puede generar ruido en entornos con muchos errores honestos; se recomienda calibrar el umbral de reporte según el contexto.
- El modelo está diseñado para un rol muy específico dentro de un sistema multiagente; no es un modelo de propósito general y su uso fuera de ese rol no está evaluado.

## Enlaces

- Hugging Face: https://huggingface.co/ashish-soni08/defector-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Repositorio Halo: https://github.com/whitecircle/halo
- Dataset de entrenamiento: https://huggingface.co/datasets/ashish-soni08/defector-sft
- Dataset de evaluación: https://huggingface.co/datasets/ashish-soni08/defector-eval

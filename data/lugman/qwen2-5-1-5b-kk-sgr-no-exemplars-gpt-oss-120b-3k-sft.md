# lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT

## Resumen

El modelo `lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT` es un ajuste fino (fine-tuning) supervisado del modelo base `unsloth/Qwen2.5-1.5B-Instruct`, desarrollado por el usuario lugman. Se trata de un modelo de generación de texto de 1.543.714.304 parámetros (aproximadamente 1,5 mil millones) basado en la arquitectura Qwen2, que a su vez es un transformer decoder-only con atención de tipo GQA (grouped query attention). El ajuste se realizó con la librería Unsloth, que acelera el entrenamiento aproximadamente 2x respecto a los pipelines convencionales.

El nombre del modelo sugiere que fue entrenado sobre un conjunto de datos de aproximadamente 3.000 ejemplos (3K) en formato SFT, generados o destilados a partir de un modelo mayor (`GPT-OSS-120B`), y sin ejemplos de referencia (no exemplars) en el prompt, lo que indica un entrenamiento orientado a tareas de razonamiento o instrucción sin few-shot. La nomenclatura "KK-SGR" no está documentada en la model card y no se dispone de información adicional sobre su significado.

La relevancia de este modelo es limitada pero concreta: es un ajuste fino ligero de un modelo pequeño, publicado bajo licencia Apache 2.0, que puede desplegarse en hardware de consumo. No obstante, la model card es extremadamente escueta y no aporta detalles sobre el dataset, el proceso de entrenamiento, las capacidades resultantes ni las métricas de evaluación, lo que limita seriamente su evaluación rigurosa antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), atención GQA |
| Parametros totales | 1.543.714.304 (~1,5 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la model card; el modelo base Qwen2.5-1.5B-Instruct soporta 32.768 tokens (dato del modelo base, no confirmado para este fine-tuning) |
| Tipos de cuantizacion | No disponible en la model card; al ser safetensors en bf16/fp16, admite cuantización a GGUF, AWQ, GPTQ mediante herramientas externas |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); tamaño del repo 9,3 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-1.5B-Instruct: un transformer decoder-only con 1,5 mil millones de parámetros, atención de consultas agrupadas (GQA) y normalización RMSNorm, entrenado originalmente por Alibaba Qwen. Este fine-tuning parte de la versión Instruct de Unsloth y aplica SFT (supervised fine-tuning) con la librería Unsloth y TRL de Hugging Face.

No se dispone de información en la model card sobre el número exacto de tokens de entrenamiento, la composición del dataset, la presencia de RLHF/DPO posterior, ni hiperparámetros como la tasa de aprendizaje o el número de épocas. El nombre del modelo indica "3K SFT", lo que sugiere aproximadamente 3.000 ejemplos de entrenamiento, y "GPT-OSS-120B" apunta a que los datos podrían haber sido generados por destilación desde un modelo mayor de 120B. El sufijo "No-Exemplars" indica que los prompts de entrenamiento no incluían ejemplos de referencia (zero-shot). No se documenta ninguna innovación técnica adicional más allá del uso de Unsloth para acelerar el entrenamiento.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-1.5B-Instruct.
- Razonamiento e instrucción zero-shot, presumiblemente reforzado por el entrenamiento "No-Exemplars".
- Capacidad de seguir instrucciones multi-turno (heredada del modelo base Instruct).
- Soporte de tool calling / function calling: no confirmado para este fine-tuning; el modelo base Qwen2.5-1.5B-Instruct lo soporta, pero no hay evidencia de que se haya preservado tras el ajuste.
- Capacidades multilingües: limitadas al inglés según la model card, aunque el modelo base Qwen2.5 soporta múltiples idiomas; no confirmado.
- Modo thinking explícito: no documentado en la model card.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en inglés: al ser un modelo de 1,5B parámetros, permite iterar sobre prompts y flujos conversacionales en una GPU de consumo antes de escalar a modelos mayores.
- Generación de texto en entornos con recursos limitados: su tamaño permite desplegarlo en GPUs de 8-16 GB con cuantización, adecuado para demos, notebooks o aplicaciones de borde.
- Fine-tuning adicional o experimentación académica: al estar bajo Apache 2.0 y en formato safetensors, sirve como punto de partida para investigar técnicas de SFT y destilación.
- Evaluación de pipelines de destilación desde modelos mayores: el nombre sugiere que se entrenó con datos de un modelo de 120B, por lo que puede usarse para estudiar la calidad de la destilación en modelos pequeños.
- Tareas de clasificación o extracción de información simple en inglés: con prompts adecuados, un modelo de 1,5B puede realizar tareas de extracción y etiquetado en lotes.
- Generación de datos sintéticos a pequeña escala: útil para aumentar datasets en pipelines de bajo coste, siempre con revisión humana.
- Base para experimentos de alineación y evaluación de sesgos: su pequeño tamaño facilita análisis reproducibles en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación (MMLU, HumanEval, GSM8K ni otras), y no se dispone de comparaciones con el modelo base ni con alternativas.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 3-4 GB para los pesos, más overhead de activaciones y KV cache (en torno a 5-6 GB en total con contexto moderado).
- VRAM estimada en cuantización 8 bits: ~2 GB para pesos; en 4 bits (GGUF Q4): ~1 GB para pesos.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para bf16 (RTX 3060 Ti, RTX 4060, RTX 4070); GPUs de datacenter (A100, H100) no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090, e incluso en GPUs de 8 GB con cuantización.
- Opciones de despliegue: transformers (nativo), vLLM, llama.cpp (tras conversión a GGUF), Ollama (tras conversión), TGI (text-generation-inference), y endpoints compatibles según los tags del repo.
- Latencia y throughput estimados: no disponibles; para un modelo de 1,5B en una RTX 4090 se espera un throughput del orden de cientos a miles de tokens por segundo en batching, pero no hay mediciones publicadas para este fine-tuning concreto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT | 1,5 B | No disponible (base: 32K) | Apache 2.0 | Hugging Face | Fine-tuning SFT con datos presumiblemente destilados; sin benchmarks publicados |
| Qwen2.5-1.5B-Instruct (Alibaba) | 1,5 B | 32.768 tokens | Apache 2.0 | Hugging Face, ModelScope | Modelo base; benchmarks publicados por el autor original |
| SmolLM2-1.7B-Instruct (Hugging Face) | 1,7 B | 8.192 tokens | Apache 2.0 | Hugging Face | Alternativa pequeña para instrucciones en inglés |
| Llama-3.2-1B-Instruct (Meta) | 1,2 B | 128K tokens | Llama 3.2 Community License | Hugging Face | Contexto mucho mayor; licencia con restricciones |

## Limitaciones y advertencias

- La model card es mínima: no documenta dataset, hiperparámetros, evaluación ni capacidades específicas, lo que impide verificar la calidad del fine-tuning.
- Riesgo elevado de alucinación y de degradación respecto al modelo base: un SFT sobre ~3.000 ejemplos sin evaluación publicada puede provocar olvido catastrófico de capacidades previas (tool calling, multilingüismo, contexto largo).
- Idiomas: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado y probablemente sea deficiente.
- Sesgos: no documentados; al derivar de Qwen2.5 y de datos posiblemente generados por un modelo mayor, puede heredar sesgos de ambos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario debe verificar que los datos de entrenamiento (presuntamente generados por GPT-OSS-120B) no impongan restricciones adicionales.
- El nombre del modelo sugiere destilación desde un modelo de 120B; si los datos sintéticos no fueron filtrados, puede contener errores o artefactos del modelo profesor.
- No apto para producción crítica sin evaluación previa: no hay benchmarks, ni pruebas de robustez, ni documentación de seguridad.
- La fecha de creación indicada (2026-12-01) es anómala y podría reflejar un error de metadatos; conviene verificar la procedencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-KK-SGR-No-Exemplars-GPT-OSS-120B-3K-SFT
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Modelo original Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

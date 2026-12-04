# jaydeepb/qwen2.5-1.5b-code-run1

## Resumen

qwen2.5-1.5b-code-run1 es un ajuste fino (fine-tuning) del modelo Qwen2.5-1.5B de Alibaba, desarrollado por Jaydeep Borkar en el marco de un trabajo de investigación sobre memorización en modelos de lenguaje. El modelo ha sido entrenado durante una época sobre una muestra de un millón de secuencias de 128 tokens extraídas del dataset The Stack, un corpus masivo de código fuente. No es un modelo destinado a producción, sino un artefacto experimental diseñado para estudiar qué secuencias memoriza un modelo tras el ajuste fino.

La relevancia del modelo radica en su papel dentro del paper "Predicting Memorization Before Fine-Tuning Language Models" (EACL 2027), en el que los autores entrenan un clasificador capaz de predecir, a partir del modelo base y antes de realizar el ajuste, qué secuencias serán memorizadas. Este modelo corresponde al "Run 1", cuyas secuencias memorizadas sirven para entrenar dicho clasificador, mientras que un "Run 2" independiente se emplea para evaluarlo.

Arquitectónicamente hereda la estructura transformer decoder-only de Qwen2.5-1.5B, con 1.543.714.304 parámetros totales y una ventana de contexto nativa de 32.768 tokens en el modelo base. La ficha se centra en sus especificaciones técnicas y en su uso legítimo como objeto de estudio de memorización, no como asistente de código general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), heredada del modelo base Qwen2.5-1.5B |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card; el modelo base Qwen2.5-1.5B soporta 32.768 tokens |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en precisión completa) |
| Idiomas soportados | no disponibles (el ajuste se realizó exclusivamente sobre código de The Stack) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B, un transformer decoder-only con atención causal estándar, normalización RMSNorm, activación SwiGLU y embeddings rotatorios (RoPE). El ajuste fino se realizó durante una única época sobre una muestra de 1.000.000 de secuencias de 128 tokens extraídas de bigcode/the-stack, con una tasa de aprendizaje de 5e-5 y un schedule coseno. No se documenta el uso de RLHF, DPO ni técnicas de alineación adicionales; el objetivo es puramente de investigación sobre memorización.

La innovación del trabajo no reside en el modelo en sí, sino en el protocolo experimental: se entrena un clasificador que, a partir de señales del modelo base (antes del ajuste), predice qué secuencias concretas serán memorizadas tras el fine-tuning. Este modelo "Run 1" proporciona las secuencias memorizadas que alimentan el entrenamiento del clasificador, mientras que un "Run 2" independiente, entrenado sobre otra muestra distinta de un millón de secuencias, se reserva para la evaluación. La secuencia de entrenamiento es corta (128 tokens), lo que limita la ventana efectiva de contexto durante el ajuste.

## Capacidades

- Generación de texto autoregresiva sobre código fuente, heredada del modelo base y sesgada hacia el estilo de The Stack.
- Reproducción (memorización) de secuencias concretas vistas durante el ajuste fino, que es precisamente el fenómeno que el modelo está diseñado para exhibir.
- Generación de texto conversacional básica, según el tag `conversational` del repo, aunque el ajuste sobre código puede degradar esta capacidad.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües no documentadas; el entrenamiento se limita a código.
- No se documentan capacidades de visión ni audio.

## Casos de uso

- Estudio de memorización en modelos de lenguaje: el modelo permite extraer las secuencias exactas que memoriza tras el ajuste fino, sirviendo como ground truth para entrenar clasificadores de memorización.
- Reproducción de experimentos académicos: investigadores que quieran replicar los resultados del paper pueden cargar este checkpoint y comparar las secuencias generadas con las del dataset de entrenamiento.
- Investigación sobre privacidad y copyright en código: analizar qué fragmentos de The Stack son reproducidos literalmente permite evaluar riesgos de filtración de código licenciado.
- Evaluación de metodologías de detección de memorización: sirve como caso controlado donde se conoce el conjunto de entrenamiento y se puede medir la tasa de extracción.
- Docencia en cursos de seguridad de LLM: ejemplo reproducible de cómo el fine-tuning induce memorización incluso con una sola época y secuencias cortas.
- Benchmarking de clasificadores predictivos: el par Run 1 / Run 2 permite entrenar y validar clasificadores de memorización en condiciones controladas.
- No se recomienda su uso como asistente de código en producción, dado su propósito experimental y el riesgo elevado de reproducir fragmentos literales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de MMLU, HumanEval, GSM8K ni de tasa de memorización cuantificada.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB de pesos más overhead de activaciones, en torno a 4-6 GB según longitud de secuencia.
- En cuantización de 8 bits: aproximadamente 1,6-2 GB de pesos; en 4 bits, en torno a 0,8-1 GB (estimaciones basadas en el número de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con al menos 6-8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) para fp16; A100 o H100 no son necesarias para este tamaño.
- Cabe holgadamente en GPUs consumer modernas e incluso en CPU con llama.cpp u Ollama si se convierte a GGUF.
- Opciones de despliegue: transformers (formato nativo), text-generation-inference (tag `text-generation-inference` en el repo), vLLM y llama.cpp/Ollama previa conversión a GGUF.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Propósito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| jaydeepb/qwen2.5-1.5b-code-run1 | 1.543.714.304 | 128 tokens de entrenamiento (32.768 en el base) | Investigación sobre memorización | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B | 1.543.714.304 | 32.768 tokens | Modelo base generalista | apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-Coder-1.5B | 1.543.714.304 | 32.768 tokens | Generación de código en producción | apache-2.0 | Hugging Face |

La comparación con Qwen2.5-Coder-1.5B es la más relevante para quien busque un modelo de código: este último está entrenado y alineado para generar código útil, mientras que qwen2.5-1.5b-code-run1 solo ha visto una época de secuencias cortas de The Stack y su objetivo es reproducir fragmentos, no asistir en programación. No se dispone de métricas de rendimiento comparadas en la información proporcionada.

## Limitaciones y advertencias

- Riesgo elevado de memorización y reproducción literal de código de The Stack, incluyendo posibles fragmentos con licencias restrictivas o datos sensibles.
- Modelo de investigación: no ha sido alineado con RLHF/DPO ni evaluado para uso conversacional o de asistencia.
- Ventana de entrenamiento de solo 128 tokens, muy inferior al contexto nativo del modelo base; el comportamiento en contextos largos no está validado.
- Idiomas no documentados; el ajuste se limita a código fuente y puede degradar el rendimiento en lenguaje natural.
- Sesgos potencialmente heredados del modelo base Qwen2.5-1.5B y del corpus The Stack (predominio de ciertos lenguajes y estilos de código).
- Aunque la licencia es apache-2.0, el uso comercial no está recomendado por el propósito experimental y por el riesgo de reproducir código de terceros.
- No apto para producción: sin garantías de calidad, sin benchmarks publicados y sin soporte de tool calling ni agentes.
- El identificador arXiv (2611.38437) y la fecha de creación del repo (2026) corresponden a un trabajo futuro respecto al momento actual de consulta; verificar la vigencia de los enlaces antes de citarlos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jaydeepb/qwen2.5-1.5b-code-run1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
- Dataset The Stack: https://huggingface.co/datasets/bigcode/the-stack
- Paper: https://arxiv.org/abs/2611.38437
- Repositorio de Qwen2.5 (referencia de arquitectura): https://github.com/QwenLM/Qwen2.5

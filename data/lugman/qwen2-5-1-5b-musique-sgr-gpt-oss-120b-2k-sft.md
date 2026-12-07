# lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct de Alibaba, publicado por el usuario lugman en Hugging Face. El modelo está especializado en razonamiento multi-salto (multi-hop reasoning): se entrenó sobre 2.000 preguntas del conjunto MuSiQue con 2 y 3 saltos, cuyas soluciones del profesor (generadas por gpt-oss-120b) fueron reescritas mediante Surprisal-Guided Rewriting (SGR), una técnica que acerca las reescrituras a lo que el propio modelo base escribiría, reduciendo la divergencia entre el estilo del profesor y el del alumno.

Con 1.543.714.304 parámetros (1,5B), es un modelo compacto pensado para ejecutarse en hardware modesto, con licencia Apache 2.0 y pesos en safetensors. Su relevancia radica en demostrar que un modelo pequeño puede mejorar en tareas de razonamiento multi-salto mediante destilación cuidadosamente alineada, a costa de un rendimiento limitado en otras áreas como instrucciones o matemáticas.

La información pública es escasa: la model card es breve, no incluye detalles sobre la composición completa del dataset, hiperparámetros de entrenamiento más allá de la semilla (3407) y tres épocas, ni datos sobre cuantizaciones publicadas. El repo ocupa 9,3 GB, lo que sugiere la presencia de múltiples ramas (epoch-1, epoch-2 y pesos principales).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 (1,5B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct; la model card no la especifica) |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors en precisión original) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only con atención causal estándar, y se ajusta mediante SFT sobre 2.000 preguntas de MuSiQue (2 y 3 saltos). Las soluciones del profesor fueron generadas por gpt-oss-120b bajo una instrucción afinada por Claude Opus 5.5 y posteriormente reescritas con Surprisal-Guided Rewriting (SGR), una técnica que selecciona o modifica las reescrituras para minimizar la sorpresa (surprisal) del modelo alumno, es decir, para que el texto del profesor se parezca más a lo que el alumno produciría de forma natural. Esto reduce el desajuste de distribución entre profesor y alumno, un problema habitual en destilación.

El entrenamiento se realizó con semilla 3407 y tres épocas; el repo incluye las ramas `epoch-1` y `epoch-2` con los pesos intermedios. No se especifican en la model card el número de tokens de entrenamiento, la composición exacta del dataset más allá de MuSiQue, ni si hubo etapas de RLHF o DPO posteriores. No se documentan innovaciones arquitectónicas propias; la novedad está en el pipeline de generación de datos (SGR), no en el modelo.

## Capacidades

- Generación de texto conversacional en inglés, heredada de Qwen2.5-1.5B-Instruct.
- Razonamiento multi-salto: entrenado específicamente para responder preguntas que requieren encadenar 2 o 3 hechos.
- Comprensión lectora y respuesta a preguntas sobre contexto (question answering).
- Razonamiento matemático básico (MATH, 34,7 % de precisión).
- Generación de código elemental (MBPP, 40,1 % de pass rate).
- Seguimiento de instrucciones (IFEval, 33,9 % de precisión).
- Razonamiento científico y de sentido común (ARC-Challenge, 68,0 %).
- No se documenta soporte explícito de tool calling, function calling, agentes multi-paso, visión, audio ni modo de razonamiento extendido (thinking mode) más allá de lo que herede del modelo base.

## Casos de uso

- Responder preguntas multi-salto sobre documentación técnica: el modelo puede encadenar información de varias secciones de un manual o base de conocimiento para responder consultas que requieren combinar 2 o 3 hechos, su tarea principal de entrenamiento.
- Extracción de respuestas en pipelines de RAG: dado un contexto recuperado con varios fragmentos, el modelo sintetiza la respuesta combinando evidencias dispersas, aprovechando su ajuste en MuSiQue.
- Evaluación de sistemas de recuperación: sirve como componente de respuesta en experimentos académicos de question answering multi-salto, con métricas F1 y exact match ya reportadas.
- Prototipado rápido en hardware de consumo: con 1,5B de parámetros cabe en GPUs de gama media y permite iterar sobre pipelines de razonamiento sin infraestructura dedicada.
- Generación de explicaciones educativas: puede descomponer una pregunta compleja en pasos intermedios, útil en asistentes de estudio para materias factuales.
- Filtrado y clasificación de preguntas: como modelo pequeño y rápido, puede preclasificar consultas por complejidad (1 salto frente a multi-salto) antes de derivarlas a un modelo mayor.
- Base para experimentos de destilación: sirve como referencia para investigar técnicas de reescritura de datos (SGR) y su efecto en modelos pequeños.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según la model card:

| Benchmark | Métrica | Puntuación |
|---|---|---|
| MuSiQue | F1 | 47,4 |
| MuSiQue | Exact match | 38,3 |
| MATH | Accuracy | 34,7 |
| IFEval | Accuracy | 33,9 |
| ARC-Challenge | Accuracy | 68,0 |
| MBPP | Pass rate | 40,1 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la información disponible para comparar la mejora atribuible al ajuste fino.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV (estimación típica de 4-6 GB en total).
- En cuantización de 8 bits: en torno a 1,6 GB de pesos; en 4 bits, en torno a 0,8 GB (estimaciones, no publicadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 6-8 GB de VRAM o más (RTX 3060, RTX 4060, RTX 4090) para fp16; A100/H100 no son necesarias para este tamaño.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas modernas con al menos 6 GB de VRAM.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), y previsiblemente llama.cpp/Ollama tras conversión a GGUF, aunque no se publican cuantizaciones oficiales.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Especialización | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-SGR (este) | 1,5B | No disponible | Apache 2.0 | Razonamiento multi-salto (MuSiQue) | Hugging Face, 208 descargas |
| Qwen2.5-1.5B-Instruct | 1,5B | 32.768 tokens (según Qwen) | Apache 2.0 | Instrucciones generales | Hugging Face, ampliamente usado |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 tokens (según Hugging Face) | Apache 2.0 | Instrucciones generales | Hugging Face |
| Llama-3.2-1B-Instruct | 1,2B | 128.000 tokens (según Meta) | Llama 3.2 Community License | Instrucciones generales | Hugging Face |

No se dispone de comparaciones directas de benchmarks entre este modelo y las alternativas en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- El ajuste fino sobre solo 2.000 ejemplos de MuSiQue puede provocar sobreajuste al formato de esa tarea y degradar capacidades generales del modelo base.
- Riesgo de alucinación inherente a modelos de 1,5B, especialmente en razonamiento multi-salto cuando el contexto es insuficiente.
- Los resultados de benchmarks son la media de tres ejecuciones; no se reportan intervalos de confianza ni desviaciones.
- No se documentan sesgos específicos, pero hereda los del modelo base y del dataset MuSiQue.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- No se publican cuantizaciones oficiales; el uso en producción requeriría conversión y validación propias.
- La model card menciona una instrucción afinada por "Claude Opus 5.5", dato que no se puede verificar con la información disponible.
- El repo de 9,3 GB incluye varias ramas de pesos; conviene verificar qué rama se descarga para evitar confusión entre épocas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-GPT-OSS-120B-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

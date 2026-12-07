# lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT es un ajuste fino supervisado (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El modelo está especializado en razonamiento multi-salto (multi-hop), concretamente en responder preguntas del dataset MuSiQue que requieren encadenar dos o tres saltos de inferencia sobre varios documentos. Para ello se entrenó sobre 2.000 preguntas cuyas soluciones del profesor (gpt-oss-120b) fueron reescritas mediante una técnica denominada Exemplar-Guided Rewriting (EGR), que reformula cada solución en el estilo de las respuestas propias del estudiante.

La relevancia de este modelo es acotada pero clara: demuestra que un transformer denso de 1.500 millones de parámetros puede mejorar de forma medible en una tarea de razonamiento compuesto cuando se le entrena con datos destilados y reescritos con guía de estilo. No es un modelo de propósito general competitivo, sino una pieza experimental dentro de una línea de investigación sobre destilación y reescritura de datos.

Arquitectura transformer decoder-only de la familia Qwen2, con 1.543.714.304 parámetros reales según safetensors, licencia Apache 2.0 y orientación exclusivamente al inglés. El repositorio ocupa 9,3 GB, lo que incluye los pesos de las ramas de época además de los principales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (heredada de Qwen2.5-1.5B-Instruct, no confirmada en la model card) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-1.5B-Instruct, un transformer decoder-only denso con atención causal estándar, normalización RMSNorm y activación SwiGLU, típico de la familia Qwen2. El ajuste fino se realizó mediante SFT sobre 2.000 preguntas de MuSiQue con 2 y 3 saltos. La innovación metodológica es la reescritura EGR: las soluciones generadas por gpt-oss-120b se reescribieron para imitar el estilo de las respuestas que el propio estudiante produce en la misma tarea, reduciendo la brecha de distribución entre datos del profesor y capacidad del alumno.

El entrenamiento se ejecutó con semilla 3407 y tres épocas. El repositorio incluye las ramas `epoch-1` y `epoch-2` con los pesos tras la primera y segunda época, además de los pesos finales. El dataset de entrenamiento es `lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites`, configuración `egr`. No se documenta el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO posteriores.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base.
- Razonamiento multi-salto sobre preguntas que requieren encadenar evidencia de varios pasajes (2 y 3 saltos).
- Resolución de problemas matemáticos de competición (evaluado en MATH).
- Seguimiento de instrucciones con formato restringido (evaluado en IFEval).
- Razonamiento científico y de sentido común (evaluado en ARC-Challenge).
- Generación de código Python a nivel de función (evaluado en MBPP).
- Soporte de tool calling: no confirmado en la model card, aunque el modelo base lo incluye.
- Modo thinking o etiquetas think: no disponible en este ajuste.
- Capacidades multimodales (visión, audio): no disponibles.

## Casos de uso

- Investigación en destilación de datos: sirve como caso de estudio reproducible de cómo la reescritura EGR afecta al rendimiento de un estudiante pequeño frente a soluciones de un profesor grande, con semilla y dataset públicos.
- Evaluación de razonamiento multi-salto: útil como baseline ligero en experimentos que midan F1 y exact match en MuSiQue sin incurrir en costes de modelos de mayor tamaño.
- Prototipado de pipelines de QA sobre múltiples documentos: con 1.500 millones de parámetros puede desplegarse en una sola GPU consumer para validar arquitecturas de retrieval + razonamiento antes de escalar.
- Generación de código asistida en entornos con recursos limitados: su pass rate en MBPP (31,6 %) permite usarlo en tareas de autocompletado de funciones sencillas donde no se justifica un modelo mayor.
- Filtrado y anotación de datos: puede emplearse para preetiquetar respuestas en inglés en conjuntos de razonamiento compuesto, que luego se revisan manualmente.
- Docencia y experimentación con fine-tuning: el tamaño reducido y la licencia Apache 2.0 lo hacen adecuado para cursos y talleres donde se enseña SFT sobre modelos pequeños.

## Benchmarks y rendimiento

Resultados publicados por el autor, media de tres ejecuciones de evaluación, en porcentaje.

| Benchmark | Métrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 43,5 |
| MuSiQue | Exact match | 34,6 |
| MATH | Accuracy | 32,9 |
| IFEval | Accuracy | 31,5 |
| ARC-Challenge | Accuracy | 64,7 |
| MBPP | Pass rate | 31,6 |

No se proporcionan resultados del modelo base Qwen2.5-1.5B-Instruct en la misma configuración de evaluación, por lo que no es posible cuantificar la mejora atribuible al ajuste fino con los datos disponibles.

## Requisitos de hardware

- VRAM para inferencia en fp16: aproximadamente 3,1 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica unos 4-5 GB.
- VRAM en cuantización de 8 bits: alrededor de 1,6 GB de pesos; en 4 bits, en torno a 0,8-1 GB, más overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o más (RTX 3060, RTX 4060, RTX 4070, RTX 4090) es suficiente en fp16; A100 y H100 no son necesarias pero funcionan.
- Cabe holgadamente en GPU consumer: sí, en todas las RTX de 8 GB en adelante.
- Opciones de despliegue: transformers, text-generation-inference (el modelo está etiquetado como compatible con endpoints), vLLM y llama.cpp/Ollama previa conversión a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-EGR (este) | 1,54 B | No disponible | Razonamiento multi-salto en inglés | Apache 2.0 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32.768 tokens (según documentación de Qwen) | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| Qwen2.5-3B-Instruct | 3,09 B | 32.768 tokens (según documentación de Qwen) | Propósito general, multilingüe | Qwen Research License | Hugging Face |

La comparación directa de rendimiento con los modelos base no puede establecerse porque la model card no incluye sus puntuaciones en los mismos benchmarks. El modelo aquí descrito solo soporta inglés, frente al carácter multilingüe de los Qwen2.5 originales.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste se limita a 2.000 preguntas de MuSiQue; el rendimiento fuera de esa distribución puede degradarse respecto al modelo base.
- Solo inglés: la model card declara únicamente el idioma `en`, aunque el modelo base es multilingüe; el ajuste puede haber erosionado capacidades en otros idiomas.
- Riesgo de alucinación: con 1,5 B de parámetros y un entrenamiento centrado en razonamiento compuesto, la generación de hechos inventados en dominios abiertos es probable.
- Rendimiento modesto en matemáticas y código: 32,9 % en MATH y 31,6 % en MBPP indican que no es adecuado para producción en esas tareas sin un modelo mayor.
- Sesgos: no se documenta ninguna evaluación de sesgos; hereda los del corpus de Qwen2.5 y los de las soluciones generadas por gpt-oss-120b.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; conviene auditar el modelo antes de integrarlo en productos.
- El repositorio de 9,3 GB incluye ramas de época intermedias, lo que puede confundir en la selección de pesos para despliegue.
- No se publican cuantizaciones oficiales; cualquier GGUF disponible provendría de terceros y sin validación del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-EGR-GPT-OSS-120B-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-GPT-OSS-120B-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct

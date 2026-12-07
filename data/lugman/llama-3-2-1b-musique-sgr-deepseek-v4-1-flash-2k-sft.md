# lugman/Llama-3.2-1B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT

## Resumen

Llama-3.2-1B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT es un ajuste fino supervisado (SFT) del modelo meta-llama/Llama-3.2-1B-Instruct, desarrollado por el usuario lugman. El modelo se entrena sobre 2.000 preguntas multi-salto (2 y 3 saltos) del conjunto MuSiQue, cuyas soluciones del profesor fueron reescritas por DeepSeek v4.1 Flash siguiendo una instrucción afinada por Claude Opus 5.5 bajo la técnica Surprisal-Guided Rewriting (SGR), que aproxima las reescrituras a lo que el propio estudiante base escribiría.

El objetivo es especializar un modelo pequeño de 1.235.814.400 parámetros en razonamiento multi-salto y comprensión de contexto, un dominio donde los modelos de este tamaño suelen fallar. La relevancia radica en explorar hasta qué punto un modelo de 1B puede mejorar en tareas de razonamiento compuesto mediante datos de destilación reescritos de forma adaptativa al estudiante.

La arquitectura subyacente es un transformer decoder-only de la familia Llama 3.2, con licencia llama3.2, pesos en safetensors y soporte declarado únicamente para inglés. Los resultados publicados por el autor muestran un F1 de 42,9 en MuSiQue y un 35,3 de exact match, con un rendimiento limitado en matemáticas (9,3 en MATH) y código (24,6 en MBPP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 1.235.814.400 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del base Llama-3.2-1B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-1B-Instruct, un transformer decoder-only denso de aproximadamente 1.235 millones de parámetros. Sobre esta base se aplica un ajuste fino supervisado (SFT) durante tres épocas (el autor publica las ramas `epoch-1` y `epoch-2` con los pesos intermedios), con semilla de entrenamiento 3407.

Los datos de entrenamiento consisten en 2.000 preguntas multi-salto de MuSiQue (2 y 3 saltos) del dataset lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites, configuración `sgr`. Las soluciones del profesor fueron generadas por DeepSeek v4.1 Flash y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR), una instrucción afinada por Claude Opus 5.5 que orienta las reescrituras hacia la distribución que el propio estudiante base produciría. No se documenta en la información disponible el uso de RLHF, DPO ni innovaciones de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento multi-salto sobre preguntas compuestas (2 y 3 saltos), especialidad del ajuste.
- Comprensión lectora y extracción de respuestas a partir de contexto.
- Seguimiento de instrucciones básico (IFEval 40,1).
- Razonamiento aritmético y matemático limitado (MATH 9,3).
- Generación de código básica (MBPP 24,6).
- Soporte de tool calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no documentado explícitamente, aunque el ajuste apunta a razonamiento multi-salto.
- Capacidades multilingües: solo inglés declarado.
- Capacidades especiales (thinking mode, visión, audio): no disponibles.

## Casos de uso

- Respuesta a preguntas multi-salto sobre documentación: el modelo puede encadenar evidencia de varias fuentes para responder preguntas compuestas, aprovechando su ajuste específico en MuSiQue con F1 de 42,9.
- Extracción de respuestas en pipelines de RAG: adecuado para combinar varios fragmentos recuperados y sintetizar una respuesta, aunque su ventana de contexto debe validarse contra el modelo base.
- Prototipado rápido en entornos con recursos limitados: al ser un modelo de 1B, permite iterar en local con hardware modesto antes de escalar a modelos mayores.
- Evaluación de técnicas de destilación: sirve como referencia para estudiar el efecto de Surprisal-Guided Rewriting en modelos pequeños.
- Clasificación y respuesta sobre dominios cerrados en inglés: útil para tareas de comprensión lectora acotadas donde el contexto esté en inglés.
- Filtrado y priorización de candidatos en búsqueda: puede generar respuestas cortas y comparar hipótesis en tareas de QA de bajo coste.

## Benchmarks y rendimiento

Media de tres ejecuciones de evaluación, en porcentaje, según el autor:

| Benchmark | Resultado |
|---|---|
| MuSiQue (F1) | 42,9 |
| MuSiQue (exact match) | 35,3 |
| MATH (accuracy) | 9,3 |
| IFEval (accuracy) | 40,1 |
| ARC-Challenge (accuracy) | 38,2 |
| MBPP (pass rate) | 24,6 |

No se han publicado resultados comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en FP16 (1.235 M parámetros); en cuantización de 8 bits en torno a 1,3 GB y en 4 bits en torno a 0,7 GB, aunque no se confirman cuantizaciones publicadas.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para FP16; A100, H100 o RTX 4090 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, RTX 4060 o superiores.
- Opciones de despliegue: transformers, text-generation-inference (declarado en los tags), y potencialmente llama.cpp u Ollama si se generan pesos GGUF (no confirmado).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Llama-3.2-1B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT | 1.235 M | No disponible | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-1B-Instruct | 1.235 M | No disponible | llama3.2 | Hugging Face |
| Qwen2.5-1.5B-Instruct | 1.500 M aprox. | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en inglés; no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación elevado en tareas fuera del dominio de MuSiQue, dado el ajuste específico y el reducido tamaño del modelo.
- Rendimiento bajo en matemáticas (MATH 9,3) y código (MBPP 24,6), por lo que no es adecuado para esas tareas.
- El ajuste se limita a 2.000 ejemplos, lo que puede provocar sobreajuste al formato de MuSiQue y escasa generalización.
- Licencia llama3.2: el uso comercial está sujeto a los términos de la licencia de Meta para Llama 3.2, que incluyen restricciones y obligaciones de atribución.
- No se documentan sesgos específicos ni evaluaciones de seguridad en la información disponible.
- La longitud de contexto efectiva no está confirmada; debe verificarse antes de usarlo en producción con contextos largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Llama-3.2-1B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Llama-3.2-1B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct

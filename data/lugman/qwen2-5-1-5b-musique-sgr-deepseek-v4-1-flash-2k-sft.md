# lugman/Qwen2.5-1.5B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT

## Resumen

Qwen2.5-1.5B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT es un ajuste fino (SFT) del modelo Qwen2.5-1.5B-Instruct, desarrollado por el usuario lugman. El modelo parte del checkpoint instructivo de Qwen2.5 de 1.500 millones de parámetros y se entrena sobre 2.000 preguntas multi-salto del conjunto MuSiQue (2 y 3 saltos), cuyas soluciones del profesor fueron reescritas por DeepSeek v4.1 Flash bajo una instrucción afinada por Claude Opus 5.5 mediante una técnica denominada Surprisal-Guided Rewriting (SGR). Esta técnica busca acercar las reescrituras al estilo que el propio modelo estudiante generaría, reduciendo la discrepancia entre distribución del profesor y del alumno.

El modelo está pensado para el razonamiento multi-salto: responder preguntas que requieren encadenar evidencia de varios pasajes. Su relevancia radica en que demuestra que un modelo pequeño (1.5B) puede mejorar su rendimiento en tareas de razonamiento composicional mediante datos de destilación reescritos con criterio de sorpresa, sin aumentar el tamaño del modelo. La arquitectura es la de Qwen2.5 (transformer decoder-only), con licencia Apache 2.0 y pesos en safetensors.

El repositorio ocupa 9,3 GB, lo que sugiere que incluye múltiples ramas de pesos (epoch-1 y epoch-2 además del checkpoint final). El modelo solo declara soporte para inglés y está orientado a generación de texto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) del checkpoint Qwen/Qwen2.5-1.5B-Instruct, que emplea la arquitectura transformer decoder-only de Qwen2.5 con atención causal estándar. No se trata de un modelo MoE ni híbrido: es un modelo denso de 1.543.714.304 parámetros, tal como confirman los pesos en safetensors.

El entrenamiento se realizó sobre 2.000 preguntas del dataset MuSiQue (preguntas multi-salto de 2 y 3 saltos). Las soluciones del profesor fueron generadas por DeepSeek v4.1 Flash y posteriormente reescritas mediante Surprisal-Guided Rewriting (SGR), una instrucción afinada por Claude Opus 5.5 que orienta la reescritura hacia el estilo que el propio modelo estudiante produciría. El dataset de entrenamiento se publica en la configuración `sgr` del repositorio lugman/MuSiQue-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites. La semilla de entrenamiento fue 3407 y se realizaron tres épocas; las ramas `epoch-1` y `epoch-2` contienen los pesos tras la primera y segunda época. No se especifica en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset más allá de MuSiQue, ni si hubo fases de RLHF o DPO posteriores al SFT.

## Capacidades

- Generación de texto y razonamiento multi-salto: entrenado específicamente para preguntas que requieren encadenar evidencia de varios pasajes (2 y 3 saltos).
- Razonamiento matemático: evaluado en MATH con una precisión del 35,1 %, lo que indica capacidad moderada en problemas matemáticos.
- Seguimiento de instrucciones: evaluado en IFEval con una precisión del 28,7 %.
- Generación de código: evaluado en MBPP con una tasa de aprobación del 41,7 %.
- Razonamiento de sentido común y conocimiento: evaluado en ARC-Challenge con una precisión del 66,5 %.
- Conversación multi-turno: heredada del modelo base Qwen2.5-1.5B-Instruct, con pipeline de text-generation y conversacional.
- Capacidades multilingües: limitadas al inglés según la model card; no se declaran otros idiomas.
- Tool calling / function calling: no disponible en la información proporcionada.
- Modo thinking o etiquetas think: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponibles; el modelo es solo de texto.

## Casos de uso

- Respuesta a preguntas multi-salto sobre documentación técnica: el modelo puede encadenar información de varios fragmentos de manuales o wikis para responder preguntas que requieren composición de evidencia, aprovechando su entrenamiento específico en MuSiQue con 2 y 3 saltos.
- Asistente de investigación documental: dado un conjunto de pasajes recuperados por un sistema RAG, el modelo puede sintetizar respuestas que integren evidencia de múltiples fuentes, adecuado por su especialización en razonamiento composicional.
- Verificación de hechos con múltiples fuentes: el modelo puede contrastar afirmaciones que requieren cruzar dos o tres documentos, un escenario alineado con el formato de MuSiQue.
- Generación de código en scripts pequeños: con una tasa de aprobación del 41,7 % en MBPP, puede emplearse para autocompletar funciones sencillas o generar snippets en entornos de prototipado, no para producción crítica.
- Tutoría educativa en matemáticas básicas: con un 35,1 % en MATH, puede apoyar la resolución guiada de problemas de nivel escolar o preuniversitario, siempre con supervisión humana.
- Clasificación y respuesta a instrucciones simples: con un 28,7 % en IFEval, es adecuado para tareas de formato y seguimiento de instrucciones sencillas en inglés, como extracción de campos o reescritura de textos.
- Despliegue en entornos con recursos limitados: al ser un modelo de 1.5B parámetros, puede ejecutarse en GPU de consumo y en CPU con cuantización, lo que lo hace útil para prototipos y demos locales.

## Benchmarks y rendimiento

Resultados publicados por el autor (media de tres ejecuciones de evaluación, en porcentaje):

| Benchmark | Métrica | Resultado |
|---|---|---|
| MuSiQue | F1 | 45,8 |
| MuSiQue | Exact match | 37,0 |
| MATH | Accuracy | 35,1 |
| IFEval | Accuracy | 28,7 |
| ARC-Challenge | Accuracy | 66,5 |
| MBPP | Pass rate | 41,7 |

No se han publicado en la información disponible resultados comparativos con el modelo base Qwen2.5-1.5B-Instruct ni con otros modelos similares.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16, los 1.543.714.304 parámetros ocupan aproximadamente 3,1 GB de pesos, más overhead de activaciones y caché KV; se estiman entre 4 y 6 GB de VRAM en fp16. En cuantización de 8 bits, alrededor de 2 GB; en 4 bits, alrededor de 1,2 GB (estimaciones basadas en el tamaño de parámetros, no publicadas por el autor).
- GPU recomendadas: cualquier GPU con al menos 6 GB de VRAM para fp16 (RTX 3060, RTX 4060, RTX 2070). Para mayor throughput, A100 o H100 no son necesarias por el tamaño del modelo, pero pueden usarse en despliegues por lotes.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090 24 GB, e incluso en GPUs de 6-8 GB con cuantización.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag endpoints_compatible), llama.cpp/Ollama si se generan cuantizaciones GGUF (no publicadas por el autor), vLLM para serving.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MuSiQue F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-1.5B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT | 1.543.714.304 | no disponible | 45,8 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct (modelo base) | 1.543.714.304 | 32.768 tokens (según model card del base) | no disponible | Apache 2.0 | Hugging Face |
| Otros fine-tunes de Qwen2.5-1.5B para razonamiento | no disponible | no disponible | no disponible | variable | Hugging Face |

No se dispone de resultados de benchmarks del modelo base ni de alternativas comparables en la información proporcionada, por lo que la comparación de rendimiento queda limitada a los datos del propio modelo.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste fino se realizó únicamente sobre 2.000 preguntas de MuSiQue, lo que puede provocar sobreajuste a ese formato y degradación en tareas fuera de distribución.
- Riesgo de alucinación: como todo modelo generativo de 1.5B, puede inventar hechos, especialmente en preguntas multi-salto cuando la evidencia es ambigua o insuficiente.
- Idiomas: solo se declara inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Contexto: la longitud de contexto no está documentada en la model card; se desconoce si se mantiene la ventana del modelo base o se ha modificado durante el ajuste.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el rendimiento en producción ni sobre la procedencia de los datos de destilación (DeepSeek v4.1 Flash y Claude Opus 5.5), cuyos términos de uso podrían afectar a la redistribución.
- Datos de entrenamiento generados por modelos: las soluciones del profesor provienen de DeepSeek v4.1 Flash y la instrucción de reescritura de Claude Opus 5.5; esto puede introducir sesgos y estilos de esos modelos, así como riesgos de contaminación si sus datos de entrenamiento incluían MuSiQue.
- Tamaño del repositorio: 9,3 GB para un modelo de 1.5B indica que contiene múltiples ramas de pesos (epoch-1, epoch-2 y checkpoint final), lo que puede confundir en la selección del checkpoint adecuado.
- Sin datos de tool calling ni de agentes: no se documenta soporte para function calling, lo que limita su uso en pipelines agénticos.
- Sin cuantizaciones oficiales: no se publican versiones GGUF, AWQ o GPTQ, por lo que el usuario debe generarlas por su cuenta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/lugman/Qwen2.5-1.5B-MuSiQue-SGR-DeepSeek-V4.1-Flash-2K-SFT
- Dataset de entrenamiento: https://huggingface.co/datasets/lugman/MuSiQue-Qwen2.5-1.5B-DeepSeek-V4.1-Flash-Rewrites
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de MuSiQue (referencia del dataset): no disponible en la información proporcionada
- Repositorio de Qwen2.5: no disponible en la información proporcionada

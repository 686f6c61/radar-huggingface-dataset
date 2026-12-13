# beileng/rewrite4-medium-iq3xs

## Resumen

rewrite4-medium-iq3xs es una cuantización GGUF de tipo IQ3_XS del modelo rewrite4-medium, un ajuste fino de Qwen/Qwen3.8-27B desarrollado por el usuario beileng y orientado a la reescritura de novelas web chinas. El modelo no está pensado para generar ficción desde cero, sino para recibir texto narrativo de baja calidad (típicamente salida directa de un LLM con marcas de probabilidad de "estilo IA") y reescribirlo eliminando fórmulas repetitivas, calcos de traducción y prosa artificial, manteniendo la trama y la voz de los personajes.

La relevancia del modelo reside en su especialización: incorpora una cadena de pensamiento de edición que diagnostica párrafo a párrafo los problemas de estilo antes de emitir el texto reescrito, y añade capacidades específicas para contenido NSFW, preservación de etiquetas HTML y barras de estado frontend, y mantenimiento de registro lingüístico en varios idiomas y dialectos. El autor distribuye el modelo bajo licencia Apache 2.0, con un tamaño de repositorio de 12,2 GB para esta cuantización concreta.

Con 27.320.697.856 parámetros totales (arquitectura densa, no MoE), el modelo se posiciona en la gama alta de consumo local: el autor recomienda IQ4_XS (14,4 GB) para GPUs de 16 GB y FP8 (W8A8) para 32-48 GB. Esta variante IQ3_XS reduce el peso a 12,2 GB a costa de una pérdida de calidad que el autor no cuantifica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen/Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la model card; el autor sugiere servicio con contexto de 14336-16384 tokens |
| Tipos de cuantizacion | IQ3_XS (esta variante); el autor menciona IQ4_XS y FP8 (W8A8) en la familia |
| Idiomas soportados | chino (zh) como idioma principal; la model card menciona mantenimiento multilingüe y de dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (librería llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-27B, un transformer denso de 27B parámetros, y se ajusta mediante una combinación de LoRA por capas con rangos efectivos calibrados por módulo y destilación KL on-policy para una cabeza de decodificación especulativa MTP (multi-token prediction). El entrenamiento se realizó sobre el dataset v15 del propio autor, publicado como beileng/rewrite-v15, con cuatro dominios de calibración que también se emplean para las recetas de cuantización.

La innovación técnica más destacable es la cabeza MTP reentrenada para decodificación especulativa, que acelera la inferencia en vLLM y llama.cpp. La model card insiste en que el ajuste está orientado a la tarea de reescritura con formato específico: el prompt de instrucciones (INSTRUCTION.txt) es obligatorio y distinto del de la generación anterior, y el modelo espera texto con marcas de probabilidad de estilo IA al final de cada frase.

## Capacidades

- Reescritura de prosa narrativa en chino con diagnóstico previo: emite una cadena de pensamiento de edición (etiquetas think) y después el texto reescrito.
- Eliminación de fórmulas de "estilo IA", calcos de traducción y estructuras repetitivas, con diagnóstico por párrafo.
- Especialización en contenido NSFW dentro del contexto de ficción.
- Preservación de etiquetas HTML y barras de estado frontend (por ejemplo, el marcador `<MagicStatus>`) sin alterarlas.
- Mantenimiento de registro lingüístico multilingüe y dialectal.
- Decodificación especulativa MTP integrada para acelerar la generación.
- Generación de texto conversacional y de formato largo (el autor recomienda hasta 10240 tokens de salida).

## Casos de uso

- Reescritura editorial de novelas web: el modelo recibe capítulos generados por otros LLM con marcas de probabilidad de estilo IA y devuelve una versión con prosa más natural, conservando trama y personajes; es su caso de uso central y para el que fue entrenado.
- Limpieza de traducciones automáticas de ficción: al detectar calcos y estructuras de traducción literal, puede reprocesar textos traducidos al chino para que suenen nativos, manteniendo el registro del original.
- Preprocesado en pipelines de publicación: integrado antes de la publicación de capítulos, reduce la carga de edición humana y preserva las etiquetas HTML y barras de estado que el sistema de publicación necesita.
- Mantenimiento de consistencia multilingüe en series: para obras con diálogos en varios idiomas o dialectos, el modelo conserva el registro de cada personaje al reescribir.
- Generación de variantes de estilo para A/B testing editorial: con temperatura entre 0,88 y 0,92 y min_p entre 0,05 y 0,08, produce reescrituras con distinto grado de libertad creativa para evaluar qué versión funciona mejor.
- Investigación sobre detección y eliminación de estilo IA: sirve como herramienta de estudio para medir hasta qué punto una reescritura reduce métricas de "estilo IA" (el autor reporta una caída media de JEV del 38,2 % en su conjunto de prueba).
- Despliegue local en estaciones de trabajo con GPU de 16 GB: la variante IQ3_XS (12,2 GB) permite ejecutar el modelo en hardware de consumo mediante llama.cpp u Ollama.

## Benchmarks y rendimiento

El autor publica una evaluación propia basada en la métrica JEV (probabilidad de estilo IA asignada por un clasificador jevnovel3 0.8B) sobre 13 muestras de alta dificultad de varios géneros, no benchmarks estándar de LLM:

| Configuracion | Muestras | Truncamientos | JEV medio | Observaciones |
|---|---|---|---|---|
| Original (referencia) | 13 | no aplica | 0,1692 | 173 frases con JEV >= 0,20; 92 con >= 0,35 |
| Recomendada (t=0,90, min_p=0,08, top_p=1,0, top_k=-1, rp=1,0) | 13 | 0/13 | 0,1045 (-38,2 %) | 54 frases residuales >= 0,20 (-68,8 %); solapamiento 4-gramas 0,274 |
| Antigua con top_p=0,90, top_k=20 | 12 | 0/12 | 0,1010 | Sustituida por la recomendada |
| Con repetition_penalty 1,02-1,05 | 12 | 0-1/12 | 0,0659-0,1033 | Desaconsejada: provoca pérdida de caracteres y errores gramaticales |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 12,2 GB de pesos en IQ3_XS; con contexto de 14336-16384 tokens y caché KV, se recomienda reservar al menos 16 GB.
- GPU recomendadas: RTX 4090 (24 GB) o superior para esta variante; el autor recomienda IQ4_XS para 16 GB y FP8 para 32-48 GB.
- Cabe en GPU de consumo: sí, en GPUs con 16 GB o más usando IQ3_XS o IQ4_XS.
- Opciones de despliegue: llama.cpp (llama-server), vLLM (con soporte de min_p y MTP), Ollama y cualquier runtime compatible con GGUF.
- Parámetros de inferencia recomendados: temperatura 0,90, min_p 0,08, top_p 1,0, top_k -1, repetition_penalty 1,0, max_tokens 10240.
- Latencia y throughput: no disponibles; la cabeza MTP está pensada para acelerar la decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rewrite4-medium-iq3xs | 27,3B (denso) | no disponible | Reescritura de novela web china | Apache 2.0 | GGUF en Hugging Face |
| rewrite3 (generación anterior del mismo autor) | no disponible | no disponible | Reescritura de novela web china | no disponible | Hugging Face |
| rewrite4-flash (mismo autor) | no disponible (3B activos según la model card) | no disponible | Reescritura con inferencia rápida | no disponible | Hugging Face (checkpoints tempranos) |
| Qwen/Qwen3.8-27B (modelo base) | 27B | no disponible | Modelo generalista | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado: no es un modelo de creación o continuación de ficción; usarlo fuera de la tarea de reescritura degrada su rendimiento.
- Requiere el INSTRUCTION.txt específico de rewrite4; mezclar el prompt de rewrite3 o prescindir de él reduce drásticamente la calidad de la reescritura.
- Sensible a los parámetros de muestreo: activar top_p, top_k o repetition_penalty (incluso 1,02) provoca pérdida de caracteres, palabras extrañas y errores de concordancia según el autor.
- Riesgo de confusión de referentes en escenas con múltiples personajes y cambios rápidos de sujeto, por limitaciones del dataset v15.
- Contenido NSFW: el modelo está especializado en expresiones explícitas dentro de ficción; requiere moderación y políticas de uso adecuadas en producción.
- Idioma principal chino; el soporte multilingüe se limita a mantener el registro del texto de entrada, no a una competencia general demostrada.
- La cuantización IQ3_XS puede degradar la calidad respecto a IQ4_XS o FP8; el autor no publica una comparativa de JEV entre cuantizaciones.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara el modelo para fines de investigación y prohíbe usos ilegales.
- Riesgo de alucinación en la fase de diagnóstico: la cadena de pensamiento puede introducir afirmaciones sobre el texto original que no se correspondan con el contenido real.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Dataset de entrenamiento v15: https://huggingface.co/datasets/beileng/rewrite-v15
- Colección rewrite4-flash: https://huggingface.co/collections/beileng/rewrite4-flash-6b1d6649badee1f4161b53bb
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

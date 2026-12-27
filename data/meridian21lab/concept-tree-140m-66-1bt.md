# Meridian21Lab/concept-tree-140m-66.1bt

## Resumen

`Meridian21Lab/concept-tree-140m-66.1bt` es un modelo de lenguaje base en inglés de 141,5 millones de parámetros, desarrollado por Meridian21Lab dentro del proyecto de investigación MrCogito. Se entrenó desde cero sobre 66,1 miles de millones de tokens de datos públicos y su innovación principal es el mecanismo "concept-tree": en lugar de una ventana de atención tradicional, el modelo organiza todo el documento en un árbol jerárquico de resúmenes (bloques de 512 tokens agrupados semánticamente en 64 grupos, resumidos de nuevo cada 4k, 32k y 256k tokens) que actúa como índice sobre el texto lejano.

El modelo está diseñado específicamente para el razonamiento sobre contexto largo con un presupuesto reducido de parámetros. Declara encontrar un número plantado a cuatro millones de tokens de distancia y recuperar la mayor parte de sus dígitos a diez millones, cuarenta veces su longitud máxima de entrenamiento, mediante dos escalas de inferencia (length scale y carry) que no requieren reentrenamiento. Es un lanzamiento de investigación: modelo base, una sola semilla de entrenamiento y sin ajuste de instrucciones.

Su relevancia radica en que demuestra que un transformer de solo 140M de parámetros puede competir en tareas de lectura de documentos largos con modelos 2,5 veces mayores, lo que lo convierte en una referencia interesante para investigación en contexto extendido y para despliegues en hardware muy limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | perceiver_ar (varianza propia sobre transformer con árbol jerárquico de resúmenes y capa de lectura en bucle) |
| Parametros totales | 141.506.176 (141,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 256k tokens en entrenamiento; extrapolación declarada hasta 10M tokens con escalas de inferencia |
| Tipos de cuantizacion | no disponible (pesos safetensors sin cuantizaciones publicadas) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB), con custom_code de transformers |

## Arquitectura y entrenamiento

El modelo se construye sobre una arquitectura propia denominada `perceiver_ar`, con una capa de lectura en bucle que recorre un árbol de resúmenes. Cada bloque de 512 tokens se agrupa en 64 grupos de tokens con significado similar y cada nivel superior agrupa y resume esos grupos (8 por bloque, luego 8 cada 4k, 32k y 256k tokens). En cada paso de generación, el modelo recorre el árbol desde la cima, sigue las ramas relevantes, lee las demás como un resumen y abre literalmente los tokens anteriores que mejor coincidan. El árbol no añade pesos: un resumen es la suma de sus partes.

El entrenamiento cubrió 66,1B tokens de datos públicos, según los datasets declarados en la model card: Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, fineweb-edu, stackv2_edu_filtered, project_gutenberg_filtered, arxiv_papers_filtered, doab_filtered, usgpo_filtered, uk_hansard_filtered, dolma3_longmino_pool y smol-smoltalk. Respecto a la versión anterior de 12,2B tokens, se añadieron 54B tokens adicionales: 50B de una mezcla mayor (un tercio de preguntas y respuestas sintéticas, matemáticas y libros de texto), un cool-down de 3,5B tokens sobre documentos largos y una fase final con filas de 256k tokens mezcladas con un cuarto de texto web corto. No se indica en la información disponible si hubo RLHF o DPO; al ser un modelo base, no se declara ajuste de instrucciones.

## Capacidades

- Generación de texto autoregresiva en inglés como modelo base (no instruido).
- Recuperación de información en contexto muy largo: localización de hechos plantados a 512k–10M tokens con las escalas de inferencia length scale y carry.
- Modelado de lenguaje y perplejidad sobre documentos de hasta 64k tokens o más, con resúmenes jerárquicos que preservan más de la mitad de la información lejana.
- Comprensión gramatical evaluada en BLiMP (80,47 % de precisión en 67 conjuntos, 0-shot).
- Seguimiento de documentos largos tipo RULER (56,3 % de respuestas esperadas encontradas a 8k tokens en 13 tareas).
- Lectura ventana a ventana sobre una única tarjeta de 24 GB, lo que permite procesar textos de millones de tokens en hardware consumer.
- Capacidades de tool calling, agentes, visión, audio o razonamiento multietapa: no disponibles; es un modelo base sin ajuste instructivo.

## Casos de uso

- Recuperación de datos en corpus masivos: el modelo puede localizar un dato concreto (un número, una fecha, una cifra) dentro de documentos de cientos de miles o millones de tokens, útil para búsqueda factual en archivos legales, informes o literatura científica sin técnicas RAG externas.
- Análisis de documentación extensa en investigación: lectura de tesis, artículos de arXiv o informes de organismos públicos (los datasets de entrenamiento incluyen arxiv_papers_filtered, usgpo_filtered y uk_hansard_filtered) para obtener resúmenes jerárquicos y responder preguntas sobre secciones muy anteriores.
- Evaluación de técnicas de contexto largo: como modelo pequeño y de código abierto, sirve de banco de pruebas para comparar mecanismos de compresión de contexto, resúmenes jerárquicos y extrapolación sin necesidad de clústeres de GPU.
- Base para fine-tuning específico de dominio: al ser un modelo base Apache 2.0 de 140M, es adecuado para ajustar a tareas concretas (clasificación, extracción, generación asistida) con recursos modestos.
- Prototipado en hardware limitado: su tamaño de 0,6 GB permite ejecutar experimentos de modelado de lenguaje en una GPU consumer o incluso CPU, útil para docencia y validación rápida de pipelines.
- Investigación en razonamiento conceptual: el proyecto MrCogito busca modelos que compriman texto largo en conceptos y razonen sobre ellos con ~10M de tokens de contexto; este modelo es la referencia pública para reproducir esos experimentos y extenderlos a otras arquitecturas.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Benchmark | Metrica | Valor | Notas |
|---|---|---|---|
| RULER (13 tareas, 8k tokens) | Accuracy | 56,3 % | Porcentaje de respuestas esperadas encontradas |
| BLiMP (67 conjuntos, 0-shot) | Accuracy | 80,47 % | Gramática |
| WikiText-2 | Perplexity | 1,894 | Byte perplexity (menor es mejor) |

Datos adicionales declarados por el autor (no verificados):

- Localización de un número de 7 dígitos plantado en 512k–10M tokens: 56, 55, 55 y 48 de 56 dígitos a 512k, 1M, 2M y 4M tokens (número completo en 8, 7, 7 y 4 de 8 textos); 25 de 28 dígitos a 10M tokens (número completo en 2 de 4). Qwen3.5-0.8B-Base obtiene 31, 15 y 6 de 56 a 512k, 1M y 2M.
- Bits por byte en las últimas páginas de 55 documentos de 64k tokens: 0,776 (Granite 4.0 350M: 0,776; Gemma 3 270M: 0,805; SmolLM2-135M: 0,832; concept-tree-140m-12.2bt: 0,789).
- Retención de información lejana leyendo solo por resúmenes: 58 % a 64k y 55 % a 128k (frente a 35 % y 32 % de la versión de 12,2B tokens).
- Media de siete pruebas estándar: 48,9 % (versión 12,2B: 46,2 %); puesto 18 de 101 en Tiny-ML Leaderboard y puesto 8 en gramática.
- No se han publicado en la información disponible otros resultados de benchmarks como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión nativa (safetensors en fp32/bf16 según custom code): alrededor de 0,6–1 GB de pesos; con cuantizaciones de 4–8 bits, por debajo de 0,5 GB.
- Cabe en cualquier GPU consumer: RTX 4090, RTX 3080, RTX 4060, incluso iGPU; el autor declara lectura de documentos de 10M tokens ventana a ventana en una única tarjeta de 24 GB.
- GPUs de centro de datos (A100, H100) no necesarias para el tamaño del modelo, salvo para entrenamiento o fine-tuning a gran escala.
- Opciones de despliegue: la model card declara transformers con custom_code como librería; no se menciona compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible (el formato safetensors con código personalizado condiciona el soporte de motores estándar).
- Latencia y throughput: no disponibles; el tamaño reducido sugiere throughput alto, pero no se han publicado cifras.
- Nota: la ventana efectiva de lectura larga depende de las escalas de inferencia (length scale y carry) y del acceso a la memoria suficiente para mantener el árbol de resúmenes, que crece con la longitud del documento aunque no añade parámetros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado (bits/byte a 64k, todos no verificados) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| concept-tree-140m-66.1bt | 141,5M | 256k entrenamiento; hasta 10M con escalas | 0,776 | Apache 2.0 | Hugging Face (227 descargas) |
| Granite 4.0 350M | 350M | no disponible | 0,776 | no disponible | no disponible |
| Gemma 3 270M | 270M | no disponible | 0,805 | no disponible | no disponible |
| SmolLM2-135M | 135M | no disponible | 0,832 | no disponible | no disponible |
| concept-tree-140m-12.2bt | 141,5M | 256k entrenamiento | 0,789 | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B-Base | ~0,8B | 262k | no disponible | no disponible | no disponible |

El modelo se posiciona por delante de Gemma 3 270M y SmolLM2-135M en modelado de lenguaje sobre documentos largos y a la par de Granite 4.0 350M, con parámetros significativamente menores que este último. Frente a modelos de contexto similar como Qwen3.5-0.8B-Base, la ventaja declarada se concentra en longitudes superiores a su ventana nativa.

## Limitaciones y advertencias

- Es un modelo base sin instruction tuning: no responde de forma conversacional fiable y necesita fine-tuning o prompts de continuación para tareas aplicadas.
- Entrenado solo en inglés; no hay soporte multilingüe declarado.
- Una sola semilla de entrenamiento y lanzamiento de investigación: no se han publicado medidas de varianza ni verificaciones independientes de los resultados del author.
- Riesgo de alucinación normal en modelos de este tamaño (140M), especialmente en generación libre y tareas que no sean de recuperación literal.
- Las capacidades de contexto de hasta 10M tokens dependen de dos modificaciones en tiempo de inferencia (length scale y carry) no validadas en producción y de implementaciones con código personalizado; la extrapolación más allá de 256k degrada (25 de 28 dígitos a 10M frente a 56 de 56 a 512k).
- Sesgos: no se documentan sesgos conocidos en la información disponible; el entrenamiento con corpus públicos como fineweb-edu y stackv2 introduce sesgos propios de esos datasets.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el código personalizado (custom_code) y la ausencia de documentación de dependencias del modelo obligan a revisar el código antes de un despliegue en producción.
- El mecanismo de árbol de resúmenes no añade pesos, pero sí memoria de estado proporcional a la longitud del documento; su impacto en latencia para contextos de millones de tokens no está documentado.
- No hay compatibilidad verificada con motores de inferencia estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita la integración directa en pipelines de producción.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código: https://github.com/ksopyla/MrCogito/tree/09f22039
- Detalles de evaluación: EVALUATION.md (enlace relativo dentro del repositorio de Hugging Face)
- Versión anterior (12,2B tokens): https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Modelo con las mismas capas y primera etapa: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Trazas de entrenamiento en W&B:
  - Preentrenamiento continuado: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261205_162451_tree_xl_scan_rr_open_m120t_trunk
  - Cool-down a 16k: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261211_181728_tree_xl_scan_rr_testread40_m120t_decay
  - Fase a 64k: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261213_041643_tree_xl_scan_rr_testread40_m120t_long
  - Fase a 256k: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261216_202046_tree_xl_scan_rr_testread40_m120t_long
- Paper: no disponible en la información proporcionada.

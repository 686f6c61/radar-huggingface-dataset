# Meridian21Lab/concept-memory-140m-11.5bt

## Resumen

concept-memory-140m-11.5bt es un modelo de lenguaje base en inglés de 141,5 millones de parámetros desarrollado por Meridian21Lab (proyecto MrCogito) y entrenado desde cero sobre 11,5 mil millones de tokens de datos públicos con un coste aproximado de 320 dólares. Su innovación principal es una capa de lectura denominada "concept memory": mientras procesa el texto, agrupa los tokens ya vistos en pequeños clústeres de tokens relacionados ("conceptos", de unos 8 tokens cada uno) y mantiene un resumen de cada uno; para predecir la siguiente palabra relee literalmente los clústeres más relevantes y consulta los resúmenes del resto. Cada capa local ve solo los últimos 128 tokens, pero el modelo aprovecha hasta 64k tokens de un documento (unas 50.000 palabras, una novela corta).

Se trata de la primera publicación pública de MrCogito, un proyecto centrado en modelos que comprimen texto largo en conceptos y razonan sobre ellos. Es un lanzamiento de investigación: modelo base, una sola semilla de entrenamiento y sin ajuste por instrucciones. Meridian21 entrena varios modelos con los mismos datos, mismo orden, mismo presupuesto y mismas capas, cambiando únicamente la capa de lectura, lo que permite comparaciones controladas entre variantes (topic-index, catalogue, full-attention).

El modelo es relevante porque demuestra que una arquitectura de memoria de conceptos puede igualar a la atención completa dentro de su ventana de entrenamiento de 64k y superarla en predicción de documentos largos, con un coste de entrenamiento muy bajo y licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas locales (ventana de 128 tokens) y capa de lectura "concept memory" (perceiver_ar, custom_code) |
| Parametros totales | 141.506.176 (141,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 64k tokens (evaluado hasta 61k) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer con capas de atención local limitadas a los últimos 128 tokens, complementadas por una capa de lectura de memoria de conceptos. Durante la lectura, el modelo agrupa el texto previo en clústeres de tokens relacionados de aproximadamente 8 tokens ("conceptos") y almacena un resumen de cada uno. En cada paso de predicción relee de forma literal los pocos clústeres más relevantes y consulta los resúmenes del resto, lo que le permite operar sobre hasta 64k tokens de contexto pese a que sus capas locales solo ven 128. El pipeline declarado es `perceiver_ar` con código personalizado (`custom_code`).

El entrenamiento se realizó desde cero sobre 11,5B tokens de un conjunto de datos públicos que incluye Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, subconjuntos filtrados de Common Pile (StackV2 edu, Project Gutenberg, arXiv, DOAB, USGPO, UK Hansard), dolma3_longmino_pool y smol-smoltalk. El coste aproximado fue de 320 dólares, con unas 40 horas en un nodo de 4 GPU. No se menciona RLHF ni DPO: es un modelo base sin ajuste por instrucciones. La innovación técnica destacable es precisamente la memoria de conceptos, que permite extender el contexto efectivo sin atención completa y sin coste apreciable frente a la atención completa dentro de los 64k de entrenamiento.

## Capacidades

- Generación de texto en inglés como modelo base (sin ajuste por instrucciones).
- Modelado de lenguaje y predicción de siguiente token sobre documentos largos de hasta 64k tokens.
- Manejo de contexto largo efectivo: sus predicciones mejoran a medida que el contexto crece hasta 61k tokens (0,051 bits por byte de mejora de 1k a 61k).
- Recuperación de información ("needle in a haystack") en documentos reales: 1,00 hasta 16k tokens y 0,98 a 32k en RULER.
- Razonamiento gramatical y de sentido común básico medido en BLiMP y ARC-Easy.
- Capacidades multilingües: solo inglés.
- Tool calling / function calling: no disponible (modelo base sin ajuste).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en arquitecturas de contexto largo: el modelo sirve como referencia reproducible para estudiar memorias de conceptos frente a atención completa, ya que comparte datos y presupuesto con las variantes topic-index, catalogue y full-attention.
- Modelado y perplejidad de documentos largos: útil para evaluar la calidad de representaciones sobre libros, artículos y informes de gobierno de hasta 64k tokens, donde logra 0,795 bits por byte en 55 documentos reservados.
- Base para fine-tuning ligero: al ser un modelo base Apache 2.0 de 141,5M parámetros, puede ajustarse para tareas concretas de clasificación, resumen o extracción sobre textos largos en inglés con recursos modestos.
- Recuperación de hechos en documentos extensos: su rendimiento en RULER (needle en ensayos reales) lo hace adecuado como componente de sistemas de pregunta-respuesta sobre corpus largos, aunque requiere ajuste para uso conversacional.
- Experimentación educativa y de bajo presupuesto: con un coste de entrenamiento de unos 320 dólares y un repositorio de 0,6 GB, es viable reproducir y estudiar el pipeline en entornos académicos.
- Prototipado de pipelines de generación de texto en inglés: puede integrarse en flujos de continuación de texto o generación condicionada donde no se requiera instrucción explícita.
- Comparación controlada de capas de lectura: sirve para validar empíricamente diseños de atención dispersa o memorias comprimidas frente a atención completa en la misma configuración de entrenamiento.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados de forma independiente):

| Benchmark | Metrica | Resultado |
|---|---|---|
| BLiMP (67 conjuntos, 0-shot) | accuracy (%) | 80,56 |
| ARC-Easy (0-shot) | accuracy (%) | 48,95 |
| WikiText-2 | byte perplexity (menor es mejor) | 1,95 |

Datos adicionales citados en la model card: 0,795 bits por byte en 55 documentos reservados de 64k tokens; mejora de 0,051 bits por byte de 1k a 61k tokens; RULER a 8k de 0,62 y 0,98 a 32k; media de 46,2 % en siete tareas estándar, a la par de full-attention-140m-11.5bt (46,2 %) y de las otras dos variantes de memoria (46,5 %).

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de 141,5M parámetros, en fp16 requiere aproximadamente 0,3 GB de pesos; en fp32 unos 0,6 GB. El repositorio completo ocupa 0,6 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; también A100 o H100 para despliegues por lotes.
- Cabe en GPU consumer: sí, en cualquier GPU con al menos 2-4 GB de VRAM libre, incluidas GTX 1660 o superiores.
- Opciones de despliegue: transformers con `trust_remote_code=True` (requerido por el código personalizado `perceiver_ar`). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP | Bits por byte (docs 64k) | Licencia |
|---|---|---|---|---|---|
| concept-memory-140m-11.5bt | 141,5M | 64k | 80,56 % | 0,795 | Apache 2.0 |
| SmolLM2-135M | 135M | 8k | 79,72 % (tras 252B tokens) | 0,832 | Apache 2.0 |
| Pythia-160M | 160M | 2k | no disponible | 0,942 | Apache 2.0 |
| Gemma 3 270M | 270M | 32k | no disponible | 0,805 | Gemma license |
| LFM2.5-350M-Base | 350M | no disponible | 80,17 % | 0,879 | no disponible |
| Granite 4.0 350M | 350M | no disponible | no disponible | 0,776 | no disponible |

Los datos de comparación provienen de la model card del autor; los resultados de los modelos comparados no han sido verificados de forma independiente en esta ficha.

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no sigue instrucciones de forma fiable ni mantiene conversaciones sin fine-tuning previo.
- Solo soporta inglés; no hay capacidades multilingües declaradas.
- Entrenado con una única semilla y un presupuesto de 11,5B tokens, por lo que la varianza entre ejecuciones no está caracterizada.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de factualidad.
- Sesgos potenciales derivados de los corpus de entrenamiento (Nemotron-CC, Common Pile, dclm-edu), no analizados en la información disponible.
- Requiere `trust_remote_code=True` por el uso de código personalizado (`perceiver_ar`), lo que implica ejecutar código del autor.
- Licencia Apache 2.0 permite uso comercial, pero al ser un modelo base de investigación conviene validar su comportamiento en producción.
- No se dispone de datos sobre cuantizaciones soportadas ni sobre integración con motores de inferencia habituales.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código: https://github.com/ksopyla/MrCogito/tree/1fddc505
- Detalles de evaluación: EVALUATION.md (en el repositorio del modelo)
- Entrenamiento en W&B: https://wandb.ai/ksopyla/MrCogito/reports/150M-concept-memory-vs-earlier-100M-runs--VmlldzoxODMxMjMwMw
- Variante topic-index: https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt
- Variante catalogue: https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt
- Variante full-attention: https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
- Variante concept-tree: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt

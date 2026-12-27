# Meridian21Lab/concept-tree-140m-12.2bt

## Resumen

concept-tree-140m-12.2bt es un modelo de lenguaje base en inglés de 141,5 millones de parámetros desarrollado por Meridian21Lab (proyecto MrCogito), entrenado desde cero sobre 12.200 millones de tokens de datos públicos. Su rasgo diferencial es el mecanismo "concept-tree": en lugar de atender a todo el contexto previo con attention densa, archiva cada bloque de 512 tokens en 64 grupos de tokens con significado similar y resume esos grupos en niveles superiores (8 por bloque y luego 8 por cada 4k, 32k y 256k tokens), formando un árbol de resúmenes jerárquico que el modelo recorre para generar cada siguiente token.

El modelo está pensado para leer documentos largos de forma eficiente en cómputo y memoria: recorre el árbol desde la cima, sigue las ramas relevantes, lee el resto como resúmenes y abre palabra por palabra solo los tokens previos que mejor coinciden. El árbol no añade pesos: cada resumen es la suma de sus partes. La última etapa de entrenamiento enseña al modelo a trabajar solo con los resúmenes, de modo que estos concentran más información del texto.

Es un lanzamiento de investigación (modelo base, una sola semilla de entrenamiento, sin ajuste por instrucciones) orientado a demostrar que un modelo de ~140M puede localizar hechos en contexto largo y modelar documentos extensos con mejor rendimiento que modelos del mismo orden de tamaño. Su relevancia actual radica en que compite en tareas de contexto largo con modelos de 2,5 veces más parámetros y muchos más tokens de entrenamiento, y en que forma parte de una línea de trabajo que aspira a contextos de ~10 millones de tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | perceiver_ar (Transformer con lectura por árbol de resúmenes "concept-tree", custom_code) |
| Parametros totales | 141.506.176 (141,5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | entrenado con filas de hasta 256k tokens; evaluación RULER hasta 32k tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas en la información disponible) |
| Idiomas soportados | inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 0,6 GB) |

## Arquitectura y entrenamiento

El modelo usa la arquitectura `perceiver_ar` con código personalizado (`custom_code`) y una lectura jerárquica del contexto denominada concept-tree. Cada bloque de 512 tokens se agrupa en 64 grupos de tokens semánticamente afines; esos grupos se resumen a su vez en niveles superiores: 8 resúmenes por bloque y 8 resúmenes por cada nivel de 4k, 32k y 256k tokens, como un índice de contenidos sobre resúmenes de capítulo y de página. En cada paso de generación el modelo parte de la cima del árbol, sigue las ramas relevantes, representa el resto mediante resúmenes y accede literalmente a los tokens previos que mejor coinciden con el contexto actual. El árbol no introduce parámetros adicionales: un resumen es la suma de sus componentes. Una etapa final de entrenamiento adiestra al modelo para operar únicamente con resúmenes, aumentando la carga informativa de estos.

El entrenamiento consta de cuatro etapas sobre un presupuesto total de 12.200 millones de tokens: una primera etapa de 8.000 millones de tokens (idéntica en pesos a la de concept-memory-140m-11.5bt), dos etapas sobre una mezcla revisada con filas de recall (3.500 millones), una etapa con filas de 256k tokens leídas mediante el árbol (300 millones) y una etapa de resúmenes (2 × 200 millones sobre documentos largos). Las fuentes de datos incluyen Nemotron-CC-v2, Nemotron-CC-Math-v1, Nemotron-Pretraining-Specialized-v1, dclm-edu, subconjuntos filtrados de Common Pile (Stack v2 educativo, Project Gutenberg, arXiv, DOAB, US GPO, UK Hansard), dolma3_longmino_pool y smol-smoltalk. No se menciona RLHF ni DPO; es un modelo base sin ajuste por instrucciones.

## Capacidades

- Generación de texto en inglés como modelo base (sin ajuste por instrucciones).
- Recuperación y localización de hechos en textos largos mediante el árbol de resúmenes (RULER, 13 tareas, hasta 32k tokens).
- Modelado de lenguaje de documentos extensos con lectura jerárquica (evaluado en documentos de 64k tokens).
- Reconocimiento gramatical en inglés (BLiMP, 67 conjuntos, 0-shot).
- Compresión de contexto en resúmenes jerárquicos sin parámetros adicionales.
- Entrenado con filas de hasta 256k tokens, lo que le permite procesar contextos muy largos durante la inferencia.
- Sin soporte documentado de tool calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Recuperación de hechos en documentos extensos: el modelo localiza información enterrada en textos de hasta 32k tokens con una puntuación RULER de 0,578 a 4k y 0,433 a 32k, útil para preguntas concretas sobre contratos, informes o normativas largas.
- Modelado y perplejidad sobre corpus largos: con 0,789 bits por byte en documentos de 64k tokens, es adecuado para evaluar o puntuar calidad de textos extensos en pipelines de investigación.
- Base para ajuste fino (fine-tuning) en tareas de dominio: al ser un modelo base de 141,5M con licencia Apache 2.0, sirve como punto de partida para ajustar tareas específicas en inglés (clasificación, resumen, extracción) en hardware modesto.
- Prototipado de mecanismos de lectura jerárquica: investigadores que estudien atención eficiente o compresión de contexto pueden reproducir el diseño concept-tree y compararlo con attention completa usando los otros modelos de Meridian21Lab como referencia.
- Evaluación de gramática y coherencia lingüística: su 80,37 % en BLiMP lo hace útil para validar modelos de análisis gramatical del inglés en entornos controlados.
- Servicio de generación interactiva de baja latencia: con 141,5M parámetros cabe en GPU de consumo (por ejemplo, RTX 4090 o incluso GPUs de 8-16 GB) y puede desplegarse con transformers o llama.cpp para experimentar con datos conversacionales (se entrenó con smol-smoltalk).
- Estudio comparativo de escalado: permite analizar la relación entre datos de entrenamiento (12,2B frente a 66,1B en concept-tree-140m-66.1bt) y rendimiento en tareas de contexto largo sin cambiar de arquitectura.

## Benchmarks y rendimiento

Datos declarados por el autor (model-index; no verificados):

| Benchmark | Metrica | Resultado |
|---|---|---|
| RULER (13 tareas, 8k tokens) | share of expected answers found (%) | 53,2 |
| BLiMP (67 sets, 0-shot) | accuracy (%) | 80,37 |
| WikiText-2 | byte perplexity (menor es mejor) | 1,954 |

Resultados adicionales citados en la model card:

| Benchmark | Resultado |
|---|---|
| RULER 4k / 8k / 16k / 32k | 0,578 / 0,532 / 0,443 / 0,433 |
| Documentos de 64k (bits por byte, menor es mejor) | 0,789 |
| Test estándar agregado | 46,2 % |

Comparaciones declaradas por el autor:

| Modelo | RULER 8k | Bits/byte en 64k | Notas |
|---|---|---|---|
| concept-tree-140m-12.2bt | 0,532 | 0,789 | 141,5M, 12,2B tokens |
| Granite 4.0 350M | 0,538 | no disponible | 2,5× tamaño, ≈15T tokens |
| SmolLM2-135M | 0,299 | 0,832 | ≈2T tokens |
| Gemma 3 270M | 0,326 | 0,805 | 2× tamaño, 6T tokens |
| LFM2.5-350M-Base | 0,419 | no disponible | — |
| topic-index-140m-11.5bt (Meridian21) | 0,540 | no disponible | 11,5B tokens |
| Otros Meridian21 150M | 0,20–0,39 (32k) | 0,795–0,812 | — |

## Requisitos de hardware

- VRAM para inferencia: pesos de 141,5M en fp32 (~0,57 GB), fp16/bf16 (~0,28 GB) o cuantización 8 bits (~0,14 GB); el árbol de resúmenes añade memoria proporcional al contexto en lugar de la matriz de attention completa.
- GPU recomendadas: cualquier GPU con ≥4 GB de VRAM es suficiente; H100/A100 permiten procesar filas de 256k tokens con mayor comodidad. En GPUs de consumo como RTX 4090, RTX 3090 o incluso RTX 3060/4060 cabe sin problemas.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna con 4-8 GB de VRAM.
- Despliegue: transformers (librería declarada, requiere `trust_remote_code=True` por el `custom_code`); llama.cpp/Ollama/TGI/vLLM son teóricamente posibles con conversión, aunque no se documenta soporte explícito para `perceiver_ar`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | RULER 8k | Bits/byte 64k | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| concept-tree-140m-12.2bt | 141,5M | hasta 256k entrenado | 0,532 | 0,789 | Apache 2.0 | HF, transformers |
| SmolLM2-135M | 135M | 8k (declarado por el autor en comparativa) | 0,299 | 0,832 | Apache 2.0 | HF, transformers |
| Gemma 3 270M | 270M | no disponible | 0,326 | 0,805 | Gemma License | HF, transformers |
| LFM2.5-350M-Base | 350M | no disponible | 0,419 | no disponible | no disponible | HF |
| Granite 4.0 350M | 350M | no disponible | 0,538 | no disponible | no disponible | HF |

## Limitaciones y advertencias

- Es un modelo base sin ajuste por instrucciones: no responde a prompts complejos ni mantiene conversaciones; requiere fine-tuning o prompting estructurado.
- Entrenado solo en inglés (en); no soporta castellano ni otros idiomas de forma fiable.
- Una única semilla de entrenamiento: los resultados pueden variar y no hay garantía de robustez frente a otras inicializaciones.
- Riesgo de alucinación presente como en cualquier modelo base de 141,5M; su pequeño tamaño limita el conocimiento factual y el razonamiento complejo.
- Las métricas de contextos muy largos (64k, 256k) se declaran en la model card pero no figuran en el model-index verificable; el autor indica que las comparaciones se hicieron contra modelos propios y de terceros sin verificación externa.
- Requiere código personalizado (`trust_remote_code=True` en transformers), lo que implica ejecutar código del repositorio: conviene revisarlo antes de usar en producción.
- El árbol de resúmenes añade complejidad de implementación y posible dependencia de la longitud y estructura del documento; su comportamiento fuera de los rangos evaluados (más allá de 32k en RULER) no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero al ser un modelo de investigación sin garantías, conviene validar su calidad antes de integrarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt
- Página del proyecto: https://ai.ksopyla.com/projects/concept-reasoning/
- Código (MrCogito): https://github.com/ksopyla/MrCogito/tree/26f4167b
- Evaluación (EVALUATION.md): https://huggingface.co/Meridian21Lab/concept-tree-140m-12.2bt/blob/main/EVALUATION.md
- W&B etapa 1: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261115_052641_e37a_m120t_trunk
- W&B etapa 2: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261124_114036_e37a_m120t_decay
- W&B etapa 3: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261124_190049_e37a_m120t_long
- W&B etapa 4: https://wandb.ai/ksopyla/MrCogito/runs/perceiver_ar_perceiver_H896L3g1s9N128_20261128_025016_tree_xl_scan_rr_open_m120t_long
- Modelos relacionados: https://huggingface.co/Meridian21Lab/concept-memory-140m-11.5bt, https://huggingface.co/Meridian21Lab/topic-index-140m-11.5bt, https://huggingface.co/Meridian21Lab/catalogue-150m-11.5bt, https://huggingface.co/Meridian21Lab/full-attention-140m-11.5bt
- Versión entrenada con más tokens (66.1B): https://huggingface.co/Meridian21Lab/concept-tree-140m-66.1bt

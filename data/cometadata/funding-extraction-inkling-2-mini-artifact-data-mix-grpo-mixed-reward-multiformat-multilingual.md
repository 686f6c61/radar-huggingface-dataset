# cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual

## Resumen

El modelo `funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual` es un ajuste fino (fine-tune) del modelo base Inkling 2 Mini de Thinking Machines, especializado en la extracción estructurada de metadatos de financiación a partir de declaraciones de agradecimiento en artículos académicos. Lo desarrolla el usuario cometadata y su propósito es convertir texto libre, como "RLK, TD y JG were partially supported by NSF 0856285", en un array JSON estructurado con financiadores, identificadores de subvención, esquemas de financiación y títulos de las ayudas.

Se trata de un modelo denso de aproximadamente 26.400 millones de parámetros distribuido en safetensors (32,7 GB en el repositorio), con licencia Apache 2.0 y soporte declarado para 19 idiomas. El ajuste se realizó mediante GRPO (Group Relative Policy Optimization) con una recompensa mixta sobre un conjunto de datos multiformato y multilingüe, y se exportó fusionando las 217 actualizaciones LoRA del entrenamiento Tinker en el checkpoint público del modelo base.

Su relevancia práctica radica en que automatiza una tarea de enriquecimiento de metadatos científicos (identificar quién financió qué y con qué identificador) que normalmente se realiza de forma manual o con reglas frágiles, y lo hace preservando los identificadores como cadenas de texto para no perder ceros iniciales ni formatos específicos de cada agencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Inkling 2 Mini); pesos de atención y salida en BF16, pesos de expertos enrutados en MXFP8 |
| Parametros totales | 26.388.641.280 (~26,4 mil millones) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens (configuración de despliegue recomendada con `--max-model-len 8192`) |
| Tipos de cuantizacion | MXFP8 para pesos de expertos enrutados; BF16 para atención y salida; FP8 en el repositorio (tag `fp8`) |
| Idiomas soportados | 19: cs, de, en, es, fr, hu, id, it, ja, ko, nl, pl, pt, ru, sk, tr, uk, vi, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (checkpoint fusionado con tokenizador y chat template incluidos) |

## Arquitectura y entrenamiento

El modelo parte de Inkling 2 Mini, un transformer denso de unos 26,4 mil millones de parámetros. El proceso de ajuste se realizó en la infraestructura Tinker de Thinking Machines mediante GRPO con una recompensa mixta, y el resultado se exportó fusionando las 217 actualizaciones LoRA en el checkpoint base público. En la fusión, los pesos de atención y de salida se mantienen en BF16, mientras que los pesos de los expertos enrutados se almacenan en MXFP8, de modo que las actualizaciones no tengan que redondearse de nuevo a cuatro bits. El checkpoint publicado incluye tokenizador, chat template y pesos fusionados, y está preparado para servirse con vLLM.

El conjunto de entrenamiento combinó declaraciones de financiación degradadas, pasajes con texto de contexto circundante, ejemplos sintéticos en tres formatos y ejemplos de asignación de subvenciones a financiadores. Tras eliminar 6.870 pares duplicados de entrada y objetivo, quedaron 21.152 ejemplos de entrenamiento y validación. La partición se realizó agrupando por identificadores de fuente, DOI, identificadores de trabajo de OpenAlex y texto normalizado de pasajes, de forma que ningún grupo de entrenamiento solapara con un grupo de test en la revisión fijada. El modelo vio ejemplos en 19 idiomas durante el entrenamiento.

Una innovación destacable es el tratamiento de los identificadores: se conservan siempre como cadenas de texto para preservar ceros iniciales y formatos exactos, y el esquema admite un nombre de financiador nulo cuando la fuente menciona una subvención sin atribuirla a una organización. Además, el modelo incorpora un modo de razonamiento configurable (etiquetas think) que en producción se recomienda desactivar (`reasoning_effort: none`) para obtener extracciones directas y deterministas.

## Capacidades

- Extracción de entidades de financiación: identifica financiadores, identificadores de subvención, esquemas de financiación y títulos de ayudas a partir de declaraciones de agradecimiento.
- Salida estructurada en JSON con un esquema fijo: array de objetos de financiador, cada uno con `funder_name` (cadena o nulo) y `awards` (arrays de `award_ids`, `funding_scheme` y `award_title`).
- Procesamiento de declaraciones aisladas o de pasajes con texto de contexto circundante.
- Soporte multilingüe en 19 idiomas, incluyendo checo, alemán, inglés, español, francés, húngaro, indonesio, italiano, japonés, coreano, neerlandés, polaco, portugués, ruso, eslovaco, turco, ucraniano, vietnamita y chino.
- Modo de razonamiento configurable mediante etiquetas think, con esfuerzo ajustable (se recomienda esfuerzo cero en producción).
- Compatibilidad con servidores OpenAI-compatible a través de vLLM, incluyendo `--reasoning-parser inkling`.
- Preservación exacta de identificadores alfanuméricos como cadenas, incluyendo ceros iniciales.
- Capacidad de generar múltiples subvenciones por financiador y múltiples identificadores, esquemas o títulos por subvención.

## Casos de uso

- Enriquecimiento de repositorios académicos: procesar en lote las secciones de agradecimiento de artículos de arXiv, PubMed o repositorios institucionales para poblar bases de datos de financiación con financiador, identificador y esquema, usando el contexto de 8.192 tokens para incluir el pasaje completo.
- Auditoría de cumplimiento de agencias: verificar que las declaraciones de financiación de publicaciones financiadas por una agencia concreta citan correctamente el identificador de subvención exigido, comparando la salida JSON con los registros internos de la agencia.
- Construcción de grafos de financiación: extraer relaciones financiador-subvención-publicación de forma masiva para alimentar grafos de conocimiento científicos, aprovechando que el esquema separa financiador, subvención y título.
- Normalización de metadatos en pipelines editoriales: integrar el modelo en el flujo de aceptación de manuscritos de una revista para convertir declaraciones de financiación en campos estructurados antes de la publicación.
- Análisis bibliométrico multilingüe: procesar declaraciones de financiación en 19 idiomas para estudios comparativos de financiación entre países y regiones, algo que las reglas basadas en expresiones regulares no cubren.
- Deduplicación y reconciliación de registros: usar los identificadores extraídos como cadenas exactas para cruzar registros de financiación entre Crossref, OpenAlex y repositorios institucionales sin perder ceros iniciales ni formatos propios de cada agencia.
- Servicio de extracción bajo demanda: desplegar el modelo con vLLM como endpoint OpenAI-compatible y ofrecer una API interna que reciba una declaración de financiación y devuelva el JSON estructurado, con decodificación greedy para resultados deterministas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas como MMLU, HumanEval o GSM8K, ni una evaluación numérica específica de la tarea de extracción de financiación (precisión, recall o F1 sobre el conjunto de test). Tampoco se documentan cifras de latencia o throughput medidas.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 32,7 GB en safetensors; con pesos en BF16 y MXFP8, se requiere una GPU con al menos 40-48 GB de memoria para cargar el modelo completo con contexto de 8.192 tokens. El despliegue probado se realizó en una NVIDIA RTX PRO 6000.
- GPU recomendadas: NVIDIA RTX PRO 6000 (configuración probada por el autor), A100 de 80 GB, H100 de 80 GB. Las GPU de consumo con 24 GB (RTX 4090, RTX 3090) no son suficientes para cargar el checkpoint completo en la configuración documentada.
- Cabe en GPU de consumo: no en la configuración publicada; requeriría cuantizaciones adicionales no documentadas por el autor.
- Opciones de despliegue: vLLM (versión probada `0.34.1rc1.dev353+g94e09ea83`, imagen Docker `vllm/vllm-openai` con digest fijado), servidor OpenAI-compatible, y uso del adaptador PEFT original sobre el modelo base Inkling 2 Mini. También se documenta el uso de `tml-renderers==0.4.2` para replicar la tokenización exacta de Tinker.
- Parámetros de despliegue recomendados: `--max-model-len 8192`, `--max-num-seqs 24`, `--enforce-eager`, `--language-model-only`, `--reasoning-parser inkling`, decodificación greedy (`temperature=0`) y `reasoning_effort: none`.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de comparativas publicadas en la información proporcionada que permitan contrastar este modelo con alternativas de la misma categoría. Como referencia estructural, se puede comparar con su modelo base y con el adaptador PEFT del mismo autor:

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (checkpoint fusionado) | ~26,4 mil millones | 8.192 tokens | Extracción de financiación | Apache 2.0 | Hugging Face, vLLM |
| thinkingmachines/Inkling-2-Mini (base) | ~26,4 mil millones | No disponible | Generación de texto general | No disponible en la información | Hugging Face |
| Adaptador PEFT del mismo autor | No aplica (LoRA sobre el base) | No disponible | Extracción de financiación | Apache 2.0 | Hugging Face |

No se identifican en la información proporcionada otros modelos especializados en extracción de entidades de financiación con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está especializado en una única tarea (extracción de financiación); no debe esperarse un rendimiento generalista en otras tareas de generación de texto.
- Riesgo de alucinación en identificadores de subvención: aunque el esquema preserva los identificadores como cadenas, el modelo podría generar identificadores inexistentes o alterar dígitos en declaraciones ambiguas; se recomienda validación posterior contra registros oficiales.
- El esquema permite `funder_name` nulo, lo que puede producir entradas sin financiador atribuido que requieran revisión manual.
- La ventana de contexto de 8.192 tokens limita el tamaño del pasaje de entrada; declaraciones muy largas o documentos completos deben segmentarse.
- El rendimiento en idiomas distintos de los 19 declarados no está garantizado, y no se documentan métricas por idioma.
- La decodificación debe ser greedy y con esfuerzo de razonamiento cero para reproducir el comportamiento esperado; otros ajustes de muestreo pueden degradar la calidad de la extracción.
- El despliegue probado depende de una versión concreta de vLLM y de una imagen Docker fijada por digest; otras versiones pueden no reproducir el comportamiento documentado.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Inkling 2 Mini debe verificarse por separado, ya que su licencia no se detalla en la información proporcionada.
- El modelo se publicó en noviembre de 2026 y cuenta con 582 descargas y 0 likes en el momento de la consulta, por lo que la validación comunitaria es aún muy limitada.
- No se han publicado evaluaciones cuantitativas de precisión o recall en la tarea, lo que dificulta estimar su fiabilidad en producción sin una validación propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual
- Adaptador PEFT del mismo autor: https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-grpo-mixed-reward-multiformat-multilingual-peft
- Dataset de entrenamiento: https://huggingface.co/datasets/cometadata/funding-entity-extraction-dataset-mix-multi-format-multilingual
- Modelo base Inkling 2 Mini (checkpoint fijado): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/c9d028302cd0f035fdf8e7e91f089a4ce94d2195
- Adaptador Tinker original (revisión fijada): https://huggingface.co/cometadata/funding-extraction-inkling-2-mini-artifact-data-mix-grpo-mixed-reward-multiformat-multilingual/tree/bdb3754b3b34457f0e345768091effa9f4ce3d32

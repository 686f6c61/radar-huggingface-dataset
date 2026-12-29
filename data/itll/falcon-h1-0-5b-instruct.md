# ITLL/Falcon-H1-0.5B-Instruct

## Resumen

Falcon-H1-0.5B-Instruct es la variante instruida del modelo de 0,5B de la familia Falcon-H1, desarrollada por el Technology Innovation Institute (TII) de Abu Dabi y distribuida en el Hub bajo el espacio ITLL corporativo como fine-tuning de `tiiuae/Falcon-H1-0.5B-Base`. Es un modelo causal decoder-only de arquitectura híbrida que combina capas Transformer y Mamba, con 521.411.104 parámetros completos según los metadatos del Hub, lo que le permite mantener un coste computacional bajo en generación de secuencias largas gracias a los componentes de tipo state space model (SSM).

El modelo ataca el problema concreto de disponer de un LLM pequeño y ajustado por instrucciones, desplegable en una sola GPU de consumo o incluso en CPU con cuantización, que mantenga un rendimiento competitivo en razonamiento, matemáticas y código frente a otros modelos del mismo orden de magnitud como Qwen3-0.6B, Qwen2.5-0.5B, Gemma3-1B y Llama3.2-1B. Su relevancia actual radica en que la familia Falcon-H1 publica un informe técnico (arXiv:2507.22448) con comparativas directas en más de 25 benchmarks y en la existencia de checkpoints GGUF oficiales para `llama.cpp`, lo que facilita la evaluación y el despliegue en entornos de investigación.

Se distribuye con licencia propia de TII (`falcon-llm-license`, términos y condiciones en falconllm.tii.ae) y en formato `safetensors` para `transformers`, con soporte declarado por el autor para `vLLM` (versión 0.9.0 o superior) y `llama.cpp`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Transformer + Mamba, causal decoder-only |
| Parámetros totales | 521.411.104 (metadatos del Hub) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantización | No disponibles en la model card; existen checkpoints GGUF oficiales para `llama.cpp` (perfiles concretos no confirmados) |
| Idiomas soportados | Inglés (según la model card) |
| Licencia | Falcon-LLM License (`falcon-llm-license`, licencia "other") |
| Formato de pesos | `safetensors` (repo de 1,0 GB); GGUF en la colección oficial de TII |

## Arquitectura y entrenamiento

Falcon-H1 emplea una arquitectura híbrida denominada "Hybrid-Head" en el informe técnico de la familia (arXiv:2507.22448), que intercala capas de atención Transformer con capas de tipo Mamba (state space models). Esta combinación reduce el coste de atención en contextos largos frente a un Transformer puro y mantiene las capacidades de atención selectiva sobre tokens relevantes. El checkpoint base es `tiiuae/Falcon-H1-0.5B-Base`, sobre el que se aplica el ajuste de instrucciones que da lugar a esta variante.

Los detalles concretos del protocolo de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no figuran en la model card; el autor remite al blog de lanzamiento de Falcon-H1 (falcon-lm.github.io/blog/falcon-h1/) y al informe técnico de arXiv:2507.22448 para la descripción completa. La model card tampoco detalla innovaciones de decodificación especulativa ni mecanismos de atención lineal específicos para esta variante de 0,5B.

## Capacidades

- Generación de texto de forma conversacional, con etiqueta `conversational` en el Hub.
- Razonamiento de varios pasos: el informe de la familia incluye benchmarks como BBH (42,91) y MMLU-Pro (31,03), orientados a razonamiento complejo.
- Matemáticas: resolución de problemas de competición (GSM8k 68,39; MATH-500 58,4; AMC-23 33,13; AIME-25 4,38).
- Generación y comprensión de código: HumanEval 51,83 y HumanEval+ 45,12, además de CRUXEval 25,75 y LiveCodeBench 7,05.
- Seguimiento de instrucciones: IFEval 72,07 y MTBench 7,06, los mejores de su categoría según la tabla del autor.
- Conocimiento científico y general: GPQA 29,95, MMLU-stem 54,55, ARC-C 37,8.
- Soporte multilingüe limitado al inglés según la model card; no se declaran otros idiomas.
- No se declaran capacidades de visión, audio, tool calling, function calling ni modo de razonamiento explícito (etiquetas think) en la documentación disponible.

## Casos de uso

- Evaluación de modelos pequeños en investigación: el checkpoint sirve como línea base de 0,5B con arquitectura híbrida Transformer/Mamba para comparar frente a Transformers puros en tareas de razonamiento y eficiencia en contextos largos.
- Generación de código asistida en entornos con recursos limitados: con HumanEval de 51,83 puede emplearse para autocompletado y sugerencias en IDE sobre GPU de consumo o CPU con GGUF.
- Resolución de problemas matemáticos educativos: GSM8k de 68,39 lo sitúa por delante de Qwen3-0.6B, Qwen2.5-0.5B, Gemma3-1B y Llama3.2-1B en esta tarea, útil para tutores automáticos de aritmética y álgebra elemental.
- Clasificación y extracción de información en inglés: como modelo instruct de bajo coste, puede ejecutarse en lotes sobre CPU con `llama.cpp` para etiquetado de texto, resúmenes cortos y extracción de entidades en pipelines de ingesta.
- Agente conversacional embebido en dispositivos: su tamaño de 521M parámetros permite ejecutarlo en portátiles, mini-PC o entornos edge sin GPU dedicada, atendiendo consultas de soporte de baja complejidad en inglés.
- Filtrado previo en arquitecturas de enrutamiento (routing) de LLM: puede actuar como clasificador de intención o de dificultad antes de derivar consultas a modelos mayores, reduciendo el coste por token.
- Pruebas de despliegue de la familia Falcon-H1: sirve como modelo de referencia para validar servidores `vLLM` (>=0.9.0) o `llama.cpp` antes de escalar a las variantes 1B, 3B o 7B de la misma familia.

## Benchmarks y rendimiento

Resultados publicados por el autor de la familia Falcon-H1 en la model card (valores en porcentaje; en negrita el mejor de cada fila):

| Tarea | Falcon-H1-0.5B | Qwen3-0.6B | Qwen2.5-0.5B | Gemma3-1B | Llama3.2-1B | Falcon3-1B |
|---|---|---|---|---|---|---|
| BBH | **42,91** | 32,95 | 33,26 | 35,86 | 33,21 | 34,47 |
| ARC-C | 37,8 | 31,06 | 33,28 | 34,13 | 34,64 | **43,09** |
| TruthfulQA | 44,12 | **51,65** | 46,19 | 42,17 | 42,08 | 42,31 |
| HellaSwag | 51,93 | 42,17 | 52,38 | 42,24 | 55,3 | **58,53** |
| MMLU | **53,4** | 42,98 | 46,07 | 40,87 | 45,93 | 46,1 |
| GSM8k | **68,39** | 42,61 | 38,51 | 42,38 | 44,28 | 44,05 |
| MATH-500 | **58,4** | 46,0 | 27,8 | 45,4 | 13,2 | 19,8 |
| AMC-23 | **33,13** | 27,97 | 12,5 | 19,22 | 7,19 | 6,87 |
| AIME-24 | **3,75** | 2,71 | 0,62 | 0,42 | 1,46 | 0,41 |
| AIME-25 | **4,38** | 1,67 | 0,21 | 1,25 | 0,0 | 0,21 |
| GPQA | **29,95** | 26,09 | 26,85 | 28,19 | 26,59 | 26,76 |
| GPQA-Diamond | 27,95 | 25,08 | 24,24 | 21,55 | 25,08 | **31,31** |
| MMLU-Pro | **31,03** | 16,95 | 18,73 | 14,46 | 16,2 | 18,49 |
| MMLU-stem | **54,55** | 39,3 | 39,83 | 35,39 | 39,16 | 39,64 |
| HumanEval | **51,83** | 41,46 | 36,59 | 40,85 | 34,15 | 22,56 |
| HumanEval+ | **45,12** | 37,19 | 32,32 | 37,2 | 29,88 | 20,73 |
| MBPP | 42,59 | 56,08 | 46,83 | **57,67** | 33,6 | 20,63 |
| MBPP+ | 33,07 | 47,08 | 39,68 | **50,0** | 29,37 | 17,2 |
| LiveCodeBench | 7,05 | **9,78** | 2,94 | 5,09 | 2,35 | 0,78 |
| CRUXEval | **25,75** | 23,63 | 14,88 | 12,7 | 0,06 | 15,58 |
| IFEval | **72,07** | 62,16 | 32,11 | 61,48 | 55,34 | 54,26 |
| Alpaca-Eval | 10,79 | 9,59 | 3,26 | **17,87** | 9,38 | 6,98 |
| MTBench | **7,06** | 5,75 | 4,71 | 7,03 | 6,37 | 6,03 |
| LiveBench | 20,8 | **27,78** | 14,27 | 18,79 | 14,97 | 14,1 |

Nota: la tabla corresponde a la familia Falcon-H1 y el autor la presenta como comparativa de la serie; no se indica en la información disponible si los valores de la columna Falcon-H1-0.5B se midieron sobre el checkpoint base o sobre esta variante instruct. La model card no incluye comparativas específicas de esta revisión `ITLL/Falcon-H1-0.5B-Instruct`.

## Requisitos de hardware

- VRAM estimada en `bfloat16`: aproximadamente 1,05 GB solo para pesos (521,4 M de parámetros × 2 bytes), más la memoria de activaciones y KV/SSM cache; en la práctica se recomienda reservar entre 2 y 3 GB en GPU para secuencias moderadas.
- VRAM estimada con cuantización de 8 bits: en torno a 0,55-0,6 GB de pesos.
- VRAM estimada con cuantización de 4 bits (GGUF Q4): en torno a 0,3-0,35 GB de pesos, lo que permite ejecución en GPU de consumo de 4 GB o incluso en CPU con RAM abundante.
- GPU recomendadas para producción con `vLLM`: A100, H100, L40S o A10G para servir múltiples peticiones concurrentes; con un único modelo de 0,5B no es necesario tensor parallelism y la tarjeta queda infrautilizada.
- GPU de consumo compatibles: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090 24 GB y cualquier tarjeta con 4 GB o más en cuantización de 4 bits; en tarjetas de 2-3 GB solo cabe en cuantización reducida con secuencias cortas.
- Opciones de despliegue declaradas por el autor: `transformers` (instalación desde main según la model card), `vLLM` >= 0.9.0 y `llama.cpp` mediante los GGUF oficiales de la colección de TII. No se mencionan TGI ni Ollama en la documentación disponible.
- Latencia y throughput: no disponibles en la información proporcionada. No se publican cifras de tokens por segundo ni de latencia para esta variante.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Destacado en benchmarks (según tabla del autor) |
|---|---|---|---|---|
| Falcon-H1-0.5B-Instruct (objeto de esta ficha) | 521,4 M (híbrido Transformer + Mamba) | No disponible | Falcon-LLM License | Lidera en BBH, MMLU, GSM8k, MATH-500, AMC-23, AIME-24/25, GPQA, MMLU-Pro, MMLU-stem, HumanEval, HumanEval+, CRUXEval, IFEval y MTBench |
| Qwen3-0.6B | 0,6 B | No disponible en la información proporcionada | Apache 2.0 (habitual en Qwen; no confirmado aquí) | Lidera LiveBench (27,78) y LiveCodeBench (9,78); segundo en IFEval y HumanEval |
| Qwen2.5-0.5B | 0,5 B | No disponible en la información proporcionada | Apache 2.0 (habitual en Qwen; no confirmado aquí) | Segundo en HellaSwag (52,38) y MMLU (46,07) |
| Gemma3-1B | 1 B | No disponible en la información proporcionada | Gemma Terms of Use (no confirmado aquí) | Lidera Alpaca-Eval (17,87), MBPP (57,67) y MBPP+ (50,0) |
| Llama3.2-1B | 1 B | No disponible en la información proporcionada | Llama Community License (no confirmado aquí) | Segundo en HellaSwag (55,3) |
| Falcon3-1B | 1 B | No disponible en la información proporcionada | Falcon-LLM License | Lidera ARC-C (43,09), HellaSwag (58,53) y GPQA-Diamond (31,31) |

Las licencias de los modelos comparados no aparecen en la información proporcionada; se indican únicamente como referencia habitual de cada familia y deben verificarse antes de su uso comercial. El contexto de los modelos comparados tampoco está en la información disponible.

## Limitaciones y advertencias

- Idiomas: el modelo está declarado únicamente en inglés; el rendimiento en castellano u otros idiomas no está respaldado por evaluación publicada.
- Contexto: la longitud de contexto no se especifica en la model card, por lo que no debe asumirse una ventana larga sin verificar la configuración de `max_position_embeddings` en el repositorio.
- Licencia: `falcon-llm-license` es una licencia propia de TII con términos y condiciones específicos en falconllm.tii.ae; es obligatorio revisarla antes de cualquier uso comercial o redistribución. No es una licencia de código abierto estándar (no es Apache 2.0 ni MIT).
- Alucinación: modelos de 0,5B tienen alta propensión a generar contenido plausible pero incorrecto; TruthfulQA de 44,12 frente a 51,65 de Qwen3-0.6B indica margen de mejora en veracidad.
- Benchmark débil en algunos ejes: MBPP de 42,59 (por debajo de Qwen2.5-0.5B, Qwen3-0.6B y Gemma3-1B) y LiveBench de 20,8 (por debajo de Qwen3-0.6B), lo que sugiere menor fiabilidad en código Python a partir de descripciones y en tareas generales complejas.
- Reputación del Hub: el repositorio `ITLL/Falcon-H1-0.5B-Instruct` registra 0 descargas y 0 likes en el momento de la consulta y no fue actualizado desde su creación; no es un checkpoint publicado oficialmente por TII, sino un fine-tuning sobre el base de TII. Conviene contrastar su calidad frente al checkpoint oficial `tiiuae/Falcon-H1-0.5B-Instruct` antes de usarlo en producción.
- No se documentan capacidades de tool calling, function calling ni agentes multi-paso; la ausencia de soporte declarado no implica que no pueda formatearse, pero no existe evaluación publicada al respecto.
- El modelo no declara soporte de visión ni de audio, y no se menciona un modo de razonamiento explícito con etiquetas think.
- Sin datos de latencia, throughput ni contexto máximo, la planificación de un despliegue en producción requiere medir directamente sobre el hardware objetivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ITLL/Falcon-H1-0.5B-Instruct
- Modelo base: https://huggingface.co/tiiuae/Falcon-H1-0.5B-Base
- Colección oficial Falcon-H1 (incluye GGUF): https://huggingface.co/collections/tiiuae/falcon-h1-6819f2795bc406da60fab8df
- Informe técnico (arXiv): https://arxiv.org/abs/2507.22448
- Blog de lanzamiento de Falcon-H1: https://falcon-lm.github.io/blog/falcon-h1/
- Licencia Falcon-LLM: https://falconllm.tii.ae/falcon-terms-and-conditions.html
- TII (Technology Innovation Institute): https://www.tii.ae
- Servidor Discord del equipo Falcon: https://discord.gg/trwMYP9PYm
- Imagen de cabecera de la model card: https://huggingface.co/datasets/tiiuae/documentation-images/resolve/main/falcon_mamba/falcon-h1-logo.png

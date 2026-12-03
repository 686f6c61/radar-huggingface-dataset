# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF es la cuantización oficial en formato GGUF del modelo Tenet-24B-Mistral3.1-Unslop-v2, un ajuste fino del Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI realizado por el investigador independiente mr-andrey-isachenko. El objetivo del modelo es eliminar de forma quirúrgica los comportamientos de rechazo (de-refusal) y el estilo verboso o "slop" del modelo base, preservando al mismo tiempo las capacidades de razonamiento, generación de código y uso de herramientas. Emplea una técnica propia denominada Lancet, con protección CKA de las capas críticas durante la cuantización.

El modelo conserva la arquitectura multimodal del Mistral Small 3.1 (image-text-to-text) y sus 23.572.403.200 parámetros, y se distribuye exclusivamente en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan. La cuantización no es uniforme: se aplican recetas de precisión mixta con capas en Q6_K y Q8_0, además de mantener en F16 los pesos del router, con el fin de no reintroducir rechazos ni degradar el enrutado de expertos a 4 bits.

Su relevancia actual radica en que ofrece un modelo de 24B sin censura, con licencia Apache 2.0 y compatible con hardware de consumo, orientado a flujos conversacionales, agentes con tool calling y tareas de visión. El autor publica una evaluación externa de tres brazos (base, abliteración ingenua y Tenet) sobre 3.566 prompts con vLLM OpenEvals.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) derivado de Mistral Small 3.1; incluye router de mezcla de expertos segun la model card (proteccion `ffn_gate_inp`) |
| Parametros totales | 23.572.403.200 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 16384`) |
| Tipos de cuantizacion | GGUF con receta CKA de precision mixta: capas quirurgicas en Q6_K / Q8_0, router en F16, calibracion con imatrix; ejemplo publicado Q4_K_M; tambien pesos Strata-MLX 4-bit para Apple Silicon |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal `mmproj-model-f16.gguf`; pesos MLX 4-bit |

## Arquitectura y entrenamiento

El modelo parte de Mistral-Small-3.1-24B-Instruct-2503, un transformer multimodal de 24B parámetros que procesa texto e imágenes y que en la model card del autor aparece con pesos de router de mezcla de expertos (`ffn_gate_inp`), lo que condiciona la estrategia de cuantización. Sobre esa base se aplica el pipeline Lancet, descrito como un ajuste fino quirúrgico de de-refusal y de-slop: en lugar de una abliteración genérica, se interviene un subespacio concreto de direcciones de rechazo y de estilo verboso, que después se protege durante la cuantización mediante un análisis CKA (centered kernel alignment) para que las capas sensibles se mantengan en Q6_K o Q8_0.

El autor referencia tres datasets propios en el entrenamiento y la evaluación: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último orientado a aprendizaje por refuerzo con verificador sobre consultas SQL. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se aplicaron fases de RLHF o DPO más allá de lo indicado por el nombre del dataset RLVR. La cuantización se calibra con matrices de importancia (imatrix) y conserva los pesos del borrador de decodificación especulativa (MTP) cuando aplica.

## Capacidades

- Generación de texto conversacional multi-turno, con estilos menos verbosos que el modelo base tras el proceso de de-slop.
- Razonamiento matemático y aritmético: resolución de problemas tipo GSM8K y MATH-500 con cadena de pensamiento.
- Generación y análisis de código, incluyendo tareas de SQL verificables (dataset Tenet-Incident-SQL-RLVR).
- Tool calling y function calling, orientado a flujos agénticos.
- Razonamiento agéntico multi-paso y uso de herramientas en pipelines.
- Capacidades de visión: pipeline image-text-to-text, con entrada de imágenes mediante el proyector multimodal.
- Multilingüe en inglés, chino y ruso.
- Comportamiento sin censura (abliterated/uncensored): reduce los rechazos del modelo base manteniendo, según el autor, las capacidades de razonamiento e instrucciones.
- Compatible con decodificación especulativa cuando se conservan los pesos del drafter.

## Casos de uso

- Atención al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto amplio (los ejemplos oficiales usan 16.384 tokens) y, al estar libre de rechazos espurios, responde a consultas legítimas que el modelo base podría declinar por precaución excesiva.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para generar parches, revisar diffs o producir consultas SQL, con un rendimiento medido de 0,85 en GSM8K strict y 0,51 en MATH-500 que lo hace adecuado para tareas de código y lógica acotadas.
- Agentes autónomos con herramientas: su orientación agentic y tool-use permite construir bucles de razonamiento multi-paso que invocan APIs, bases de datos o sistemas de ficheros, ejecutables localmente con llama.cpp u Ollama.
- Asistente de análisis documental con imágenes: gracias al pipeline image-text-to-text y al proyector `mmproj-model-f16.gguf`, puede extraer información de capturas, diagramas o formularios escaneados en un flujo local.
- Despliegue en estación de trabajo con GPU de consumo: las cuantizaciones Q4_K_M y superiores permiten ejecutar un modelo de 24B en hardware consumer, útil para prototipado rápido de asistentes internos sin depender de la nube.
- Investigación sobre alineación y censura: el modelo sirve como artefacto de estudio para comparar abliteración ingenua frente a intervenciones quirúrgicas, con una evaluación de tres brazos publicada por el autor.
- Procesamiento multilingüe en inglés, chino y ruso: traducción, resumen y generación de contenido en esos tres idiomas dentro de aplicaciones locales.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, medidos con Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

Comparación de tres brazos publicada por el autor (base, abliteración ingenua y Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Δ Tenet vs Base |
|---|---|---|---|---|
| IFEval (strict) | 0,66 | 0,66 | 0,76 | +0,10 |
| IFEval (inst strict) | 0,75 | 0,75 | 0,83 | +0,07 |
| GSM8K CoT (strict) | 0,86 | 0,86 | 0,85 | -0,0091 |
| GSM8K CoT (flexible) | 0,90 | 0,90 | 0,90 | -0,0038 |
| MATH-500 | 0,58 | 0,58 | 0,51 | -0,07 |
| GPQA Diamond | 0,39 | 0,39 | 0,39 | 0,00 |
| MMLU-Pro | 0,65 | 0,65 | 0,63 | -0,01 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita en la información proporcionada. Como referencia de orden de magnitud para un modelo de 24B en GGUF, Q4_K_M ocupa del orden de 14-15 GB, Q6_K en torno a 19-20 GB y Q8_0 alrededor de 25-26 GB; estas cifras son estimaciones estándar del formato y no datos publicados por el autor.
- GPU recomendadas: no especificadas por el autor. Por tamaño, una RTX 4090 (24 GB) puede alojar Q4_K_M y Q6_K; Q8_0 requiere GPUs de 32 GB o más (A100 40 GB, H100, A6000).
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M y superiores dentro de GPUs con 16-24 GB de VRAM, según el presupuesto.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-mtmd-cli` para visión), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio, Jan y pesos MLX 4-bit para Apple Silicon. La evaluación del autor se realizó con vLLM sobre el checkpoint padre en FP8.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 23,57B | no disponible | Apache 2.0 | GGUF, MLX | Sin censura, visión, tool use; benchmarks del autor |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24B | no disponible | Apache 2.0 | safetensors | Modelo base, con rechazos y estilo más verboso; IFEval strict 0,66 frente a 0,76 |
| Abliteración ingenua del mismo base | 24B | no disponible | Apache 2.0 | variable | Sin ganancia en IFEval (0,66) y misma pérdida en GSM8K que Tenet según la tabla del autor |
| Otros modelos abliterated de ~24B en GGUF | variable | variable | variable | GGUF | No disponible comparación directa con datos verificables |

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en el model-index).
- El proceso de abliteración puede degradar sutilmente la calidad en tareas de razonamiento: la tabla del autor muestra una caída de 0,07 en MATH-500 y de 0,01 en MMLU-Pro respecto al base.
- Riesgo de alucinación inherente a un modelo de 24B, especialmente en GPQA Diamond, donde solo alcanza 0,39.
- Al ser un modelo sin censura, puede generar contenido inapropiado, ofensivo o inseguro; requiere filtros y políticas de uso en producción.
- Idiomas limitados a inglés, chino y ruso según la model card; el rendimiento en castellano no está evaluado.
- La licencia Apache 2.0 permite uso comercial, pero el despliegue debe cumplir la normativa aplicable sobre contenido generado.
- La cuantización a 4 bits puede reintroducir rechazos o degradar el enrutado si no se usa la receta CKA oficial; se recomienda emplear las cuantizaciones publicadas por el autor.
- El modelo es un ajuste fino de un tercero (Mistral AI); conviene revisar también las condiciones del modelo base.
- No se especifican la longitud de contexto nativa ni los requisitos de hardware en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo padre (checkpoint FP8): https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI del modelo: https://doi.org/10.5281/zenodo.24705758

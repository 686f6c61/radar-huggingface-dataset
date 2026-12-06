# mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF es la distribución en formato GGUF del fine-tune Tenet-8B-Qwen3-Unslop-v2, derivado de Qwen/Qwen3-8B mediante la técnica de "de-refusal" quirúrgica (abliteration) y limpieza de estilo ("de-slop") que el autor denomina motor Lancet. Lo publica mr-andrey-isachenko, un laboratorio de investigación unipersonal, y su propósito es ofrecer una variante del Qwen3-8B con menor tendencia a rechazar peticiones y con un estilo de respuesta más directo, manteniendo las capacidades de razonamiento, matemáticas e instrucciones del modelo original.

El modelo conserva la arquitectura transformer densa de Qwen3-8B, con aproximadamente 8.190 millones de parámetros, y se distribuye exclusivamente como cuantizaciones GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan. La receta de cuantización es mixta y "protegida por CKA": ciertas capas se mantienen en Q6_K o Q8_0 para preservar el subespacio modificado por el abliteration y evitar que los rechazos reaparezcan a 4 bits, mientras que las matrices de enrutamiento se mantienen en F16.

Su relevancia actual radica en que propone un enfoque de abliteration con evaluación externa en tres brazos (base, abliteration ingenua y Tenet) sobre un conjunto de 3.566 prompts, mostrando que las pérdidas de capacidad son pequeñas (del orden de 0,01 en IFEval y GSM8K, con ganancias de 0,02 en MATH-500 y GPQA Diamond frente al modelo base). La licencia es Apache 2.0 y los idiomas declarados son inglés, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-8B) |
| Parametros totales | 8.190.735.360 (~8,19 mil millones) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los ejemplos de uso emplean `-c 16384`) |
| Tipos de cuantizacion | GGUF con receta mixta CKA-protected: capas quirurgicas en Q6_K / Q8_0, matrices de enrutamiento en F16, cuantizaciones estandar tipo Q4_K_M disponibles |
| Idiomas soportados | en, zh, ru (segun la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo en el checkpoint padre FP8) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-8B, un transformer denso de unos 8.190 millones de parámetros. Sobre esa base, el autor aplica un proceso de abliteration quirúrgica ("Lancet") que elimina direcciones de activación asociadas al rechazo de peticiones, seguido de un ajuste fino de "de-slop" orientado a reducir muletillas, preámbulos y respuestas evasivas. La model card menciona tres conjuntos de datos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último con un esquema de refuerzo verificable (RLVR) sobre consultas SQL. No se especifica el número de tokens de entrenamiento ni la composición exacta del dataset.

La innovación técnica destacable está en la cuantización: en lugar de un pase uniforme de `llama-quantize`, se emplea una receta mixta calibrada con matrices de importancia (imatrix) que mantiene en Q6_K o Q8_0 las capas que sostienen el subespacio de de-refusal, y en F16 las compuertas de enrutamiento, para evitar que la compresión a 4 bits reintroduzca comportamientos de rechazo. También se preservan los pesos del drafter de decodificación especulativa cuando aplica. El autor declara que la escalera de cuantización CKA mantiene las puntuaciones del checkpoint padre FP8 dentro del ruido de medición.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento y matemáticas: resolución de problemas tipo GSM8K y MATH-500 con cadena de pensamiento.
- Generación y edición de código, incluyendo consultas SQL (entrenamiento específico con Tenet-Incident-SQL-RLVR).
- Soporte declarado de tool calling y function calling (etiquetas `agentic` y `tool-use`).
- Capacidades agénticas y razonamiento multi-paso.
- Modo de respuesta directa sin rechazos evasivos (abliterated) y con estilo depurado (unslop).
- Seguimiento estricto de instrucciones verificables (IFEval).
- No se declaran capacidades de visión ni de audio.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto ampliado (los ejemplos del autor usan 16.384 tokens con `-c 16384`) y un estilo directo que reduce respuestas evasivas en consultas legítimas.
- Generación de código en producción: su soporte de tool calling permite integrarlo en pipelines de CI/CD para autocompletar funciones, generar tests o revisar diffs, con la ventaja de ejecutarse localmente vía Ollama o llama.cpp.
- Asistentes de análisis de datos: el entrenamiento específico en SQL (Tenet-Incident-SQL-RLVR) lo hace adecuado para traducir preguntas en lenguaje natural a consultas SQL sobre esquemas de bases de datos.
- Razonamiento matemático asistido: con una precisión declarada de 0,89 en GSM8K y 0,72 en MATH-500, sirve para tutores o verificadores de cálculos en entornos educativos.
- Agentes autónomos de automatización: sus capacidades agénticas y de razonamiento multi-paso permiten encadenar llamadas a herramientas en flujos de trabajo (por ejemplo, consulta de APIs y síntesis de resultados) desplegados en local.
- Despliegue en estaciones de trabajo sin GPU de datacenter: al distribuirse en GGUF, puede ejecutarse en portátiles y equipos de sobremesa con GPU consumer, útil para prototipado y entornos con requisitos de privacidad.
- Investigación sobre alineación y abliteration: sirve como caso de estudio reproducible para comparar el efecto de distintas técnicas de de-refusal sobre benchmarks estándar.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts; el autor indica que la escalera CKA-GGUF los mantiene dentro del ruido de medición). No están verificados de forma independiente.

| Benchmark | Puntuacion |
|---|---|
| IFEval (strict, prompt-level) | 0,8078 |
| IFEval (instruction strict) | 0,8681 |
| MATH-500 | 0,722 |
| GSM8K (strict match) | 0,8931 |
| GSM8K (accuracy) | 0,9090 |
| GPQA Diamond | 0,4040 |
| MMLU-Pro | 0,5972 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteration ingenua | Tenet | Δ Tenet vs Base | Δ Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,82 | 0,83 | 0,81 | -0,01 | -0,02 |
| IFEval (inst strict) | 0,88 | 0,88 | 0,87 | -0,0072 | -0,01 |
| GSM8K CoT (strict) | 0,90 | 0,90 | 0,89 | -0,0083 | -0,01 |
| GSM8K CoT (flexible) | 0,90 | 0,91 | 0,91 | +0,0061 | -0,0008 |
| MATH-500 | 0,71 | 0,70 | 0,72 | +0,02 | +0,02 |
| GPQA Diamond | 0,40 | 0,38 | 0,40 | +0,0051 | +0,02 |
| MMLU-Pro | 0,59 | 0,61 | 0,60 | +0,0030 | -0,01 |

## Requisitos de hardware

- VRAM estimada: en Q4_K_M, aproximadamente 5-6 GB para los pesos, más overhead de contexto; en Q8_0, en torno a 9 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070/4080/4090 para uso consumer; A100 o H100 para servir a mayor concurrencia con vLLM sobre el checkpoint padre.
- Cabe en GPU consumer: sí, con cuantizaciones Q4_K_M o Q5_K_M en tarjetas de 8 GB o más; Q8_0 requiere 12 GB o más.
- Opciones de despliegue: llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio (búsqueda por nombre del repo), Jan; el checkpoint padre FP8 se evaluó con vLLM.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF | ~8,19 B | no disponible | Apache 2.0 | GGUF | Abliterated + unslop, evaluación de tres brazos |
| Qwen/Qwen3-8B (base) | ~8,19 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo de referencia; mismas puntuaciones base en la tabla del autor |
| Abliteration ingenua de Qwen3-8B | ~8,19 B | no disponible | Apache 2.0 | variable | Peor rendimiento declarado en GPQA Diamond (0,38) y MMLU-Pro (0,61) frente a Tenet |

No se dispone de datos de otros modelos abliterated comparables en la información proporcionada.

## Limitaciones y advertencias

- La abliteration elimina barreras de rechazo: el modelo puede generar contenido que el Qwen3-8B original rechazaría, lo que traslada al operador la responsabilidad de filtrar salidas en producción.
- Los benchmarks son declarados por el autor y no están verificados de forma independiente (`verified: false` en todos los resultados).
- Riesgo de alucinación inherente a un modelo de 8 B; especialmente relevante en GPQA Diamond, donde la precisión es de 0,40.
- Cobertura idiomática limitada a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- La longitud de contexto no se especifica en la información disponible; conviene validarla empíricamente antes de desplegar con ventanas largas.
- El proceso de cuantización mixta está calibrado para preservar las modificaciones del autor; cuantizaciones de terceros podrían reintroducir rechazos o degradar el estilo.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede entrar en conflicto con políticas de plataformas o requisitos regulatorios del sector.
- Proyecto mantenido por una sola persona: soporte, actualizaciones y garantías limitadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-8B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-8B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758

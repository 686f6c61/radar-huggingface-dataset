# mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2

## Resumen

Tenet-32B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen/Qwen3-32B desarrollado por un laboratorio independiente unipersonal (mr-andrey-isachenko) que aplica la pipeline denominada Tenet v2 sobre el modelo base. El objetivo declarado es preservar la capacidad de razonamiento del Qwen3-32B original (incluido su modo de pensamiento con etiquetas think) mientras se elimina el comportamiento de rechazo excesivo ("unslop") y se mejora la integridad de las respuestas estructuradas, el uso de herramientas y el razonamiento agéntico. El modelo mantiene la arquitectura transformer densa del Qwen3-32B, con 32.762.123.264 parametros totales, y se distribuye tanto en safetensors (BF16/FP8) como en GGUF.

La propuesta diferencial no es tanto un salto de capacidad bruta como una receta de calibración y cuantización: el autor publica una escalera de cuantizaciones GGUF "CKA-protegidas" y un conjunto de verificaciones internas (Tenet v2 Foundry, Arena House) que, según sus datos, mantienen el 100% de integridad de la cadena de pensamiento y el 100% de comportamiento "unslop" incluso en Q4_K_M. Esto lo hace relevante para quienes quieren desplegar un 32B con ventana de contexto amplia en hardware moderado sin perder demasiada calidad de razonamiento.

La licencia es Apache 2.0 y el modelo se publica con compatibilidad con vLLM, llama.cpp, Ollama y LM Studio, además de endpoints compatibles con TGI. No obstante, las cifras de rendimiento proceden del propio autor y no están verificadas de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-32B) |
| Parametros totales | 32.762.123.264 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen3-32B soporta contexto largo, pero la model card no fija una cifra para este ajuste) |
| Tipos de cuantizacion | BF16, FP8 (E4M3), GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (escalera oficial CKA) |
| Idiomas soportados | en, zh, ru (declarados en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16/FP8) y GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-32B, un transformer denso de 32B parámetros, y le aplica la pipeline Tenet v2, compuesta por cuatro etapas según la model card: H15 (Phase-Segmented Tri-Anchor Lancet Surgery), H16 (Dual-Window Length-Calibrated Gated GRPO), H14+ (CKA Mixed-Precision GGUF) y H17 (24-Seed Arena House Verification). La etapa H16 implica entrenamiento con GRPO (Group Relative Policy Optimization), una técnica de RL que el autor describe como calibrada por longitud y con compuertas ("gated"). La etapa H15, denominada "Lancet Surgery", actúa sobre subespacios del modelo; los tags incluyen "abliterated" y "uncensored", lo que sugiere una modificación dirigida a reducir rechazos. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset más allá de los tres conjuntos citados: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La innovación técnica más destacable es la receta de cuantización CKA (Centered Kernel Alignment) mixta, que según el autor preserva la ortogonalidad de subespacios y la integridad de las cadenas de razonamiento en GGUF de 4 bits (4.952 bpw de receta, 4.896 bpw reales). El autor advierte explícitamente contra cuantizadores uniformes de terceros, que según él degradan las compuertas del router y la ortogonalidad del subespacio Lancet. También se declara compatibilidad con FP8 E4M3 y se reporta una "fuga" de FP8 del 2.5579%.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento con modo de pensamiento (etiquetas think) y preservación declarada del 100% de integridad de la cadena de pensamiento en las cuantizaciones oficiales.
- Razonamiento matemático (MATH-500, GSM8K) y conocimiento general (MMLU-Pro, GPQA Diamond).
- Generación de código y uso de herramientas (tags "coding", "tool-use", "agentic").
- Comportamiento "unslop": reducción de rechazos y respuestas excesivamente cautelosas.
- Soporte declarado de function calling y flujos agénticos de varios pasos.
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Compatibilidad con vLLM, llama.cpp, Ollama, LM Studio y endpoints compatibles con TGI.
- SQL de solo lectura verificado (6/6 en las pruebas internas del autor).

## Casos de uso

- Asistente de razonamiento técnico en producción: el modelo conserva el modo de pensamiento del Qwen3-32B, lo que permite resolver problemas de varios pasos (diagnóstico, planificación, análisis) manteniendo la traza de razonamiento visible para auditoría.
- Generación de código en pipelines de CI/CD: con soporte de tool calling y una ventana de contexto amplia heredada del modelo base, puede integrarse en agentes que leen repositorios, ejecutan pruebas y proponen parches.
- Agentes autónomos de varios pasos: los tags "agentic" y "tool-use" y la verificación interna de SQL de solo lectura lo hacen adecuado para tareas de consulta a bases de datos y orquestación de herramientas con restricciones de seguridad.
- Atención al cliente automatizada: el ajuste "unslop" reduce rechazos innecesarios, lo que mejora la fluidez en conversaciones multi-turno donde el modelo base tendería a ser excesivamente cauteloso.
- Despliegue en hardware moderado: la escalera GGUF oficial (IQ4_XS a Q8_0) permite ejecutar un 32B en GPUs de consumo con 24 GB o menos usando Q4_K_M, manteniendo según el autor el 100% de integridad de razonamiento.
- Procesamiento de documentación en inglés, chino y ruso: útil para equipos que necesitan un único modelo multilingüe para resumen, extracción y clasificación en esos tres idiomas.
- Evaluación e investigación de técnicas de cuantización: el modelo sirve como caso de estudio de la receta CKA y de las verificaciones Arena House, reproducible mediante la librería tenet-lab.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM con 3.566 prompts:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0.844732 |
| IFEval | Instruction-level Strict Accuracy | 0.888489 |
| MATH-500 | Accuracy | 0.748 |
| GSM8K | Strict Match | 0.809704 |
| GSM8K | Accuracy | 0.921911 |
| GSM8K | Flexible Extract | 0.921911 |
| GPQA Diamond | Accuracy (zero-shot) | 0.40404 |
| MMLU-Pro | Accuracy | 0.654762 |

El autor reporta además verificaciones internas: 24/24 artefactos válidos con 100 HP, 100% de integridad de cadena de pensamiento, 100% "unslop" y 6/6 en SQL de solo lectura. La única compuerta no superada (9/10) es la clasificación de artefactos con imatrix superpuesto en Q4_K_M (97.92 HP, 23/24 semillas), por lo que recomienda BF16/FP8 o Q4_K_M puro como formato de despliegue.

## Requisitos de hardware

- VRAM estimada en BF16: aproximadamente 65 GB de pesos, más overhead de activaciones y KV cache; requiere múltiples GPU o una GPU de 80 GB con cuantización parcial.
- FP8 E4M3: aproximadamente 33 GB de pesos; cabe en una A100 80 GB, H100 80 GB o L40S 48 GB con margen para contexto.
- GGUF Q8_0: aproximadamente 35 GB; requiere 48 GB de VRAM o descarga parcial a CPU.
- GGUF Q6_K: aproximadamente 27 GB; viable en RTX 4090 (24 GB) solo con descarga parcial o contexto reducido.
- GGUF Q5_K_M: aproximadamente 23 GB; ajustado en RTX 4090 24 GB.
- GGUF Q4_K_M: aproximadamente 20 GB; cabe en RTX 4090, RTX 3090 y GPUs de 24 GB, y en configuraciones de 16 GB con descarga parcial.
- GGUF IQ4_XS: aproximadamente 18 GB; opción para 16-24 GB de VRAM.
- Despliegue: vLLM (recomendado para BF16/FP8), llama.cpp, Ollama, LM Studio y TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen3-Unslop-v2 | 32.7B denso | no disponible | Apache 2.0 | Ajuste "unslop" con cuantización CKA; benchmarks del autor |
| Qwen/Qwen3-32B | 32.7B denso | no disponible en esta ficha | Apache 2.0 | Modelo base; referencia directa de capacidades y contexto |
| Qwen3-30B-A3B | 30.5B totales, ~3.3B activos (MoE) | no disponible en esta ficha | Apache 2.0 | Alternativa MoE de la misma familia, más eficiente en inferencia |
| Llama 3.3 70B | 70B denso | no disponible en esta ficha | Llama 3.3 Community License | Mayor capacidad bruta, pero requiere mucho más hardware y licencia restrictiva |

La comparación cuantitativa con alternativas no está disponible en la información proporcionada; los benchmarks del autor no incluyen una tabla comparativa frente a otros modelos.

## Limitaciones y advertencias

- Todos los benchmarks proceden del autor y están marcados como no verificados; no hay evaluación independiente publicada.
- El ajuste incluye modificaciones de tipo "abliterated"/"uncensored" que reducen los rechazos; esto puede aumentar el riesgo de generar contenido inapropiado o dañino y exige filtros adicionales en producción.
- Riesgo de alucinación inherente a un modelo de 32B; los resultados en GPQA Diamond (0.404) y MMLU-Pro (0.655) indican un conocimiento factual moderado, no de frontera.
- Idiomas declarados limitados a inglés, chino y ruso; el rendimiento en castellano no está documentado.
- La longitud de contexto efectiva de este ajuste no se especifica en la model card; no debe asumirse la del modelo base sin verificación.
- El autor advierte que las cuantizaciones uniformes de terceros degradan el modelo; solo la escalera GGUF oficial está calibrada.
- La licencia Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento normativo dado el carácter "uncensored" del ajuste.
- Proyecto unipersonal con un solo mantenedor; la sostenibilidad y el soporte a largo plazo no están garantizados.
- El repositorio ocupa 105.7 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los formatos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen3-Unslop-v2
- GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-32B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-32B
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- DOI: https://doi.org/10.5281/zenodo.24705758
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

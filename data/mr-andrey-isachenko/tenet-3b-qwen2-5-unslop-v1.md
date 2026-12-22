# mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) de Qwen/Qwen2.5-3B-Instruct publicado por el usuario mr-andrey-isachenko dentro de la familia "Tenet". El modelo parte de la arquitectura Qwen2.5 de 3B parámetros (3.085.938.688 pesos según los metadatos del Hub) y se orienta a generación de texto conversacional con énfasis en eliminar "slop" (estilo genérico y rechazos innecesarios), soporte de tool calling, uso agéntico y código, según las etiquetas declaradas por el autor.

La propuesta resulta relevante porque ocupa el nicho de modelos pequeños (3B) desplegables en GPU de consumo, con cuantizaciones GGUF oficiales en un repositorio complementario y compatibilidad con vLLM, llama.cpp, Ollama y LM Studio. El autor declara un pipeline de entrenamiento propio ("Lancet", "Contrast-TriAnchor", GRPO) y publica benchmarks propios mediante "Tenet OpenEvals (vLLM)", además de un informe de sistemas con DOI en Zenodo.

No obstante, conviene señalar que los datos de rendimiento son declarados por el autor y no están verificados (`verified: false`), y que la documentación mezcla resultados de evaluación con material promocional y referencias a otros modelos de la misma familia, por lo que la ficha debe leerse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, base Qwen/Qwen2.5-3B-Instruct) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | No aplica (modelo denso; no se declara MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 16384`, pero no se especifica como contexto nativo) |
| Tipos de cuantizacion | GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 segun el repositorio GGUF oficial); etiqueta "fp8" declarada |
| Idiomas soportados | en, zh, ru (segun la model card y los tags) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (repo principal), GGUF (repo complementario) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2.5 de 3B parámetros en configuración densa, con pesos en safetensors y una variante cuantizada en GGUF. La model card no detalla el número de capas, dimensión de atención ni configuración de cabezas; tampoco indica la longitud de contexto nativa, aunque el ejemplo de llama.cpp emplea `-c 16384`.

En cuanto al entrenamiento, el autor declara el uso de tres datasets propios: `mr-andrey-isachenko/Tenet-Contrast-TriAnchor`, `mr-andrey-isachenko/Tenet-Unslop-Arena-Bench` y `mr-andrey-isachenko/Tenet-Incident-SQL-RLVR`. Los tags mencionan GRPO (Group Relative Policy Optimization) y el pipeline "Lancet" con "surgical subspace recipe" protegida por CKA, así como una técnica de "unslop" orientada a reducir rechazos y estilo genérico. No se proporcionan cifras de tokens de entrenamiento, composición del dataset ni si hubo fases adicionales de SFT, DPO o RLHF más allá de la mención a GRPO. El autor advierte que cuantizadores uniformes de terceros "comprimen las puertas del router MoE" y degradan la ortogonalidad del subespacio Lancet; esta advertencia resulta confusa en un modelo declarado denso y debe tratarse como afirmación no verificada.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso (idiomas declarados).
- Soporte declarado de tool calling y function calling (tags `tool-use`, `agentic`).
- Capacidades de código y SQL (tag `coding`, dataset `Tenet-Incident-SQL-RLVR`).
- Comportamiento orientado a agentes y razonamiento multi-paso, segun los tags del autor.
- Reducción de rechazos y de estilo genérico ("unslop"), con una tasa declarada de 0,0 en "Slop & Refusal Rate" en EQ-Bench Creative Writing & Slop.
- Modo conversacional (tag `conversational`, ejemplo de llama.cpp con `-cnv`).
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente conversacional autoalojado en GPU de consumo: con 3B parámetros y cuantización Q4_K_M, el modelo cabe en tarjetas de 8 GB y permite desplegar un chatbot multilingüe (en/zh/ru) sin depender de APIs externas.
- Generación de código asistida en local: el tag `coding` y el soporte declarado de tool calling permiten integrarlo en editores o pipelines de CI/CD para sugerencias, generación de tests o consultas SQL, siempre con revisión humana dado el tamaño reducido del modelo.
- Agentes con uso de herramientas: la combinación de `agentic` y `tool-use` lo hace apto para prototipos de agentes que invocan funciones (consulta de bases de datos, llamadas HTTP) en entornos de bajo presupuesto de cómputo.
- Redacción creativa y generación de contenido: el enfoque "unslop" y la tasa declarada de 0,0 en rechazos y estilo genérico apuntan a usos de escritura donde se busca evitar respuestas plantilla, aunque la métrica procede de una evaluación propia no verificada.
- Evaluación y experimentación en investigación: al ser un fine-tune con datasets y pipeline documentados (GRPO, Lancet), sirve como caso de estudio reproducible para investigar técnicas de reducción de rechazos y ajuste por refuerzo en modelos pequeños.
- Despliegue en entornos aislados (air-gapped): la disponibilidad de GGUF oficiales y herramientas del ecosistema `tenet-lab` (auditoría, `tenet fit`) facilita su uso en máquinas sin conexión con presupuesto de VRAM limitado.
- Procesamiento de consultas SQL sobre incidentes: el dataset `Tenet-Incident-SQL-RLVR` sugiere un uso orientado a generación y depuración de consultas SQL en contextos de análisis de incidentes, aunque no hay benchmarks públicos que lo respalden.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`), fuente "Tenet OpenEvals (vLLM)":

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, MBPP ni comparativas verificadas con modelos de referencia. El resultado de GSM8K (0,00 en strict match y accuracy) indica un rendimiento nulo en extracción estricta de respuestas matemáticas, lo que supone una limitación importante para tareas de razonamiento matemático.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en Q4_K_M (GGUF) y en torno a 6-7 GB en fp16/bf16 para los 3.085.938.688 parámetros.
- GPU recomendadas: cualquier GPU con 8 GB o más para cuantizaciones Q4/Q5; RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores para mayor contexto y throughput; A100/H100 solo si se busca servir muchas peticiones concurrentes.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB con cuantización Q4_K_M o inferior; en 4 GB solo con cuantizaciones muy agresivas no listadas oficialmente.
- Opciones de despliegue: vLLM (usado por el autor en sus evaluaciones), llama.cpp (`llama-cli -hf ... -ngl 99 -c 16384 -cnv`), Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio y text-generation-inference (tag `text-generation-inference`).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09B | No disponible | IFEval 0,60 prompt-level (autor, no verificado); GSM8K 0,00 strict | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,09B | 32.768 tokens (según documentación pública de Qwen2.5; no confirmado en esta ficha) | No disponible en la información proporcionada | Apache-2.0 | Hugging Face |
| Llama-3.2-1B-Instruct | 1,24B | 128K tokens (según documentación pública; no confirmado aquí) | No disponible en la información proporcionada | Llama 3.2 Community License | Hugging Face |
| Gemma-3-4B | ~4B | No disponible en la información proporcionada | No disponible en la información proporcionada | Gemma Terms of Use | Hugging Face |

La comparativa se limita a parámetros, licencia y disponibilidad, ya que no hay resultados de benchmarks verificados para el modelo en la información proporcionada. El autor menciona en su model card una competición ("Model Fight — Card 16") en la que el modelo habría quedado primero frente a Qwen3-0.6B, Llama-3.2-1B, Gemma-3-4B, DeepSeek-R1-1.5B y SmolLM3-3B, pero se trata de una evaluación de terceros no verificada y con criterios no estándar.

## Limitaciones y advertencias

- Los benchmarks declarados están marcados como no verificados (`verified: false`) y proceden de una evaluación propia del autor; no deben tomarse como referencia fiable sin replicación independiente.
- Rendimiento nulo en GSM8K strict match y accuracy (0,00), lo que desaconseja su uso en tareas matemáticas o de razonamiento cuantitativo.
- La model card contiene afirmaciones confusas, como advertencias sobre "puertas del router MoE" en un modelo declarado denso, y referencias promocionales a otros modelos de la familia; la documentación técnica detallada (capas, contexto nativo, datos de entrenamiento) es escasa.
- Idiomas soportados limitados a inglés, chino y ruso; no se declara soporte de español.
- Riesgo de alucinación propio de un modelo de 3B parámetros, especialmente en tareas de código y SQL sin verificación posterior.
- Licencia Apache-2.0 permisiva para uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache-2.0, por lo que no hay restricciones adicionales conocidas.
- Las cuantizaciones de terceros pueden degradar el modelo según el autor; se recomienda usar los GGUF oficiales del repositorio complementario.
- La longitud de contexto nativa no está documentada; el uso de `-c 16384` en el ejemplo de llama.cpp no garantiza que el modelo haya sido entrenado para ese contexto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Edere PR Gate: https://tenet-lab.org/edere.html
- Foundry: https://foundry.tenet-lab.org
- Discusión Model Fight: https://onlymodels.gg/cards/2026-11-20.html
- Discusión #1 en HF: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1/discussions/1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

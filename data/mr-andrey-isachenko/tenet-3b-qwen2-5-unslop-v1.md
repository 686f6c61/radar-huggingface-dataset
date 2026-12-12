# mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1

## Resumen

Tenet-3B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) del modelo Qwen2.5-3B-Instruct de Alibaba, publicado por el desarrollador independiente mr-andrey-isachenko dentro de su familia "Tenet". El modelo parte de la arquitectura transformer decoder-only de Qwen2.5, con 3.085.938.688 parámetros totales, y se distribuye bajo licencia Apache 2.0 en formatos safetensors y GGUF. Su objetivo declarado es reducir el "slop" (verbosidad vacía, muletillas y respuestas de relleno) y mejorar el seguimiento de instrucciones y el uso de herramientas en un tamaño compacto.

El modelo se presenta como especializado en generación de texto conversacional, tool use, código y flujos agénticos, con soporte declarado para inglés, chino y ruso. El autor documenta un pipeline de entrenamiento que combina datasets propios (Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench, Tenet-Incident-SQL-RLVR) y técnicas de RL (GRPO) junto con un proceso denominado "Lancet" y variantes cuantizadas en FP8 orientadas a vLLM y OpenRouter.

Es relevante ahora por su enfoque en la eficiencia (3B parámetros, ejecutable en GPU de consumo) y por una propuesta de "unslopping" que busca respuestas más concisas y directas, un problema recurrente en asistentes conversacionales. No obstante, los benchmarks publicados son escasos y no verificados, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5) |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5-3B-Instruct soporta 32.768 tokens, pero no se confirma para este fine-tune) |
| Tipos de cuantizacion | FP8 (variante propia), GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 en repo companion) |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-3B-Instruct, con atención multi-cabeza estándar y sin componentes MoE. El autor no detalla en la información disponible el número exacto de tokens de entrenamiento ni la composición completa del dataset, pero sí referencia tres datasets propios: Tenet-Contrast-TriAnchor (contraste de anclas), Tenet-Unslop-Arena-Bench (evaluación de slop) y Tenet-Incident-SQL-RLVR (datos de SQL con RLVR). El pipeline incluye GRPO (Group Relative Policy Optimization) como técnica de refuerzo, además de un proceso denominado "Lancet" que el autor describe como preservación de subespacios ortogonales y una receta "CKA-protected surgical subspace" para cuantización.

Como innovaciones destacables, el autor menciona variantes FP8 optimizadas para vLLM y OpenRouter, y advierte que los cuantizadores uniformes de terceros degradan la ortogonalidad del subespacio Lancet en los routers MoE (aunque este modelo concreto no es MoE, la advertencia parece genérica de la familia). No se documentan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno.
- Seguimiento de instrucciones (IFEval evaluado).
- Tool calling / function calling (etiqueta "tool-use").
- Flujos agénticos y razonamiento multi-paso (etiqueta "agentic").
- Generación de código (etiqueta "coding").
- Capacidades multilingües limitadas a inglés, chino y ruso según la model card.
- Modo "unslop": respuestas más concisas y con menor tasa de rechazo declarada (0 en EQ-Bench Slop & Refusal Rate).
- No se documenta soporte de visión, audio ni modo thinking explícito.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con un tono conciso gracias a su entrenamiento "unslop", reduciendo respuestas de relleno en entornos de soporte.
- Generación de código en pipelines: su etiqueta "coding" y soporte de tool calling permiten integrarlo en asistentes de IDE o scripts de CI/CD para autocompletado y refactorización acotada.
- Agentes de automatización de tareas: con tool calling y orientación agéntica, puede encadenar llamadas a APIs en flujos de bajo riesgo donde el tamaño compacto es prioritario.
- Procesamiento de SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere uso en generación y corrección de consultas SQL en contextos de diagnóstico técnico.
- Despliegue en edge o GPU de consumo: sus 3B parámetros y cuantizaciones GGUF permiten ejecutarlo en portátiles o estaciones con poca VRAM para prototipos y demos.
- Traducción y asistencia multilingüe limitada: útil para inglés, chino y ruso en tareas de resumen o reescritura, no para otros idiomas.
- Evaluación comparativa de "unslopping": como referencia para investigadores que estudian la verbosidad y el rechazo en asistentes pequeños.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, fuente Tenet OpenEvals con vLLM):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

El resultado en GSM8K es especialmente bajo (0 en strict match y accuracy), lo que indica poca fiabilidad en razonamiento matemático. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~6-7 GB en FP16/BF16 para 3B parámetros; ~3-4 GB en cuantización Q4_K_M; ~2 GB en IQ4_XS.
- GPU recomendadas: RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4090, A100, H100 para despliegues de mayor concurrencia.
- Cabe en GPU de consumo: sí, en RTX 3060/4060 y superiores; también en Mac con memoria unificada.
- Opciones de despliegue: vLLM (variante FP8), llama.cpp, Ollama, LM Studio, TGI (etiqueta text-generation-inference), OpenRouter.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-3B-Qwen2.5-Unslop-v1 | 3,09B | no disponible | Apache 2.0 | Fine-tune "unslop", benchmarks escasos |
| Qwen2.5-3B-Instruct | 3,09B | 32.768 | Apache 2.0 | Modelo base, benchmarks públicos amplios |
| Llama-3.2-3B-Instruct | 3,21B | 128.000 | Llama 3.2 Community | Mayor contexto, licencia restrictiva |
| Gemma-3-4B | ~4B | 128.000 | Gemma Terms | Multimodal en algunas variantes |

El modelo base Qwen2.5-3B-Instruct ofrece un contexto documentado de 32.768 tokens y benchmarks públicos verificables; este fine-tune no confirma esa ventana y sus métricas son limitadas. Llama-3.2-3B-Instruct y Gemma-3-4B son alternativas con mayor contexto declarado pero licencias más restrictivas.

## Limitaciones y advertencias

- Los benchmarks publicados son declarados por el autor y no están verificados; el 0 en GSM8K strict match es una señal de alerta para tareas matemáticas.
- No se confirma la longitud de contexto efectiva del fine-tune; asumir la del modelo base puede ser arriesgado.
- Idiomas limitados a inglés, chino y ruso; no hay soporte declarado para castellano.
- Riesgo de alucinación inherente a modelos de 3B parámetros, especialmente en dominios especializados.
- La model card contiene afirmaciones de marketing (premios, créditos, packs de pago) que no constituyen evidencia técnica.
- Advertencia del autor sobre cuantizadores de terceros: usar preferentemente los GGUF oficiales del repo companion.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5.
- Un solo "like" y procedencia de un autor independiente: menor validación comunitaria que modelos de grandes laboratorios.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Repo GGUF companion: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Web oficial: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

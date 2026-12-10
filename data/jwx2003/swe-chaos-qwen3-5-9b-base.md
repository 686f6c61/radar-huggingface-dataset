# jwx2003/swe-chaos-qwen3.5-9b-base

## Resumen

`swe-chaos-qwen3.5-9b-base` es un fine-tune del modelo base Qwen3.5-9B-Base, publicado por el usuario jwx2003 en Hugging Face. Se trata de un modelo multimodal de tipo imagen-texto-a-texto (pipeline `image-text-to-text`) construido sobre la arquitectura Qwen3.5, que combina atención lineal (Gated DeltaNet) con atención clásica y una red de mezcla de expertos dispersa. El modelo cuenta con 9.653.104.368 parámetros reales según los pesos en safetensors y un repositorio de 19,3 GB.

El modelo hereda las capacidades del Qwen3.5-9B original: fusión temprana de visión y lenguaje, contexto nativo de 262.144 tokens extensible hasta 1.010.000, soporte para 201 idiomas y entrenamiento con RL a gran escala sobre entornos multiagente. El sufijo "swe-chaos" sugiere un ajuste orientado a tareas de ingeniería de software, aunque la model card no documenta el proceso de fine-tune ni el dataset empleado.

La relevancia de esta ficha radica en que el modelo base Qwen3.5-9B es una referencia reciente en la categoría de modelos pequeños con capacidades multimodales y de agente, y este fine-tune concreto se publica bajo licencia Apache 2.0, lo que facilita su uso comercial. No obstante, al no haber descargas ni documentación específica del ajuste, debe evaluarse con cautela antes de llevarlo a producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal Language Model con vision encoder; híbrido Gated DeltaNet + Gated Attention con FFN y MoE disperso |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no disponible (la model card no desglosa el número de expertos activos) |
| Longitud de contexto | 262.144 tokens nativos, extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precisión original) |
| Idiomas soportados | 201 idiomas y dialectos (según la model card del base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otros datos técnicos del base: dimensión oculta 4096, 32 capas, embedding de 248.320 tokens (padded), layout 8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)), FFN con dimensión intermedia 12.288, MTP entrenado con múltiples pasos.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido que alterna bloques de Gated DeltaNet (atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128) con bloques de Gated Attention clásica (16 cabezas para Q, 4 para KV, dimensión de cabeza 256, RoPE de 64 dimensiones). Esta combinación busca alto throughput y baja latencia frente a un transformer denso equivalente. El modelo incorpora un vision encoder con fusión temprana de tokens multimodales, de modo que texto e imagen se procesan conjuntamente desde las primeras capas.

El entrenamiento del base Qwen3.5-9B incluye pre-entrenamiento y post-entrenamiento, con RL escalado sobre millones de entornos de agente y distribuciones de tareas progresivamente complejas. La model card menciona entrenamiento MTP (multi-token prediction) con múltiples pasos. No se especifica el número de tokens de entrenamiento ni la composición del dataset. Respecto al fine-tune `swe-chaos`, no hay información disponible sobre datos, método (SFT, DPO, RL) ni hiperparámetros.

## Capacidades

- Generación de texto y razonamiento multimodal: procesa entradas de imagen y texto de forma conjunta.
- Comprensión visual: la model card indica paridad o mejora frente a Qwen3-VL en benchmarks de razonamiento, código, agentes y comprensión visual.
- Razonamiento y matemáticas: el base reporta resultados en MMLU-Pro y MMLU-Redux (ver sección de benchmarks).
- Generación de código: el base se evalúa en benchmarks de coding y agentes; el sufijo "swe" sugiere especialización en ingeniería de software, aunque no está documentado.
- Soporte multilingüe: 201 idiomas y dialectos según la model card del base.
- Capacidades de agente: el base fue entrenado con RL sobre entornos multiagente, lo que habilita razonamiento multi-paso y orquestación de tareas.
- Tool calling / function calling: no confirmado explícitamente en la información disponible para este fine-tune.
- Modo thinking: no confirmado para este fine-tune; el base Qwen3.5-9B se presenta como modelo post-entrenado, sin detallar etiquetas think en la información proporcionada.
- Compatibilidad de despliegue: transformers, vLLM, SGLang y KTransformers según la model card del base.

## Casos de uso

- Asistencia en ingeniería de software: dado el nombre "swe-chaos", el modelo podría emplearse para resolver issues, generar parches y razonar sobre repositorios; su contexto de 262.144 tokens permite cargar archivos y trazas largas. Requiere validación empírica porque el fine-tune no está documentado.
- Análisis de documentación técnica con imágenes: al ser image-text-to-text, puede procesar diagramas de arquitectura, capturas de pantalla de errores y documentación escaneada junto con texto.
- Agentes autónomos multi-paso: el entrenamiento RL del base sobre entornos de agente lo hace adecuado para pipelines de tool use y orquestación, siempre que se verifique el soporte de function calling en el fine-tune.
- Atención al cliente multilingüe: los 201 idiomas del base permiten desplegar un asistente con cobertura amplia y contexto largo para historiales de conversación.
- Generación de código en CI/CD: integrable vía vLLM o SGLang para revisión automática de PRs, generación de tests y explicación de diffs, con la cautela de validar la calidad del ajuste.
- Extracción de información de documentos mixtos: facturas, informes con tablas e imágenes y formularios, aprovechando la fusión temprana de visión y lenguaje.
- Investigación sobre fine-tunes especializados: útil como punto de partida para estudiar el efecto de ajustes "chaos" en modelos base pequeños con contexto largo.

## Benchmarks y rendimiento

Los únicos datos disponibles corresponden al modelo base Qwen3.5-9B según la model card. No hay benchmarks publicados del fine-tune `swe-chaos`.

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

El extracto de la model card se interrumpe en MMLU-Redux; no se dispone del resto de resultados (código, agentes, visión). No se han publicado resultados de benchmarks del fine-tune en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 19,3 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica se recomiendan 24 GB o más.
- Cuantización: el repo no incluye GGUF ni cuantizaciones; habría que generarlas. En 8 bits se estiman unos 10 GB; en 4 bits, unos 5-6 GB, aunque no hay datos oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) puede ejecutar el modelo en BF16 con contexto moderado, y en cuantización 4/8 bits cabe en GPUs consumer de 12-16 GB.
- Consumer GPU: sí, en RTX 4090, RTX 3090 y, con cuantización, en RTX 4080/4070 Ti y similares.
- Despliegue: transformers, vLLM, SGLang y KTransformers según la model card del base; llama.cpp/Ollama requerirían convertir los pesos a GGUF.
- Latencia y throughput: no disponibles; la arquitectura híbrida con Gated DeltaNet está diseñada para alto throughput y baja latencia, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| swe-chaos-qwen3.5-9b-base | 9,65 B | 262.144 (ext. 1.010.000) | no disponible (base: 82,5) | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4 B | no disponible | 79,1 | Apache 2.0 (según base) | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30 B (MoE) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20 B | no disponible | 74,8 | no disponible | no disponible |

La comparativa se limita a los datos del extracto de la model card; no se dispone de información sobre contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Fine-tune sin documentación: no se describe el dataset, el método de ajuste ni los objetivos, lo que impide garantizar su comportamiento en producción.
- Sin benchmarks propios: no hay resultados publicados del modelo ajustado; los datos de la tabla corresponden al base.
- Riesgo de alucinación: inherente a los modelos generativos; el ajuste "chaos" podría amplificar comportamientos impredecibles.
- Sesgos: no documentados; el base hereda sesgos de sus datos de entrenamiento, no especificados.
- Idiomas: la cobertura de 201 idiomas corresponde al base; el fine-tune podría degradar el multilingüismo si se entrenó solo en inglés.
- Tool calling y modo thinking: no confirmados para este fine-tune.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del base Qwen3.5-9B enlazada en la model card.
- Cero descargas y cero likes: modelo sin validación comunitaria; tratar como experimental.
- Contexto extensible a 1.010.000 tokens: no hay datos sobre degradación de calidad en contextos muy largos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/jwx2003/swe-chaos-qwen3.5-9b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Licencia del base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE

# ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501

## Resumen
Mistral-Small-24B-Base-2501 es un modelo de lenguaje base de 24B de parámetros desarrollado por Mistral AI, publicado en enero de 2025 como la base de la familia Mistral Small 3. Está pensado para ofrecer capacidades de razonamiento y generación de texto comparables a modelos de mayor tamaño (por encima de 70B) dentro de una categoría "small" por debajo de esa cifra, con una ventana de contexto de 32k tokens y soporte multilingüe amplio (10 idiomas declarados en el Hub, decenas según la model card).

El repositorio analizado, `ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501`, no contiene un entrenamiento propio: es una copia byte-identical de los pesos de `mistralai/Mistral-Small-24B-Base-2501` (revisión `b0a2e4ed093c26997495ae625528f81ea04b749f`), verificada por hash de objeto LFS el 15 de diciembre de 2026. La licencia Apache 2.0 pertenece a Mistral AI y permite uso comercial y modificación.

Su relevancia actual radica en dos factores: es un modelo base abierto de tamaño medio (23,57B de parámetros) con contexto largo y buen rendimiento multilingüe, adecuado para fine-tuning; y la disponibilidad de una versión instruct derivada (`Mistral-Small-24B-Instruct-2501`) permite usar el modelo directamente en tareas conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la información disponible) |
| Parámetros totales | 23.572.403.200 (~23,6B) |
| Parámetros activos | no disponible (no es MoE según la información) |
| Longitud de contexto | 32k tokens |
| Tipos de cuantización | no disponible explícitamente (pesos safetensors; compatible con cuantización posterior, no listada) |
| Idiomas soportados | en, fr, de, es, it, pt, zh, ja, ru, ko (decenas adicionales según la model card: neerlandés, polaco) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería: vllm, mistral-common) |

## Arquitectura y entrenamiento
La información disponible no detalla la arquitectura interna (tipo de atención, número de capas, estrategia de RoPE, etc.), más allá de tratarse de un transformer de 23,57B de parámetros con una ventana de 32k tokens y un tokenizador Tekken de 131k entradas de vocabulario. La model card describe el modelo como un "small LLM" por debajo de 70B con capacidades "state-of-the-art" en su categoría.

No se proporcionan datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alignment (RLHF, DPO) al modelo base. La información disponible indica únicamente que el modelo es la base a partir de la cual Mistral AI publica una versión fine-tuned instruct. El repositorio específico analizado no modifica ningún peso: es una copia exacta del repositorio upstream, con archivos LICENSE y NOTICE añadidos para acreditar la procedencia.

## Capacidades
- Generación de texto en modo base (completado y few-shot prompting).
- Razonamiento y conocimiento general: MMLU 5-shot de 80,73 y ARC-c 91,29.
- Razonamiento matemático: GSM8K 5-shot 80,73 y MATH 4-shot 45,98.
- Generación de código: MBPP pass@1 de 69,64.
- Soporte multilingüe en 10 idiomas declarados en el Hub (en, fr, de, es, it, pt, zh, ja, ru, ko) y decenas más según la model card.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes, visión, audio ni modo thinking; son modelos **base**, no instruct, por lo que estas capacidades deberían obtenerse vía fine-tuning o usando la versión instruct.

## Casos de uso
- Fine-tuning para dominio específico: al ser un modelo base de 23,6B con licencia Apache 2.0, es un punto de partida para SFT/DPO en sectores verticales (legal, sanidad, financiero) sin coste de licencia.
- Generación de texto multilingüe: cobertura de 10 idiomas declarados (español, francés, alemán, etc.) con resultados MMLU por idioma entre 56 y 79, adecuado para pipelines de contenido multi-idioma.
- Completado de texto en producción con vLLM: la librería declarada es vllm y el formato safetensors, lo que permite desplegarlo con batching continuo para servicios de completado.
- Evaluación interna de LLMs: uso como baseline de tamaño medio en comparativas contra modelos de 30B-70B para justificar elecciones arquitectónicas.
- Generación de código asistida (pre-entrenamiento adicional): con MBPP pass@1 de 69,64, puede servir como base para fine-tuning en tareas de código antes de pasar a modelos mayores.
- Investigación académica reproducible: la copia auditada con hashes permite reproducir experimentos sin depender de la disponibilidad del repositorio original de Mistral AI.
- Sistemas de resumen y extracción sobre documentos largos: 32k tokens de contexto permiten procesar artículos, informes o transcripciones extensas en una sola pasada.
- Chat conversacional (conversión a instruct): la propia Mistral AI publica `Mistral-Small-24B-Instruct-2501`, que hereda estas capacidades base y añade seguimiento de instrucciones.

## Benchmarks y rendimiento
Resultados publicados por Mistral AI en la model card del modelo base:

| Benchmark | Métrica | Mistral-Small-24B-Base |
|---|---|---|
| MMLU | 5-shot | 80,73 |
| MMLU Pro | 5-shot, CoT | 54,37 |
| GPQA Main | 5-shot, CoT | 34,37 |
| TriviaQA | 5-shot | 80,32 |
| ARC-c | 0-shot | 91,29 |
| MBPP | pass@1 | 69,64 |
| GSM8K | 5-shot, maj@1 | 80,73 |
| MATH | 4-shot, MaJ | 45,98 |
| AGIEval | - | 65,80 |

Resultados multilingües (MMLU por idioma):

| Idioma | MMLU |
|---|---|
| Francés | 78,03 |
| Alemán | 77,69 |
| Español | 78,86 |
| Ruso | 75,64 |
| Chino | 70,35 |
| Coreano | 56,42 |
| Japonés | 74,46 |

No se han publicado resultados en la información disponible para comparaciones directas con modelos equivalentes de otros fabricantes.

## Requisitos de hardware
- VRAM estimada en FP16/BF16: ~47 GB (23,57B × 2 bytes) más overhead de activaciones y KV cache; requiere 2× GPU de 48 GB o una GPU de 80 GB.
- VRAM en cuantización INT8: ~24-27 GB; viable en una RTX 4090 de 24 GB con margen ajustado o en A6000 / L40S.
- VRAM en cuantización INT4 (GGUF Q4): ~13-15 GB; viable en RTX 4090, RTX 4080 o superior de consumo.
- GPUs recomendadas: A100 40/80 GB, H100 80 GB, L40S, H200 para mayor throughput; RTX 4090/A6000 para cuantizado.
- Opciones de despliegue: la model card declara `vllm` como librería principal; al estar en formato safetensors con tokenizer mistral-common es compatible con vLLM, TGI y transformers. Para consumo, GGUF (llama.cpp, Ollama) tras conversión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mistral-Small-24B-Base-2501 (este) | 23,57B | 32k | Apache 2.0 | Hugging Face |
| Mistral-Small-24B-Instruct-2501 | 23,57B | 32k | Apache 2.0 | Hugging Face (versión instruct del mismo modelo) |
| Alternativas de la misma categoría (30B-70B) | no disponible | no disponible | no disponible | no disponible |

La información disponible solo permite contrastar con la versión instruct del propio modelo. No se dispone de comparativas cuantitativas contra otros modelos de la misma categoría en los datos proporcionados.

## Limitaciones y advertencias
- Es un modelo **base**, no instruct: no sigue instrucciones de forma fiable sin few-shot prompting o fine-tuning posterior.
- Riesgo de alucinación no cuantificado en la información disponible; el modelo no incluye información de alignment (RLHF/DPO) declarada.
- MMLU en coreano (56,42) y chino (70,35) muy por debajo del inglés (80,73): los idiomas no occidentales tienen cobertura inferior.
- La model card no documenta datos sobre sesgos ni evaluaciones de toxicidad pese a enlazar papers de referencia.
- Licencia Apache 2.0 permite uso comercial, pero el copyright y los términos del modelo pertenecen a Mistral AI; la copia del repositorio analizado no aporta garantías adicionales.
- Ventana de 32k: suficiente para la mayoría de aplicaciones, pero limitada frente a modelos actuales con 128k o más.
- No hay información pública en la ficha sobre cuantizaciones oficiales pre-publicadas; el repo pesa 94,3 GB (probablemente incluyendo múltiples shards y archivos duplicados).
- La copia analizada tiene 217 descargas y 0 likes: no es la fuente oficial recomendada para producción; usar el repositorio upstream de Mistral AI.

## Enlaces
- Modelo en Hugging Face (copia): https://huggingface.co/ExclusiveMoviesOfficial/Mistral-Small-24B-Base-2501
- Repositorio upstream: https://huggingface.co/mistralai/Mistral-Small-24B-Base-2501
- Versión instruct: https://huggingface.co/mistralai/Mistral-Small-24B-Instruct-2501
- Blog de Mistral AI: https://mistral.ai/news/mistral-small-3/
- Política de privacidad de Mistral AI: https://mistral.ai/terms/
- Paper MMLU: https://arxiv.org/abs/2009.03300
- Paper MMLU Pro: https://arxiv.org/abs/2406.01574
- Paper GPQA: https://arxiv.org/abs/2311.12022
- Paper GSM8K: https://arxiv.org/abs/2110.14168
- Paper MATH: https://arxiv.org/abs/2103.03874
- Paper MBPP: https://arxiv.org/abs/2108.07732
- Paper AGIEval: https://arxiv.org/abs/2304.06364
- Paper ARC: https://arxiv.org/abs/1911.01547
- Paper TriviaQA: https://arxiv.org/abs/1705.03551

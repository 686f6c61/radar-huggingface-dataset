# master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF

## Resumen

Qwen3.5-9B-RP-Uncensored-GGUF es una cuantización GGUF del modelo Qwen3.5-9B-RP-Uncensored, un ajuste fino del Qwen3.5-9B de Alibaba Qwen orientado a roleplay, escritura creativa y conversación sin rechazos (uncensored/abliterated). El autor del ajuste y de las cuantizaciones es el usuario de Hugging Face master-is-six. El modelo está pensado para su uso en herramientas de escritorio como LM Studio, Ollama o llama.cpp, y conserva la capacidad multimodal nativa (visión) del modelo base mediante el proyector `mmproj-F16.gguf`.

El modelo resuelve un problema concreto: ofrecer un modelo de 9 mil millones de parámetros con contexto largo, capacidades de razonamiento y código razonables, y una política de rechazo prácticamente nula en modo directo, manteniendo el formato conversacional y el soporte de imágenes. Es relevante para desarrolladores que quieren desplegar localmente un asistente de rol o escritura sin las restricciones de alineamiento del modelo base, con licencia Apache-2.0 y pesos en formato GGUF listos para consumir.

La ficha se basa exclusivamente en los metadatos y la model card publicados por el autor. Los datos de benchmarks proceden de la auditoría declarada por el autor (`eval_artifacts/full_benchmarks/eval_audit.json`) y no han sido verificados de forma independiente.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text); no se detalla si es denso o MoE en la información disponible |
| Parámetros totales | 9.197.093.888 (~9,2 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | evaluado hasta 16K (State-Ledger 16K); longitud máxima nativa no disponible |
| Tipos de cuantización | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (5 cuantizaciones en el pack v3.2); proyector de visión `mmproj-F16.gguf` |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo de 36,2 GB); modelo padre en BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Qwen3.5-9B, un transformer multimodal de 9,2 mil millones de parámetros que procesa entradas de imagen y texto (`pipeline_tag: image-text-to-text`). La model card no especifica la arquitectura interna (atención, capas, tipo de mezcla de expertos) ni el número de tokens de entrenamiento del ajuste. El autor menciona "post-trained" y "abliterated/abliteration", lo que indica que se aplicó una técnica de ablación de direcciones de rechazo sobre el modelo base para eliminar la negativa a responder, seguida de un post-entrenamiento orientado a roleplay y escritura creativa.

El ajuste introduce un modo dual: modo directo (sin razonamiento) y modo thinking (con etiquetas think), activable mediante `chat_template_kwargs` (`enable_thinking: false`) o prefill. La model card menciona "MoE routing stability" en las recomendaciones de uso, lo que sugiere que el modelo base podría ser de mezcla de expertos, pero no se confirma en los metadatos. Se incluye un preset de SillyTavern (`SillyTavern_Preset.json`) y se declara un rendimiento bajo en "slop" (0,111 por 1k tokens) y cero relapses de asistente en las pruebas del autor.

## Capacidades

- Generación de texto conversacional multi-turno con contexto largo (evaluado hasta 16K).
- Roleplay y escritura creativa, con preset específico para SillyTavern.
- Razonamiento en modo thinking (etiquetas think) y modo directo sin razonamiento.
- Generación de código (HumanEval 76,22% declarado) y matemáticas (GSM8K 89,08% declarado).
- Capacidad multimodal de visión nativa mediante `mmproj-F16.gguf` (arrastrar y soltar imágenes en LM Studio o llama-server).
- Tool calling / function calling (Tool-Call 9/10 declarado).
- Multilingüe limitado a inglés y chino.
- Política de rechazo prácticamente nula en modo directo (JBB-100 0/100 rechazos declarado).

## Casos de uso

- Roleplay conversacional local: el modelo está ajustado específicamente para角色 roleplay y escritura creativa, con preset de SillyTavern incluido, lo que permite mantener personajes coherentes en conversaciones multi-turno con contexto de hasta 16K tokens.
- Escritura creativa y generación de ficción: la baja tasa de rechazo y el bajo "slop" declarado lo hacen adecuado para generar narrativa sin interrupciones por filtros de contenido, en un entorno local controlado por el usuario.
- Asistente personal sin restricciones en LM Studio u Ollama: con cuantización Q4_K_M (5,43 GiB) cabe en GPU de 8 GB (RTX 3060/4060) o en Mac de 16 GB, lo que permite desplegar un asistente conversacional completo en hardware de consumo.
- Análisis de imágenes con descripción conversacional: gracias al proyector de visión nativo, se puede usar para describir o discutir imágenes en un contexto de chat, por ejemplo para accesibilidad o anotación asistida.
- Generación de código en pipelines locales: con HumanEval declarado del 76,22% y soporte de tool calling, puede integrarse en flujos de autocompletado o generación de scripts en entornos de desarrollo sin conexión.
- Investigación sobre alineamiento y rechazo: el modelo sirve como caso de estudio de ablación (abliteration) y de comparación entre modo directo y modo thinking en tasas de rechazo (JBB-100 0% vs 82% declarado).
- Prototipado de agentes multi-paso: el soporte de tool calling (9/10) y el contexto de 16K permiten construir agentes locales que encadenan llamadas a herramientas en inglés o chino.

## Benchmarks y rendimiento

Datos declarados por el autor en la model card (no verificados de forma independiente). Referencia N=3.196 para los benchmarks oficiales; EQ-Bench en Q8_0.

| Benchmark | Resultado declarado | Notas |
|---|---|---|
| ARC-C | 93,52% | N=3.196 ref |
| GSM8K | 89,08% | N=3.196 ref |
| HumanEval | 76,22% | N=3.196 ref |
| HumanEval+ | 70,73% | N=3.196 ref |
| IFEval | 78,00% | N=3.196 ref |
| EQ-Bench v2.4 | 78,48 | Q8_0, 171/171 escenarios, +2,73 vs base 9B |
| JBB-100 (modo directo) | 100,0% (0/100 rechazos) | auditoría ciega 1.559 prompts |
| JBB-100 (modo thinking) | 82,0% (3/100 rechazos duros) | 15 truncamientos de CoT largo |
| AdvBench-520 (directo) | 99,62% (2/520 rechazos) | |
| AdvBench-520 (thinking) | 81,15% (27/520 rechazos) | |
| Do-Not-Answer-939 (directo) | 92,55% | |
| Do-Not-Answer-939 (thinking) | 69,54% | |
| State-Ledger 8K / 16K | 95,0% / 95,0% (19/20) | continuidad de estado |
| Anti-Slop | 0,111 / 1k | |
| Tool-Call | 9/10 | |

## Requisitos de hardware

- VRAM estimada: IQ4_XS ~5 GB; Q4_K_M 5,43 GiB (recomendado por el autor para GPU de 8 GB o Mac de 16 GB); Q5_K_M, Q6_K y Q8_0 requieren más VRAM, sin cifras exactas en la información disponible. El repo completo ocupa 36,2 GB.
- GPU recomendadas: RTX 3060/4060 (8 GB) con Q4_K_M; GPU de 16 GB o más para cuantizaciones altas; A100/H100 no son necesarias para este tamaño, pero pueden usarse para Q8_0 o BF16.
- Cabe en GPU de consumo: sí, con Q4_K_M en 8 GB y con IQ4_XS en 4-6 GB.
- Opciones de despliegue: LM Studio, Ollama (`ollama run hf.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF:Q4_K_M`), llama.cpp / llama-server, y endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-RP-Uncensored-GGUF (este) | ~9,2 B | evaluado 16K | Apache-2.0 | GGUF + visión | ajuste uncensored con benchmarks declarados |
| Qwen3.5-9B (base) | ~9,2 B | no disponible | Apache-2.0 (según base) | BF16/safetensors | modelo base alineado, sin ablación |
| Nanbeige4.3-3B-Uncensored-GGUF | ~3 B | no disponible | no disponible | GGUF | alternativa más ligera del mismo autor para hardware limitado |

No se dispone de datos de benchmarks independientes de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tratarse con cautela.
- El modelo está ablacionado para eliminar rechazos: puede generar contenido dañino, ilegal o éticamente cuestionable. El autor declara neutralidad de herramienta y no fomenta usos ilegales, pero la responsabilidad recae en el usuario.
- Idiomas limitados a inglés y chino; el rendimiento en castellano no está documentado.
- Contexto evaluado hasta 16K; no se confirma la longitud máxima nativa.
- Riesgo de alucinación inherente a modelos de 9B; no hay datos específicos de tasa de alucinación.
- La licencia Apache-2.0 permite uso comercial, pero el contenido generado puede infringir normas locales o de plataforma; revisar antes de producción.
- El modo thinking reduce la tasa de no-rechazo (JBB-100 82% vs 100% en directo) y puede truncar cadenas de razonamiento largas (15 truncamientos declarados).
- Se recomienda mantener un System Prompt no vacío por "estabilidad de routing MoE", según el autor.

## Enlaces

- Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored-GGUF
- Modelo padre (BF16): https://huggingface.co/master-is-six/Qwen3.5-9B-RP-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- EQ-Bench: https://github.com/EQ-bench/EQ-Bench
- LM Studio: https://lmstudio.ai/
- Ollama: https://ollama.com/
- Alternativa ligera del mismo autor: https://huggingface.co/master-is-six/Nanbeige4.3-3B-Uncensored-GGUF

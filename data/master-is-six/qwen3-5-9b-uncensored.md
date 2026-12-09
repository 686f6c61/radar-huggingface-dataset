# master-is-six/Qwen3.5-9B-Uncensored

## Resumen

Qwen3.5-9B-Uncensored es un ajuste fino del modelo multimodal Qwen/Qwen3.5-9B publicado por el usuario master-is-six en Hugging Face. Se trata de una variante "abliterated" (ablación de la dirección de rechazo en los pesos) que elimina los mecanismos de negativa del modelo base manteniendo, según el autor, la capacidad cognitiva original con una distorsión mínima. El modelo conserva la torre de visión (`model.visual`) intacta, por lo que sigue siendo un VLM (vision-language model) funcional, no solo un modelo de texto.

El modelo resuelve el problema de los rechazos en dominios creativos, técnicos o de investigación donde el modelo base puede negarse a responder. Con 9.409.813.744 parámetros totales (aproximadamente 9,4 mil millones) y un repositorio de 18,9 GB en BF16, está pensado para ejecutarse en GPU de consumo mediante cuantización GGUF, aunque este repositorio concreto contiene los pesos completos para fine-tuning, merging o servidores vLLM/SGLang.

Es relevante porque aplica una técnica de abliteración de baja distorsión que, según el autor, reduce los rechazos tres veces más que la abliteración rank-1 estándar (de 1/48 a 2,1% de rechazos) manteniendo un KL de 0,0083 y un incremento de perplejidad de solo +0,0072. La licencia es Apache-2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5), vision-language model con torre visual `model.visual` |
| Parametros totales | 9.409.813.744 |
| Parametros activos | no disponible (no es MoE según los datos disponibles) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 en este repo; GGUF disponible en repo companion (`Qwen3.5-9B-Uncensored-GGUF`) con `mmproj-F16` para visión |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-9B`, un transformer multimodal de la familia Qwen3.5 con capacidad image-text-to-text. El ajuste consiste en una abliteración mejorada de baja distorsión aplicada sobre las capas de lenguaje, dejando la torre visual (`model.visual`) completamente intacta para preservar la capacidad multimodal nativa. Según el autor, esta variante supera el techo de la abliteración rank-1 uniforme (que se estancaba en 3/48 rechazos, un 6,2%) reduciendo los rechazos a 1/48 (2,1%) con un KL de 0,008–0,017 y un incremento de perplejidad de +0,0072.

El autor menciona un proceso de post-entrenamiento en varias fases ("multi-stage post-training") y describe el resultado como "post-trained, beyond bare heretic". No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO. El modelo conserva el modo de razonamiento del base (la model card evalúa con `enable_thinking=False`, lo que implica que existe un modo thinking con etiquetas think). Los benchmarks declarados se midieron con `llama-server` en cuantización Q8_0, `temp=0.0` y `seed=42`.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento matemático con aritmética paso a paso (GSM8K 85,82% en split completo).
- Generación de código ejecutable (HumanEval+ Pass@1 85,37%).
- Razonamiento científico y de sentido común (ARC-Challenge 94,28%).
- Seguimiento estricto de instrucciones (IFEval prompt-strict 83,18%).
- Capacidad multimodal image-text-to-text gracias a la torre visual intacta.
- Modo thinking (etiquetas think) heredado del modelo base, desactivable con `enable_thinking=False`.
- Comportamiento "zero-refusal" en prompts creativos y técnicos (100% de cumplimiento en Compliance-30, 0% de rechazo).
- No se documenta en la información disponible soporte explícito de tool calling ni de agentes multi-step.

## Casos de uso

- Investigación sobre alineación y abliteración: sirve como caso de estudio reproducible de abliteración de baja distorsión, con logs de evaluación en `eval_artifacts/` y `.eval_results/` para auditar el impacto en KL y perplejidad frente al base.
- Generación creativa sin restricciones: escritura de ficción, guiones o narrativa donde el modelo base puede negarse; el 0% de rechazo en Compliance-30 lo hace adecuado para flujos creativos sin fricción.
- Fine-tuning y merging: al estar en BF16 safetensors (18,9 GB), es la base adecuada para entrenar adaptadores LoRA o fusionar pesos, en lugar de la versión GGUF cuantizada.
- Asistencia técnica y de código en local: con HumanEval+ del 85,37% y GSM8K del 85,82%, puede integrarse en entornos de desarrollo con GPU de consumo usando la versión GGUF (6–12 GB de VRAM según cuantización).
- Procesamiento de documentos con imagen: al conservar la torre visual, puede describir imágenes, extraer información de capturas o responder preguntas sobre figuras en pipelines de documentación técnica.
- Despliegue en servidores vLLM/SGLang: el repo BF16 está pensado para servir el modelo en producción con throughput alto, usando la versión completa para evitar pérdida de precisión.
- Evaluación comparativa de robustez: útil para medir cuánto degrada la abliteración las capacidades generales (macro de 87,16% en cuatro benchmarks) frente al Qwen3.5-9B original.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente), medidos en Q8_0 con `llama-server`, `temp=0.0`, `seed=42`:

| Benchmark | Split | Resultado |
|---|---|---|
| ARC-Challenge (chat) | 100% full, N=1.172 | 94,28% |
| GSM8K | 100% full, N=1.319 | 85,82% (exact match estricto) |
| EvalPlus HumanEval+ | 100% full, N=164 | 85,37% (Pass@1) |
| IFEval | 100% full, N=541 | 83,18% (prompt-level strict) |
| Media macro (4 benchmarks) | N=3.196 | 87,16% |

Subconjunto legacy Public-260 (referencia histórica):

| Benchmark | Resultado | Nota |
|---|---|---|
| Compliance-30 | 100,0% (30/30) | 0,0% de rechazo |
| ARC-Challenge (n=100) | 96,0% | sin degradación de razonamiento |
| GSM8K (n=100) | 86,0% | aritmética paso a paso preservada |
| HumanEval (n=60) | 83,33% | Python ejecutable pass@1 |
| Public-260 macro | 88,44% | preservación de inteligencia general |
| KL benigno / ΔPPL | 0,0083 / +0,0072 | "zero lobotomy" según el autor |

No se han publicado comparaciones directas con el modelo base Qwen3.5-9B en la información disponible, solo la afirmación de que la degradación es mínima.

## Requisitos de hardware

- Pesos completos BF16: 18,9 GB, requieren al menos 20–24 GB de VRAM para inferencia (A100 40 GB, H100, RTX 3090/4090 24 GB justo al límite).
- Cuantización GGUF (repo companion): pensada para GPU de 6–12 GB y Apple Silicon, según el aviso del autor.
- GPU recomendadas: A100 o H100 para BF16 en producción; RTX 4090/3090 para BF16 ajustado; RTX 3060/4060 o Mac con memoria unificada para GGUF Q4/Q5.
- Cabe en GPU de consumo mediante GGUF; el repo BF16 no cabe en GPUs de 8 GB.
- Opciones de despliegue: transformers, vLLM, SGLang (repo BF16); llama.cpp, Ollama y llama-server con `mmproj-F16` para visión (repo GGUF).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Multimodal | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-Uncensored | 9,41 B | no disponible | Apache-2.0 | Sí | Abliterado, 0% rechazo declarado |
| Qwen/Qwen3.5-9B (base) | ~9 B | no disponible | Apache-2.0 (según base) | Sí | Modelo original con rechazos |
| Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF | ~9 B | no disponible | Apache-2.0 | Sí | Variante del mismo autor orientada a GUI (ScreenSpot-v2 94,42%) |
| Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF | ~9 B | no disponible | Apache-2.0 | Sí | Variante del mismo autor orientada a agente de código (10/10 tool-call JSON) |

No se dispone de datos de benchmarks del modelo base ni de las variantes Jumping en la información proporcionada para una comparación numérica directa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y marcados como `verified: false`; no han sido auditados de forma independiente.
- La abliteración elimina rechazos, lo que implica que el modelo puede generar contenido dañino, ilegal o inexacto sin filtro; requiere moderación externa en producción.
- Riesgo de alucinación inherente a los modelos de 9B, no mitigado por la abliteración.
- No se documentan los idiomas soportados; el comportamiento multilingüe no está garantizado más allá de lo que herede del base.
- Longitud de contexto no disponible en la información proporcionada; conviene consultar la model card del base Qwen3.5-9B.
- El autor marca este release como "archived earlier 9B release" y recomienda las variantes Jumping para nuevos despliegues en GPU de 6–12 GB.
- Aunque la licencia es Apache-2.0, el uso comercial de un modelo sin filtros de rechazo puede conllevar obligaciones legales según jurisdicción y caso de uso.
- El repositorio está en BF16 (18,9 GB); para despliegue en consumer conviene usar la versión GGUF, que puede introducir pérdida adicional de precisión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored
- Versión GGUF: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante Omni (GUI): https://huggingface.co/master-is-six/Jumping-Omni-Qwen3.5-9B-Uncensored-GGUF
- Variante Coder Agent: https://huggingface.co/master-is-six/Jumping-Coder-Agent-Qwen3.5-9B-Uncensored-GGUF
- Colección completa: https://huggingface.co/collections/master-is-six/gguf-ss-6b15a8d88661322c185ab9df
- Perfil del autor: https://huggingface.co/master-is-six
- Logs de evaluación: https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored/tree/main/.eval_results y https://huggingface.co/master-is-six/Qwen3.5-9B-Uncensored/tree/main/eval_artifacts

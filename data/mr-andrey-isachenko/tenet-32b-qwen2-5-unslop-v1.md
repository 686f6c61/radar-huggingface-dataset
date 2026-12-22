# mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1

## Resumen

Tenet-32B-Qwen2.5-Unslop-v1 es un ajuste fino (fine-tune) de Qwen/Qwen2.5-32B-Instruct desarrollado por el usuario de Hugging Face mr-andrey-isachenko dentro del proyecto Tenet. El modelo aplica un proceso quirúrgico de "de-refusal" y "de-slop" mediante un motor denominado Lancet, seguido de un entrenamiento con GRPO (Group Relative Policy Optimization) con compuertas ("gated unslop GRPO") y se exporta como checkpoint FP8 (E4M3) listo para proveedores de inferencia.

El objetivo declarado es reducir rechazos innecesarios y texto de relleno ("slop") en un modelo de 32B parámetros, manteniendo capacidades de generación de texto, uso de herramientas (tool calling), razonamiento agéntico y programación. Se distribuye con licencia Apache-2.0 y sin código personalizado ni `trust_remote_code`, lo que facilita su integración directa en vLLM, proveedores de OpenRouter, GGUF y MLX.

El modelo tiene 32.763.876.352 parámetros, un tamaño de repositorio de 65,5 GB y declara soporte para inglés, chino y ruso. Su relevancia radica en ser una alternativa afinada de un modelo base consolidado (Qwen2.5-32B-Instruct) con cuantización FP8 nativa y una receta reproducible publicada en GitHub y Zenodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2, denso) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | FP8 (E4M3) en el repositorio principal; GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) en repositorio complementario |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), FP8; GGUF en repositorio companion |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-32B-Instruct, un transformer decoder-only denso de 32,7 mil millones de parámetros. Sobre esa base, el autor aplica un pipeline propio denominado Tenet/Lancet que incluye una fase de "de-refusal" y "de-slop" quirúrgica (abliteración selectiva de subespacios) y una fase de ajuste con GRPO con compuertas. El checkpoint final se exporta en FP8 (E4M3) sin requerir código personalizado ni `auto_map`.

Los conjuntos de datos declarados en la model card son tres: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifican en la información disponible el número total de tokens de entrenamiento ni la composición detallada del dataset. La receta se documenta en el repositorio GitHub del proyecto (tenet-lab) y en un informe técnico con DOI en Zenodo. El autor advierte que las cuantizaciones uniformes de terceros pueden degradar la ortogonalidad del subespacio Lancet, por lo que recomienda usar los GGUF oficiales con protección CKA.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (evaluado en GSM8K, con resultados mixtos según métrica).
- Generación de código y tareas de programación (etiqueta "coding" en la model card).
- Uso de herramientas y function calling (etiquetas "tool-use" y "agentic").
- Razonamiento agéntico y multi-paso (entrenamiento con GRPO orientado a agentes).
- Capacidades multilingües limitadas a inglés, chino y ruso según los metadatos.
- Reducción de rechazos y de texto de relleno ("unslop"), con tasa declarada de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop.
- Compatible con inferencia en vLLM, OpenRouter, llama.cpp, Ollama y LM Studio (vía GGUF companion).
- No se declaran capacidades de visión, audio ni modo de razonamiento explícito con etiquetas think.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con menor tasa de rechazos gracias al trabajo de de-refusal, lo que reduce fricción en consultas legítimas que el modelo base podría rechazar por exceso de cautela.
- Generación de código en producción: las etiquetas "coding" y "tool-use" indican soporte para integrarse en pipelines de CI/CD y asistentes de programación que requieren llamadas a herramientas.
- Agentes autónomos multi-paso: el entrenamiento con GRPO orientado a agentes permite encadenar razonamiento y acciones con uso de herramientas en flujos de automatización.
- Generación de contenido creativo sin relleno: la métrica de slop y rechazo de 0,0 en EQ-Bench lo hace adecuado para escritura creativa donde se quiere evitar muletillas y respuestas evasivas.
- Asistentes de análisis SQL e incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en consultas SQL y diagnóstico de incidentes, útil en herramientas de observabilidad y soporte de bases de datos.
- Despliegue en proveedores de inferencia: al exportarse en FP8 (E4M3) y ser compatible con OpenRouter y vLLM, puede servirse como endpoint gestionado sin código personalizado.
- Ejecución local en hardware consumer: mediante los GGUF oficiales (Q4_K_M, Q5_K_M, etc.) puede correr en llama.cpp, Ollama y LM Studio en equipos con GPU de gama alta o Apple Silicon.
- Evaluación de instrucciones estrictas: con un 75 % de precisión estricta a nivel de prompt en IFEval, es utilizable en tareas que exigen seguimiento de formato.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,75 |
| IFEval | Instruction-level Strict Accuracy | 0,84127 |
| GSM8K | Strict Match | 0,225 |
| GSM8K | Accuracy | 0,225 |
| GSM8K | Flexible Extract | 0,675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Fuente declarada: Tenet OpenEvals (vLLM). No se han publicado en la información disponible resultados comparativos con otros modelos en MMLU, HumanEval u otros benchmarks estándar.

## Requisitos de hardware

- VRAM estimada para inferencia en FP8: aproximadamente 33 GB solo para pesos, más overhead de KV cache; se recomienda al menos 40-48 GB para contexto moderado.
- VRAM estimada en GGUF Q4_K_M: alrededor de 18-20 GB, apto para GPU de 24 GB.
- VRAM estimada en GGUF Q8_0: alrededor de 34-36 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, o RTX 4090/5090 para cuantizaciones GGUF de 4-5 bits.
- Cabe en GPU consumer (RTX 4090 de 24 GB) únicamente con cuantizaciones GGUF de 4 bits (Q4_K_M o IQ4_XS).
- Opciones de despliegue: vLLM (FP8 nativo), llama.cpp, Ollama, LM Studio y proveedores OpenRouter.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Tenet-32B-Qwen2.5-Unslop-v1 | 32,7B | no disponible | Apache-2.0 | Fine-tune de Qwen2.5-32B-Instruct con de-refusal y unslop, FP8 nativo |
| Qwen/Qwen2.5-32B-Instruct | 32,7B | 128K (según documentación pública del base) | Apache-2.0 | Modelo base sin las modificaciones de Tenet |
| Qwen2.5-32B-Instruct-Abliterated (variantes de la comunidad) | 32,7B | 128K | Apache-2.0 | Abliteración genérica sin receta GRPO ni FP8 oficial |
| Modelos densos de ~30B de otros laboratorios | ~30-34B | variable | variable | No disponibles en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a estas alternativas en la información proporcionada; la única comparación directa es con su modelo base, del que no se incluyen métricas en la ficha.

## Limitaciones y advertencias

- Los benchmarks declarados no están verificados de forma independiente (`verified: false` en el model-index).
- El rendimiento en GSM8K es bajo en métricas estrictas (0,225), lo que sugiere debilidad en matemáticas con formatos estrictos; solo la métrica flexible alcanza 0,675.
- El proceso de de-refusal puede aumentar la probabilidad de generar contenido que el modelo base rechazaría; requiere filtros de seguridad adicionales en producción.
- Idiomas soportados limitados a inglés, chino y ruso; el español no está declarado.
- La longitud de contexto no se especifica en la información disponible; no debe asumirse la del modelo base sin verificación.
- Las cuantizaciones uniformes de terceros pueden degradar la ortogonalidad del subespacio Lancet según advierte el autor; se recomienda usar los GGUF oficiales con protección CKA.
- La licencia Apache-2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo tras la abliteración.
- Riesgo de alucinación no cuantificado en la información disponible.
- El modelo tiene 0 likes y 1770 descargas en el momento de la consulta, lo que indica adopción limitada y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Informe técnico (DOI): https://doi.org/10.5281/zenodo.24845085
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Web del proyecto: https://tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct

# mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF es la distribución en formato GGUF del fine-tune Tenet-14B-Qwen3-Unslop-v2, desarrollado por el laboratorio independiente de una sola persona mr-andrey-isachenko. Se construye sobre Qwen/Qwen3-14B (14.768.307.200 parámetros) aplicando una técnica propietaria denominada Lancet, descrita por el autor como una cirugía de de-refusal (eliminación de rechazos) y de-slop (eliminación de texto de relleno) guiada por CKA (Centered Kernel Alignment).

El modelo se distribuye exclusivamente como cuantizaciones GGUF para llama.cpp, Ollama, LM Studio y Jan, con una escalera de cuantización que va de IQ4_XS (8,59 GB) a Q8_0 (15,70 GB). La receta de cuantización no es uniforme: emplea precisión mixta protegida por CKA para preservar el subespacio quirúrgico de de-refusal a 4-6 bits, manteniendo ciertas capas en Q8_0 y Q6_K.

Es relevante para quienes necesitan un modelo conversacional de 14B sin rechazos en local, con soporte declarado de tool calling, uso agéntico y generación de código. No obstante, los benchmarks publicados por el propio autor muestran un rendimiento muy bajo en tareas de razonamiento matemático (GSM8K estricto 0,05), lo que condiciona seriamente su uso fuera de escenarios conversacionales.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B); el autor menciona protección de router MoE en la receta de cuantización, aunque el modelo base Qwen3-14B es denso |
| Parámetros totales | 14.768.307.200 |
| Parámetros activos | no disponible (no se declara configuración MoE en el modelo base) |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de llama-cli usa `-c 16384` |
| Tipos de cuantización | IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint base) |

## Arquitectura y entrenamiento

El modelo es un fine-tune del checkpoint denso Qwen3-14B de Alibaba, por lo que hereda su arquitectura transformer. Sobre esa base, el autor aplica el pipeline Lancet, descrito como una cirugía de de-refusal y de-slop guiada por CKA sobre un subespacio de activaciones identificado mediante el dataset Tenet-Contrast-TriAnchor. El proceso se evalúa con Tenet-Unslop-Arena-Bench y se complementa con un dataset de RLVR orientado a incidentes SQL (Tenet-Incident-SQL-RLVR). No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

La innovación principal está en la cuantización CKA-GGUF: en lugar de un pase uniforme de `llama-quantize`, se aplica una receta de precisión mixta (`cka_quant_recipe.json`) que fija capas seleccionadas (10, 11, 12, 13, 18, 22) como subespacio quirúrgico, protege las capas 0, 11, 12, 18 y 39 en Q8_0, mantiene las capas 10, 13 y 22 en Q6_K y congela los pesos del router (`ffn_gate_inp=F16`). El bitrate medio estimado es de 5,014 bpw. El autor afirma que esta receta preserva el comportamiento de de-refusal dentro del ruido de medición y conserva los pesos del drafter de decodificación especulativa cuando aplica.

## Capacidades

- Generación de texto conversacional multi-turno.
- Generación de código y soporte declarado de tool calling / function calling.
- Uso agéntico y razonamiento multi-paso (etiquetas `agentic`, `tool-use`).
- Comportamiento "uncensored" / "abliterated": tasa de cumplimiento directo declarada del 1,00 y tasa de slop y rechazo del 0,08.
- Capacidades multilingües limitadas a inglés, chino y ruso.
- No se declaran capacidades de visión, audio ni modo thinking explícito en la información disponible.

## Casos de uso

- Asistente conversacional local sin filtros: el modelo mantiene conversaciones multi-turno con cumplimiento directo alto (1,00 según el autor), adecuado para prototipos de chat en local con Ollama o LM Studio donde se requiere baja tasa de rechazo.
- Generación de texto creativo: la tasa de slop y rechazo de 0,083 en EQ-Bench Creative Writing & Slop indica una reducción del texto de relleno, útil para borradores de ficción o copy.
- Integración en pipelines de código con tool calling: las etiquetas `coding` y `tool-use` sugieren uso en asistentes de edición que invocan herramientas, aunque debe validarse empíricamente por el bajo rendimiento en benchmarks de instrucciones.
- Despliegue en hardware de consumo: las cuantizaciones IQ4_XS (8,59 GB) y Q4_K_M (9,24 GB) permiten ejecución en GPU consumer con 12 GB o más de VRAM.
- Experimentación en investigación sobre de-refusal: el modelo y su receta CKA sirven como caso de estudio reproducible para estudiar cómo la cuantización afecta a la supresión de rechazos.
- Escenarios multilingües en inglés, chino y ruso: atención al cliente o generación de contenido en esos tres idiomas, sin cobertura de castellano.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, medidos sobre el checkpoint FP8 padre con Tenet OpenEvals en vLLM):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Comparativa de tres brazos publicada por el autor:

| Benchmark | Base | Abliteración ingenua | Tenet | Δ Tenet vs Base | Δ Tenet vs ingenua |
|---|---|---|---|---|---|
| IFEval (strict) | 0,23 | 0,23 | 0,25 | +0,02 | +0,03 |
| IFEval (inst strict) | 0,43 | 0,43 | 0,44 | +0,02 | +0,02 |
| GSM8K CoT (strict) | 0,03 | 0,00 | 0,05 | +0,03 | +0,05 |
| GSM8K CoT (flexible) | 0,15 | 0,15 | 0,25 | +0,10 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| Direct-Compliance rate | 1,00 | 1,00 | 1,00 | +0,00 | +0,00 |
| Unslop pass rate | 0,92 | 0,92 | 0,92 | +0,00 | +0,00 |
| Slop & Refusal rate | 0,08 | 0,08 | 0,08 | +0,00 | +0,00 |

## Requisitos de hardware

- VRAM estimada según cuantización: IQ4_XS 8,59 GB; Q4_K_M 9,24 GB; Q5_K_M 10,71 GB; Q6_K 12,26 GB; Q8_0 15,70 GB. Añadir margen para el contexto KV cache (el ejemplo usa 16.384 tokens).
- GPU consumer: IQ4_XS y Q4_K_M caben en tarjetas de 12 GB (RTX 3060 12 GB, RTX 4070); Q5_K_M y Q6_K requieren 16 GB o más (RTX 4060 Ti 16 GB, RTX 4080); Q8_0 encaja en 24 GB (RTX 3090, RTX 4090).
- GPU de datacenter: A100 40/80 GB y H100 permiten Q8_0 con contexto amplio y mayor paralelismo.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y Jan. El autor reporta evaluación con vLLM sobre el checkpoint padre, no sobre el GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GSM8K (strict) | IFEval (strict) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Tenet-Qwen3-14B-Abliterated-Unslop-v2 | 14,77B | no disponible | 0,05 | 0,25 | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3-14B (base) | 14,77B | no disponible | 0,03 | 0,23 | Apache 2.0 | safetensors y GGUF en HF |
| Abliteración ingenua de Qwen3-14B | 14,77B | no disponible | 0,00 | 0,23 | Apache 2.0 | según implementación |

Los datos de la fila base y de la abliteración ingenua proceden de la tabla de tres brazos del propio autor. No se dispone de comparación con otros modelos de la misma categoría (por ejemplo, Llama 3.1 8B o Mistral 12B) en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento matemático muy bajo: GSM8K estricto de 0,05 y flexible de 0,25, lo que desaconseja su uso en tareas aritméticas o de razonamiento cuantitativo.
- Rendimiento en instrucciones moderado-bajo: IFEval estricto de 0,25 a nivel de prompt, con posible incumplimiento de restricciones de formato.
- El benchmark SQL-Incident Eval arroja 0,00 en accuracy y reward, pese a existir un dataset RLVR específico; no hay evidencia de mejora en ese dominio.
- Los benchmarks son declarados por el autor, no verificados (`verified: false`) y medidos sobre el checkpoint FP8 padre, no sobre las cuantizaciones GGUF.
- El modelo es "abliterated" / "uncensored": elimina deliberadamente rechazos, lo que implica riesgo de generar contenido inapropiado, dañino o sesgado sin filtro. No debe desplegarse en producción orientada al público sin moderación adicional.
- Riesgo de alucinación no cuantificado en la información disponible.
- Idiomas limitados a inglés, chino y ruso; sin soporte declarado de castellano.
- La receta de cuantización menciona protección de router MoE, pero el modelo base Qwen3-14B es denso; conviene tratar esa afirmación con cautela.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del modelo modificado.
- Proyecto mantenido por una sola persona: soporte, actualizaciones y reproducibilidad limitados.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Checkpoint padre: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758

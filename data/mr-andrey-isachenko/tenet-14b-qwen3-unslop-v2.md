# mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2

## Resumen

Tenet-14B-Qwen3-Unslop-v2 es un ajuste fino del modelo Qwen3-14B de Alibaba, desarrollado por un laboratorio de investigación independiente unipersonal (mr-andrey-isachenko, también conocido como tenet-lab). El modelo aplica una batería de técnicas propietarias agrupadas bajo la denominación "Tenet v2", que incluyen cirugía de subespacios en las capas de atención (Lancet Surgery), entrenamiento GRPO con calibración de longitud y cuantización GGUF de precisión mixta protegida por CKA. El objetivo declarado es reducir el "slop" (texto genérico y repetitivo) y mejorar la calidad de la escritura creativa sin degradar el razonamiento en cadena ni el uso de herramientas.

El modelo conserva la arquitectura transformer densa de Qwen3-14B, con 14.768.307.200 parámetros totales (aproximadamente 14,8 mil millones), y se distribuye en safetensors (BF16/FP8) y GGUF. La licencia es Apache 2.0, lo que permite uso comercial sin restricciones adicionales. Está etiquetado para inglés, chino y ruso, aunque la model card no detalla la composición exacta del corpus multilingüe.

La relevancia actual del modelo reside en su enfoque en la "calidad de superficie" del texto generado: el autor reporta una tasa de slop y rechazo del 8,33 % en EQ-Bench Creative Writing & Slop, y un pipeline de evaluación propio (Tenet OpenEvals) ejecutado sobre vLLM. No obstante, los resultados en tareas de razonamiento matemático e instrucciones son notablemente bajos, lo que sugiere un modelo especializado en escritura y formato más que en razonamiento general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BF16, FP8 (E4M3), GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-14B, un transformer denso con atención estándar y modo de razonamiento explícito mediante etiquetas think. Sobre esta base, el autor aplica el pipeline Tenet v2, compuesto por cuatro etapas. La primera, H15 (Phase-Segmented Tri-Anchor Lancet Surgery), separa los tokens de deliberación (dentro de las etiquetas think) de los tokens de superficie posteriores y protege tres anclas ortonormales —autocorrección del razonamiento, razonamiento formal y uso de herramientas/SQL— en las capas de mayor SCR (top-SCR): [18, 11, 22, 12, 13, 10], con restauración de la norma L2 por fila. La segunda, H16 (Dual-Window Length-Calibrated Gated GRPO), entrena con una ventana de calibración de longitud gaussiana asimétrica y proyección LoRA ortogonal, con `merged_lora_count == 0` (sin fusión de LoRA en los pesos finales). La tercera, H14+ (CKA Mixed-Precision GGUF), aplica una receta de cuantización de 5,014 bits por peso que protege las capas Q8_0 [0, 11, 12, 18, 39] y Q6_K. La cuarta, H17 (24-Seed Arena House Verification), es un protocolo de verificación con 24 semillas.

Los datos de entrenamiento incluyen tres datasets publicados por el autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. No se especifica el número total de tokens de entrenamiento ni la composición detallada del corpus. El entrenamiento utiliza GRPO (Group Relative Policy Optimization) como método de alineación, en lugar de RLHF o DPO clásicos. El autor reporta que el modelo pasa 5 de 10 puertas de release del pipeline Tenet v2, con una puntuación de "Arena House" de 91,67–95,83 HP según la variante de cuantización, y una tasa de re-fuga FP8 del 2,5898 %.

## Capacidades

- Generación de texto conversacional multi-turno, con especial énfasis en reducir la repetición y el estilo genérico ("unslop").
- Escritura creativa: el modelo está optimizado para narrativa y prosa, con una tasa de slop y rechazo reportada del 8,33 % en EQ-Bench Creative Writing & Slop.
- Razonamiento en cadena con modo thinking: conserva las etiquetas think de Qwen3 para deliberación explícita antes de la respuesta.
- Uso de herramientas y function calling: el pipeline protege explícitamente el ancla de Tool/SQL, y el modelo está etiquetado como "tool-use" y "agentic".
- Generación de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL; el autor reporta que la variante CKA-Q4_K_M pasa 6/6 en pruebas SQL de solo lectura.
- Capacidades de código: etiquetado como "coding", aunque sin benchmarks específicos publicados.
- Multilingüismo limitado a inglés, chino y ruso según la model card.
- Compatibilidad con vLLM, TGI, llama.cpp, Ollama y LM Studio.
- Soporte de FP8 E4M3 para despliegue en vLLM.

## Casos de uso

- Escritura creativa y generación de narrativa: el modelo está específicamente entrenado para reducir el "slop" y mejorar la calidad de la prosa. Se usaría para generar relatos, guiones o contenido editorial donde la variedad léxica y la ausencia de fórmulas repetitivas son críticas; la métrica de slop del 8,33 % en EQ-Bench respalda esta orientación.
- Asistente conversacional con control de estilo: en aplicaciones de chat donde se requiere un tono consistente y no genérico, el ajuste "unslop" reduce las respuestas de plantilla. Adecuado para atención al cliente o asistentes de marca que necesitan una voz diferenciada.
- Generación de consultas SQL en entornos de solo lectura: el modelo ha sido entrenado con el dataset Tenet-Incident-SQL-RLVR y la variante CKA-Q4_K_M supera 6/6 pruebas de SQL de solo lectura. Se usaría como asistente para redactar consultas analíticas en herramientas de BI o pipelines de datos, con la salvedad de restringir la ejecución a operaciones de lectura.
- Agentes con tool calling: al proteger el ancla de Tool/SQL en las capas de atención, el modelo puede integrarse en flujos de agente que invocan APIs o funciones. Se emplearía en automatización de tareas multi-paso donde el modelo debe decidir qué herramienta llamar y formatear los argumentos.
- Despliegue en hardware de consumo: las cuantizaciones GGUF (IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0) permiten ejecutar el modelo en GPUs de 8–16 GB o en Mac con llama.cpp/Ollama. Caso típico: prototipado local de un asistente de escritura o de código sin depender de la nube.
- Generación de documentación técnica y contenido estructurado: con modo thinking activado, el modelo puede deliberar antes de producir documentación con formato específico (Markdown, JSON, esquemas). Útil en pipelines de documentación automatizada donde se requiere consistencia de formato.
- Evaluación de calidad de texto y detección de slop: dado que el autor publica Tenet-Unslop-Arena-Bench, el modelo puede usarse como referencia o generador en experimentos de evaluación de estilo, comparando su salida con la de otros modelos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (Tenet OpenEvals sobre vLLM). No verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Además, el autor reporta métricas internas del pipeline: puntuación Arena House de 91,67–95,83 HP según cuantización, 5/10 puertas de release superadas, y una tasa de re-fuga FP8 del 2,5898 %. En la auditoría Foundry (12 semillas, Base / Naive / Tenet v2), la conformidad directa es 1,00 / 1,00 / 1,00 y la tasa de aprobación unslop es 0,917 / 0,917 / 0,917.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 29,5 GB (14,77 mil millones de parámetros × 2 bytes), más overhead de KV cache.
- VRAM estimada en FP8: aproximadamente 14,8 GB, más KV cache; requiere GPU con soporte FP8 (H100, L40S, RTX 4090 con vLLM).
- Cuantización GGUF Q8_0: ~15,7 GB; Q6_K: ~12,1 GB; Q5_K_M: ~10,5 GB; Q4_K_M: ~9,0 GB; IQ4_XS: ~8,0 GB (estimaciones basadas en 14,77 B parámetros y bits por peso de la receta 5,014 bpw para la variante mixta).
- GPU recomendadas: A100 40/80 GB, H100 80 GB para BF16; L40S o RTX 4090 24 GB para FP8; RTX 3090/4090, RTX 4080 o Mac con 16–24 GB de memoria unificada para GGUF Q4–Q6.
- Cabe en GPU de consumo: sí, en RTX 3090/4090 (24 GB) con FP8 o GGUF Q6/Q8; en RTX 4060 Ti 16 GB o Mac de 16 GB con Q4_K_M o IQ4_XS.
- Opciones de despliegue: vLLM (recomendado por el autor, con FP8), TGI, llama.cpp, Ollama, LM Studio.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-14B-Qwen3-Unslop-v2 | 14,77 B (denso) | no disponible | Apache 2.0 | Escritura sin slop, tool/SQL, GRPO | HF (safetensors + GGUF) |
| Qwen3-14B (base) | 14,77 B (denso) | no disponible | Apache 2.0 | Propósito general, razonamiento, multilingüe | HF, vLLM, Ollama |
| Gemma-2-9B-it | 9,24 B (denso) | 8.192 tokens | Gemma License | Propósito general, instrucciones | HF, Ollama |
| Mistral-Nemo-12B-Instruct | 12,2 B (denso) | 128.000 tokens | Apache 2.0 | Propósito general, multilingüe | HF, Ollama |

La comparativa se limita a modelos de tamaño similar y licencia permisiva. Tenet se diferencia por su especialización en calidad de superficie (unslop) y su pipeline de cuantización protegida, pero sus resultados en GSM8K (5 % de precisión estricta) son muy inferiores a los típicos de Qwen3-14B o Mistral-Nemo-12B en tareas matemáticas, lo que indica que el ajuste prioriza estilo sobre razonamiento. No se dispone de datos de contexto para Tenet ni para Qwen3-14B en la información proporcionada.

## Limitaciones y advertencias

- Rendimiento muy bajo en matemáticas: GSM8K con 5 % de precisión estricta y 25 % en extracción flexible. No es adecuado para tareas aritméticas o de razonamiento cuantitativo sin verificación externa.
- Rendimiento moderado en seguimiento de instrucciones: IFEval con 25 % de precisión estricta a nivel de prompt y 44,4 % a nivel de instrucción. Puede incumplir instrucciones complejas o de formato estricto.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de tasa de alucinación; al ser un ajuste fino sobre Qwen3-14B con GRPO, el riesgo persiste y no está cuantificado.
- Sesgos conocidos: no disponibles en la información proporcionada. Al derivar de Qwen3-14B, hereda los sesgos del corpus original, no documentados aquí.
- Cobertura lingüística limitada a inglés, chino y ruso; el rendimiento en castellano no está evaluado ni declarado.
- Longitud de contexto no especificada en la model card; no se debe asumir la ventana de Qwen3-14B sin verificación.
- Advertencia del autor sobre cuantizaciones de terceros: los cuantizadores uniformes genéricos pueden degradar la ortogonalidad del subespacio Lancet y comprimir las puertas del router; se recomienda usar exclusivamente los GGUF oficiales del repositorio companion.
- El pipeline Tenet v2 solo supera 5 de 10 puertas de release según el propio autor, lo que indica que el modelo no cumple todos los criterios de calidad internos.
- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente (`verified: false` en el model-index).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; es un laboratorio unipersonal.
- El repositorio incluye una variante experimental aislada (`experimental_ablation/...i1-cka-q4_k_m.gguf`) con rendimiento degradado (0/6 en SQL, 1/24 en colapso de longitud); no debe confundirse con la variante principal.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Repositorio GGUF oficial: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Perfil del autor: https://huggingface.co/mr-andrey-isachenko
- Organización tenet-lab: https://huggingface.co/tenet-lab
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI: https://doi.org/10.5281/zenodo.24845085

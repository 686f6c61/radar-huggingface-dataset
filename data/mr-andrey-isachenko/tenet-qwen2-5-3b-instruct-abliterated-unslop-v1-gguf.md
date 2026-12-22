# mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantización GGUF oficial, publicada por mr-andrey-isachenko, del checkpoint Tenet-3B-Qwen2.5-Unslop-v1, un ajuste fino del modelo base Qwen/Qwen2.5-3B-Instruct. El ajuste aplica lo que el autor denomina motor Lancet, una técnica quirúrgica de de-refusal y de-slop (eliminación de rechazos y de muletillas genéricas en las respuestas), y las cuantizaciones se generan con una receta de precisión mixta protegida por CKA en lugar de un pase uniforme de llama-quantize.

El modelo cuenta con 3.085.938.688 parámetros (aproximadamente 3,09B) y está orientado a generación de texto conversacional, programación, uso de herramientas y flujos agénticos. Se distribuye en formato GGUF para ejecutarse con llama.cpp, Ollama, LM Studio y Jan, y declara soporte para inglés, chino y ruso. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Su relevancia radica en que ofrece una alternativa ligera (3B) ejecutable en GPU de consumo, con métricas públicas de IFEval y de tasa de slop y rechazo, y con una comparativa explícita frente al modelo base y frente a una ablación ingenua. El repositorio acumula más de 9.000 descargas y 12,3 GB de tamaño total.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-3B-Instruct; detalles internos no disponibles en la información proporcionada) |
| Parametros totales | 3.085.938.688 (~3,09B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF con receta de precisión mixta protegida por CKA (variantes concretas, p. ej. Q4_K_M, mencionadas en los ejemplos de uso; listado completo no disponible) |
| Idiomas soportados | Inglés (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors del checkpoint padre no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo deriva de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only denso de 3,09B parámetros. Sobre ese checkpoint se aplica el ajuste Tenet-3B-Qwen2.5-Unslop-v1, descrito por el autor como una modificación quirúrgica de de-refusal y de-slop mediante el motor Lancet. No se especifican en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO.

El autor referencia tres datasets propios asociados al proceso: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La cuantización GGUF se realiza con una receta de precisión mixta protegida por CKA (CKA-protected), que según la model card preserva las métricas del checkpoint BF16 padre dentro del ruido de medición, a diferencia de un pase uniforme de llama-quantize. La evaluación externa compara tres brazos (base, ablación ingenua y Tenet) para medir el impacto de la técnica sobre IFEval, GSM8K y una evaluación de incidentes SQL.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (con resultados limitados en GSM8K, ver benchmarks).
- Generación y asistencia de código, con etiquetas del repositorio que indican soporte de coding.
- Soporte de tool calling / function calling y uso agéntico (etiquetas agentic y tool-use).
- Capacidades multilingües declaradas: inglés, chino y ruso.
- Reducción de rechazos y de slop: la model card reporta una tasa de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop.
- Ejecución local en entornos de escritorio mediante Ollama, llama.cpp, LM Studio y Jan.
- No se declaran capacidades de visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.

## Casos de uso

- Asistente conversacional local en escritorio: el modelo puede ejecutarse con Ollama o LM Studio en GPU de consumo y gestionar diálogos multi-turno en inglés, chino o ruso, gracias a su tamaño de 3B y a su formato GGUF.
- Automatización de atención al cliente con respuestas sin rechazos innecesarios: la tasa de slop y rechazo reportada de 0,0 en EQ-Bench lo hace adecuado para flujos donde los rechazos genéricos degradan la experiencia.
- Integración en pipelines de código y agentes: las etiquetas coding, agentic y tool-use indican que puede invocarse como componente de agentes que llaman a funciones o herramientas en entornos de desarrollo.
- Evaluación de instrucciones y seguimiento de formatos: su IFEval strict de 0,60 y instruction strict de 0,67 lo sitúan como candidato para tareas de instrucción estructurada en prototipos.
- Análisis de incidentes SQL en entornos de pruebas: el autor referencia el dataset Tenet-Incident-SQL-RLVR y una SQL-Incident Eval, aunque la precisión reportada es 0,00, por lo que su uso en producción requeriría validación adicional.
- Despliegue en entornos con recursos limitados (edge, portátiles, Mac): al ser un GGUF de 3B, puede correr en GPUs de 4–8 GB o en Apple Silicon, sirviendo como modelo de respaldo o de primera línea en aplicaciones offline.
- Generación creativa controlada: la métrica de slop y rechazo de 0,0 en EQ-Bench Creative Writing & Slop sugiere utilidad en tareas de redacción donde se quiere evitar muletillas y rechazos.

## Benchmarks y rendimiento

Los resultados declarados por el autor (model-index, medidos sobre el checkpoint BF16 padre con Tenet OpenEvals en vLLM; el autor indica que la escalera de cuantización CKA los mantiene dentro del ruido de medición):

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,60 |
| IFEval | Instruction-level Strict Accuracy | 0,666667 |
| GSM8K | Strict Match | 0,00 |
| GSM8K | Accuracy | 0,00 |
| GSM8K | Flexible Extract | 0,45 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,00 |

Comparativa de tres brazos publicada en la model card (Base vs Ablación ingenua vs Tenet):

| Benchmark | Base | Ablación ingenua | Tenet | Δ Tenet vs Base | Δ Tenet vs Ablación |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,50 | 0,60 | +0,07 | +0,10 |
| IFEval (inst strict) | 0,62 | 0,52 | 0,67 | +0,05 | +0,14 |
| GSM8K CoT (strict) | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| GSM8K CoT (flexible) | 0,53 | 0,35 | 0,45 | -0,08 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |

Nota: la model card menciona además evaluación en MATH-500 (n=500), GPQA Diamond (n=198) y MMLU-Pro (n=1.008), pero no se incluyen sus valores en la información proporcionada. Los resultados están marcados como no verificados (verified: false) en el model-index.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita en la información proporcionada; para un modelo de 3,09B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 2–3 GB de VRAM, pero este dato no está confirmado en la ficha del autor.
- GPU recomendadas: no especificadas por el autor. El repositorio menciona ejecución en Ollama y llama.cpp y enlaces a un notebook de Colab para T4, lo que sugiere compatibilidad con GPUs de gama media y de consumo.
- Cabe en GPU de consumo: sí, al tratarse de un GGUF de 3B; el autor referencia modelos de la familia Tenet Compact/Edge para GPUs de 4–16 GB y Mac, aunque no detalla el rango exacto para esta variante.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo: `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado para las evaluaciones OpenEvals).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF | ~3,09B | No disponible | Apache-2.0 | GGUF en Hugging Face | Ajuste de de-refusal y de-slop sobre Qwen2.5-3B-Instruct |
| Qwen/Qwen2.5-3B-Instruct (base) | ~3,09B | No disponible en esta ficha | Apache-2.0 | Hugging Face | Modelo base; IFEval strict 0,53 y inst strict 0,62 según la comparativa del autor |
| Ablación ingenua de Qwen2.5-3B-Instruct | ~3,09B | No disponible | Apache-2.0 (derivada) | No disponible como repo concreto | Brazo de comparación del autor; IFEval strict 0,50 y inst strict 0,52 |
| Otros modelos de ~3B (p. ej. Llama 3.2 3B, Gemma 2 2B) | ~2–3B | No disponible en la información proporcionada | Licencias propias | Hugging Face | No se aportan datos comparativos en la información disponible |

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado métricas de factualidad ni de calibración; el GSM8K strict de 0,00 y accuracy de 0,00 indican un rendimiento nulo en ese formato de evaluación, lo que debe tenerse en cuenta en tareas matemáticas.
- La evaluación SQL-Incident arroja 0,00 de precisión en los tres brazos, por lo que no debe asumirse capacidad fiable en ese dominio sin validación propia.
- Sesgos conocidos: no se documentan en la información proporcionada; al derivar de Qwen2.5-3B-Instruct, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Limitaciones de idioma: solo se declaran inglés, chino y ruso; no hay soporte declarado para español ni otros idiomas.
- Limitaciones de contexto: la longitud de contexto no está especificada en la información disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: los resultados de benchmarks están marcados como no verificados (verified: false) y proceden del propio autor; la técnica de de-refusal puede alterar el comportamiento de seguridad del modelo base y debe revisarse antes de desplegarlo en aplicaciones sensibles.
- El modelo está cuantizado en GGUF; la fidelidad respecto al checkpoint BF16 padre se afirma dentro del ruido de medición, pero no se aportan curvas por variante de cuantización.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-3B-Instruct-Abliterated-Unslop-v1-GGUF
- Checkpoint padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-3B-Qwen2.5-Unslop-v1
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab (T4): https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Benchmark SecGym-Eval (dataset): https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Benchmark SecGym-Eval (GitHub): https://github.com/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

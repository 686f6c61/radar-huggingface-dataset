# mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF es una cuantización GGUF oficial del modelo Tenet-12B-Nemo-Unslop-v1, un fine-tune del Mistral-Nemo-Instruct-2407 de Mistral AI. Lo desarrolla el usuario mr-andrey-isachenko dentro de su familia Tenet, y su objetivo es eliminar los rechazos excesivos y el "slop" (texto genérico de relleno) mediante un proceso quirúrgico de de-refusal y de-slop denominado Lancet, aplicado sobre el modelo base de 12.000 millones de parámetros.

El modelo mantiene la arquitectura transformer densa del Mistral-Nemo original, con 12.247.782.400 parámetros y una ventana de contexto de 128.000 tokens heredada del base (no se detalla explícitamente en la información disponible para este fine-tune, pero es la del modelo original). La cuantización se ha realizado con una receta de precisión mixta protegida por CKA (Centered Kernel Alignment) en lugar de un pase uniforme de llama-quantize, lo que según el autor preserva el rendimiento del checkpoint BF16 dentro del ruido de medición.

Es relevante ahora porque ofrece una alternativa Apache-2.0 lista para ejecutar en llama.cpp, Ollama, LM Studio o Jan, orientada a casos de uso conversacionales, de código, agénticos y de tool calling, con un enfoque explícito en reducir la tasa de rechazo y el texto de relleno, dos problemas habituales en modelos instructivos alineados de forma agresiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Mistral-Nemo-Instruct-2407) |
| Parametros totales | 12.247.782.400 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Mistral-Nemo, 128.000 tokens) |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (variantes Q4_K_M y otras del repo, 48,3 GB en total) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors en el checkpoint BF16 padre) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Mistral-Nemo-Instruct-2407, un transformer denso de 12.000 millones de parámetros con atención por grupos (GQA) y ventana de contexto larga. Sobre ese base se aplica un fine-tune denominado Tenet-12B-Nemo-Unslop-v1, que el autor describe como un proceso quirúrgico de de-refusal y de-slop mediante su motor Lancet. La información disponible no detalla el número de tokens de entrenamiento ni la composición completa del dataset, pero sí referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento con datos de contraste, evaluación de estilo y refuerzo con verificador (RLVR) sobre tareas SQL.

La innovación técnica destacable está en la cuantización: en lugar de un pase uniforme de llama-quantize, se emplea una receta de precisión mixta protegida por CKA. El autor afirma que la escalera de cuantización CKA conserva las puntuaciones del checkpoint BF16 dentro del ruido de medición, lo que permite reducir el tamaño de pesos sin degradar de forma apreciable el rendimiento. También se menciona una relación de cuantización con el base (base_model_relation: quantized) y la disponibilidad de un checkpoint BF16 padre separado.

## Capacidades

- Generación de texto conversacional multi-turno con estilo directo y baja tasa de rechazo.
- Razonamiento y matemáticas básicas (evaluado en GSM8K y MATH-500 según la model card).
- Generación de código y tareas de programación (etiqueta coding).
- Tool calling y function calling (etiquetas tool-use y agentic).
- Razonamiento agéntico multi-paso (etiqueta agentic).
- Capacidades multilingües limitadas a inglés, chino y ruso (etiquetas en, zh, ru).
- Reducción de "slop" y de rechazos: el autor reporta una tasa de slop y refusal de 0,0 en EQ-Bench Creative Writing & Slop.
- Soporte de etiquetas think según la model card (no se detalla el formato exacto).
- Compatible con endpoints de inferencia (tag endpoints_compatible).

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a la ventana heredada del base Mistral-Nemo, y su baja tasa de rechazo reduce las respuestas evasivas ante consultas legítimas.
- Generación de código en producción: soporta tool calling y puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar parches, con la ventaja de una licencia Apache-2.0 sin restricciones comerciales.
- Agentes autónomos multi-paso: las etiquetas agentic y tool-use indican que está ajustado para encadenar llamadas a herramientas y razonamiento intermedio, adecuado para orquestadores de tareas.
- Asistentes de análisis SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en consultas SQL y análisis de incidentes, útil para copilotos de bases de datos.
- Escritura creativa y generación de contenido: la tasa de slop y refusal de 0,0 en EQ-Bench lo hace adecuado para tareas creativas donde otros modelos alineados producen texto genérico o rechazan peticiones.
- Despliegue en local y edge: al estar en GGUF y ser compatible con Ollama, llama.cpp, LM Studio y Jan, puede ejecutarse en equipos de consumo para prototipado y uso personal.
- Evaluación de instrucciones y formato: con IFEval strict de 0,55 y instruction strict de 0,65, es utilizable en tareas de seguimiento de instrucciones estructuradas, aunque no es su punto fuerte.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (medidos sobre el checkpoint BF16 padre, 0-shot chat en IFEval n=541 y MATH-500 n=500, 5-shot GSM8K n=1.319, 0-shot GPQA Diamond n=198, 5-shot MMLU-Pro n=1.008; la escalera CKA retiene estos valores dentro del ruido de medición):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,55 |
| IFEval | Instruction-level Strict Accuracy | 0,650794 |
| GSM8K | Strict Match | 0,35 |
| GSM8K | Accuracy | 0,35 |
| GSM8K | Flexible Extract | 0,775 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Comparativa de tres brazos reportada por el autor (Base vs Naive Abliteration vs Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Δ Tenet vs Base | Δ Tenet vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0,53 | 0,60 | 0,55 | +0,03 | -0,05 |
| IFEval (inst strict) | 0,63 | 0,68 | no disponible (truncado en la informacion) | no disponible | no disponible |

No se han publicado en la información disponible resultados de MMLU, HumanEval ni MATH-500 numéricos, aunque se mencionan como parte del conjunto de evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repo GGUF ocupa 48,3 GB en total, por lo que una variante Q4_K_M de un modelo de 12B se sitúa típicamente en torno a 7-8 GB de VRAM, aunque el dato exacto por variante no está en la información proporcionada.
- GPU recomendadas: no disponibles en la información; por tamaño, cabría en RTX 4090 (24 GB) con holgura en cuantizaciones Q4-Q8, y en A100/H100 para el checkpoint BF16.
- Cabe en GPU de consumo: sí, en cuantizaciones GGUF de 4-8 bits, en tarjetas con 8-16 GB de VRAM (dato inferido del tamaño del modelo, no confirmado en la ficha).
- Opciones de despliegue: llama.cpp, Ollama (comando `ollama run hf.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio, Jan, y vLLM para el checkpoint BF16 (el autor usa vLLM en Tenet OpenEvals).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF | 12,25B | No disponible (base 128k) | Apache-2.0 | GGUF en HF, Ollama, llama.cpp | Fine-tune de-slop/de-refusal con cuantización CKA |
| mistralai/Mistral-Nemo-Instruct-2407 | 12,25B | 128.000 tokens | Apache-2.0 | BF16 en HF, GGUF comunitarios | Modelo base oficial de Mistral AI |
| Tenet-12B-Nemo-Unslop-v1 (BF16 padre) | 12,25B | No disponible | Apache-2.0 | BF16 en HF | Checkpoint sin cuantizar del mismo fine-tune |
| Naive Abliteration (variantes comunitarias) | 12,25B | 128.000 tokens | Apache-2.0 | GGUF comunitarios | Abliteración ingenua; el autor reporta peor IFEval que Tenet en algunos ejes |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, salvo los tres brazos Base/Naive/Tenet reportados por el propio autor.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al ser un fine-tune de de-refusal, puede producir respuestas menos filtradas que el base, con el riesgo asociado de contenido inapropiado.
- Riesgo de alucinación: no se reportan métricas de fidelidad; el GSM8K strict de 0,35 frente a flexible de 0,775 indica que el formato de respuesta matemática puede fallar aunque el razonamiento sea correcto.
- Limitaciones de contexto o idioma: solo se declaran en, zh y ru; no hay soporte declarado para español. La longitud de contexto no está confirmada en la ficha para este fine-tune.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor comercializa un "AppSec Pro Pack" y servicios asociados; conviene revisar los términos del ecosistema Tenet si se integra en producto.
- Caveats para producción: los benchmarks son declarados por el autor y marcados como no verificados (verified: false); la cuantización CKA es una receta propia no estándar, por lo que la reproducibilidad frente a llama-quantize estándar no está garantizada. El modelo tiene 0 likes y 5.242 descargas en el momento de la consulta, lo que indica adopción limitada.
- El fine-tune de de-refusal puede degradar el cumplimiento de políticas de seguridad en despliegues comerciales; se recomienda evaluar con conjuntos propios antes de producción.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Nemo-Instruct-2407-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Nemo-Instruct-2407
- Checkpoint BF16 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-12B-Nemo-Unslop-v1
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab 1-click: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Paper v4 DOI: https://doi.org/10.5281/zenodo.24945467
- Systems Report DOI: https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Coleccion HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac
- Foundry: https://foundry.tenet-lab.org
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

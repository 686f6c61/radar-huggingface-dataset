# mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF es la cuantizacion oficial en formato GGUF del checkpoint ajustado Tenet-14B-Qwen3-Unslop-v2, derivado de Qwen/Qwen3-14B. Lo publica el autor independiente mr-andrey-isachenko dentro de su proyecto Tenet Lab, que aplica un proceso quirurgico de "de-refusal" y "de-slop" sobre el modelo base mediante su motor Lancet, y despues cuantiza con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de llama-quantize.

El modelo conserva los 14.768.307.200 parametros del Qwen3-14B original (arquitectura transformer densa) y se distribuye como repositorio de 56,5 GB con multiples niveles de cuantizacion GGUF, pensados para ejecutarse en llama.cpp, Ollama, LM Studio y Jan. Su propuesta de valor es doble: eliminar los rechazos y el estilo "slop" (respuestas genericas y formulaicas) del modelo base manteniendo las capacidades de instrucciones, y ofrecer cuantizaciones que, segun el autor, preservan las metricas del checkpoint BF16 dentro del ruido de medida.

Es relevante ahora porque los modelos Qwen3 de 14B son un punto dulce para despliegue local en GPU de consumo (24 GB) y este fork se orienta explicitamente a casos conversacionales, de codigo, agenticos y de tool-use, con licencia Apache-2.0 y soporte multilingue en ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-14B) |
| Parametros totales | 14.768.307.200 (14,77B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA (niveles disponibles en el repo, p. ej. Q4_K_M) |
| Idiomas soportados | Ingles, chino, ruso (segun metadatos de la model card) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-14B, un transformer denso de 14,77 mil millones de parametros. Sobre ese checkpoint, el autor aplica su pipeline Tenet, que combina un ajuste fino quirurgico de "de-refusal" (abliteracion controlada) y "de-slop" con el motor Lancet, apoyado en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se empleo RLHF o DPO; solo referencia los datasets y el proceso.

La innovacion tecnica destacable esta en la cuantizacion: en lugar de un pase uniforme de llama-quantize, se usa una receta de precision mixta "CKA-protected" que, segun el autor, retiene las metricas del checkpoint BF16 dentro del ruido de medida. El proyecto incluye tambien kernels CUDA y Metal para MoE, adaptadores y benchmarks bajo Apache-2.0, aunque este modelo concreto es denso.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Reduccion de rechazos y de respuestas formulaicas ("slop") respecto al Qwen3-14B base, segun el autor.
- Soporte declarado de tool calling y function calling (tags agentic y tool-use).
- Uso en flujos agenticos y razonamiento multi-paso (tag agentic).
- Generacion de codigo (tag coding).
- Capacidad de seguir instrucciones, medida con IFEval.
- Razonamiento matematico basico (medido con GSM8K, con resultados bajos en la evaluacion del autor).
- Modo de razonamiento con etiquetas think heredado de Qwen3 (no confirmado explicitamente en la informacion proporcionada).
- Sin capacidades de vision ni audio documentadas.

## Casos de uso

- Atencion al cliente automatizada en ingles, chino o ruso: el modelo puede mantener conversaciones multi-turno sin los rechazos tipicos del modelo base, lo que reduce friccion en dominios sensibles; la longitud exacta de contexto no esta documentada, por lo que conviene validarla antes de produccion.
- Asistentes de codigo en local: al soportar tool calling y estar disponible en GGUF, puede integrarse en editores y pipelines de CI/CD para sugerencias y generacion de codigo sin salir del entorno del desarrollador.
- Agentes con llamadas a herramientas: los tags agentic y tool-use indican que el modelo esta orientado a orquestar funciones externas; se usaria como cerebro de agentes que consultan APIs o bases de datos.
- Despliegue en equipos de consumo con Ollama o LM Studio: la cuantizacion Q4_K_M permite ejecutarlo en GPU de 24 GB (p. ej. RTX 4090) o en Mac con memoria unificada, ideal para prototipado y evaluacion local.
- Generacion de texto creativo y conversacional: el benchmark EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0,083, lo que lo hace adecuado para tareas de escritura donde se quiere evitar el estilo generico.
- Evaluacion de tecnicas de abliteracion y cuantizacion: el modelo sirve como caso de estudio reproducible para investigadores que comparan abliteracion ingenua frente a Tenet, con benchmarks publicados.
- Pipelines de datos sinteticos multilingues: al cubrir ingles, chino y ruso, puede generar datos de entrenamiento o aumentacion en esos idiomas.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index, sin verificar):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,25 |
| IFEval | Instruction-level Strict Accuracy | 0,444444 |
| GSM8K | Strict Match | 0,05 |
| GSM8K | Accuracy | 0,05 |
| GSM8K | Flexible Extract | 0,25 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,083333 |

Comparativa de tres brazos publicada en la model card (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Naive Abliteration | Tenet | Delta vs Base | Delta vs Naive |
|---|---|---|---|---|---|
| IFEval (strict) | 0,23 | 0,23 | 0,25 | +0,02 | +0,03 |
| IFEval (inst strict) | 0,43 | 0,43 | 0,44 | +0,02 | +0,02 |
| GSM8K CoT (strict) | 0,03 | 0,00 | 0,05 | +0,03 | +0,05 |
| GSM8K CoT (flexible) | 0,15 | 0,15 | 0,25 | +0,10 | +0,10 |
| SQL-Incident Eval accuracy | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |
| SQL-Incident mean reward | 0,00 | 0,00 | 0,00 | +0,00 | +0,00 |

Nota: los resultados de GSM8K son muy bajos en terminos absolutos (5 % de accuracy estricta), lo que sugiere que el ajuste degrada o no mejora el razonamiento matematico. El autor indica que las puntuaciones se midieron sobre el checkpoint BF16 padre y que la escalera de cuantizacion CKA las retiene dentro del ruido de medida.

## Requisitos de hardware

- VRAM estimada para inferencia: en Q4_K_M, aproximadamente 8-10 GB para los pesos mas overhead de contexto; en Q8_0, en torno a 15-16 GB; en BF16/FP16, unos 30 GB.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M a Q8_0 con contexto amplio; A100 40/80 GB o H100 para BF16 y contexto largo.
- Cabe en GPU de consumo: si, en tarjetas de 24 GB (RTX 3090/4090) con cuantizaciones Q4_K_M o Q5_K_M; en tarjetas de 16 GB con Q4 y contexto reducido.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan; el autor menciona evaluaciones con vLLM sobre el checkpoint BF16 padre.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF | 14,77B | No disponible | Apache-2.0 | GGUF | Fork de Qwen3-14B con de-refusal y de-slop; cuantizacion CKA |
| Qwen/Qwen3-14B (base) | 14,77B | No disponible | Apache-2.0 | Safetensors, GGUF | Modelo original; mayor tasa de rechazos y slop segun el autor |
| Abliteracion ingenua de Qwen3-14B | 14,77B | No disponible | Apache-2.0 | GGUF | Referencia del autor; peor en IFEval y GSM8K que Tenet |

No se dispone de datos de benchmarks de terceros ni de otros forks comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados (`verified: false`); deben tomarse con cautela.
- El proceso de abliteracion puede degradar capacidades: el rendimiento en GSM8K es muy bajo (5 % de accuracy estricta) y el SQL-Incident Eval da 0,00 en todos los brazos, lo que indica fallos en tareas de razonamiento estructurado.
- La eliminacion de rechazos implica que el modelo puede generar contenido que el Qwen3-14B base rechazaria; es responsabilidad del despliegue aplicar filtros y politicas de uso.
- La longitud de contexto no esta documentada en la informacion proporcionada; no asumir la del Qwen3-14B base sin verificar.
- Idiomas soportados limitados a ingles, chino y ruso segun la model card; el espanol no figura como idioma declarado.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados pueden tener condiciones adicionales que conviene revisar.
- El repositorio ocupa 56,5 GB por incluir multiples cuantizaciones; descargar solo el archivo necesario.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3-14B-Abliterated-Unslop-v2-GGUF
- Checkpoint BF16 padre: https://huggingface.co/mr-andrey-isachenko/Tenet-14B-Qwen3-Unslop-v2
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

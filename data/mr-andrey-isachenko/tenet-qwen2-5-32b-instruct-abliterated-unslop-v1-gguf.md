# mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF

## Resumen

Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF es una cuantización oficial en formato GGUF de Tenet-32B-Qwen2.5-Unslop-v1, un fine-tune del modelo Qwen/Qwen2.5-32B-Instruct realizado por mr-andrey-isachenko (proyecto Tenet Lab) mediante su motor "Lancet". El objetivo declarado es eliminar rechazos innecesarios y el estilo de escritura "slop" (clichés, muletillas, respuestas genéricas) preservando las capacidades conversacionales, de código, agénticas y de uso de herramientas del modelo base.

Se distribuye exclusivamente como cuantizaciones GGUF con una receta de precisión mixta "CKA-protected" en lugar de un pase uniforme de `llama-quantize`, pensada para ejecutarse en llama.cpp, Ollama, LM Studio y Jan. Con 32.763.876.352 parámetros y licencia Apache-2.0, es relevante para quien necesite un modelo de ~33B sin filtros de rechazo excesivos, ejecutable en equipos con GPU de 24 GB o más mediante cuantizaciones de 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen2.5-32B-Instruct; detalles internos no disponibles) |
| Parametros totales | 32.763.876.352 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF con receta mixta "CKA-protected"; se menciona explícitamente Q4_K_M |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (tamaño del repo: 123,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-32B-Instruct y se somete a un proceso de "abliteration" y "unslop" mediante el motor Lancet del proyecto Tenet. La model card describe el resultado como un "surgical de-refusal / de-slop fine-tune", es decir, una modificación dirigida para reducir rechazos y eliminar patrones de escritura repetitivos o genéricos. No se detalla la arquitectura interna más allá de la del modelo base, ni el número de tokens de entrenamiento.

En cuanto a datos, el autor referencia tres conjuntos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Este último sugiere entrenamiento con RLVR (reinforcement learning con verificación) sobre tareas de SQL e incidentes. La cuantización se realiza con una receta de precisión mixta protegida por CKA (análisis de kernel centrado), que según el autor conserva las métricas del checkpoint BF16 padre dentro del ruido de medición, a diferencia de una cuantización uniforme estándar. No se indica si hubo RLHF o DPO en el proceso.

## Capacidades

- Generación de texto conversacional en inglés, chino y ruso.
- Programación y generación de código (etiqueta "coding" en el modelo).
- Uso de herramientas y function calling (etiqueta "tool-use").
- Flujos agénticos y razonamiento multi-paso (etiqueta "agentic").
- Reducción de rechazos y de estilo "slop" en las respuestas, según el propósito declarado del fine-tune.
- Tareas de SQL e incidentes, coherentes con el dataset Tenet-Incident-SQL-RLVR.
- No se documentan capacidades de visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente conversacional sin rechazos excesivos: el fine-tune está diseñado para responder a peticiones legítimas que el modelo base podría rechazar por exceso de cautela, manteniendo el formato conversacional de Qwen2.5-32B-Instruct.
- Generación de código en pipelines de desarrollo: con soporte de tool calling y etiqueta "coding", puede integrarse en flujos de autocompletado, revisión o generación de scripts ejecutados mediante llama.cpp u Ollama.
- Agentes multi-paso: la etiqueta "agentic" y el soporte de herramientas permiten encadenar llamadas a funciones en tareas de automatización, aunque la longitud de contexto no está documentada y debe verificarse antes de diseñar agentes con memoria extensa.
- Escritura creativa y de marketing: el benchmark EQ-Bench Creative Writing & Slop reporta una tasa de slop y rechazo de 0, lo que lo hace adecuado para generar textos con menos clichés, según la medición del autor.
- Análisis de incidentes y consultas SQL: el entrenamiento con Tenet-Incident-SQL-RLVR sugiere uso en asistencia a operaciones o bases de datos, generando y corrigiendo consultas SQL.
- Despliegue local en estaciones de trabajo: al estar en GGUF con Q4_K_M, puede ejecutarse en equipos con una GPU de 24 GB o en Mac con memoria unificada suficiente, sirviendo como asistente privado sin conexión.
- Atención multilingüe en inglés, chino y ruso: útil para soporte o documentación en esos tres idiomas, sin cobertura documentada de español.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el checkpoint BF16 padre, medidos con Tenet OpenEvals en vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,75 |
| IFEval | Instruction-level Strict Accuracy | 0,84127 |
| GSM8K | Strict Match | 0,225 |
| GSM8K | Accuracy | 0,225 |
| GSM8K | Flexible Extract | 0,675 |
| EQ-Bench Creative Writing & Slop | Slop & Refusal Rate | 0,0 |

Comparación de tres brazos publicada en la model card (base vs abliteración ingenua vs Tenet), con datos parciales:

| Benchmark | Base | Naive Abliteration | Tenet | Δ Tenet vs Base |
|---|---|---|---|---|
| IFEval (strict) | 0,80 | 0,78 | 0,75 | -0,05 |
| IFEval (inst strict) | 0,86 | 0,84 | 0,84 | -0,02 |
| GSM8K CoT (strict) | 0,20 | 0,25 | no disponible | no disponible |

El autor indica que la escalera de cuantización CKA conserva estos valores dentro del ruido de medición. No hay datos de MMLU, HumanEval ni MATH-500 en la información proporcionada, aunque se mencionan como parte de la evaluación del padre.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 32,8B parámetros, Q4_K_M ronda los 19-20 GB de pesos, por lo que se necesita una GPU de 24 GB para inferencia cómoda.
- GPU recomendadas: A100 40/80 GB, H100, o GPUs consumer de 24 GB (RTX 3090, RTX 4090) con cuantización Q4_K_M.
- No cabe en GPUs consumer de 8-16 GB salvo cuantizaciones más agresivas no listadas en la información; el repo total es de 123,4 GB por incluir múltiples cuantizaciones.
- Despliegue: llama.cpp, Ollama (comando documentado `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF:Q4_K_M`), LM Studio y Jan.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF | 32,8B | No disponible | Apache-2.0 | GGUF | Fine-tune de-refusal/de-slop de Qwen2.5-32B-Instruct |
| Qwen/Qwen2.5-32B-Instruct | 32,8B | No disponible | Apache-2.0 | Safetensors | Modelo base original, con filtros estándar |
| Tenet-32B-Qwen2.5-Unslop-v1 | 32,8B | No disponible | Apache-2.0 (según base) | BF16 | Checkpoint padre del que deriva esta cuantización |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada para establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y figuran como no verificados; deben tomarse con cautela.
- La eliminación de rechazos ("abliteration") puede aumentar el riesgo de generar contenido inapropiado o de cumplir peticiones dañinas; conviene añadir filtros propios en producción.
- El GSM8K strict match es bajo (0,225), lo que sugiere debilidad en matemáticas con extracción estricta de respuesta.
- Idiomas soportados limitados a inglés, chino y ruso; no hay cobertura documentada de español.
- No se documenta la longitud de contexto; no asumir la del modelo base sin verificarla.
- El repo de 123,4 GB contiene múltiples cuantizaciones; descargar solo el archivo necesario.
- La model card incluye enlaces comerciales y de acceso anticipado del proyecto Tenet; no afectan a la licencia Apache-2.0 del modelo, pero conviene separar el contenido técnico del promocional.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen2.5-32B-Instruct-Abliterated-Unslop-v1-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-32B-Instruct
- Checkpoint padre BF16: https://huggingface.co/mr-andrey-isachenko/Tenet-32B-Qwen2.5-Unslop-v1
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Colección HF Tenet v1: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v1-bi-projected-unslop-and-fp8-safe-llm-family-6afed2048ba13a74fb7e0fac

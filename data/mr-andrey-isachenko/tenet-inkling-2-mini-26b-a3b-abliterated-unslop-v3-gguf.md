# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF es una cuantización GGUF oficial, publicada por el usuario mr-andrey-isachenko, del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un fine-tune quirúrgico de de-refusal y de-slop sobre el modelo base thinkingmachines/Inkling-2-Mini. El modelo base es un Mixture of Experts (MoE) multimodal con 26.070.385.152 parámetros totales y aproximadamente 3.000 millones de parámetros activos (denominación A3B), orientado a conversación, código, uso de herramientas y razonamiento agéntico, con soporte de visión (pipeline image-text-to-text).

La relevancia de esta publicación radica en que ofrece pesos listos para ejecutar en llama.cpp, Ollama, LM Studio y Jan mediante una receta de cuantización mixta protegida con CKA (no un `llama-quantize` uniforme), lo que permite desplegar un MoE de 26B en hardware de consumo. El repositorio acumula 22.712 descargas y 153,9 GB de tamaño total, e incluye datos de evaluación declarados por el autor sobre IFEval, MATH-500, GSM8K, GPQA Diamond y MMLU-Pro, ejecutados con vLLM.

El modelo está licenciado bajo Apache-2.0 y declara soporte para inglés, chino y ruso. La información disponible no detalla la longitud de contexto ni los tipos exactos de cuantización publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) multimodal, transformer; cuantizacion GGUF con receta mixta protegida CKA |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (receta mixta protegida CKA; se menciona Q4_K_M en el ejemplo de Ollama; el resto de variantes no disponible) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base, thinkingmachines/Inkling-2-Mini, es un Mixture of Experts con ~26B parámetros totales y ~3B activos por token, con capacidad de entrada de imagen y texto (pipeline image-text-to-text). Sobre ese base, el autor aplica un fine-tune que denomina "Lancet-engine surgical de-refusal / de-slop" (Tenet-26B-A3B-Inkling2-Unslop-v3), orientado a reducir rechazos excesivos y "slop" en las respuestas, y a reforzar comportamiento conversacional, de código y agéntico. El autor declara tres datasets propios asociados al proceso: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR (este último sugiere entrenamiento con RLVR sobre tareas SQL de incidentes).

La versión publicada aquí es una cuantización GGUF generada con una receta de precisión mixta "protegida con CKA" en lugar de un pase uniforme de `llama-quantize`, según la model card. No se dispone de información sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon RLHF o DPO. Tampoco se especifican innovaciones de decodificación (decodificación especulativa, atención lineal, etc.) ni la longitud de contexto nativa.

## Capacidades

- Generación de texto conversacional multi-turno, con etiquetas think si la model card las menciona.
- Razonamiento y matemáticas (evaluado en GSM8K, MATH-500, GPQA Diamond y MMLU-Pro).
- Generación y asistencia de código (etiqueta `coding`).
- Uso de herramientas y function calling (etiquetas `tool-use` y `agentic`).
- Comportamiento agéntico y razonamiento multi-paso (etiqueta `agentic`).
- Capacidad multimodal de imagen a texto (pipeline `image-text-to-text`, etiqueta `vision`).
- Multilingüe limitado a inglés, chino y ruso.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- Ejecución en llama.cpp, Ollama, LM Studio y Jan (etiquetas de librería).

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en un IDE o en un pipeline de CI/CD mediante llama.cpp u Ollama, aprovechando su etiqueta `coding` y el soporte de tool calling para generar parches, explicar errores y ejecutar llamadas a herramientas de compilación o test.
- Agente de automatización de incidencias SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento específico en tareas SQL de incidentes; el modelo puede usarse para diagnosticar consultas lentas, proponer índices o generar migraciones en un flujo agéntico con acceso a herramientas de base de datos.
- Atención al cliente multilingüe (en/zh/ru): adecuado para desplegar en un servidor con Ollama y gestionar conversaciones multi-turno en los tres idiomas soportados, aunque la longitud de contexto no está documentada y debe validarse antes de producción.
- Análisis de documentos con imágenes: al ser un modelo image-text-to-text, puede extraer información de capturas, diagramas o formularios y combinarla con texto en un flujo de extracción estructurada.
- Evaluación de instrucciones complejas: con un 62,3 % de precisión estricta a nivel de prompt en IFEval, es utilizable para tareas de seguimiento de instrucciones en entornos controlados, aunque conviene complementarlo con validación programática.
- Prototipado en estación de trabajo con GPU de consumo: al ser un MoE de ~3B activos cuantizado en GGUF, permite experimentar con un modelo de 26B en GPUs de 16-24 GB (por ejemplo, RTX 4090) usando Q4_K_M, sin necesidad de infraestructura de datacenter.
- Razonamiento matemático de nivel escolar: con un 89,9 % de precisión en GSM8K (extracción flexible), es apto para tutores o asistentes de resolución de problemas aritméticos, con cautela en problemas de mayor dificultad (MATH-500 al 32,6 %).

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados, `verified: false`), ejecutados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match (CoT) | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract (CoT) | 0,8992 |
| GPQA Diamond | Accuracy | 0,4192 |
| GPQA Diamond | Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado en la información disponible resultados de otros benchmarks (HumanEval, MMLU clásico, etc.) ni comparaciones con modelos de referencia.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Como referencia orientativa basada en el tamaño de pesos de un MoE de 26B en GGUF, una cuantización Q4_K_M suele ocupar del orden de 14-16 GB, pero el autor no publica cifras por variante en la información disponible.
- GPU recomendadas: no especificadas por el autor. Por el tamaño del modelo, GPUs de datacenter como A100 40/80 GB o H100 permiten cargar variantes de mayor precisión; en consumo, una RTX 4090 (24 GB) es candidata para Q4_K_M, aunque no está confirmado en la model card.
- Compatibilidad con GPU de consumo: probable en RTX 4090 y GPUs de 24 GB para cuantizaciones Q4; no confirmado para GPUs de 16 GB o menos.
- Opciones de despliegue: llama.cpp, Ollama (ejemplo oficial: `ollama run hf.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio, Jan y vLLM (usado por el autor para las evaluaciones).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada. Como referencia estructural, el modelo base thinkingmachines/Inkling-2-Mini comparte arquitectura MoE de ~26B con ~3B activos, y el propio autor publica una versión más compacta (Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF) en la organización tenet-lab, pero no hay cifras de rendimiento comparativas en la información disponible para establecer una tabla rigurosa.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF | ~26B totales / ~3B activos | no disponible | apache-2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini (base) | ~26B totales / ~3B activos | no disponible | no disponible | HF |
| Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF | ~14B totales / ~3B activos | no disponible | no disponible | GGUF en HF |

## Limitaciones y advertencias

- Los resultados de benchmarks están declarados por el autor y marcados como no verificados (`verified: false`); deben tratarse como orientativos.
- El fine-tune de "de-refusal" implica que el modelo puede producir respuestas que un modelo alineado estándar rechazaría; es responsabilidad del despliegador aplicar sus propias salvaguardas.
- Riesgo de alucinación no cuantificado en la información disponible; el rendimiento en MATH-500 (32,6 %) y GPQA Diamond (41,9 %) sugiere capacidad limitada en razonamiento matemático y científico avanzado.
- Idiomas soportados limitados a inglés, chino y ruso; no se declara soporte de español.
- Longitud de contexto no documentada, lo que impide garantizar conversaciones multi-turno largas o procesamiento de documentos extensos.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets asociados pueden tener condiciones adicionales no detalladas en la información disponible; conviene revisar la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- El repositorio ocupa 153,9 GB, lo que implica que contiene múltiples variantes de cuantización; el usuario debe seleccionar la adecuada a su VRAM.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Modelo fuente del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Versión compacta v4: https://huggingface.co/tenet-lab/Tenet-Inkling-2-Mini-14B-A3B-Compact-Terse-Unslop-v4-GGUF
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

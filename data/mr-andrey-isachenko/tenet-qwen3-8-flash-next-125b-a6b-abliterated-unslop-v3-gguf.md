# mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial, publicada por el usuario mr-andrey-isachenko, del modelo Tenet-125B-A6B-Qwen3.8-Unslop-v3, un fine-tune del Qwen/Qwen3.8-Flash-Next de Qwen. El modelo base es un transformer de tipo Mixture of Experts (MoE) con 179.551.050.368 parametros totales en pesos y una nomenclatura de 125B-A6B que indica aproximadamente 125.000 millones de parametros totales y unos 6.000 millones activos por token. La variante Tenet aplica un proceso de "de-refusal / de-slop" quirurgico mediante el motor Lancet, orientado a reducir rechazos y respuestas genericas, y se distribuye en formato GGUF para su uso con llama.cpp, Ollama, LM Studio y Jan.

La relevancia actual de esta ficha radica en que combina tres elementos poco habituales: un modelo MoE de gran escala con vision (pipeline image-text-to-text), soporte declarado de MTP y decodificacion especulativa, y una receta de cuantizacion mixta con proteccion CKA en lugar de un pase uniforme de llama-quantize. El repositorio ocupa 1056,9 GB, lo que refleja la presencia de multiples niveles de cuantizacion. La licencia declarada es Apache-2.0 y los idiomas soportados son ingles, chino y ruso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts) con soporte MTP y vision; pipeline image-text-to-text |
| Parametros totales | 179.551.050.368 (metadatos del Hub); nomenclatura 125B-A6B |
| Parametros activos | Aproximadamente 6B (segun nomenclatura A6B); no se detalla el numero exacto en la informacion disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA (se menciona Q4_K_M como ejemplo de ejecucion en Ollama); no se lista el conjunto completo de niveles |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.8-Flash-Next, un transformer MoE con capacidades multimodales (image-text-to-text) y soporte de MTP (multi-token prediction) y decodificacion especulativa, segun las etiquetas del repositorio. Sobre esa base, el autor aplica el fine-tune Tenet-125B-A6B-Qwen3.8-Unslop-v3, descrito como un ajuste "Lancet" de de-refusal y de-slop, es decir, orientado a reducir comportamientos de rechazo y respuestas genericas. Los datasets asociados declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere un entrenamiento con datos de contraste, evaluacion tipo arena y refuerzo sobre tareas SQL de incidentes.

La innovacion tecnica destacable en esta publicacion es la cuantizacion: en lugar de un pase uniforme de llama-quantize, se emplea una receta mixta de precision protegida por CKA (CKA-gguf), que preserva las representaciones del modelo original en las capas mas sensibles. No se dispone del numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO en el fine-tune; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y matematicas, con resultados declarados en GSM8K y MATH-500.
- Generacion de codigo y tareas de programacion, segun las etiquetas coding y agentic.
- Soporte de tool calling y function calling (etiqueta tool-use).
- Soporte de agentes y razonamiento multi-paso (etiqueta agentic).
- Capacidades de vision e image-text-to-text (pipeline declarado).
- Decodificacion especulativa mediante MTP (etiqueta speculative-decoding).
- Modo de razonamiento con etiquetas think, segun la nomenclatura del modelo base Qwen3.8.
- Capacidades multilingues limitadas a en, zh y ru.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso, con soporte de tool calling para consultar sistemas internos. La ventana de contexto no esta documentada, por lo que habria que medirla antes de desplegar.
- Generacion de codigo en produccion: las etiquetas coding y agentic, junto al soporte de function calling, permiten integrarlo en pipelines de CI/CD para revision de cambios, generacion de tests o resolucion de incidencias.
- Asistentes agenticos con vision: al ser image-text-to-text, puede analizar capturas de pantalla, diagramas o documentos escaneados y encadenar acciones mediante herramientas.
- Analisis de SQL sobre incidentes: el dataset Tenet-Incident-SQL-RLVR sugiere un ajuste especifico para consultas SQL en contextos de incidentes, util en equipos de SRE y observabilidad.
- Evaluacion de instrucciones estrictas: con un 66,5 % de precision estricta a nivel de prompt en IFEval, es adecuado para tareas donde el cumplimiento de formato es critico, aunque conviene validar el resultado en produccion.
- Razonamiento matematico de nivel escolar: el 96,9 % en GSM8K lo hace util para tutoria automatica y resolucion de problemas aritmeticos paso a paso.
- Despliegue en local con Ollama o LM Studio: al estar en GGUF, se puede ejecutar en estaciones de trabajo con GPU consumer o Apple Silicon usando Q4_K_M, segun el ejemplo de la model card.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (fuente: Tenet OpenEvals con vLLM; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,665434 |
| IFEval | Instruction-level Strict Accuracy | 0,64988 |
| MATH-500 | Accuracy | 0,532 |
| GSM8K | Strict Match | 0,968916 |
| GSM8K | Accuracy | 0,969674 |
| GSM8K | Flexible Extract | 0,969674 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,348485 |
| MMLU-Pro | Accuracy | 0,512897 |

No se han publicado resultados de benchmarks adicionales ni comparativas con modelos similares en la informacion disponible. Los valores anteriores son declarados por el autor y no estan verificados de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 179.551.050.368 parametros totales en pesos, una cuantizacion Q4_K_M implicaria del orden de 90-100 GB de pesos, mas overhead de contexto y KV cache; una cuantizacion Q2 o Q3 reduciria esa cifra pero con perdida de calidad. Estos calculos son estimaciones y no estan confirmados en la informacion proporcionada.
- GPU recomendadas: no disponibles en la model card. Por tamano, el modelo completo en Q4 requeriria configuraciones multi-GPU (por ejemplo, varias A100 80 GB o H100 80 GB) o un Mac con memoria unificada muy alta.
- GPU consumer: no cabe en una RTX 4090 (24 GB) en cuantizaciones de 4 bits o superiores; seria necesario bajar a cuantizaciones muy agresivas o usar offload a CPU, con impacto fuerte en latencia.
- Opciones de despliegue: llama.cpp, Ollama (ejemplo oficial `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio y Jan. La model card menciona tambien evaluacion con vLLM, aunque este repo es GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF | 179,55B totales / ~6B activos | No disponible | GSM8K 96,9 %; MMLU-Pro 51,3 %; IFEval strict 66,5 % | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-Flash-Next (base) | No disponible en la informacion | No disponible | No disponible | No disponible en la informacion | HF |
| Tenet-125B-A6B-Qwen3.8-Unslop-v3 (fine-tune sin cuantizar) | 125B-A6B | No disponible | No disponible | No disponible en la informacion | HF |
| Otros MoE de ~100-130B con ~6B activos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para comparar con alternativas concretas de la misma categoria; la informacion proporcionada solo cubre el modelo base y su fine-tune sin cuantizar.

## Limitaciones y advertencias

- El fine-tune se describe como "de-refusal / de-slop", lo que implica que se han reducido los mecanismos de rechazo del modelo base; esto puede aumentar el riesgo de respuestas inapropiadas o de contenido no seguro en produccion.
- Los benchmarks son declarados por el autor y no estan verificados; conviene reproducirlos antes de tomar decisiones.
- El rendimiento en GPQA Diamond (34,8 %) y MMLU-Pro (51,3 %) es moderado, lo que sugiere limitaciones en razonamiento cientifico y conocimiento experto.
- La longitud de contexto no esta documentada, lo que dificulta planificar despliegues con ventanas largas.
- Los idiomas soportados se limitan a en, zh y ru; no hay soporte declarado de castellano.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base Qwen/Qwen3.8-Flash-Next puede tener condiciones adicionales que deben revisarse.
- El repositorio ocupa 1056,9 GB, lo que implica requisitos de almacenamiento considerables para descargar todos los niveles de cuantizacion.
- El pipeline declarado es image-text-to-text, pero no se detallan las capacidades de vision ni los formatos de imagen admitidos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen3.8-Flash-Next-125B-A6B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- Fine-tune sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-125B-A6B-Qwen3.8-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Edere PR Gate: https://tenet-lab.org/edere.html
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Repositorio SecGym-Eval: https://github.com/tenet-lab/SecGym-Eval
- Datasets del autor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench, https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

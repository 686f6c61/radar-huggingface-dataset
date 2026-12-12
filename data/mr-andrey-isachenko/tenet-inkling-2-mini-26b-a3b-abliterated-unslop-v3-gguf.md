# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF, publicada por el usuario mr-andrey-isachenko bajo el paraguas del proyecto Tenet Lab, del modelo Tenet-26B-A3B-Inkling2-Unslop-v3. Este a su vez es un ajuste fino (fine-tune) del modelo base thinkingmachines/Inkling-2-Mini, orientado a eliminar comportamientos de rechazo y "slop" conversacional mediante una receta propia denominada Lancet. El modelo conserva la arquitectura MoE del original, con 26.070.385.152 parametros totales y aproximadamente 3.000 millones de parametros activos por token (sufijo A3B), y anade capacidad de vision (pipeline image-text-to-text).

El modelo resuelve el problema de disponer de un LLM conversacional, con codigo, agentico y tool-use en formato GGUF listo para llama.cpp, Ollama, LM Studio y Jan, con cuantizacion mixta protegida por CKA en lugar de un `llama-quantize` uniforme. Es relevante porque permite ejecutar un MoE de 26B en hardware de consumo con cuantizaciones Q4, manteniendo el soporte multilingue (en, zh, ru) y de vision del modelo base, bajo licencia Apache 2.0.

La ficha se basa exclusivamente en los datos publicados en la model card y en el model-index del autor; los resultados de benchmarks son declarados por el autor y no han sido verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, con capacidad de vision (image-text-to-text) |
| Parametros totales | 26.070.385.152 (~26B) |
| Parametros activos | ~3B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA (CKA-protected mixed-precision); se cita Q4_K_M como ejemplo de ejecucion |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como dato de parametros del modelo base) |

## Arquitectura y entrenamiento

El modelo es un MoE derivado de thinkingmachines/Inkling-2-Mini, con 26B parametros totales y unos 3B activos por token. La model card no detalla el numero de expertos, la composicion exacta de capas ni el mecanismo de enrutamiento. La pipeline declarada es image-text-to-text, lo que indica que el modelo conserva la torre de vision del base y acepta entradas imagen+texto.

El ajuste fino se realizo con la receta Lancet del autor, orientada a "de-refusal" y "de-slop", es decir, a reducir rechazos y respuestas genericas. Se citan tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este ultimo sugiere entrenamiento con RLVR sobre tareas SQL de incidentes. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO. La innovacion tecnica destacable es la cuantizacion mixta CKA-protected, que asigna precision por capa segun la sensibilidad medida con CKA en lugar de aplicar una precision uniforme.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas (resultados declarados en GSM8K y MATH-500).
- Generacion de codigo y tareas de SQL (dataset Tenet-Incident-SQL-RLVR).
- Tool calling / function calling (tag tool-use).
- Uso agentico y razonamiento multi-paso (tag agentic).
- Capacidad de vision: entrada imagen-texto (pipeline image-text-to-text).
- Multilingue en ingles, chino y ruso.
- Modo conversacional con comportamiento "unslop" (menos respuestas genericas).
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino y ruso; su ajuste de-refusal reduce rechazos innecesarios en consultas legitimas.
- Generacion de codigo en produccion: el soporte de tool calling y el entrenamiento sobre SQL de incidentes lo hacen adecuado para asistentes de consulta a bases de datos y generacion de queries en pipelines de CI/CD.
- Agentes autonomos multi-paso: la etiqueta agentic y el tool-use permiten integrarlo en orquestadores de agentes que encadenan llamadas a APIs y herramientas.
- Analisis de documentos con imagenes: gracias a la pipeline image-text-to-text, puede procesar capturas, diagramas o formularios junto con texto.
- Despliegue local en estaciones de trabajo: al estar en GGUF con Q4_K_M, puede ejecutarse con Ollama o LM Studio en equipos con GPU de consumo, util para prototipado sin nube.
- Asistente de desarrollo en IDE: integrable via llama.cpp o Jan para autocompletado y explicacion de codigo en local, con privacidad de datos.
- Evaluacion de instrucciones y formato: sus resultados en IFEval (62,3% prompt-level strict) permiten usarlo en tareas de seguimiento de formato controlado.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals, vLLM); no verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy / Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; en Q4_K_M un MoE de 26B totales suele requerir del orden de 15-17 GB, pero el autor no publica cifras exactas por cuantizacion.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- GPU de consumo: el autor promociona ejecucion en Ollama con Q4_K_M y menciona un notebook para Colab T4, lo que sugiere que cabe en GPUs de consumo con suficiente VRAM; no se confirma el minimo exacto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan; el autor evalua con vLLM para los benchmarks.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-GGUF | 26B totales / ~3B activos | no disponible | apache-2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales / ~3B activos | no disponible | no disponible en la informacion | HF |
| Tenet-26B-A3B-Inkling2-Unslop-v3 (pesos completos) | 26B totales / ~3B activos | no disponible | apache-2.0 | HF |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no se puede establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no han sido verificados de forma independiente; deben tomarse con cautela.
- El ajuste "de-refusal" puede reducir salvaguardas del modelo base; conviene evaluar el comportamiento en dominios sensibles antes de usarlo en produccion.
- El ajuste "unslop" puede alterar el estilo y la verbosidad respecto al modelo original.
- Solo se declaran idiomas en, zh y ru; el rendimiento en castellano no esta documentado.
- No se publica la longitud de contexto, lo que impide planificar cargas de contexto largo.
- La cuantizacion GGUF introduce perdida de precision respecto a los pesos completos; la receta CKA busca mitigarla, pero no se aportan metricas de degradacion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y sus terminos deben verificarse por separado.
- La model card incluye enlaces promocionales y de venta (Pro Pack, creditos Foundry) que no afectan a la licencia del modelo pero conviene tratar como material comercial.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Pesos completos del fine-tune: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

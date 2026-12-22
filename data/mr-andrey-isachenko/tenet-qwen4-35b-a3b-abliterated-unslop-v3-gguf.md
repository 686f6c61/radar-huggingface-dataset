# mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF es la version cuantizada en formato GGUF del fine-tune Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3, desarrollado por mr-andrey-isachenko sobre el modelo base Qwen/Qwen4-35B-A3B. Se trata de un ajuste quirurgico de tipo "de-refusal / de-slop" realizado con el motor Lancet del autor, orientado a reducir rechazos innecesarios y salida generica, y distribuido como cuantizacion mixta protegida por CKA en lugar de un `llama-quantize` uniforme. El modelo es de arquitectura MoE (Mezcla de Expertos) con etiquetas que indican soporte de vision, tool calling, uso agentico y decodificacion especulativa (MTP).

Su relevancia practica reside en que permite ejecutar un modelo MoE de gran tamano en equipos de consumo mediante cuantizacion GGUF compatible con llama.cpp, Ollama, LM Studio y Jan, con una sola linea de comando. El repositorio acumula 56.365 descargas y 10 likes, y esta publicado bajo licencia Apache-2.0. El pipeline declarado es image-text-to-text, lo que confirma capacidades multimodales de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mezcla de Expertos) con soporte MTP (multi-token prediction) para decodificacion especulativa |
| Parametros totales | 35B (segun la nomenclatura del modelo base; recuento de parametros no verificado) |
| Parametros activos | 3B (segun la nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con receta mixta protegida por CKA (variantes disponibles no detalladas; se menciona Q4_K_M en el ejemplo de Ollama) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors disponible en el modelo base sin cuantizar) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura MoE del base Qwen/Qwen4-35B-A3B, con 35B parametros totales y 3B activos por token, lo que permite un coste de inferencia propio de un modelo de 3B pese a la capacidad total. Incluye MTP (multi-token prediction), tecnicamente util para decodificacion especulativa y mejora de throughput. El pipeline image-text-to-text indica que el base incorpora torre de vision, por lo que el modelo conserva capacidades multimodales.

El fine-tune se realizo con el motor Lancet del autor, descrito como un ajuste quirurgico de de-refusal y de-slop. Los datasets declarados son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con datos de contraste, evaluacion de estilo conversacional y RLVR (reinforcement learning con verificacion) sobre tareas SQL de incidentes. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se aplico RLHF o DPO. La cuantizacion GGUF utiliza una receta mixta protegida por CKA (CKA-gguf), que preserva capas sensibles con mayor precision en lugar de aplicar una cuantizacion uniforme.

## Capacidades

- Generacion de texto conversacional y razonamiento multi-paso.
- Programacion y generacion de codigo (etiqueta coding).
- Uso agentico y tool calling / function calling (etiquetas agentic, tool-use).
- Capacidades multimodales de vision (pipeline image-text-to-text, etiqueta vision).
- Decodificacion especulativa mediante MTP para acelerar la inferencia.
- Multilingue en ingles, chino y ruso.
- Modo conversacional optimizado con reduccion de rechazos y de salida generica ("de-refusal / de-slop").
- Soporte de agentes con razonamiento multi-paso.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling para consultar sistemas internos, y su ajuste de de-refusal reduce respuestas evasivas en consultas legitimas.
- Generacion de codigo en produccion: con soporte de tool calling y etiqueta coding, puede integrarse en pipelines de CI/CD para autocompletar, revisar o generar pruebas unitarias.
- Asistentes agenticos: la combinacion de tool-use y razonamiento multi-paso permite construir agentes que planifican y ejecutan acciones encadenadas sobre APIs.
- Analisis de imagenes con texto: al conservar la torre de vision, puede describir capturas, extraer informacion de diagramas o responder preguntas sobre imagenes en ingles, chino o ruso.
- Analisis de incidentes y SQL: el dataset Tenet-Incident-SQL-RLVR sugiere entrenamiento especifico para diagnosticar incidentes y generar consultas SQL, util en herramientas de observabilidad.
- Despliegue local en estaciones de trabajo: al ser GGUF compatible con Ollama y llama.cpp, permite ejecutar un MoE de 35B en GPUs de consumo con la cuantizacion adecuada.
- Evaluacion de instrucciones y matematicas: con resultados solidos en IFEval, GSM8K y MATH-500, sirve para tareas de resolucion de problemas y seguimiento estricto de instrucciones.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,7856 |
| IFEval | Instruction-level Strict Accuracy | 0,8501 |
| MATH-500 | Accuracy | 0,868 |
| GSM8K | Strict Match | 0,8544 |
| GSM8K | Accuracy | 0,9492 |
| GSM8K | Flexible Extract | 0,9492 |
| GPQA Diamond | Accuracy | 0,6970 |
| GPQA Diamond | Zero-shot Accuracy | 0,6970 |
| MMLU-Pro | Accuracy | 0,7649 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 254,5 GB con multiples cuantizaciones. La variante Q4_K_M mencionada en el ejemplo de Ollama seria la opcion de menor huella, pero no se confirma el tamano exacto.
- GPU recomendadas: no disponible. El modelo base es un MoE de 35B con 3B activos, por lo que el requisito de VRAM depende de la cuantizacion elegida.
- GPU de consumo: el autor promociona variantes v4 mas pequenas (16B, 12B) para GPUs de 10-24 GB; para esta version v3 de 35B no se confirma que quepa en GPU de consumo.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, Jan (todas listadas en las etiquetas). El ejemplo de Ollama es `ollama run hf.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`.
- Latencia y throughput: no disponibles; el uso de MTP y decodificacion especulativa sugiere mejora de throughput, pero sin cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos (MoE) | No disponible | Apache-2.0 | Hugging Face |
| Tenet-Qwen4-16B-A3B-Compact-Terse-Unslop-v4-GGUF | 16B (MoE compactado) | No disponible | Apache-2.0 | GGUF en Hugging Face |
| Tenet-Qwen4-12B-A3B-UltraCompact-Terse-Unslop-v4-GGUF | 12B (MoE compactado) | No disponible | Apache-2.0 | GGUF en Hugging Face |

La comparativa con modelos de terceros de la misma categoria no esta disponible en la informacion proporcionada. Las alternativas listadas son del mismo autor y familia Tenet.

## Limitaciones y advertencias

- El ajuste de de-refusal puede incrementar la probabilidad de respuestas a solicitudes sensibles; conviene evaluar politicas de seguridad antes de produccion.
- Riesgo de alucinacion estandar en modelos de lenguaje; los benchmarks declarados no estan verificados por terceros.
- Soporte de idiomas limitado a ingles, chino y ruso; no se garantiza calidad en castellano.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- El recuento de parametros (35B/3B) no esta verificado y no debe inferirse tamano de pesos ni VRAM a partir de el.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datasets derivados pueden tener condiciones adicionales no detalladas.
- La cuantizacion GGUF puede degradar calidad respecto al modelo sin cuantizar; la receta CKA mitiga pero no elimina esta perdida.
- El repositorio ocupa 254,5 GB, lo que implica coste de almacenamiento y descarga elevado si se quieren varias variantes.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-Qwen4-35B-A3B-Abliterated-Unslop-v3
- GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

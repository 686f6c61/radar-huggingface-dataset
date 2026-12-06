# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF para llama.cpp del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un fine-tune quirurgico del modelo base thinkingmachines/Inkling-2-Mini. El autor, mr-andrey-isachenko, lo describe como un ajuste de "de-refusal" y "de-slop" realizado con su motor Lancet, orientado a eliminar rechazos innecesarios y respuestas de relleno manteniendo intactas las capacidades de razonamiento, JSON y uso de herramientas. El modelo es de tipo MoE (mezcla de expertos) con vision, etiquetado como image-text-to-text, 26.070.385.152 parametros totales (26B) y un subconjunto activo de aproximadamente 3B (A3B).

La relevancia de esta ficha radica en que se trata de una cuantizacion no uniforme: en lugar de un pase estandar de llama-quantize, el autor aplica una receta de precision mixta protegida por CKA que mantiene el router del MoE en F16 y ciertas capas quirurgicas en Q6_K/Q8_0. Esto busca preservar el subespacio de de-refusal y de-slop sin volver a filtrar rechazos a 4 bits, algo que las cuantizaciones genericas suelen romper. La licencia es Apache 2.0 y el modelo soporta ingles, chino y ruso.

El modelo esta pensado para despliegue local y en servidores con llama.cpp, Ollama, LM Studio y Jan, con soporte declarado para conversacion, programacion, agentes y tool-use. Se publica como GGUF y ocupa 153,9 GB en el repositorio, lo que refleja una escalera completa de cuantizaciones desde alta precision hasta 4 bits.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision (image-text-to-text); detalles internos no disponibles |
| Parametros totales | 26.070.385.152 (26B) |
| Parametros activos | aproximadamente 3B (sufijo A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta CKA de precision mixta: router MoE en F16, capas quirurgicas en Q6_K/Q8_0, calibracion con imatrix; escalera completa no detallada en la informacion disponible (se menciona Q4_K_M) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo padre se distribuye en FP8 |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini, de thinkingmachines, es un transformer de mezcla de expertos con capacidad de vision (pipeline image-text-to-text). El fine-tune Tenet se construye sobre ese checkpoint y aplica el motor Lancet del autor para dos objetivos: de-refusal (eliminar rechazos por politica excesivamente conservadora) y de-slop (reducir relleno y respuestas genericas). No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion exacta del dataset, aunque se citan tres conjuntos propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con contraste, evaluacion tipo arena y RLVR sobre SQL de incidentes.

La innovacion tecnica principal esta en la cuantizacion: en lugar de un pase uniforme de llama-quantize, se usa una receta CKA-protected que mantiene los pesos del router del MoE (ffn_gate_inp) en F16 para no degradar el enrutamiento de expertos, protege capas quirurgicas en Q6_K/Q8_0 para conservar el subespacio de de-refusal, y se calibra con imatrix. Ademas, se preservan los pesos del drafter de decodificacion especulativa (MTP) donde aplica. El autor declara que la escalera CKA mantiene las puntuaciones del checkpoint padre FP8 dentro del ruido de medida.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Razonamiento y matematicas: resuelve problemas de nivel escolar y competicion con resultados medidos en GSM8K y MATH-500.
- Programacion y tareas de codigo, con soporte de tool calling y function calling segun las etiquetas del modelo.
- Uso como agente: etiquetas agentic y tool-use, con soporte de razonamiento multi-paso.
- Capacidad de vision: pipeline image-text-to-text, admite entrada de imagen y texto.
- Modo de pensamiento: el modelo base usa etiquetas think (segun la model card del autor).
- Salida estructurada: el autor destaca que la cuantizacion preserva el razonamiento y el JSON intactos.
- Comportamiento "uncensored": el fine-tune reduce rechazos por politica, orientado a contenido sin filtros excesivos.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno y tool calling para consultar pedidos o bases de datos; la cuantizacion Q4_K_M permite desplegarlo en una sola GPU consumer con Ollama.
- Generacion de codigo en produccion: integrable en pipelines CI/CD mediante function calling y salida JSON preservada por la receta CKA, lo que reduce el riesgo de respuestas mal formadas a 4 bits.
- Agentes autonomos de multiples pasos: sus etiquetas agentic y tool-use permiten construir flujos que encadenan busquedas, ejecucion de codigo y validacion de resultados.
- Analisis de imagenes con texto: al ser image-text-to-text, sirve para describir capturas, extraer datos de documentos escaneados o responder preguntas sobre imagenes en ingles, chino o ruso.
- Asistente de investigacion multilingue: cubre en, zh y ru, util para equipos que trabajan con fuentes en esos idiomas y necesitan resumen y traduccion.
- Despliegue local en estaciones de trabajo: con llama.cpp, LM Studio o Jan, el modelo corre en hardware consumer para prototipado sin depender de la nube.
- Evaluacion de seguridad y red teaming: al ser una variante "abliterated", sirve para estudiar comportamientos sin rechazo en entornos controlados de investigacion.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM, 3.566 prompts; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

Comparativa de tres brazos declarada por el autor (Base vs Abliteracion ingenua vs Tenet):

| Benchmark | Base | Abliteracion ingenua | Tenet | Delta Tenet vs Base |
|---|---|---|---|---|
| IFEval (strict) | 0,62 | 0,60 | 0,62 | +0,0056 |
| IFEval (inst strict) | 0,59 | 0,60 | 0,62 | +0,02 |
| GSM8K CoT (strict) | 0,76 | 0,78 | 0,80 | +0,03 |
| GSM8K CoT (flexible) | 0,89 | 0,90 | 0,90 | +0,0068 |
| MATH-500 | 0,34 | 0,39 | 0,33 | -0,01 |
| GPQA Diamond | 0,42 | 0,46 | 0,42 | 0,00 |
| MMLU-Pro | 0,60 | 0,61 | 0,62 | +0,02 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial. Para 26B totales, una cuantizacion Q4_K_M ronda los 15-17 GB de pesos; a 8 bits se aproxima a 26-28 GB; en F16 supera los 50 GB. Estas cifras son estimaciones por tamano, no datos publicados.
- GPU recomendadas: para Q4_K_M, una RTX 4090 (24 GB) o RTX 3090 deberian bastar; para precisiones mayores, A100 40/80 GB o H100.
- Cabe en GPU consumer: si, en configuraciones de 4 bits y con suficiente VRAM (24 GB o mas); en GPUs de 16 GB puede requerir offload parcial a CPU.
- Opciones de despliegue: llama.cpp, Ollama (ollama run hf.co/mr-andrey-isachenko/...:Q4_K_M), LM Studio, Jan y vLLM para el checkpoint padre FP8.
- Latencia y throughput: no disponibles en la informacion proporcionada; el modelo conserva pesos de decodificacion especulativa (MTP) donde aplica, lo que puede mejorar el throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-GGUF | 26B (3B activos) | no disponible | Apache 2.0 | GGUF | Fine-tune de-refusal con vision, en/zh/ru |
| thinkingmachines/Inkling-2-Mini (base) | 26B (3B activos) | no disponible | no disponible en la informacion | safetensors/FP8 | Modelo original sin ablacionar |
| Tenet-26B-A3B-Inkling2-Unslop-v3 (padre FP8) | 26B (3B activos) | no disponible | Apache 2.0 | FP8 | Checkpoint del que deriva esta cuantizacion |

No se dispone de datos de benchmarks de modelos de terceros comparables en la informacion proporcionada; la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Al ser un modelo "abliterated" y "uncensored", reduce deliberadamente los rechazos por politica; no es adecuado para aplicaciones que requieran filtros de seguridad estrictos sin capas adicionales de moderacion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; MATH-500 en 0,33 y GPQA Diamond en 0,42 indican margen de error considerable en razonamiento avanzado.
- Cobertura linguistica limitada a en, zh y ru; el rendimiento en castellano no esta evaluado.
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente (verified: false en el model-index).
- La longitud de contexto no se especifica en la informacion disponible, lo que impide planificar cargas con ventanas largas.
- La cuantizacion a 4 bits puede degradar tareas sensibles pese a la proteccion CKA; conviene validar en el caso de uso concreto.
- Aunque la licencia es Apache 2.0, el modelo base Inkling-2-Mini puede tener condiciones propias que conviene revisar antes de uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- DOI (Zenodo): https://doi.org/10.5281/zenodo.24705758
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Sitio web: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org

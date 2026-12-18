# mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF

## Resumen

Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF oficial, publicada por mr-andrey-isachenko (proyecto Tenet Lab), del modelo Tenet-106B-A12B-GLM4.5-Unslop-v3, un fine-tune quirurgico de de-rechazo y de-slop del modelo base zai-org/GLM-4.5-Air. El modelo base es un transformer de arquitectura Mixture-of-Experts (MoE) con 106B parametros totales y 12B activos por token, disenado para generacion de texto conversacional, codigo, uso de herramientas y flujos agenticos.

La relevancia de esta publicacion radica en dos factores: por un lado, aplica la receta CKA-protected (mixed-precision guiada por CKA) en lugar de un pase uniforme de `llama-quantize`, orientada a preservar la calidad de representaciones internas tras la cuantizacion; por otro, el fine-tune "Unslop" busca reducir rechazos innecesarios y verbosidad en el modelo base. El repositorio incluye pesos GGUF listos para llama.cpp, Ollama, LM Studio y Jan, con soporte declarado de decodificacion especulativa mediante MTP.

Con 110.468.824.832 parametros en los metadatos del Hub, licencia Apache-2.0 e idiomas declarados en, zh y ru, el modelo se posiciona como una alternativa abierta y ejecutable en entornos locales o de servidor con cuantizacion agresiva, aunque su tamano total exige hardware considerable incluso en formatos comprimidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) con Multi-Token Prediction (MTP) |
| Parametros totales | 110.468.824.832 (~110,5B) |
| Parametros activos | 12B (A12B, segun denominacion del modelo) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (receta mixta CKA-protected; variantes concretas no detalladas en la informacion disponible) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo) |

## Arquitectura y entrenamiento

El modelo deriva de zai-org/GLM-4.5-Air, un transformer de tipo Mixture-of-Experts con 106B parametros totales y 12B activos. Incluye soporte de Multi-Token Prediction (MTP), etiquetado en el repo junto a `speculative-decoding`, lo que permite acelerar la inferencia mediante decodificacion especulativa. La cuantizacion se realizo con una receta mixta "CKA-protected" (etiqueta `cka-gguf`, `imatrix`), que segun el autor sustituye al pase uniforme de `llama-quantize` para proteger la calidad de las representaciones internas.

El fine-tune Tenet-Unslop-v3 se describe como un "de-refusal / de-slop" quirurgico mediante el motor Lancet. El autor referencia tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, lo que sugiere entrenamiento con datos de contraste, evaluacion tipo arena y refuerzo sobre tareas SQL de incidentes. No se dispone de datos sobre numero de tokens de entrenamiento, composicion exacta del dataset ni si se emplearon RLHF o DPO. Tampoco se detallan innovaciones adicionales mas alla de MTP y la receta de cuantizacion.

## Capacidades

- Generacion de texto conversacional en ingles, chino y ruso.
- Razonamiento y matematicas: evaluado en MATH-500, GSM8K y GPQA Diamond.
- Generacion de codigo y tareas de programacion (etiqueta `coding`).
- Tool calling / function calling (etiqueta `tool-use`).
- Flujos agenticos y razonamiento multi-paso (etiqueta `agentic`).
- Decodificacion especulativa via MTP.
- Modo "unslop": reduccion de rechazos y de respuestas excesivamente verbosas o genericas.
- Compatibilidad con llama.cpp, Ollama, LM Studio y Jan.
- No se declaran capacidades de vision ni audio.

## Casos de uso

- Asistente conversacional multilingue en local: el modelo puede atender conversaciones en ingles, chino y ruso con un fine-tune orientado a respuestas menos verbosas y con menos rechazos, adecuado para despliegues privados en Ollama o llama.cpp.
- Generacion de codigo en pipelines de desarrollo: su etiqueta `coding` y el soporte de tool calling permiten integrarlo como asistente de programacion o generador de parches en flujos de CI/CD, siempre que el hardware soporte el modelo cuantizado.
- Agentes autonomos con uso de herramientas: la combinacion de `agentic`, `tool-use` y decodificacion especulativa lo hace apto para orquestaciones multi-paso donde el modelo decide llamadas a APIs o funciones.
- Analisis de incidentes y consultas SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especializacion en tareas de diagnostico y generacion de SQL, util en herramientas internas de operaciones o SRE.
- Evaluacion de instrucciones y cumplimiento de formatos: con un 82,4% de precision estricta a nivel de prompt en IFEval, es util en tareas donde el formato de salida es critico (extraccion estructurada, plantillas).
- Razonamiento matematico asistido: con ~75,6% en MATH-500 y ~88,8% de exactitud en GSM8K, puede emplearse en tutoria o resolucion de problemas de nivel escolar y competicion moderada.
- Despliegue air-gapped: al ser GGUF y Apache-2.0, encaja en entornos sin conexion donde se requiere inferencia local con pesos abiertos.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,824399 |
| IFEval | Instruction-level Strict Accuracy | 0,8753 |
| MATH-500 | Accuracy | 0,756 |
| GSM8K | Strict Match | 0,784685 |
| GSM8K | Accuracy | 0,887794 |
| GSM8K | Flexible Extract | 0,887794 |
| GPQA Diamond | Accuracy | 0,414141 |
| GPQA Diamond | Zero-shot Accuracy | 0,414141 |
| MMLU-Pro | Accuracy | 0,462302 |

No se han publicado en la informacion disponible resultados comparativos frente a modelos similares ni cifras de benchmarks adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repo ocupa 423,5 GB en total (incluye multiples cuantizaciones). Con 110,5B parametros totales, incluso en Q4 la huella rondaria decenas de GB, aunque solo 12B activos reducen el coste computacional por token.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano, se requeririan GPU de centro de datos (A100/H100) o configuraciones multi-GPU; el modelo no cabe en GPU de consumo individuales en cuantizaciones altas.
- Cabe en consumer GPU: no disponible; por el tamano total, no es esperable en una unica RTX 4090 en cuantizaciones de calidad.
- Opciones de despliegue: llama.cpp, Ollama (comando de ejemplo `ollama run hf.co/mr-andrey-isachenko/...:Q4_K_M`), LM Studio, Jan; evaluado con vLLM segun el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tenet-GLM-4.5-Air-106B-A12B-Unslop-v3-GGUF | 110,5B totales / 12B activos | no disponible | Apache-2.0 | GGUF en HF |
| zai-org/GLM-4.5-Air (base) | 106B totales / 12B activos | no disponible | no disponible en esta ficha | HF |
| Tenet-106B-A12B-GLM4.5-Unslop-v3 (fine-tune sin cuantizar) | 106B / 12B | no disponible | Apache-2.0 (segun repo) | HF |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada; la comparativa se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Los benchmarks son declarados por el autor y no estan verificados; deben tratarse con cautela en decisiones de produccion.
- El fine-tune "de-refusal" puede aumentar la probabilidad de respuestas a solicitudes sensibles que el modelo base rechazaria; requiere politicas de seguridad adicionales en produccion.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Cobertura linguistica limitada a en, zh y ru; no se declara soporte de espanol.
- Longitud de contexto no disponible, lo que impide garantizar escenarios de contexto largo.
- El modelo base es GLM-4.5-Air; conviene verificar restricciones de licencia del modelo original antes de uso comercial, aunque este repo declara Apache-2.0.
- El tamano del repo (423,5 GB) y el numero de parametros implican requisitos de hardware elevados; no es apto para GPU de consumo en configuraciones de alta calidad.
- La cuantizacion CKA-protected no cuenta con validacion independiente publicada en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.5-Air-106B-A12B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.5-Air
- Fine-tune sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-106B-A12B-GLM4.5-Unslop-v3
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI systems report: https://doi.org/10.5281/zenodo.24845085
- Web: https://tenet-lab.org
- Coleccion HF: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Foundry: https://foundry.tenet-lab.org

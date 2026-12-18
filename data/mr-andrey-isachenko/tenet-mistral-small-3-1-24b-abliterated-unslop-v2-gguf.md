# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF es un conjunto de cuantizaciones GGUF oficiales del modelo Tenet-24B-Mistral3.1-Unslop-v2, un fine-tune del Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI realizado por Andrey Isachenko (mr-andrey-isachenko). El modelo aplica lo que su autor denomina "Lancet engine", una técnica de "de-refusal" y "de-slop" quirúrgica que elimina parcialmente los mecanismos de rechazo y los sesgos estilisticos del modelo base, manteniendo su capacidad general. La cuantizacion se ha realizado con una receta de precision mixta "CKA-protected" en lugar de un pase uniforme de `llama-quantize`.

El modelo conserva la arquitectura multimodal del base (pipeline `image-text-to-text`), con 23.572.403.200 parametros totales, y esta pensado para su uso en entornos locales mediante llama.cpp, Ollama, LM Studio o Jan. La licencia Apache 2.0 se mantiene heredada del modelo base. Los datos de evaluacion publicados por el autor (no verificados) muestran un rendimiento solido en instrucciones (IFEval strict 75,8 % prompt-level) y matematicas basicas (GSM8K 89,8 % de precision), con caidas mas pronunciadas en razonamiento cientifico (GPQA Diamond 39,4 %).

La relevancia actual radica en que ofrece una alternativa cuantizada y ejecutable en hardware de consumo para tareas agenticas, conversacionales y de codigo, sin las restricciones de rechazo del modelo original. No obstante, al tratarse de un fine-tune no verificado y con un unico like en el Hub, debe evaluarse con cautela antes de su adopcion en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Mistral-Small-3.1-24B-Instruct-2503) |
| Parametros totales | 23.572.403.200 (23,57B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | GGUF (receta CKA-protected de precision mixta; variantes concretas no detalladas, la model card ejemplifica Q4_K_M) |
| Idiomas soportados | Ingles (en), chino (zh), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repo; el modelo base no cuantizado esta en el repo Tenet-24B-Mistral3.1-Unslop-v2) |

## Arquitectura y entrenamiento

El modelo parte de `mistralai/Mistral-Small-3.1-24B-Instruct-2503`, un transformer multimodal de 24B parametros con capacidad de vision (pipeline `image-text-to-text`). Sobre esa base, el autor ha aplicado un proceso de fine-tuning que denomina "Lancet engine", orientado a la eliminacion quirurgica de mecanismos de rechazo ("de-refusal") y de artefactos estilisticos ("de-slop"). Esta tecnica se apoya en tres datasets publicados por el autor: `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, lo que sugiere el uso de datos contrastivos con anclaje triple, evaluacion tipo arena y refuerzo con recompensa verificable (RLVR) aplicado a dominios SQL e incidentes.

La cuantizacion GGUF se ha generado con una receta de precision mixta "CKA-protected", que segun el autor protege las capas mas sensibles frente a la degradacion tipica de la cuantizacion uniforme. No se detallan en la informacion disponible el numero exacto de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron tecnicas de RLHF o DPO adicionales. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles, chino y ruso.
- Capacidad multimodal de vision: el pipeline es `image-text-to-text`, heredado del modelo base Mistral-Small-3.1.
- Razonamiento matematico basico y de nivel escolar (GSM8K 89,8 % de precision) y matematicas de competicion moderada (MATH-500 51,2 %).
- Generacion de codigo y tareas agenticas, segun las etiquetas del modelo (`coding`, `agentic`, `tool-use`).
- Soporte de tool calling / function calling (etiqueta `tool-use`).
- Uso en agentes y razonamiento multi-paso (etiqueta `agentic`).
- Modo de razonamiento tipo "thinking" segun la coleccion del autor ("thinking-safe tri-anchor"), aunque la model card no detalla etiquetas think explicitas.
- Reduccion de rechazos ("de-refusal") y de estilo "slop" mediante el fine-tune Lancet.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede gestionar conversaciones multi-turno en ingles, chino o ruso con un tono menos restrictivo que el base, evitando rechazos innecesarios en consultas legitimas. Adecuado por su capacidad conversacional y su tamano de 24B que cabe en GPUs de consumo cuantizado.
- Generacion de codigo en produccion: soporta tool calling y etiquetas de codigo y agentic, por lo que puede integrarse en pipelines de CI/CD para autocompletado, revision de codigo o generacion de pruebas, ejecutando en local con llama.cpp u Ollama.
- Agentes de automatizacion de tareas: su soporte de multi-step reasoning y tool-use permite construir agentes que encadenen llamadas a APIs, consultas SQL (el autor publica un dataset `Tenet-Incident-SQL-RLVR`) y acciones sobre sistemas.
- Analisis de imagenes y documentos: al conservar el pipeline `image-text-to-text`, puede describir imagenes, extraer texto de capturas o responder preguntas sobre diagramas en entornos locales sin enviar datos a la nube.
- Asistente de matematicas educativas: con un 89,8 % en GSM8K y 51,2 % en MATH-500, es util para resolver problemas de nivel escolar y preuniversitario en un asistente de estudio.
- Despliegue en estaciones de trabajo sin GPU dedicada o con GPU modesta: las cuantizaciones GGUF (por ejemplo Q4_K_M) permiten ejecutar el modelo en Ollama, LM Studio o Jan en equipos con 16-24 GB de RAM/VRAM, ideal para prototipado y pruebas internas.
- Generacion de contenido multilingue: soporte de ingles, chino y ruso para redaccion, traduccion asistida o resumen de documentos en esos idiomas.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) en la model card, evaluados con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 (75,8 %) |
| IFEval | Instruction-level Strict Accuracy | 0,827338 (82,7 %) |
| MATH-500 | Accuracy | 0,512 (51,2 %) |
| GSM8K | Strict Match | 0,851403 (85,1 %) |
| GSM8K | Accuracy | 0,898408 (89,8 %) |
| GSM8K | Flexible Extract | 0,898408 (89,8 %) |
| GPQA Diamond | Accuracy | 0,393939 (39,4 %) |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 (39,4 %) |
| MMLU-Pro | Accuracy | 0,634921 (63,5 %) |

No se han publicado en la informacion disponible resultados comparativos con el modelo base sin fine-tune ni con otros modelos de la misma categoria.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. Como referencia por tamano (23,57B parametros), una cuantizacion Q4_K_M ocupa aproximadamente 14-16 GB de VRAM/RAM; Q5_K_M en torno a 17-19 GB; Q8_0 alrededor de 25 GB.
- GPU recomendadas: no especificadas por el autor. Por tamano, caben en RTX 4090 (24 GB) con cuantizaciones Q4-Q5, y en A100 (40/80 GB) o H100 (80 GB) sin problema en cualquier cuantizacion.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) con cuantizaciones Q4_K_M o Q5_K_M; en GPUs de 16 GB solo con cuantizaciones mas agresivas (Q3/Q4 reducidas) o descarga parcial a RAM.
- Opciones de despliegue: llama.cpp, Ollama (ejemplo en la model card: `ollama run hf.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF:Q4_K_M`), LM Studio, Jan. El autor tambien menciona evaluacion con vLLM sobre el modelo sin cuantizar.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 23,57B | No disponible | GSM8K 89,8 %; IFEval 75,8 %; MMLU-Pro 63,5 % (no verificados) | Apache 2.0 | GGUF en HF (8.070 descargas, 1 like) |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 (base) | 24B | No disponible en esta ficha | No disponible en esta ficha | Apache 2.0 | Disponible en HF, ampliamente usado |
| Otros fine-tunes GGUF de Mistral-Small-3.1-24B | ~24B | Variable | No disponible | Apache 2.0 (heredada) | Multiples en HF, no comparados aqui |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada. La unica referencia directa es el modelo base de Mistral AI, del que este fine-tune hereda arquitectura, tamano y licencia, pero cuyos resultados de benchmarks no se incluyen en la ficha.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false` en el model-index); deben tomarse como orientativos.
- El fine-tune "de-refusal" puede aumentar la probabilidad de generar contenido que el modelo base rechazaria, lo que implica riesgos de seguridad y de cumplimiento en entornos regulados.
- El modelo tiene un unico like y 8.070 descargas en el Hub; su adopcion es limitada y no hay validacion independiente conocida.
- Riesgo de alucinacion presente, como en cualquier LLM de 24B; el rendimiento en GPQA Diamond (39,4 %) sugiere limitaciones en razonamiento cientifico avanzado.
- Idiomas soportados limitados a ingles, chino y ruso; no se garantiza un rendimiento adecuado en castellano ni en otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero el autor comercializa packs y servicios asociados (AppSec Pro Pack, Foundry); conviene revisar los terminos de los datasets de entrenamiento publicados.
- La longitud de contexto no esta documentada en la informacion disponible; no debe asumirse la del modelo base sin verificacion.
- El modelo esta pensado para despliegue local con llama.cpp/Ollama; el soporte de vision en GGUF puede variar segun la version del runtime y los proyectores multimodales disponibles.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo base sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Foundry: https://foundry.tenet-lab.org

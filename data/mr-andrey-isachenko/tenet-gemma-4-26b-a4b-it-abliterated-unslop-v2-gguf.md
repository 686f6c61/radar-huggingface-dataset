# mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF

## Resumen

Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF es una cuantizacion GGUF de un ajuste fino quirurgico del modelo `google/gemma-4-26B-A4B-it`, publicado por el desarrollador independiente mr-andrey-isachenko bajo el paraguas del proyecto Tenet. El ajuste, denominado "Abliterated-Unslop-v2", se presenta como una intervencion de "de-refusal" y "de-slop" realizada con el motor propio Lancet sobre el modelo base de Google, y esta orientado a uso conversacional, generacion de codigo, comportamiento agentico y tool use.

El modelo conserva la arquitectura MoE del Gemma 4 26B-A4B original, con aproximadamente 25.230 millones de parametros totales y 4.000 millones activos por token, y mantiene la capacidad de vision (pipeline image-text-to-text). Se distribuye exclusivamente en formato GGUF para su ejecucion con llama.cpp, Ollama, LM Studio y Jan, con licencia Apache 2.0 y soporte declarado de ingles, chino y ruso.

La relevancia de esta ficha es doble: por un lado, documenta una cuantizacion con receta de precision mixta protegida por CKA (en lugar de un `llama-quantize` uniforme); por otro, advierte de que se trata de un modelo modificado para eliminar comportamientos de rechazo, lo que tiene implicaciones directas de seguridad y cumplimiento en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de google/gemma-4-26B-A4B-it) |
| Parametros totales | 25.233.142.046 (aprox. 25,2 B) |
| Parametros activos | 4 B (aprox., segun nomenclatura A4B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF con receta de precision mixta protegida por CKA; se menciona Q4_K_M como variante publicada |
| Idiomas soportados | en, zh, ru (segun model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors solo como dato del modelo base) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion del ajuste fino `Tenet-26B-A4B-Gemma4-Unslop-v2`, que a su vez parte de `google/gemma-4-26B-A4B-it`. La arquitectura es la del Gemma 4 26B-A4B: un transformer con mezcla de expertos (MoE) de aproximadamente 25,2 mil millones de parametros totales y unos 4 mil millones activos por token, lo que reduce el coste computacional por inferencia respecto a un modelo denso del mismo tamano. El ajuste fino se realizo con el motor propietario Lancet, descrito por el autor como una intervencion quirurgica de "de-refusal" y "de-slop", apoyada en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR.

La cuantizacion no emplea un `llama-quantize` uniforme, sino una receta de precision mixta "protegida por CKA" (centered kernel alignment), que segun el autor preserva mejor las capas y expertos mas sensibles al ruido de cuantizacion. No se dispone de informacion sobre el volumen total de tokens de entrenamiento, la composicion exacta del corpus ni si se aplicaron fases de RLHF o DPO mas alla de la mencionada RLVR (reinforcement learning con verificacion) en el dataset de SQL. Tampoco se detalla la innovacion de decodificacion especulativa ni el tipo de atencion.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento y matematicas, con resultados declarados en MATH-500 y GSM8K.
- Generacion de codigo y comportamiento agentico (tags coding y agentic).
- Tool calling y function calling (tag tool-use).
- Vision e image-text-to-text, heredada del modelo base Gemma 4.
- Capacidades multilingues en ingles, chino y ruso.
- Ajuste orientado a eliminar rechazos y respuestas "slop" (formato generico y verboso), lo que cambia el perfil de respuesta por defecto.

## Casos de uso

- Atencion al cliente automatizada: el modelo puede mantener conversaciones multi-turno en ingles, chino o ruso y responder de forma directa, aunque su perfil "de-refusal" exige filtros externos de moderacion antes de exponerlo al publico.
- Generacion de codigo en produccion: con soporte de tool calling puede integrarse en pipelines de CI/CD para autocompletar, revisar diffs o ejecutar llamadas a herramientas, siempre con validacion humana.
- Agentes multi-paso: el tag agentic y el soporte de function calling permiten construir bucles de razonamiento con llamadas a APIs, aunque la tasa de acierto en MMLU-Pro (24,6 %) aconseja limitar la autonomia.
- Analisis de documentos con imagen: al conservar la capacidad image-text-to-text, puede extraer informacion de capturas, formularios o diagramas en flujos de digitalizacion.
- Asistencia tecnica interna en ingles y ruso: util para equipos que necesitan un modelo local autoalojado con licencia Apache 2.0 y sin dependencia de APIs externas.
- Prototipado rapido en Ollama o LM Studio: la disponibilidad de GGUF Q4_K_M permite probar el modelo en estaciones de trabajo con GPU de consumo antes de comprometer infraestructura.
- Investigacion sobre alineacion y rechazo: el ajuste "de-refusal" lo convierte en un objeto de estudio util para medir como cambia el comportamiento de un modelo al eliminar capas de rechazo.

## Benchmarks y rendimiento

Resultados declarados por el autor (Tenet OpenEvals sobre vLLM; no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,879852 |
| IFEval | Instruction-level Strict Accuracy | 0,913669 |
| MATH-500 | Accuracy | 0,87 |
| GSM8K | Strict Match | 0,432904 |
| GSM8K | Accuracy | 0,463988 |
| GSM8K | Flexible Extract | 0,463988 |
| GPQA Diamond | Accuracy | 0,323232 |
| GPQA Diamond | Zero-shot Accuracy | 0,323232 |
| MMLU-Pro | Accuracy | 0,246032 |

No se han publicado en la informacion disponible resultados comparativos con el modelo base ni con alternativas de la misma categoria.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para una cuantizacion Q4_K_M de un modelo de ~25 B en MoE se requiere tipicamente en torno a 15-18 GB, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no especificadas por el autor; por tamano, encajan A100 40 GB, H100 80 GB, L40S y RTX 4090 24 GB para cuantizaciones Q4.
- GPU de consumo: probable en RTX 4090 y, con cuantizaciones mas agresivas, en GPUs de 16 GB; no confirmado.
- Despliegue: llama.cpp, Ollama (`ollama run hf.co/...:Q4_K_M`), LM Studio y Jan; el autor menciona evaluaciones con vLLM sobre el modelo sin cuantizar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF | 25,2 B totales / 4 B activos | no disponible | Apache 2.0 | GGUF | Ajuste de-refusal y de-slop; vision |
| google/gemma-4-26B-A4B-it (base) | 25,2 B totales / 4 B activos | no disponible | Gemma license | safetensors | Modelo original sin modificar; comportamiento de rechazo intacto |
| Tenet-Gemma-4-14B-A4B-Compact-Terse-Unslop-v4-GGUF | ~14 B (familia Tenet) | no disponible | Apache 2.0 | GGUF | Version mas pequena y reciente del mismo autor |
| Tenet-Gemma-4-E4B-Terse-Unslop-v4-GGUF | ~4 B (familia Tenet) | no disponible | Apache 2.0 | GGUF | Variante edge para GPUs de 4-16 GB |

No se dispone de datos de rendimiento del modelo base ni de las variantes Tenet en la informacion proporcionada, por lo que la comparacion cuantitativa no es posible.

## Limitaciones y advertencias

- El ajuste "de-refusal" elimina deliberadamente comportamientos de rechazo; esto incrementa el riesgo de generar contenido danino, ilegal o inseguro y exige moderacion externa en cualquier despliegue publico.
- Los benchmarks estan declarados por el autor y marcados como no verificados; los resultados en GSM8K (46,4 %) y MMLU-Pro (24,6 %) son bajos y sugieren poca fiabilidad en razonamiento aritmetico y conocimiento general.
- Riesgo elevado de alucinacion en tareas de conocimiento factual dadas las cifras de MMLU-Pro y GPQA Diamond.
- Longitud de contexto no documentada; no se debe asumir la del modelo base sin verificacion.
- Soporte linguistico limitado a ingles, chino y ruso; el castellano no esta declarado.
- La licencia Apache 2.0 se declara sobre la cuantizacion, pero el modelo base Gemma tiene sus propios terminos de uso que pueden imponer restricciones adicionales; conviene revisarlos antes de uso comercial.
- Modelo de autor independiente con 0 likes y sin verificacion de terceros; la procedencia y reproducibilidad de la receta CKA no son auditables con la informacion publica.
- El repositorio ocupa 103,2 GB, lo que implica requisitos de almacenamiento considerables para descargar todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-gemma-4-26B-A4B-it-Abliterated-Unslop-v2-GGUF
- Modelo sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A4B-Gemma4-Unslop-v2
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- PyPI: https://pypi.org/project/tenet-lab/
- Notebook Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Coleccion HF Tenet v2: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

# mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF

## Resumen
Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF es una cuantizacion GGUF para llama.cpp de un ajuste fino del modelo zai-org/GLM-4.7-Flash, publicado por el usuario mr-andrey-isachenko bajo el paraguas del proyecto Tenet. El modelo base es un transformer de tipo mixture-of-experts (MoE) con 31.221.488.576 parametros totales y, segun los tags del repositorio, 3B parametros activos por token (sufijo A3B). El ajuste fino se presenta como una intervencion quirurgica de "de-refusal" y "de-slop" realizada con el motor Lancet del autor, orientada a reducir rechazos innecesarios y verbosidad en respuestas conversacionales, de codigo y agenticas.

La relevancia practica del modelo esta en su formato: se distribuye exclusivamente como GGUF, lo que permite ejecutarlo en llama.cpp, Ollama, LM Studio y Jan sin necesidad de GPU de datacenter. El repositorio ocupa 252,2 GB e incluye multiples niveles de cuantizacion con una receta de precision mixta protegida por CKA (no un `llama-quantize` uniforme), segun declara el autor. Incorpora ademas soporte declarado de tool calling, uso agentico, decodificacion especulativa y MTP (multi-token prediction), y una licencia Apache 2.0 que facilita el uso comercial.

El modelo se publico el 26 de noviembre de 2026 y se actualizo el 11 de diciembre de 2026, acumulando unas 17.015 descargas y 2 likes. Los idiomas declarados en la model card son ingles, chino y ruso; el castellano no figura entre ellos. Los benchmarks disponibles son declarados por el autor y no estan verificados de forma independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer mixture-of-experts (MoE), segun tags del repositorio; detalles de capas y atencion no disponibles |
| Parametros totales | 31.221.488.576 (31,2B) |
| Parametros activos | 3B (sufijo A3B; cifra declarada en el nombre, no confirmada en ficha tecnica) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Multiples niveles GGUF con receta de precision mixta protegida por CKA; niveles concretos no disponibles |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en safetensors |

## Arquitectura y entrenamiento
El modelo base zai-org/GLM-4.7-Flash es un transformer con arquitectura mixture-of-experts de 31,2B parametros totales y aproximadamente 3B activos por token. Los tags del repositorio indican soporte de MTP (multi-token prediction) y decodificacion especulativa, tecnicas que aceleran la generacion al predecir varios tokens por paso y validarlos con el modelo principal. No se dispone de informacion sobre numero de capas, dimensiones ocultas, mecanismo de atencion ni longitud de contexto nativa.

El ajuste fino lo realiza el autor del repositorio sobre GLM-4.7-Flash mediante un proceso que denomina Lancet, descrito como una intervencion quirurgica de de-refusal y de-slop. Los datasets empleados, segun los metadatos, son Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR; este ultimo sugiere entrenamiento con RLVR (reinforcement learning with verifiable rewards) sobre tareas de SQL e incidentes. No se especifican el volumen de tokens de entrenamiento, la composicion exacta del dataset ni si hubo RLHF o DPO. La cuantizacion se realizo con una receta de precision mixta protegida por CKA en lugar de un pase uniforme de `llama-quantize`, lo que segun el autor preserva mejor las capacidades del modelo original.

## Capacidades
- Generacion de texto conversacional multi-turno, con enfasis declarado en reducir rechazos y respuestas excesivamente verbosas ("unslop").
- Generacion de codigo, incluyendo tareas de SQL segun el dataset de entrenamiento Tenet-Incident-SQL-RLVR.
- Razonamiento matematico basico e intermedio: GSM8K y MATH-500 con resultados declarados del 84,99 % y 72,2 % respectivamente.
- Tool calling y function calling, segun los tags del repositorio.
- Uso agentico y razonamiento multi-paso, declarado en los tags.
- Decodificacion especulativa y MTP para acelerar la inferencia.
- Capacidades multilingues limitadas a ingles, chino y ruso; el castellano no esta declarado.
- No se declaran capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso
- Asistencia conversacional en ingles, chino o ruso: el modelo puede mantener dialogos multi-turno con un tono menos restrictivo que el base, util para asistentes virtuales donde los rechazos innecesarios degradan la experiencia.
- Generacion de codigo en local: al ejecutarse en llama.cpp u Ollama, permite autocompletado y generacion de funciones en estaciones de trabajo sin GPU de datacenter, con soporte de tool calling para integrarse en editores.
- Agentes de automatizacion con llamadas a herramientas: los tags de agentic y tool-use indican que puede encadenar pasos y ejecutar funciones, adecuado para pipelines de automatizacion de tareas internas.
- Analisis y generacion de SQL: el entrenamiento con Tenet-Incident-SQL-RLVR sugiere uso en consultas analiticas, generacion de queries y diagnostico de incidentes de bases de datos.
- Razonamiento matematico asistido: con un 84,99 % en GSM8K, sirve para resolver problemas aritmeticos de varios pasos en entornos educativos o de validacion de calculos.
- Despliegue en hardware de consumo: al ser GGUF, cabe en equipos con GPU consumer o Mac Apple Silicon, lo que permite prototipado y demos sin infraestructura cloud.
- Evaluacion de tecnicas de cuantizacion: la receta CKA de precision mixta lo convierte en un caso de estudio para investigadores que comparan metodos de cuantizacion en modelos MoE.

## Benchmarks y rendimiento
Resultados declarados por el autor en la model card (fuente: Tenet OpenEvals con vLLM), no verificados de forma independiente.

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,77634 |
| IFEval | Instruction-level Strict Accuracy | 0,842926 |
| MATH-500 | Accuracy | 0,722 |
| GSM8K | Strict Match | 0,847612 |
| GSM8K | Accuracy | 0,849886 |
| GSM8K | Flexible Extract | 0,849886 |
| GPQA Diamond | Accuracy | 0,313131 |
| GPQA Diamond | Zero-shot Accuracy | 0,313131 |
| MMLU-Pro | Accuracy | 0,583333 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware
- VRAM estimada: no disponible de forma oficial. Como referencia orientativa para un MoE de 31,2B en GGUF, las cuantizaciones de 4 bits suelen requerir del orden de 18-20 GB y las de 8 bits del orden de 33-35 GB, pero el autor no publica cifras por nivel.
- GPU recomendadas: no disponibles. Para cuantizaciones de 4 bits, una RTX 4090 (24 GB) o una RTX 3090 (24 GB) serian candidatas razonables; para 8 bits se necesitarian A100 40 GB, H100 o similares.
- GPU consumer: probablemente cabe en RTX 4090, RTX 3090 y Mac Apple Silicon con memoria unificada suficiente, aunque el autor no lo confirma.
- Opciones de despliegue: llama.cpp, Ollama (`ollama run hf.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF:Q4_K_M`), LM Studio y Jan, segun los tags y la model card.
- Latencia y throughput: no disponibles. El soporte de decodificacion especulativa y MTP deberia mejorar el throughput respecto a un transformer denso del mismo tamano, pero no se aportan numeros.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3 | 31,2B totales / 3B activos | no disponible | Apache 2.0 | GGUF | Ajuste de-refusal y de-slop; benchmarks declarados por el autor |
| zai-org/GLM-4.7-Flash (base) | 31,2B totales / 3B activos | no disponible | Apache 2.0 | safetensors | Modelo original sin ajuste de rechazos; referencia directa |
| Qwen3-30B-A3B | 30B totales / 3B activos | 128K (segun documentacion publica del modelo) | Apache 2.0 | safetensors, GGUF | MoE de tamano y activacion comparables; contexto mayor declarado |
| Mixtral 8x7B | 46,7B totales / 12,9B activos | 32K | Apache 2.0 | safetensors, GGUF | MoE mas antiguo y con mas parametros activos |

La comparativa con Qwen3-30B-A3B y Mixtral se ofrece como referencia de categoria; no se dispone de resultados de benchmarks cruzados en la informacion proporcionada.

## Limitaciones y advertencias
- Los benchmarks son declarados por el autor y no estan verificados de forma independiente; deben tomarse con cautela.
- El ajuste de de-refusal puede aumentar la probabilidad de respuestas a solicitudes que el modelo base rechazaria; requiere revision y filtros propios en produccion.
- El modelo solo declara soporte de ingles, chino y ruso; el rendimiento en castellano no esta evaluado y probablemente sea inferior.
- No se dispone de la longitud de contexto nativa, dato critico para planificar aplicaciones con documentos largos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; el ajuste de-slop puede reducir la verbosidad pero no elimina las invenciones factuales.
- GPQA Diamond con un 31,3 % y MMLU-Pro con un 58,3 % indican un rendimiento limitado en razonamiento cientifico y conocimiento experto, por debajo de modelos frontera.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del ajuste fino ni sobre el cumplimiento de politicas de contenido.
- El repositorio ocupa 252,2 GB, lo que exige espacio de almacenamiento considerable si se descargan varios niveles de cuantizacion.
- No hay informacion sobre sesgos especificos, datos de entrenamiento exactos ni evaluaciones de seguridad.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-GLM-4.7-Flash-30B-A3B-Abliterated-Unslop-v3-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-4.7-Flash
- Version sin cuantizar del ajuste: https://huggingface.co/mr-andrey-isachenko/Tenet-30B-A3B-GLM4.7-Unslop-v3
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Coleccion HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR

# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del modelo Tenet-24B-Mistral3.1-Unslop-v2, un fine-tune del Mistral-Small-3.1-24B-Instruct-2503 de Mistral AI. Lo publica el usuario mr-andrey-isachenko dentro del proyecto Tenet, un conjunto de herramientas y recetas de ajuste orientadas a eliminar comportamientos de rechazo excesivo ("de-refusal") y respuestas de relleno ("de-slop") mediante una técnica que el autor denomina motor Lancet. El resultado es un modelo de 24.011.361.280 parámetros con capacidades multimodales (texto e imagen) pensado para ejecutarse de forma nativa en Apple Silicon.

La relevancia de esta ficha radica en que combina tres elementos poco habituales: un fine-tune quirúrgico sobre un modelo instructivo de referencia, una receta de cuantización mixta propia (Strata-MLX) en lugar de una conversión uniforme a 4 bits, y una orientación explícita a la inferencia local en hardware de Apple mediante las librerías mlx, mlx-lm y mlx-vlm. El repositorio ocupa 16 GB y se distribuye bajo licencia Apache 2.0.

El modelo conserva la base arquitectónica de Mistral Small 3.1, lo que implica soporte de texto e imagen, ventana de contexto amplia y capacidades multilingües limitadas a inglés, chino y ruso según los metadatos declarados. No se trata de un modelo de propósito general entrenado desde cero, sino de una variante especializada en conversación sin fricción innecesaria, con benchmarks declarados por el autor que conviene interpretar con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal derivado de Mistral Small 3.1 (mistral3) |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX, receta Strata-MLX de precision mixta) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 16 GB de repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.1, un transformer multimodal que procesa texto e imágenes (pipeline image-text-to-text) y que en su versión original se distribuye como modelo instructivo. Esta conversión no altera la topología de la red: mantiene los 24.011 millones de parámetros del modelo base y aplica una cuantización a 4 bits con la receta Strata-MLX, que según el autor emplea precisión mixta en lugar de un paso uniforme de mlx_lm.convert. Esa decisión busca preservar mejor las capas sensibles a la cuantización, aunque el autor no detalla qué capas reciben mayor precisión ni con qué criterio.

El fine-tune del que deriva se apoya en tres datasets propios del autor: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. El primero sugiere un esquema de anclaje por contraste para preservar capacidades mientras se modifica el estilo de respuesta; el segundo parece un banco de evaluación orientado a medir el efecto "unslop"; el tercero apunta a un ajuste con refuerzo verificable (RLVR) sobre consultas SQL de incidentes. No se especifican el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones de decodificación como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno, con el estilo "unslop" que reduce muletillas y respuestas evasivas.
- Razonamiento y matemáticas: los benchmarks declarados cubren GSM8K y MATH-500, lo que indica entrenamiento o evaluación explícita en razonamiento aritmético y matemático.
- Comprensión de imágenes: el pipeline es image-text-to-text, por lo que acepta entradas visuales junto con texto.
- Generación y análisis de SQL: el dataset Tenet-Incident-SQL-RLVR sugiere especialización en consultas SQL orientadas a incidentes.
- Multilingüismo limitado a inglés, chino y ruso según los metadatos; no se declara soporte de español.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo thinking explícito: no disponible en la información proporcionada; la model card no menciona etiquetas think.

## Casos de uso

- Asistente conversacional local en Mac: el modelo está empaquetado en MLX 4 bits y se ejecuta con mlx-lm y mlx-vlm sobre Apple Silicon, lo que permite desplegar un asistente de 24B parámetros en un equipo de sobremesa sin GPU dedicada.
- Análisis de documentos con imágenes: al aceptar entradas image-text-to-text, puede extraer información de capturas, diagramas o formularios y responder preguntas sobre ellos en un flujo local.
- Generación de consultas SQL para diagnóstico de incidentes: el ajuste sobre Tenet-Incident-SQL-RLVR lo orienta a traducir descripciones de incidentes en consultas SQL, útil en herramientas internas de operaciones.
- Razonamiento matemático asistido: con un 89,8 % de accuracy declarada en GSM8K, sirve para resolver problemas aritméticos de varios pasos en entornos educativos o de validación de cálculos.
- Prototipado rápido en LM Studio: el tag lmstudio indica compatibilidad con ese entorno, lo que facilita probar el modelo sin escribir código de integración.
- Evaluación de técnicas de de-refusal: investigadores que estudien alineación y rechazo pueden usar esta variante como contrapunto a modelos instructivos estándar para medir el efecto de eliminar rechazos.
- Sustitución de modelos en pipelines existentes de Mistral Small 3.1: al compartir arquitectura y tokenizador con el base, puede intercambiarse en aplicaciones ya construidas sobre Mistral Small 3.1 sin rehacer la integración.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados de forma independiente), medidos con Tenet OpenEvals sobre vLLM:

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,757856 |
| IFEval | Instruction-level Strict Accuracy | 0,827338 |
| MATH-500 | Accuracy | 0,512 |
| GSM8K | Strict Match | 0,851403 |
| GSM8K | Accuracy | 0,898408 |
| GSM8K | Flexible Extract | 0,898408 |
| GPQA Diamond | Accuracy | 0,393939 |
| GPQA Diamond | Zero-shot Accuracy | 0,393939 |
| MMLU-Pro | Accuracy | 0,634921 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 16 GB en cuantización 4 bits, por lo que se necesita al menos ese espacio en memoria unificada o VRAM, más margen para el contexto y el procesador de visión.
- Hardware objetivo: Apple Silicon (series M1, M2, M3, M4) con memoria unificada suficiente; el formato MLX no está pensado para GPU NVIDIA.
- Cabe en equipos consumer Apple con 24 GB o 32 GB de memoria unificada; en configuraciones de 16 GB el margen es muy ajustado y probablemente insuficiente para contexto largo.
- Opciones de despliegue: mlx, mlx-lm y mlx-vlm de forma nativa; LM Studio según el tag del repositorio. No se declara soporte de vLLM, llama.cpp, Ollama ni TGI para estos pesos concretos, aunque los benchmarks se midieron en vLLM presumiblemente sobre la versión no cuantizada.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit | 24,0B | no disponible | Apache 2.0 | MLX safetensors 4 bits | Fine-tune de-refusal, solo Apple Silicon |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24,0B | no disponible | Apache 2.0 | safetensors | Modelo base oficial, sin modificaciones de rechazo |
| Tenet-24B-Mistral3.1-Unslop-v2 | 24,0B | no disponible | Apache 2.0 | safetensors | Versión sin cuantizar del mismo fine-tune |
| Mistral-Small-3.1-24B-Instruct-2503 en GGUF (comunidad) | 24,0B | no disponible | Apache 2.0 | GGUF | Alternativa para llama.cpp y Ollama en CPU/GPU |

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; no deben tomarse como resultados independientes.
- El fine-tune de de-refusal puede degradar los mecanismos de seguridad del modelo base y aumentar la probabilidad de generar contenido que el modelo original rechazaría; requiere evaluación propia antes de cualquier uso en producción.
- El soporte de idiomas se limita a inglés, chino y ruso; no se declara español, por lo que la calidad en castellano no está garantizada.
- La cuantización a 4 bits introduce pérdida de precisión respecto a la versión sin cuantizar, especialmente en tareas de razonamiento matemático y en instrucciones estrictas.
- El formato MLX restringe el despliegue a hardware Apple Silicon; no es portable a GPU NVIDIA sin reconversión.
- No se documentan sesgos conocidos, composición del dataset de entrenamiento ni procesos de alineación posteriores, lo que dificulta auditar el comportamiento del modelo.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre el comportamiento del fine-tune en dominios sensibles.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo de 24B, es esperable en dominios especializados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Modelo base sin cuantizar (Tenet): https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Modelo original de Mistral AI: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Repositorio GitHub del proyecto: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Informe de sistemas (DOI): https://doi.org/10.5281/zenodo.24845085
- Sitio web del proyecto: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección de modelos Tenet v2 en Hugging Face: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v2-thinking-safe-tri-anchor-unslop-and-domain-cka-gguf-6b00aec98d01429c224654d4

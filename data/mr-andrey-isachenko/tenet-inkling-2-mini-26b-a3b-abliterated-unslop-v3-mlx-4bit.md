# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit es una conversión a 4 bits para MLX del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un ajuste fino quirúrgico del modelo base thinkingmachines/Inkling-2-Mini. El modelo lo publica el desarrollador independiente mr-andrey-isachenko dentro de su línea de trabajo Tenet, orientada a eliminar comportamientos de rechazo excesivo ("de-refusal") y de estilo redundante ("de-slop") mediante la técnica que el autor denomina Lancet. La conversión se ha realizado con la receta de precisión mixta Strata-MLX en lugar de una cuantización uniforme a 4 bits con `mlx_lm.convert`.

El modelo es un Mixture-of-Experts (MoE) con 26.388.641.280 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (sufijo A3B), lo que lo sitúa en la categoría de modelos grandes con coste de inferencia contenido. Mantiene la torre de visión del modelo base, por lo que su pipeline es image-text-to-text, y está pensado para ejecutarse de forma nativa en Apple Silicon mediante `mlx`, `mlx-lm` y `mlx-vlm`.

Su relevancia actual radica en que ofrece una alternativa local, con licencia Apache 2.0 y optimizada para hardware de Apple, frente a despliegues en la nube de modelos MoE de tamaño similar, a costa de un ajuste fino agresivo que prioriza el cumplimiento de instrucciones y la conversación directa sobre la cautela por defecto del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), con torre de visión; librería MLX |
| Parámetros totales | 26.388.641.280 (26,4 B) |
| Parámetros activos | Aproximadamente 3 B (sufijo A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 4 bits con receta de precisión mixta Strata-MLX (no uniforme) |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 19,6 GB |

## Arquitectura y entrenamiento

El modelo parte de thinkingmachines/Inkling-2-Mini, un transformer MoE de 26,4 B de parámetros totales con unos 3 B activos por token, y conserva su torre de visión para entrada image-text-to-text. Sobre esa base, el autor aplica un ajuste fino de de-refusal y de-slop con la técnica Lancet, apoyado en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR, este último orientado a tareas de tipo SQL sobre incidentes con refuerzo. No se detalla en la información disponible el número de tokens de entrenamiento, la composición exacta del corpus ni si se emplearon RLHF o DPO más allá del componente RLVR implícito en el nombre del dataset.

La innovación técnica destacable de esta publicación no está en la arquitectura, sino en el proceso de cuantización: la receta Strata-MLX asigna precisiones distintas a distintas capas o expertos en lugar de aplicar 4 bits uniformes, lo que busca preservar la calidad del MoE tras la compresión. El resultado se distribuye como safetensors MLX y se ejecuta con `mlx-lm` y `mlx-vlm` en Apple Silicon; no se documenta en la información disponible el uso de decodificación especulativa ni de mecanismos de atención lineal.

## Capacidades

- Generación de texto conversacional multi-turno en inglés, chino y ruso.
- Razonamiento y matemáticas de nivel medio, con soporte de cadena de pensamiento (etiquetas think) según la model card.
- Comprensión de imágenes y respuesta image-text-to-text gracias a la torre de visión heredada del modelo base.
- Ejecución de instrucciones con formato estricto, evaluada mediante IFEval.
- Ajuste específico para reducir rechazos innecesarios y respuestas redundantes ("de-refusal" y "de-slop").
- Capacidad declarada de tareas de tipo SQL sobre incidentes, derivada del dataset Tenet-Incident-SQL-RLVR.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta de forma nativa con `mlx-lm` en Apple Silicon y permite mantener conversaciones multi-turno sin conexión a servicios externos, con los 26,4 B de parámetros en un repositorio de 19,6 GB apto para equipos con memoria unificada amplia.
- Análisis de capturas y documentos con imagen: al conservar la torre de visión, puede recibir una imagen junto a una pregunta y responder en texto, útil para extraer información de pantallas, diagramas o formularios.
- Generación de consultas SQL sobre datos de incidentes: el ajuste con Tenet-Incident-SQL-RLVR lo hace adecuado para traducir descripciones de incidentes a consultas SQL en herramientas internas de operaciones.
- Atención al cliente en inglés, chino o ruso: el soporte trilingüe y el ajuste de de-refusal permiten respuestas directas en escenarios donde el modelo base tendería a rechazar o a añadir cautelas excesivas.
- Prototipado de asistentes con instrucciones estrictas: su puntuación en IFEval (0,62 de precisión estricta a nivel de prompt) lo hace utilizable en pipelines donde el formato de salida está definido y se valida automáticamente.
- Evaluación de técnicas de cuantización en MoE: sirve como referencia práctica para comparar la receta Strata-MLX frente a una cuantización uniforme a 4 bits en tareas de matemáticas (GSM8K) y conocimiento (MMLU-Pro).
- Despliegue en LM Studio: las etiquetas del modelo incluyen lmstudio, lo que facilita su carga en ese entorno de escritorio para pruebas rápidas sin escribir código.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados), ejecutados con Tenet OpenEvals sobre vLLM:

| Benchmark | Métrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,3260 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy (zero-shot) | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos en estos mismos benchmarks.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 19,6 GB en 4 bits, por lo que se necesita al menos esa cantidad de memoria unificada más el margen para el contexto y la caché KV.
- Hardware objetivo: Apple Silicon (M1/M2/M3/M4) con memoria unificada suficiente; un equipo de 32 GB puede alojarlo con contexto moderado, y 64 GB o más ofrece holgura.
- GPU NVIDIA: no es el objetivo de esta conversión; para CUDA habría que usar la versión no MLX del modelo base o del ajuste Tenet.
- Consumer GPU: no cabe en GPUs de 8 o 12 GB; en el ecosistema Apple equivale a un Mac de gama alta.
- Opciones de despliegue: `mlx`, `mlx-lm`, `mlx-vlm` y LM Studio (etiqueta lmstudio). vLLM, llama.cpp, Ollama y TGI no aplican a este formato MLX.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Unslop-v3-MLX-4bit | 26,4 B totales / ~3 B activos | no disponible | Apache 2.0 | safetensors MLX 4 bits | Ajuste de de-refusal y de-slop, visión, solo Apple Silicon |
| thinkingmachines/Inkling-2-Mini (base) | 26,4 B totales / ~3 B activos | no disponible | no disponible | safetensors | Modelo original sin ajuste Tenet ni cuantización MLX |
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26,4 B totales / ~3 B activos | no disponible | no disponible | safetensors | Ajuste Tenet en precisión completa, base de esta conversión |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato.

## Limitaciones y advertencias

- Los benchmarks están declarados por el autor y marcados como no verificados; conviene tratarlos como orientativos.
- El ajuste de de-refusal puede reducir la cautela del modelo ante peticiones sensibles; es necesario evaluar su comportamiento antes de exponerlo a usuarios finales.
- MATH-500 con 0,326 de precisión indica un rendimiento matemático limitado en problemas de competición; no es adecuado como solver matemático avanzado.
- Solo cubre inglés, chino y ruso; no hay soporte declarado de castellano.
- La cuantización a 4 bits, aunque use precisión mixta, introduce pérdida de calidad respecto al ajuste en precisión completa.
- El formato MLX limita el despliegue a Apple Silicon; no es portable a servidores NVIDIA sin reconvertir.
- No se documenta la longitud de contexto, lo que impide planificar cargas con ventanas largas.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y los datasets de ajuste deben revisarse por separado si se redistribuye.
- Riesgo de alucinación y sesgos: no se documentan evaluaciones específicas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base del ajuste: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Repositorio GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Notebook de Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- Paquete PyPI: https://pypi.org/project/tenet-lab/
- DOI del paper v4: https://doi.org/10.5281/zenodo.24945467
- DOI del informe de sistemas: https://doi.org/10.5281/zenodo.24845085
- Sitio web: https://tenet-lab.org
- Foundry: https://foundry.tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1

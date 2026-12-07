# mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit

## Resumen

Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit es una conversión cuantizada a 4 bits en formato MLX del fine-tune Tenet-24B-Mistral3.1-Unslop-v2, desarrollado por el investigador independiente mr-andrey-isachenko sobre la base de mistralai/Mistral-Small-3.1-24B-Instruct-2503. El modelo parte de la arquitectura Mistral Small 3.1, un transformer multimodal de 24.011.361.280 parámetros con capacidades de texto e imagen, y aplica un proceso de "de-refusal" quirúrgico (etiquetado como abliterated) junto con un ajuste denominado unslop orientado a reducir respuestas evasivas y verbosidad excesiva.

La relevancia de esta variante concreta reside en su receta de cuantización: en lugar de una conversión uniforme a 4 bits con mlx_lm.convert, emplea el método Strata-MLX de precisión mixta, que preserva determinadas capas en BF16 o 8 bits y comprime únicamente la capacidad "fría" del checkpoint. El resultado es un paquete de 16 GB que se ejecuta de forma nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm, y que también puede cargarse en LM Studio.

El modelo está publicado bajo licencia Apache 2.0, declara soporte para inglés, chino y ruso, y mantiene el pipeline image-text-to-text heredado del modelo base, por lo que conserva la torre de visión de Mistral Small 3.1. Su difusión es todavía reducida (341 descargas en el momento de la consulta), lo que conviene tener en cuenta al evaluar su madurez para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral Small 3.1), conversión MLX con precisión mixta Strata-MLX |
| Parametros totales | 24.011.361.280 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4 bits (MLX), con capas preservadas en BF16 y 8 bits segun la receta Strata-MLX |
| Idiomas soportados | en, zh, ru |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), tamano de repo 16,0 GB |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Mistral Small 3.1 24B Instruct (marzo de 2025), un transformer denso con torre de visión que permite entrada image-text-to-text. Sobre ese checkpoint, el autor aplica un fine-tune propio (Tenet-24B-Mistral3.1-Unslop-v2) descrito como "de-refusal / de-slop quirúrgico" mediante su motor Lancet, apoyado en tres datasets propios: Tenet-Contrast-TriAnchor, Tenet-Unslop-Arena-Bench y Tenet-Incident-SQL-RLVR. Este último sugiere un componente de entrenamiento con refuerzo verificable (RLVR) orientado a tareas de SQL sobre incidentes.

La innovación técnica destacable no está en el entrenamiento sino en la cuantización: Strata-MLX mantiene congeladas en BF16 o 8 bits las partes sensibles del checkpoint y comprime solo las capas de menor impacto, en lugar de aplicar un 4 bits uniforme. Según la model card, esta receta conserva las puntuaciones del checkpoint padre FP8 dentro del ruido de medición. No se especifican en la información disponible el número de tokens de entrenamiento, la composición detallada del dataset ni si hubo RLHF o DPO más allá del componente RLVR mencionado.

## Capacidades

- Generación de texto conversacional multi-turno, con ajuste específico para reducir evasivas y respuestas excesivamente prolijas.
- Razonamiento matemático y aritmético, con resultados medidos en GSM8K y MATH-500.
- Comprensión de imágenes y respuesta image-text-to-text gracias a la torre de visión heredada de Mistral Small 3.1.
- Generación y análisis de SQL, con un dataset de entrenamiento específico de incidentes SQL (Tenet-Incident-SQL-RLVR).
- Seguimiento de instrucciones verificable mediante IFEval, con métricas a nivel de prompt e instrucción.
- Soporte multilingüe declarado para inglés, chino y ruso.
- Compatibilidad con tool calling y function calling heredada del modelo base Mistral Small 3.1 Instruct (no se detalla en la información disponible una validación específica tras el fine-tune).
- Ejecución nativa en Apple Silicon mediante mlx, mlx-lm y mlx-vlm; también cargable en LM Studio.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta íntegramente en Apple Silicon con mlx-vlm, lo que permite desplegar un asistente de 24B sin GPU dedicada ni conexión a la nube, útil para prototipado y uso personal con datos sensibles.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede recibir capturas de gráficos, tablas o formularios y generar descripciones o extracciones, integrándose en flujos de digitalización en escritorio.
- Generación y revisión de SQL: el entrenamiento con Tenet-Incident-SQL-RLVR lo hace adecuado para tareas de escritura de consultas, diagnóstico de errores en pipelines de datos y asistencia a equipos de analítica.
- Razonamiento matemático asistido: con un 89,8 % de accuracy en GSM8K y un 51,2 % en MATH-500, sirve para resolver problemas aritméticos de nivel escolar y problemas de competición de dificultad media en entornos educativos o de validación.
- Evaluación de robustez y alineación: al ser una variante "abliterated", es útil como objeto de estudio para investigadores que analizan cómo el de-refusal afecta al comportamiento del modelo, la seguridad y la calidad de las respuestas.
- Prototipado de agentes con contexto multimodal en local: combinado con mlx-lm y un orquestador ligero, permite construir agentes de un solo paso o multi-step en estaciones de trabajo Mac sin infraestructura GPU.
- Fine-tuning y experimentación con LoRA: el ecosistema tenet-lab permite exportar LoRA en formato GGUF y personalizar presets (unslop-only, terse-think) en pocos minutos, lo que facilita adaptaciones de dominio sobre esta base.

## Benchmarks y rendimiento

Resultados declarados por el autor (model-index de la model card), medidos sobre el checkpoint padre FP8 y que, según la model card, la conversión Strata-MLX 4 bits conserva dentro del ruido de medición. Las métricas no están verificadas de forma independiente.

| Benchmark | Metrica | Resultado |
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

No se han publicado en la información disponible resultados de benchmarks comparativos con otros modelos ni mediciones de latencia o throughput.

## Requisitos de hardware

- VRAM o memoria unificada estimada: el repo pesa 16,0 GB, por lo que se necesita al menos esa cantidad de memoria libre; en la práctica, conviene disponer de 18-20 GB para el modelo más caché KV y el procesador de visión.
- Plataforma objetivo: Apple Silicon con memoria unificada suficiente (familias M2 Pro/Max, M3 Pro/Max, M4 Pro/Max y equivalentes). No está pensado para CUDA.
- GPU dedicadas: no aplica de forma nativa; para CUDA, Linux o Windows el autor remite a la escalera GGUF oficial (Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF) para usar con llama.cpp u Ollama.
- Cabe en GPU de consumo: en el ecosistema Apple, sí en equipos con 24 GB o más de memoria unificada; en el ecosistema NVIDIA, no con estos pesos MLX, sino a través de la variante GGUF.
- Opciones de despliegue: mlx, mlx-lm, mlx-vlm, LM Studio (búsqueda directa del nombre del modelo) y, para otras plataformas, llama.cpp u Ollama con la versión GGUF.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit | 24,0B | no disponible | Apache 2.0 | MLX safetensors 4 bits | Fine-tune de-refusal sobre Mistral Small 3.1, solo Apple Silicon |
| mistralai/Mistral-Small-3.1-24B-Instruct-2503 | 24,0B | no disponible en la informacion | Apache 2.0 | safetensors BF16 | Modelo base oficial, sin de-refusal ni cuantizacion MLX |
| Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF | 24,0B | no disponible | Apache 2.0 | GGUF | Misma receta Tenet, para llama.cpp y Ollama en CUDA, Linux y Windows |
| Tenet-24B-Mistral3.1-Unslop-v2 (padre FP8) | 24,0B | no disponible | Apache 2.0 | safetensors FP8 | Checkpoint de referencia del que deriva esta conversión; puntuaciones declaradas idénticas dentro del ruido |

No se dispone de datos de rendimiento de terceros para establecer comparaciones cuantitativas con alternativas de otros autores.

## Limitaciones y advertencias

- El proceso "abliterated" elimina deliberadamente mecanismos de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, sesgado o inapropiado; no es recomendable para aplicaciones orientadas al público sin filtros adicionales.
- Las métricas de benchmarks son declaradas por el autor, no verificadas de forma independiente, y proceden del checkpoint padre FP8, no de una evaluación directa de estos pesos MLX 4 bits.
- La cuantización a 4 bits, aun con precisión mixta, puede degradar tareas sensibles como matemáticas complejas o generación estructurada; conviene validar en el dominio concreto antes de producción.
- Cobertura idiomática limitada a inglés, chino y ruso; el rendimiento en castellano no está documentado y probablemente sea inferior.
- La longitud de contexto no se especifica en la información disponible; no debe asumirse la del modelo base sin verificación.
- El modelo está empaquetado para MLX y Apple Silicon; en otras plataformas requiere la variante GGUF, con posibles diferencias de comportamiento.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías sobre la calidad ni la seguridad del fine-tune; la responsabilidad de filtrado y moderación recae en el integrador.
- Proyecto de un único investigador, con 341 descargas y escasa validación comunitaria; el soporte y la continuidad no están garantizados.
- Riesgo de alucinación inherente a los modelos de 24B, especialmente en tareas de conocimiento factual (GPQA Diamond en torno al 39 %) y en contextos multimodales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-MLX-4bit
- Checkpoint padre FP8: https://huggingface.co/mr-andrey-isachenko/Tenet-24B-Mistral3.1-Unslop-v2
- Variante GGUF: https://huggingface.co/mr-andrey-isachenko/Tenet-Mistral-Small-3.1-24B-Abliterated-Unslop-v2-GGUF
- Modelo base: https://huggingface.co/mistralai/Mistral-Small-3.1-24B-Instruct-2503
- Dataset Tenet-Contrast-TriAnchor: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Contrast-TriAnchor
- Dataset Tenet-Unslop-Arena-Bench: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Unslop-Arena-Bench
- Dataset Tenet-Incident-SQL-RLVR: https://huggingface.co/datasets/mr-andrey-isachenko/Tenet-Incident-SQL-RLVR
- Repositorio GitHub tenet-lab: https://github.com/mrAndreyIsachenko/tenet-lab
- Paquete PyPI tenet-lab: https://pypi.org/project/tenet-lab/
- Sitio del proyecto: https://tenet-lab.org
- Tenet Foundry: https://foundry.tenet-lab.org
- Notebook de personalización en Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- DOI Zenodo: https://doi.org/10.5281/zenodo.24705758

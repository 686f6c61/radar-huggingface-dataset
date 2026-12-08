# bambocher/Qwen3.5-2B-oQ2e-mtp

## Resumen

Qwen3.5-2B-oQ2e-mtp es una cuantización mixta del modelo Qwen3.5-2B, publicada por el usuario bambocher en Hugging Face. No se trata de un modelo entrenado desde cero, sino de una versión comprimida del checkpoint original de Qwen, orientada a la inferencia eficiente en Apple Silicon mediante la librería MLX. La cuantización se ha realizado con la herramienta oQ (oMLX v0.7.3), que aplica precisión mixta por capas en lugar de una cuantización uniforme.

El checkpoint resultante ocupa 1,342 GiB de almacenamiento para 2.274 millones de parámetros lógicos, con un promedio efectivo de 5,069 bits por peso. La distribución es muy heterogénea: un 33,2% de los pesos se almacena a 2 bits y un 15% se mantiene en BF16, lo que indica que la herramienta preserva en alta precisión las capas consideradas sensibles (probablemente embeddings, cabezas de atención o proyecciones críticas) mientras comprime agresivamente el resto.

El modelo incluye tres componentes diferenciados: el modelo de lenguaje (1.882 millones de parámetros), un módulo de visión (331 millones) y una cabeza MTP (Multi-Token Prediction, 61 millones). La presencia de visión y MTP indica que el Qwen3.5-2B original es multimodal y soporta decodificación especulativa mediante predicción multi-token. Es relevante para desarrolladores que quieran ejecutar un modelo multimodal pequeño en un Mac con memoria unificada limitada, aunque la licencia y los idiomas no están declarados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.5) con cabeza MTP; cuantización mixta por capas |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Affine 2-bit (group 64), 3-bit (group 128 y 64), 4-bit (group 64), 5-bit (group 64), 8-bit (group 64) y BF16; promedio efectivo 5,069 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-2B, un transformer multimodal de la familia Qwen3.5 que combina un modelo de lenguaje de 1.882 millones de parámetros con un codificador visual de 331 millones. La cabeza MTP (0,061 mil millones de parámetros) permite la predicción de múltiples tokens por paso, técnica habitualmente empleada para decodificación especulativa y aceleración de la generación. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, ya que la model card del repositorio solo documenta el proceso de cuantización.

La innovación técnica de esta publicación es la cuantización mixta de oQ: en lugar de aplicar un único ancho de bits, asigna precisiones distintas por tensor. El desglose muestra que el 33,2% de los pesos lógicos usa 2 bits con grupo 64, el 46,2% usa 3 bits (grupos 64 y 128), el 15% permanece en BF16 y el resto se reparte entre 4, 5 y 8 bits. Este esquema busca minimizar la pérdida de calidad en capas sensibles mientras reduce el tamaño total del checkpoint a 1,342 GiB, aproximadamente un 10% del tamaño que ocuparía en BF16.

## Capacidades

- Generación de texto y razonamiento general, heredadas del modelo base Qwen3.5-2B.
- Procesamiento de imágenes: el módulo de visión de 331 millones de parámetros permite tareas de comprensión visual (descripción de imágenes, VQA, extracción de información).
- Predicción multi-token (MTP): la cabeza dedicada habilita decodificación especulativa para acelerar la inferencia.
- Capacidades multilingües: no disponibles en la información del repositorio; dependen del modelo base.
- Tool calling y function calling: no confirmado en la información disponible.
- Modo de razonamiento extendido (etiquetas think): no confirmado en la información disponible.
- Ejecución en Apple Silicon mediante MLX, con soporte nativo de memoria unificada.

## Casos de uso

- Inferencia local en Mac con memoria unificada limitada: el checkpoint de 1,342 GiB permite cargar un modelo multimodal de 2.274 millones de parámetros en equipos con 8-16 GB de RAM unificada usando MLX, algo inviable con el modelo en BF16.
- Análisis de imágenes en local para privacidad: el módulo de visión permite procesar capturas, documentos escaneados o fotografías sin enviar datos a la nube, adecuado para entornos con requisitos de confidencialidad.
- Prototipado rápido de asistentes multimodales: la combinación de texto e imagen en un modelo pequeño facilita iterar en demos y pruebas de concepto en portátiles Apple.
- Generación de texto asistida con baja latencia: la cabeza MTP y la cuantización agresiva reducen el coste por token, útil para autocompletado o respuestas cortas en aplicaciones de escritorio.
- Educación e investigación: permite estudiar el efecto de la cuantización mixta en la calidad de un modelo multimodal sin necesidad de GPUs dedicadas.
- Procesamiento por lotes en local: para tareas de clasificación o resumen de documentos e imágenes en pequeños volúmenes, donde no se justifica el coste de una API en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 1,4 GB para los pesos en disco; en ejecución, MLX necesita memoria adicional para activaciones y caché KV, por lo que se recomienda un mínimo de 4-6 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (series M1, M2, M3, M4) con memoria unificada; la librería MLX no está pensada para GPUs NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en cualquier Mac con al menos 8 GB de memoria unificada; no aplica a GPUs dedicadas de consumo por la dependencia de MLX.
- Opciones de despliegue: MLX (librería nativa), mlx-lm y herramientas compatibles con el ecosistema oMLX; no se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-oQ2e-mtp | 2,274B | no disponible | MLX safetensors (2-16 bits mixto) | no disponible | Hugging Face (41 descargas) |
| Qwen3.5-2B (original) | ~2,27B | no disponible | safetensors BF16 | no disponible | Hugging Face (repo oficial Qwen) |
| Qwen2.5-VL-3B | ~3,75B | 32.768 tokens (referencia) | safetensors, GGUF | Apache 2.0 (referencia) | Hugging Face, Ollama |

La comparativa con el original es directa: esta versión reduce el almacenamiento de aproximadamente 4,5 GB en BF16 a 1,342 GiB, a costa de una posible degradación de calidad no documentada. Frente a alternativas multimodales pequeñas como Qwen2.5-VL-3B, este checkpoint ofrece menor tamaño en disco pero está restringido al ecosistema MLX y carece de licencia declarada, lo que limita su uso comercial.

## Limitaciones y advertencias

- La cuantización a 2 y 3 bits en dos tercios de los pesos puede degradar la calidad de generación y la comprensión visual; no se han publicado evaluaciones que cuantifiquen esa pérdida.
- La licencia no está declarada en el repositorio, por lo que no se puede confirmar si se permite uso comercial; se debe consultar la licencia del modelo base Qwen3.5-2B original.
- Los idiomas soportados no están documentados; el comportamiento multilingüe depende del modelo base y puede verse afectado por la cuantización.
- Riesgo de alucinación inherente a modelos de 2B parámetros, potencialmente agravado por la compresión agresiva.
- Dependencia exclusiva de MLX y Apple Silicon: no es desplegable en GPUs NVIDIA, AMD ni en servidores x86 convencionales sin conversión adicional.
- El repositorio tiene solo 41 descargas y 0 likes, sin validación comunitaria ni resultados de benchmarks; se recomienda evaluar antes de usar en producción.
- La model card indica una re-cuantización el 2026-11-12 con oMLX v0.7.3; versiones anteriores pueden diferir en calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/bambocher/Qwen3.5-2B-oQ2e-mtp
- Herramienta oQ (oMLX): https://github.com/jundot/omlx

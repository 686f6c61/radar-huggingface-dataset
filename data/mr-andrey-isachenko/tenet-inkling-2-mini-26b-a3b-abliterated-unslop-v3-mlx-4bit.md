# mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit

## Resumen

Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit es una cuantización oficial en 4 bits para MLX del modelo Tenet-26B-A3B-Inkling2-Unslop-v3, un ajuste fino del modelo base `thinkingmachines/Inkling-2-Mini` realizado por el autor mr-andrey-isachenko. El ajuste se centra en lo que el autor denomina "de-refusal / de-slop" mediante su motor Lancet, es decir, reducir rechazos innecesarios y eliminar respuestas de relleno, manteniendo un enfoque conversacional.

El modelo es de tipo Mixture of Experts (MoE) con 26.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura 26B-A3B. Soporta entrada de texto e imagen (pipeline `image-text-to-text`) e idiomas inglés, chino y ruso. La conversión a 4 bits se ha realizado con la receta de precisión mixta Strata-MLX en lugar de una cuantización uniforme con `mlx_lm.convert`.

Su relevancia radica en que permite ejecutar un MoE de 26B en Apple Silicon de forma nativa mediante `mlx`, `mlx-lm` y `mlx-vlm`, con un tamaño de repositorio de 19,6 GB y licencia Apache 2.0, lo que facilita su uso en entornos locales de desarrollo e investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con arquitectura de bucle, etiqueta `inkling2_loop` |
| Parametros totales | 26B (según nomenclatura 26B-A3B; recuento sin verificar) |
| Parametros activos | 3B (según nomenclatura 26B-A3B; recuento sin verificar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4-bit (receta Strata-MLX de precisión mixta) |
| Idiomas soportados | en, zh, ru |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo deriva de `thinkingmachines/Inkling-2-Mini`, un modelo MoE con arquitectura de bucle (`inkling2_loop`) y capacidad multimodal de texto e imagen. La variante aquí publicada es un ajuste fino del autor mr-andrey-isachenko sobre ese modelo base, orientado a conversación y a la reducción de rechazos y de respuestas superfluas ("unslop"), seguido de una cuantización a 4 bits con la receta Strata-MLX de precisión mixta.

Los datasets declarados en la model card son `Tenet-Contrast-TriAnchor`, `Tenet-Unslop-Arena-Bench` y `Tenet-Incident-SQL-RLVR`, lo que sugiere entrenamiento con datos de contraste, evaluación de estilo conversacional y refuerzo con datos SQL de incidentes (RLVR). No se dispone de información sobre el número de tokens de entrenamiento, la composición detallada del dataset ni si se aplicaron técnicas como RLHF o DPO. Tampoco se documentan innovaciones técnicas adicionales más allá de la propia arquitectura MoE en bucle y la receta de cuantización mixta.

## Capacidades

- Generación de texto conversacional multi-turno.
- Razonamiento y resolución de problemas matemáticos (con etiquetas think, según la model card).
- Procesamiento de imágenes y texto (pipeline `image-text-to-text`, etiqueta `vision`).
- Capacidades multilingües en inglés, chino y ruso.
- Ajuste orientado a reducir rechazos ("de-refusal") y respuestas de relleno ("de-slop").
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede ejecutarse de forma nativa con `mlx-lm` y `mlx-vlm` en un Mac con chip Apple, gestionando conversaciones multi-turno sin depender de la nube, gracias a su cuantización 4-bit y a su naturaleza MoE que activa solo ~3B parámetros por token.
- Análisis de imágenes con descripción textual: al soportar `image-text-to-text`, puede emplearse para extraer información de capturas, diagramas o documentos escaneados y generar resúmenes o respuestas en inglés, chino o ruso.
- Atención al cliente en entornos multilingües: su ajuste "de-refusal" y "de-slop" reduce respuestas evasivas o innecesariamente largas, lo que resulta adecuado para interacciones de soporte donde se requiere concisión y disponibilidad para responder.
- Evaluación de instrucciones y cumplimiento de formato: con un 62,3 % de precisión estricta a nivel de prompt en IFEval, puede usarse en tareas donde se exige seguir instrucciones estructuradas, como generación de informes con formato fijo.
- Resolución de problemas matemáticos de nivel escolar: con un 89,9 % de precisión en GSM8K, es viable para tutores automáticos o generación de explicaciones paso a paso en inglés.
- Prototipado de pipelines de visión y lenguaje en investigación: al ser un modelo MoE multimodal con licencia Apache 2.0 y pesos abiertos, sirve como base para experimentos de investigación en entornos locales sin coste de API.
- Generación de código SQL en contextos de incidentes: el dataset `Tenet-Incident-SQL-RLVR` sugiere entrenamiento específico en consultas SQL para análisis de incidentes, lo que lo hace adecuado para asistentes de diagnóstico de bases de datos.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados):

| Benchmark | Metrica | Valor |
|---|---|---|
| IFEval | Prompt-level Strict Accuracy | 0,6229 |
| IFEval | Instruction-level Strict Accuracy | 0,6151 |
| MATH-500 | Accuracy | 0,326 |
| GSM8K | Strict Match | 0,7976 |
| GSM8K | Accuracy | 0,8992 |
| GSM8K | Flexible Extract | 0,8992 |
| GPQA Diamond | Accuracy | 0,4192 |
| GPQA Diamond | Zero-shot Accuracy | 0,4192 |
| MMLU-Pro | Accuracy | 0,6190 |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,6 GB en cuantización 4-bit, por lo que se requiere al menos ~20 GB de memoria unificada o VRAM para cargar los pesos completos.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con al menos 24 GB de memoria unificada) para ejecución nativa con MLX. No se indica soporte para GPU NVIDIA en esta variante concreta (formato MLX).
- Cabe en GPU de consumo: sí, en Mac con chip Apple de 24 GB o superior. No está diseñado para GPU NVIDIA de consumo en este formato.
- Opciones de despliegue: `mlx`, `mlx-lm`, `mlx-vlm`, LM Studio (etiqueta `lmstudio`). No se menciona soporte para vLLM, llama.cpp, Ollama o TGI en esta variante MLX.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit | 26B totales / 3B activos | no disponible | apache-2.0 | safetensors (MLX 4-bit) | Ajuste "de-refusal/de-slop" sobre Inkling-2-Mini |
| thinkingmachines/Inkling-2-Mini (base) | 26B totales / 3B activos (según nomenclatura) | no disponible | no disponible | no disponible | Modelo base sin ajuste Tenet |
| Tenet-26B-A3B-Inkling2-Unslop-v3 | 26B totales / 3B activos | no disponible | apache-2.0 | no disponible | Versión sin cuantizar del mismo ajuste |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`).
- El ajuste "de-refusal" puede reducir los mecanismos de seguridad del modelo base, lo que supone un riesgo en aplicaciones sensibles.
- El modelo solo soporta inglés, chino y ruso; no hay soporte documentado para español.
- La longitud de contexto no está documentada, lo que dificulta planificar aplicaciones con ventanas largas.
- La cuantización a 4 bits puede degradar la precisión respecto al modelo sin cuantizar, especialmente en tareas de razonamiento matemático (MATH-500 con 32,6 % de precisión).
- El formato MLX limita el despliegue a entornos Apple Silicon; no es directamente utilizable en GPU NVIDIA sin reconversión.
- La licencia Apache 2.0 permite uso comercial, pero el ajuste "de-refusal" debe evaluarse cuidadosamente en producción por implicaciones de seguridad y cumplimiento.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/mr-andrey-isachenko/Tenet-Inkling-2-Mini-26B-A3B-Abliterated-Unslop-v3-MLX-4bit
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión sin cuantizar: https://huggingface.co/mr-andrey-isachenko/Tenet-26B-A3B-Inkling2-Unslop-v3
- GitHub: https://github.com/mrAndreyIsachenko/tenet-lab
- Colab: https://colab.research.google.com/github/mrAndreyIsachenko/tenet-lab/blob/main/notebooks/tenet_1click_colab_t4.ipynb
- PyPI: https://pypi.org/project/tenet-lab/
- Paper v4 (DOI): https://doi.org/10.5281/zenodo.24945467
- Systems Report (DOI): https://doi.org/10.5281/zenodo.24845085
- Website: https://tenet-lab.org
- Colección HF Tenet v3: https://huggingface.co/collections/mr-andrey-isachenko/tenet-v3-strata-and-tier-aware-moe-lancet-h21-h22-6b095c687e525659415bd6f1
- Benchmark SecGym-Eval: https://huggingface.co/datasets/tenet-lab/SecGym-Eval
- Foundry: https://foundry.tenet-lab.org

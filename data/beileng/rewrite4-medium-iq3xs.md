# beileng/rewrite4-medium-iq3xs

## Resumen

rewrite4-medium-iq3xs es una cuantización GGUF IQ3_XS del modelo rewrite4-medium, un modelo de lenguaje denso de 27.320.697.856 parámetros (unos 27,3B) desarrollado por el usuario beileng sobre el modelo base Qwen/Qwen3.8-27B. Está especializado en la reescritura de texto en chino para eliminar el estilo "AI" en novelas web, ficción china y textos de rol, tarea conocida como "去 AI 味" (eliminación del sabor a IA). No es un modelo de creación desde cero ni de continuación narrativa, sino de reescritura de texto ya existente.

El modelo se distribuye en un único archivo GGUF de aproximadamente 11,4 GiB (12,2 GB en el repositorio), pensado para equipos con 12 GiB de VRAM mediante llama.cpp. Conserva el cabezal de predicción especulativa MTP embebido (`blk.64.nextn.*`) para acelerar la decodificación. La cuantización utiliza una matriz de importancia v15 y una receta de precisión mixta v2.

El autor indica que existe una generación posterior, rewrite4-flash, basada en Qwen/Qwen4-35B-A3B con arquitectura MoE dispersa (3B activos por token) y alineamiento mediante RL en línea (GRM + BRPO), que según su model card supera a esta versión en calidad de reescritura, consistencia de persona y hablante, estabilidad lógica y despliegue en dispositivos locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen/Qwen3.8-27B), con cabezal MTP embebido para decodificación especulativa |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada; la model card recomienda configurar el servidor con 14336 o 16384 tokens |
| Tipos de cuantizacion | GGUF IQ3_XS (esta versión); la familia incluye BF16, FP8, NVFP4, Q8_0, IQ4_XS, Q4_K_M y Q3_K_M |
| Idiomas soportados | Chino (zh); la model card menciona refuerzo de consistencia multilingüe, pero el idioma declarado en metadatos es únicamente zh |
| Licencia | Apache-2.0 (según la model card, los términos concretos se rigen por la licencia oficial de Qwen) |
| Formato de pesos | GGUF (archivo `rewrite4-medium-IQ3_XS.gguf`, ~11,4 GiB) |

## Arquitectura y entrenamiento

rewrite4-medium es un modelo denso de 27,3B parámetros ajustado a partir de Qwen/Qwen3.8-27B. Está entrenado sobre el conjunto de datos v15 del autor, orientado a reescritura de novelas chinas y textos de rol, con especial énfasis en dominios periféricos, preservación sin pérdida de barras de estado frontend y etiquetas HTML, y consistencia de persona y hablante. La model card menciona dos fases de entrenamiento y un ajuste fino de rango por capas mediante SVD, detalles que remite al informe técnico `TECHNICAL_REPORT.md` del repositorio.

La cuantización IQ3_XS emplea una matriz de importancia v15 y una receta de precisión mixta v2. El archivo conserva el cabezal MTP (multi-token prediction) embebido bajo el prefijo `blk.64.nextn.*`, que permite usar decodificación especulativa con `--spec-type draft-mtp` en llama.cpp. Existe además un cabezal borrador externo opcional (DFlash2 Draft, 3,6 GiB) cuya aceleración el autor describe como limitada. No se detallan en la información disponible el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO en esta versión.

## Capacidades

- Reescritura de texto en chino para eliminar el estilo "AI" en novelas web, ficción y textos de rol.
- Preservación sin pérdida de barras de estado frontend y etiquetas HTML durante la reescritura.
- Refuerzo de consistencia de persona gramatical y de hablante en textos narrativos largos.
- Mejora de expresión en dominios periféricos o poco representados.
- Consistencia multilingüe reforzada según la model card, aunque el único idioma declarado en metadatos es el chino.
- Decodificación especulativa mediante cabezal MTP embebido (compatible con llama.cpp).
- Generación de texto conversacional (etiqueta `conversational` en el Hub).
- Compatible con endpoints de inferencia estándar (`endpoints_compatible`).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni razonamiento agéntico multi-paso.

## Casos de uso

- Reescritura de capítulos de novelas web: el modelo toma un capítulo generado por IA y lo reescribe para eliminar fórmulas repetitivas y giros "de IA", manteniendo la trama y los personajes. Es su tarea principal y para la que fue entrenado.
- Limpieza de texto de rol conversacional: en plataformas de rol o chatbots narrativos, se usa para reescribir respuestas generadas por otros modelos y darles un tono más natural y menos mecánico.
- Preservación de HTML y barras de estado en ficción interactiva: el modelo está entrenado para no romper etiquetas HTML ni barras de estado frontend, lo que lo hace adecuado para pipelines de reescritura sobre textos con marcado.
- Control de calidad editorial en pipelines de publicación: integrado vía llama.cpp o llama-server, puede procesar lotes de capítulos antes de publicación para homogeneizar el estilo.
- Reescritura local en equipos de 12 GiB de VRAM: al ser una cuantización IQ3_XS de 11,4 GiB, permite ejecutar un modelo de 27B en GPUs de gama consumer alta (por ejemplo, RTX 3060 de 12 GB o RTX 4070 Ti de 12 GB) sin depender de la nube.
- Evaluación comparativa de estilos narrativos: junto con el modelo de puntuación mencionado en la model card (jevnovel3 0.8B), puede usarse para generar variantes de un mismo texto y medir su calidad antes de elegir una.
- Investigación sobre eliminación de sesgo estilístico de IA en corpus chinos: útil para estudiar cómo se comportan los modelos locales en tareas de reescritura controlada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K ni métricas similares; remite al informe técnico `TECHNICAL_REPORT.md` del repositorio para detalles de entrenamiento y evaluación.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 11,4 GiB para los pesos en IQ3_XS, más el espacio de contexto y el estado KV. Con contexto de 16384 tokens, se recomienda una GPU de 12 GiB o superior; el autor indica que está pensado para equipos de 12 GiB de VRAM.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070 Ti 12 GB, RTX 4080 16 GB, RTX 4090 24 GB, A100 40/80 GB, H100. Para contextos largos o mayor margen, se recomienda 16 GB o más.
- Cabe en GPU consumer: sí, en GPUs de 12 GB con contexto moderado; para contexto de 16384 tokens conviene al menos 16 GB.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF. La model card proporciona un comando de ejemplo con `llama-server -ngl 99 -c 16384 --spec-type draft-mtp --draft-max 2`.
- Latencia y throughput: no disponibles en la información proporcionada. La decodificación especulativa con MTP puede reducir la latencia, pero no se publican cifras concretas.
- Parámetros de muestreo recomendados por el autor: `temperature = 0.90`, `min_p = 0.08`, `top_p = 1.0`, `top_k = 0`, `repeat_penalty = 1.0`, `max_tokens = 10240`. El autor advierte de que usar top_p/top_k o penalizaciones de repetición provoca errores gramaticales y omisiones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| rewrite4-medium-iq3xs (este) | 27,3B denso | No disponible (recomendado 14336-16384) | Apache-2.0 | GGUF IQ3_XS, ~11,4 GiB | Especializado en reescritura de novelas chinas; cabezal MTP embebido |
| rewrite4-medium-bf16 | 27,3B denso | No disponible | Apache-2.0 | BF16, 50,9 GiB | Misma familia, calidad de referencia |
| rewrite4-medium-iq4xs | 27,3B denso | No disponible | Apache-2.0 | GGUF IQ4_XS, 13,4 GiB | Misma familia, recomendado para 16 GB de VRAM |
| rewrite4-flash (Qwen4-35B-A3B) | 35B MoE, 3B activos | No disponible | Apache-2.0 | NVFP4, GGUF Q4_K_M, Q3_K_M | Generación posterior con RL en línea (GRM + BRPO); el autor la presenta como superior en calidad y despliegue |

## Limitaciones y advertencias

- La cuantización IQ3_XS es una compresión agresiva de 3 bits; el autor advierte de que la probabilidad de repeticiones o desviaciones de detalle es algo mayor que en cuantizaciones superiores. Recomienda probar con textos propios antes de usarla en producción.
- El modelo está especializado en reescritura de texto existente, no en creación desde cero ni continuación narrativa; usarlo fuera de esa tarea puede dar resultados pobres.
- El idioma declarado es únicamente chino (zh); aunque la model card menciona consistencia multilingüe reforzada, no hay garantía de calidad en otros idiomas.
- Riesgo de alucinación y de deriva de contenido en textos largos, especialmente con la cuantización IQ3_XS.
- La model card indica que el modelo es solo para fines de investigación y pide no usarlo para generaciones ilegales o contrarias a la normativa. La licencia es Apache-2.0, pero los términos concretos se rigen por la licencia oficial de Qwen.
- Es imprescindible usar el archivo `INSTRUCTION.txt` incluido en el repositorio; el autor advierte de que no debe reutilizarse el prompt de rewrite3 ni omitirse.
- Los parámetros de muestreo son críticos: usar top_p/top_k o penalizaciones de repetición provoca errores gramaticales y omisiones según el autor.
- El autor recomienda a nuevos usuarios usar rewrite4-flash, que declara superior en velocidad, despliegue y calidad.
- No hay benchmarks públicos en la información disponible para validar el rendimiento de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/beileng/rewrite4-medium-iq3xs
- Informe técnico: https://huggingface.co/beileng/rewrite4-medium-iq3xs/blob/main/TECHNICAL_REPORT.md
- Colección rewrite4-medium: https://huggingface.co/collections/beileng/rewrite4-medium-6b12d7539eeb5c5782b1138e
- Colección rewrite4-flash (BRPO): https://huggingface.co/collections/beileng/rewrite4-flashbrpo-6b266c8c240dc30859539fbe
- rewrite4-flash NVFP4: https://huggingface.co/beileng/rewrite4-flash-in-brpo-nvfp4
- rewrite4-flash GGUF Q4_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q4km
- rewrite4-flash GGUF Q3_K_M: https://huggingface.co/beileng/rewrite4-flash-in-brpo-q3km
- rewrite4-medium BF16: https://huggingface.co/beileng/rewrite4-medium-bf16
- rewrite4-medium FP8: https://huggingface.co/beileng/rewrite4-medium-fp8
- rewrite4-medium NVFP4: https://huggingface.co/beileng/rewrite4-medium-nvfp4
- rewrite4-medium Q8_0: https://huggingface.co/beileng/rewrite4-medium-q8_0
- rewrite4-medium IQ4_XS: https://huggingface.co/beileng/rewrite4-medium-iq4xs
- rewrite4-medium Q4_K_M: https://huggingface.co/beileng/rewrite4-medium-q4km
- rewrite4-medium Q3_K_M: https://huggingface.co/beileng/rewrite4-medium-q3km
- rewrite4-medium DFlash2 Draft: https://huggingface.co/beileng/rewrite4-medium-dflash2
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B

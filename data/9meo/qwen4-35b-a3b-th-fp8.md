# 9meo/Qwen4-35B-A3B-TH-FP8

## Resumen

Qwen4-35B-A3B-TH-FP8 es un ajuste fino del modelo multimodal Qwen4-35B-A3B-FP8 de Alibaba Qwen, publicado por el usuario 9meo. Su objetivo es muy concreto: eliminar la fuga de caracteres de escrituras extranjeras (chino, cirílico, árabe y otras) en las respuestas en tailandés, un problema documentado en el modelo base. Para ello edita únicamente el tensor `lm_head.weight` mediante la técnica Weight-Space Programming, sin añadir adaptadores ni coste de latencia en inferencia.

El modelo conserva la arquitectura MoE del original, con 56.823.261.843 parámetros totales según los metadatos del Hub y aproximadamente 3B activos por token (denominación A3B). Mantiene las capacidades image-text-to-text, el soporte de tool calling y el modo thinking del modelo base, y se distribuye en safetensors FP8 listo para vLLM y Transformers.

Es relevante ahora porque demuestra una vía práctica de reparación de sesgos de idioma en modelos grandes sin reentrenar: una actualización de rango 3 sobre la cabeza de salida basta para reducir la fuga de escrituras extranjeras del 43,01% al 0,06% en OpenThaiEval, con una mejora leve de precisión. El repositorio incluye además una corrección posterior que restaura 14 filas de letras ASCII para no penalizar preguntas de opción múltiple etiquetadas a-e.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | ~3B (denominación A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 (trunk oficial), cabeza de salida en BF16; base disponible en BF16 |
| Idiomas soportados | th, en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (33 shards; `model-00032-of-00033.safetensors` contiene la cabeza editada) |

## Arquitectura y entrenamiento

El modelo parte del checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 (revisión `4d35041fcd017a5608bd83bb65388757919d029c`) y no reentrena el tronco: 32 de los 33 shards, la configuración, el tokenizer y el processor son idénticos byte a byte al modelo base. La única modificación es el tensor `lm_head.weight` en BF16 con forma `[248320, 2048]`, al que se aplica una actualización de rango 3 `W' = W + B·A` fusionada en los pesos. El cambio relativo en la cabeza es `||dW|| / ||W|| = 0.222` y afecta a 233.771 de 248.320 filas.

La matriz `A` (`[3, 2048]`) es un detector ridge de forma cerrada (`lambda = 16000`) resuelto a partir de activaciones de calibración de Centillex; clasifica el estado oculto final como prosa tailandesa, glosa bilingüe intencional o inicio de respuesta tras las etiquetas think. La matriz `B` (`[248320, 3]`) es una máscara por token construida decodificando cada token BPE: penaliza hanzi, otras escrituras extranjeras, subpalabras ASCII pegadas y prosa inglesa suelta cuando el detector indica contexto tailandés, y refuerza ligeramente tokens tailandeses con norma baja. La máscara amplía la clase hanzi con U+3000–303F (excepto `々`), U+FE30–FE6F y los rangos de puntuación y signos de U+FF00–FFEF (183 tokens adicionales). Las activaciones de calibración (`qwen4_thai_activations.gguf`, SHA-256 `ced875a0…a723ff`) se reutilizan sin cambios y reproducen las cifras publicadas de Centillex (canal estricto `prose = 0.985`, `ctrl_MAE = 0.020`, 1.730 tokens tailandeses reforzados).

## Capacidades

- Generación de texto y razonamiento en tailandés, inglés y chino.
- Procesamiento multimodal image-text-to-text (pipeline declarado en el Hub).
- Modo thinking con etiquetas think, evaluado con parámetros de muestreo específicos.
- Respuestas en tailandés libres de fugas de escrituras extranjeras en el 98,2% de los casos en una comprobación de 500 prompts (base: 57,2%).
- Soporte de tool calling y function calling heredado del modelo base.
- Compatible con endpoints (tag `endpoints_compatible`) y con vLLM y Transformers sin configuración adicional.
- Sin adaptadores en inferencia: la edición está fusionada en los pesos, sin latencia añadida.
- Capacidades de agente y razonamiento multi-paso del modelo base (no verificadas específicamente en esta ficha).

## Casos de uso

- Atención al cliente en tailandés: el modelo mantiene conversaciones multi-turno sin que aparezcan caracteres chinos o cirílicos en las respuestas, lo que evita artefactos visibles para el usuario final y reduce la necesidad de post-procesado.
- Sistemas RAG en tailandés: al responder sobre documentos recuperados, la máscara de tokens evita que términos hanzi de las fuentes se filtren en la respuesta generada, manteniendo la coherencia lingüística.
- Evaluación educativa automatizada: con la cabeza corregida, el modelo responde preguntas de opción múltiple etiquetadas a-e sin el sesgo contra la opción `a` que introdujo la primera versión; útil en plataformas de exámenes tipo ThaiExam u OpenThaiEval.
- Asistentes multimodales para documentos escaneados: el pipeline image-text-to-text permite extraer y explicar contenido de imágenes con salida en tailandés limpio.
- Despliegue en producción con vLLM: al ser safetensors FP8 compatible con el runtime estándar, se integra en pipelines existentes sin adaptadores ni cambios de configuración.
- Generación de contenido bilingüe th-en: el detector distingue glosas bilingües intencionales de fugas accidentales, por lo que conserva términos ingleses cuando el contexto lo requiere.
- Moderación y clasificación de texto tailandés: la reducción de ruido de escrituras extranjeras mejora la fiabilidad de etiquetados y resúmenes en este idioma.

## Benchmarks y rendimiento

Evaluación con vLLM, tres ejecuciones muestreadas por ítem. Configuración non-thinking: `temperature = 0.7`, `top_p = 0.8`, `top_k = 20`, `presence_penalty = 1.5`. Configuración thinking: `temperature = 1.0`, `top_p = 0.95`, `top_k = 20`, `presence_penalty = 0.0`.

| Benchmark | Base, non-thinking | Este modelo, non-thinking | Base, thinking | Este modelo, thinking |
|---|---:|---:|---:|---:|
| OpenThaiEval (1.150 ítems) | 81,94% | 82,75% | 84,46% | 85,36% |
| OpenThaiEval, exámenes nacionales (443 ítems) | 78,48% | 79,16% | 81,49% | 82,84% |
| Respuestas con fuga de escritura extranjera | 43,01% | 0,06% (2/3.450) | no disponible | no disponible |

Medición adicional sobre el checkpoint BF16 con Transformers, thinking off y decodificación greedy en ThaiExam (565 ítems, opciones a-e):

| Métrica | Base | Primera versión de la cabeza | Cabeza actual |
|---|---:|---:|---:|
| Precisión ThaiExam | 69,0% | 66,0% | 67,8% |
| Precisión en ítems cuya clave es `a` | 65,6% | 45,6% | no medida por separado |

La tabla de OpenThaiEval se generó con la primera versión de la cabeza y no se ha vuelto a ejecutar; OpenThaiEval etiqueta las opciones con dígitos, por lo que no ejercita los tokens afectados. La cabeza actual no se ha re-probado en vLLM con el tronco FP8.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 64,2 GB; en FP8 se necesita aproximadamente esa cifra más overhead de activaciones y caché KV, por lo que se recomienda un mínimo de 80 GB.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia cómoda con contexto largo; múltiples GPUs para tensor parallelism si se requiere mayor throughput.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB en FP8; requeriría cuantizaciones adicionales no publicadas en este repositorio (la variante GGUF Q4_K_M existe solo en el repositorio de Centillex).
- Despliegue: vLLM (runtime evaluado) y Transformers; compatible con endpoints. No se distribuye GGUF en este repositorio.
- Latencia y throughput: no disponibles; la edición de la cabeza no añade latencia porque está fusionada en los pesos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| 9meo/Qwen4-35B-A3B-TH-FP8 | 56,8B totales, ~3B activos | no disponible | th, en, zh | apache-2.0 | safetensors FP8 | Cabeza reparada para tailandés; vLLM y Transformers |
| Qwen/Qwen4-35B-A3B-FP8 (base) | 56,8B totales, ~3B activos | no disponible | th, en, zh y otros | apache-2.0 | safetensors FP8 | Fuga de escrituras extranjeras del 43,01% en OpenThaiEval |
| centillex/Qwen4-35B-A3B-TH-GGUF | mismo tronco | no disponible | th, en, zh | no disponible | GGUF Q4_K_M (tronco) + Q8_0 (cabeza) | Misma técnica Wisp; solo para llama.cpp |
| Qwen/Qwen4-35B-A3B (BF16) | 56,8B totales, ~3B activos | no disponible | th, en, zh y otros | apache-2.0 | safetensors BF16 | Referencia para mediciones en Transformers |

## Limitaciones y advertencias

- La corrección se limita a las respuestas en tailandés; no corrige fugas de escrituras extranjeras en otros idiomas.
- La cabeza actual no se ha re-probado en vLLM con el tronco FP8; la validación publicada con la primera versión sí se hizo en vLLM.
- La tabla de OpenThaiEval no se ha re-ejecutado tras la restauración de las filas ASCII; los datos de ThaiExam con la cabeza actual son parciales.
- Riesgo de alucinación inherente al modelo base; la edición de la cabeza no lo mitiga.
- El detector depende de activaciones de calibración de Centillex capturadas sobre su build GGUF; se reutilizan sin cambios y no se ha verificado su comportamiento en dominios muy alejados del corpus tailandés.
- La máscara penaliza prosa inglesa suelta en contexto tailandés, lo que puede afectar a respuestas que mezclan idiomas de forma legítima fuera de glosas bilingües.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen4 y de las activaciones de calibración reutilizadas.
- Solo 53 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy reducido.
- Longitud de contexto no documentada en la información disponible; no asumir la del modelo base sin verificarla.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/9meo/Qwen4-35B-A3B-TH-FP8
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio de referencia de Centillex: https://huggingface.co/centillex/Qwen4-35B-A3B-TH-GGUF
- Implementación Wisp: https://github.com/centillex-labs/wisp
- Dataset OpenThaiEval: https://huggingface.co/datasets/iapp/openthaieval
- Dataset MT-Bench-Thai: https://huggingface.co/datasets/ThaiLLM-Leaderboard/mt-bench-thai

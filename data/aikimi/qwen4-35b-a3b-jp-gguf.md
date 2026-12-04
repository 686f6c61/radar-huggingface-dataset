# Aikimi/Qwen4-35B-A3B-JP-GGUF

## Resumen

Qwen4-35B-A3B-JP-GGUF es una cuantización GGUF afinada para japonés del modelo Qwen4-35B-A3B, publicada por el usuario Aikimi sobre el trabajo de cuantización previo de Unsloth. El modelo parte de una arquitectura MoE (Mixture of Experts) de Qwen con 35B parámetros nominales y 3B activos por token, y añade un ajuste del bloque de salida para mejorar la respuesta a instrucciones, el diálogo y la extracción de texto en japonés.

El ajuste se limita a la etapa de salida (`output.weight` y las capas `output_hc_norm`, `output_hc_down`, `output_hc_up`), sin tocar el resto de los pesos del transformer. El autor reporta mejoras medibles en perplejidad japonesa (entre -8,47% y -12,77% según la cuantización) y en tareas de extracción de texto, manteniendo el rendimiento en inglés y en generación de artículo. Es relevante porque demuestra que un ajuste quirúrgico del output head puede recuperar calidad en un idioma concreto sin reentrenar el modelo completo.

El repositorio es de tipo GGUF y está pensado para inferencia local con llama.cpp, con particiones diseñadas para GPUs de 16 GB y 24 GB. La licencia es Apache 2.0 y el modelo declara soporte para japonés e inglés, además de conservar la capacidad de entrada de imagen del modelo base mediante el proyector multimodal `mmproj-BF16.gguf`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture of Experts), con capa de salida ajustada y tabla Engram |
| Parametros totales | 56.376.690.560 (dato de safetensors del modelo base); nomenclatura comercial 35B-A3B |
| Parametros activos | 3B (según nomenclatura A3B del modelo base) |
| Longitud de contexto | No disponible en la información proporcionada; los ejemplos de ejecución usan `-c 4096` |
| Tipos de cuantizacion | UD-IQ4_XS, UD-IQ4_NL, UD-Q3_K_XL, UD-IQ2_M, UD-IQ2_S, UD-IQ2_XS (más Engram en IQ4_NL por defecto, con opción Q8_0 y BF16) |
| Idiomas soportados | Japonés (ja), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (particionado en dos archivos por carpeta; proyector multimodal `mmproj-BF16.gguf` separado) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura MoE: 56.376.690.560 parámetros totales con aproximadamente 3B activos por token, lo que permite un coste de cómputo por token mucho menor que un modelo denso del mismo tamaño. Incorpora una tabla Engram (en el ecosistema de Qwen, una tabla de embeddings por capa) que en esta distribución se separa en el archivo Part 2 (10,73 GiB en IQ4_NL) y se puede mantener en CPU con `-ot per_layer_token_embd=CPU`, leyendo por memory-mapping solo las filas necesarias. El modelo conserva el vocabulario, la plantilla de chat y el Engram originales.

El ajuste realizado por Aikimi es un fine-tuning de la etapa de salida: actualiza `output_hc_norm.weight`, `output_hc_down.weight`, `output_hc_up.weight` y `output.weight`, manteniendo congelado el resto del modelo. En la evaluación, la media del error absoluto entre el recálculo de la etapa de salida y la NLL nativa es de 0,0114 a 0,0125 según la cuantización. Además, aplica una corrección de vocabulario para reducir la generación de caracteres chinos simplificados en contexto japonés: extrae caracteres simplificados con equivalente CP932, excluye los usados en ejemplos japoneses y baja la puntuación de esas filas del vocabulario en contexto japonés. En UD-IQ4_XS la corrección afecta a 21.852 filas y reduce la probabilidad media asignada a esas filas al 5,4% de la original. Los datos de ajuste provienen de Aya Dataset (japonés, Apache 2.0) y OpenAssistant (conversación ja/en, Apache 2.0), entre otras fuentes citadas de forma incompleta en la model card.

## Capacidades

- Generación de texto conversacional en japonés e inglés, con ajuste específico para instrucciones y diálogo multi-turno.
- Extracción de texto (pasajes o respuestas extractivas) a partir de documentos, con mejora medida de 14 a 18 aciertos sobre 20 en UD-IQ4_XS.
- Continuación de artículos y redacción de textos con restricciones de longitud y formato.
- Razonamiento con modo de pensamiento (thinking mode), incluyendo la posibilidad de desactivarlo mediante la instrucción de sistema `Reasoning effort is set to off.` y etiquetas think vacías.
- Entrada de imagen mediante el proyector multimodal `mmproj-BF16.gguf` del repositorio base (capacidad heredada, no evaluada por el autor).
- Soporte de plantilla de chat y vocabulario originales de Qwen4, compatible con `llama-server` y endpoints compatibles.
- Capacidad multilingüe limitada a japonés e inglés según la model card; el rendimiento en otros idiomas no está medido.

## Casos de uso

- Atención al cliente en japonés: el modelo puede gestionar conversaciones multi-turno con plantilla de chat nativa y un ajuste específico de diálogo, desplegado con `llama-server` para exponer un endpoint compatible con la API de OpenAI.
- Extracción de datos de documentos japoneses: el ajuste mejora la tarea de extracción de pasajes (de 14 a 18 sobre 20 en UD-IQ4_XS), por lo que es adecuado para pipelines de parsing de contratos, facturas o informes en japonés.
- Generación de contenido editorial: continuación de artículos y redacción con restricciones de longitud, con perplejidad de continuación de artículo reducida entre un 1,25% y un 6,15% según la cuantización.
- Asistente local en estaciones de trabajo con GPU de 16 GB: la variante UD-IQ2_S (13,06 GiB en Part 1) permite ejecutar el modelo en una Tesla T4 o GPU consumer de 16 GB, dejando margen para KV cache.
- Despliegue en servidores con GPU de 24 GB: las variantes UD-IQ4_XS (19,11 GiB) y UD-IQ4_NL (20,10 GiB) caben en una NVIDIA L4 o RTX 4090, con el Engram en CPU.
- Procesamiento de imágenes con texto en japonés: usando el proyector multimodal del modelo base, se puede emplear para descripción o extracción de información de capturas y documentos escaneados, aunque esta capacidad no está evaluada por el autor.
- Evaluación comparativa de cuantizaciones: el repositorio incluye métricas por formato (PPL, JCommonsenseQA, extracción, generación), útil para seleccionar el compromiso entre VRAM y calidad en un despliegue concreto.

## Benchmarks y rendimiento

Resultados reportados por el autor (PPL menor es mejor; intervalo de confianza del 95% entre corchetes):

| Formato | PPL japonés antes → después | Cambio % | PPL diálogo inglés antes → después | PPL continuación artículo antes → después |
|---|---:|---:|---:|---:|
| UD-IQ4_XS | 19,710 → 17,192 | -12,77 [-15,35, -10,30] | 5,221 → 4,884 (-6,45%) | 19,274 → 18,088 (-6,15%) |
| UD-IQ4_NL | 19,112 → 16,857 | -11,80 [-14,31, -9,48] | 6,799 → 6,369 (-6,32%) | 19,366 → 18,458 (-4,69%) |
| UD-Q3_K_XL | 16,620 → 15,072 | -9,32 [-11,66, -7,14] | 6,195 → 5,859 (-5,42%) | 17,665 → 17,065 (-3,40%) |
| UD-IQ2_M | 14,232 → 12,821 | -9,92 [-11,81, -8,01] | 4,822 → 4,663 (-3,31%) | 14,140 → 13,904 (-1,67%) |
| UD-IQ2_S | 14,126 → 12,771 | -9,60 [-11,44, -7,76] | 4,754 → 4,613 (-2,96%) | 14,338 → 14,121 (-1,51%) |
| UD-IQ2_XS | 13,682 → 12,522 | -8,47 [-10,30, -6,70] | 4,663 → 4,541 (-2,62%) | 14,242 → 14,064 (-1,25%) |

| Formato | JCommonsenseQA (64 preguntas) | Extracción de texto | Respuesta corta (6) | Respuesta corta vacía | Conjunto de evaluación | GPU |
|---|---:|---:|---:|---:|---|---|
| UD-IQ4_XS | 58 → 58 | 14 → 18 / 20 | 2 → 2 | 0 → 0 | Verificación independiente 3, japonés 112 ítems | NVIDIA L4 |
| UD-IQ4_NL | 58 → 59 | 15 → 17 / 20 | 3 → 3 | 0 → 0 | Verificación independiente 2, japonés 112 ítems | NVIDIA L4 |
| UD-Q3_K_XL | 58 → 58 | 14 → 15 / 20 | 4 → 4 | 0 → 0 | Verificación independiente 2, japonés 112 ítems | NVIDIA L4 |
| UD-IQ2_M | 58 → 58 | 14 → 12 / 24 | 3 → 3 | 0 → 0 | Inicial, japonés 134 ítems | Tesla T4 |
| UD-IQ2_S | 58 → 60 | 12 → 12 / 24 | 3 → 3 | 0 → 0 | Inicial, japonés 134 ítems | Tesla T4 |
| UD-IQ2_XS | 58 → 57 | 13 → 11 / 24 | 3 → 4 | 0 → 0 | Inicial, japonés 134 ítems | Tesla T4 |

Pruebas de generación (máximo 1.024 tokens, greedy):

| Formato | Restricciones de longitud superadas (6 tareas) | Terminación correcta | Pensamiento desactivado + respuesta final en japonés |
|---|---:|---:|---:|
| UD-IQ4_XS | 5 → 4 | 6 → 6 | 2/2 |
| UD-IQ2_S | 5 → 5 | 6 → 6 | 2/2 |

El autor documenta dos fallos concretos en UD-IQ4_XS tras el ajuste: un relato corto que excede el límite de 100-150 caracteres (250 caracteres sin espacios) y un problema de diferencia presupuestaria con respuesta incorrecta ("quedan 150 yenes" frente a la correcta "quedan 50 yenes"). En UD-IQ2_S el fallo es el mismo problema presupuestario, con respuesta "quedan 120 yenes".

## Requisitos de hardware

- VRAM estimada para inferencia: Part 1 de 12,06 a 20,10 GiB según cuantización, más KV cache y buffers de ejecución según longitud de contexto.
- El Engram (Part 2, 10,73 GiB en IQ4_NL) puede residir en CPU y mapearse en memoria; el autor recomienda `-ot per_layer_token_embd=CPU` para ello.
- GPU de 24 GB: UD-IQ4_XS (19,11 GiB), UD-IQ4_NL (20,10 GiB) y UD-Q3_K_XL (18,03 GiB); validado en NVIDIA L4.
- GPU de 16 GB: UD-IQ2_M (14,06 GiB), UD-IQ2_S (13,06 GiB) y UD-IQ2_XS (12,06 GiB); validado en Tesla T4.
- GPU consumer: una RTX 4090 (24 GB) admite las variantes UD-IQ4; una GPU de 16 GB admite las variantes UD-IQ2. No se especifican requisitos de CPU ni de RAM del sistema.
- Despliegue: llama.cpp b12986 (versión mínima indicada por el autor), con `llama-cli` y `llama-server`. No se documenta soporte de vLLM, Ollama ni TGI para esta distribución GGUF.
- Entrada de imagen: requiere el archivo `mmproj-BF16.gguf` del repositorio base y `--mmproj` en `llama-server`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Aikimi/Qwen4-35B-A3B-JP-GGUF | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Ajuste de salida para japonés; 6 cuantizaciones UD |
| unsloth/Qwen4-35B-A3B-GGUF (base) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | GGUF | Modelo base sin ajuste japonés; referencia de comparación del autor |
| Qwen4-35B-A3B (original) | 56,4B totales, ~3B activos | No disponible | Apache 2.0 | safetensors | Pesos originales; sin cuantizar, requiere más VRAM |

No se han identificado en la información disponible otros modelos comparables de la misma categoría (MoE japonés de ~35B-A3B) con datos verificables.

## Limitaciones y advertencias

- El ajuste solo modifica la etapa de salida; no se ha reentrenado el transformer ni el router del MoE, por lo que las capacidades de razonamiento y conocimiento subyacentes son las del modelo base.
- La corrección de vocabulario para reducir caracteres chinos simplificados tiene un efecto no medido sobre la generación en chino; el autor lo declara explícitamente como no evaluado.
- El rendimiento en contextos largos, comprensión de imágenes y otros idiomas distintos de japonés e inglés no está medido.
- Riesgo de alucinación: el modelo falla en tareas aritméticas sencillas de diferencia presupuestaria (respuestas "quedan 150 yenes" y "quedan 120 yenes" frente a la correcta "quedan 50 yenes") y en el cumplimiento estricto de límites de longitud (250 caracteres frente a un máximo de 150).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una publicación reciente y sin validación comunitaria independiente.
- La licencia Apache 2.0 permite uso comercial, pero las condiciones de las fuentes de datos de ajuste (Aya Dataset, OpenAssistant y otras citadas de forma incompleta) deben verificarse por separado.
- El Engram por defecto es IQ4_NL; sustituirlo por Q8_0 o BF16 requiere descargar tablas adicionales del repositorio base y más almacenamiento y memoria del sistema.
- La versión mínima de llama.cpp indicada es b12986; versiones anteriores pueden no cargar correctamente el modelo o el Engram.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Aikimi/Qwen4-35B-A3B-JP-GGUF
- Modelo base (GGUF): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Revisión concreta del modelo base citada por el autor: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/tree/85a51187d937d87d799be9a10fa30732ee31432c
- Aya Dataset: https://huggingface.co/datasets/CohereForAI/aya_dataset
- OpenAssistant: https://huggingface.co/datasets/OpenAssistant

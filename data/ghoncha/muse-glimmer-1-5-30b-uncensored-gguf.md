# ghoncha/Muse-Glimmer-1.5-30B-Uncensored-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-GGUF es una reedición cuantizada en formato GGUF del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicada por el usuario ghoncha y atribuida en la model card a AtomicChat como responsable de la cuantización. El modelo base es un modelo de imagen-texto-a-texto (pipeline `image-text-to-text`) de aproximadamente 27.850 millones de parámetros, adaptado aquí mediante una edición de dirección de rechazo (*abliteration*) para eliminar las negativas del modelo original. La variante se distribuye en 13 cuantizaciones GGUF (de Q8_0 a IQ2_XXS) más un adaptador LoRA rank-1 y un proyector de visión en BF16.

La relevancia de esta ficha radica en que permite ejecutar localmente un modelo multimodal de ~28B con llama.cpp y Atomic Chat en GPUs de consumo, algo inviable con los pesos originales en BF16. La model card documenta métricas de fidelidad por cuantización (acuerdo top-1 y divergencia KL frente al modelo original) y velocidades de prompt y generación, lo que facilita elegir el compromiso entre tamaño en disco y precisión.

La información disponible no incluye detalles sobre la arquitectura interna del modelo base, la longitud de contexto, los idiomas soportados ni resultados de benchmarks estándar (MMLU, HumanEval, GSM8K); estos datos se marcan como no disponibles a lo largo de la ficha.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelo multimodal imagen-texto-a-texto; arquitectura interna no especificada) |
| Parámetros totales | 27.854.794.240 (~27,85B) |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, más LoRA rank-1 y proyector de visión BF16 (mmproj, 3,85 GB) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector de visión BF16 en GGUF |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Muse-Glimmer-1.5-30B (tipo de transformer, atención, capas, etc.). Lo que sí documenta la model card es el proceso de edición aplicado: se toma una dirección de rechazo (*refusal direction*) en la fila residual 32, calculada a partir de prompts dañinos y no dañinos en inglés, y se aplica de forma idéntica a todos los "writers" con una fuerza de 1,1. La primera versión de la edición usaba direcciones por capa con fuerza 1,0 y seguía rechazando peticiones con esfuerzo de razonamiento `xhigh` (el modo *Extra High* de Atomic Chat). La versión reconstruida (19 de diciembre de 2026) no rechaza ninguno de los prompts de test retenidos, ni con esfuerzo `low` ni con `xhigh`, y según la model card mantiene el MMLU del modelo original.

Las cuantizaciones se generaron con la misma matriz de importancia (*imatrix*) que la versión estándar para los archivos de baja precisión (IQ) y Q2_K. Se ofrece además un adaptador LoRA rank-1 que puede aplicarse sobre cualquier GGUF estándar (desde BF16 hasta baja precisión), de modo que la edición no obliga a descargar una cuantización concreta. No hay datos sobre el número de tokens de entrenamiento, la composición del dataset ni si el modelo base empleó RLHF o DPO.

## Capacidades

- Generación de texto conversacional en formato chat (etiqueta `conversational`).
- Procesamiento multimodal imagen-texto-a-texto: acepta imágenes junto con texto mediante el proyector de visión BF16 (mmproj).
- Modo de razonamiento con niveles de esfuerzo configurables (`low`, `xhigh` / *Extra High* en Atomic Chat), según se deduce de la model card.
- Edición de dirección de rechazo: el modelo no rechaza prompts de la categoría dañina evaluada en los tests retenidos, a diferencia del modelo base.
- Compatibilidad con llama.cpp y con endpoints compatibles (etiqueta `endpoints_compatible`).
- No se documenta soporte de tool calling, function calling, uso de agentes ni capacidades multilingües específicas.

## Casos de uso

- Ejecución local de un modelo multimodal de ~28B en GPU de consumo: con Q4_K_M (16,94 GB en disco) y el proyector de visión BF16 (3,85 GB) se puede desplegar en una RTX 4090 de 24 GB o en dos GPU de 16 GB, usando llama.cpp o Atomic Chat.
- Investigación sobre *abliteration* y seguridad de modelos: el repositorio sirve como caso reproducible para estudiar cómo una edición de dirección de rechazo en la fila residual 32 afecta al comportamiento del modelo y a su fidelidad (acuerdo top-1, KL) frente al original.
- Asistentes conversacionales sin filtros de contenido para entornos de desarrollo: útil en prototipos donde se necesita que el modelo no aplique rechazos automáticos, por ejemplo en generación de texto creativo o análisis de contenido sensible.
- Evaluación de cuantizaciones GGUF: la tabla de fidelidad por cuantización (de Q8_0 con 96,896% de acuerdo top-1 a IQ2_XXS con 75,721%) permite estudiar el impacto de la compresión en un modelo de ~28B y elegir el nivel adecuado para un presupuesto de VRAM dado.
- Aplicaciones de visión por computador en local: el pipeline `image-text-to-text` con mmproj permite describir imágenes, responder preguntas sobre capturas o extraer información de documentos escaneados sin enviar datos a servicios en la nube.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp sobre hardware propio, el modelo no requiere conexión externa una vez descargados los pesos, lo que encaja en escenarios con datos confidenciales.
- Integración en pipelines de inferencia compatibles con OpenAI: la etiqueta `endpoints_compatible` sugiere que puede servirse a través de servidores compatibles con la API de endpoints, facilitando su incorporación a aplicaciones existentes.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) más allá de afirmar que la edición mantiene el MMLU del modelo original. Sí incluye una tabla de fidelidad y rendimiento por cuantización:

| GGUF | GB en disco | Acuerdo top-1 | Divergencia KL media | Prompt tok/s | Generación tok/s |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 29,61 | 96,896% | 0,00821 | 2648,7 | 53,1 |
| Q6_K | 22,87 | 96,848% | 0,00944 | 1961,1 | 57,8 |
| Q5_K_M | 19,81 | 96,084% | 0,01283 | 2167,7 | 60,6 |
| Q4_K_M | 16,94 | 94,752% | 0,02527 | 2256,0 | 69,3 |
| IQ4_XS | 15,22 | 94,911% | 0,02357 | 2693,9 | 81,7 |
| Q3_K_M | 13,68 | 91,147% | 0,06522 | 2025,1 | 76,5 |
| IQ3_S | 12,52 | 92,064% | 0,05725 | 2182,3 | 63,6 |
| IQ3_XXS | 11,14 | 89,974% | 0,08991 | 2224,4 | 71,1 |
| Q2_K | 10,69 | 86,516% | 0,16359 | 1501,3 | 94,6 |
| IQ2_M | 9,85 | 86,064% | 0,17517 | 1791,0 | 70,5 |
| IQ2_S | 9,13 | 82,979% | 0,25937 | 1790,8 | 72,1 |
| IQ2_XS | 8,71 | 81,171% | 0,31001 | 1848,4 | 74,6 |
| IQ2_XXS | 7,96 | 75,721% | 0,49812 | 2394,3 | 81,1 |

No se especifica el hardware utilizado para medir estas velocidades.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamaño del archivo GGUF más el proyector de visión BF16 (3,85 GB) si se usan imágenes. Para Q4_K_M (16,94 GB) se necesitan ~21 GB en total con visión, o ~17-18 GB solo texto; para Q8_0 (29,61 GB) se requiere más de 33 GB con visión.
- GPU recomendadas: A100 40/80 GB, H100 80 GB o RTX 4090 24 GB para cuantizaciones Q4_K_M o inferiores; para Q8_0 y Q6_K se recomienda A100/H100 o dos GPU de 24 GB.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB con Q4_K_M (16,94 GB) y el mmproj; en tarjetas de 12-16 GB solo con cuantizaciones IQ3 o IQ2 (12,52 GB o menos), con pérdida de fidelidad notable (IQ2_XXS baja al 75,7% de acuerdo top-1).
- Opciones de despliegue: llama.cpp (formato nativo GGUF), Atomic Chat, servidores compatibles con endpoints (etiqueta `endpoints_compatible`), y la API de AI/ML API mencionada en la model card.
- Latencia y throughput estimados: según la tabla del autor, entre 1501 y 2694 tok/s de prompt y entre 53 y 95 tok/s de generación según cuantización (hardware no especificado). Destaca IQ4_XS con 2693,9 tok/s de prompt y 81,7 tok/s de generación, y Q2_K con 94,6 tok/s de generación.

## Comparativa con modelos similares

No se dispone de datos suficientes para comparar con modelos de la misma categoría (multimodales de ~28B en GGUF), ya que la ficha no incluye benchmarks ni especificaciones de contexto o arquitectura del modelo base. La única referencia directa es la versión estándar del mismo modelo:

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-GGUF (esta ficha) | ~27,85B | No disponible | Apache 2.0 | GGUF en 13 cuantizaciones + LoRA |
| Muse-Glimmer-1.5-30B-GGUF (versión estándar, AtomicChat) | ~27,85B | No disponible | Apache 2.0 | GGUF estándar, misma matriz de importancia |
| Muse-Glimmer-1.5-30B (base, meta-models) | ~27,85B | No disponible | Apache 2.0 | Pesos originales |

No se han publicado resultados de benchmarks comparativos con otros modelos en la información disponible.

## Limitaciones y advertencias

- La edición de dirección de rechazo elimina las negativas del modelo: no existe filtro de contenido, por lo que puede generar respuestas dañinas o inapropiadas. No es apto para aplicaciones de cara al público sin una capa de moderación adicional.
- La model card solo verifica que no hay rechazos en los prompts de test retenidos en inglés; el comportamiento en otros idiomas o dominios no está validado.
- Riesgo de alucinación: no se han publicado evaluaciones de factualidad ni de benchmarks de razonamiento; el único dato de calidad es el acuerdo top-1 frente al original, que no mide la corrección de las respuestas.
- Las cuantizaciones de baja precisión (IQ2_XXS, IQ2_XS, IQ2_S) degradan notablemente la fidelidad (75,7%-83,0% de acuerdo top-1 y divergencia KL de hasta 0,498), por lo que no se recomiendan para producción.
- La licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre el contenido generado sin filtros recae en el despliegue.
- El repositorio ocupa 195,8 GB en total; hay que descargar solo el archivo GGUF deseado, no el repositorio completo.
- La model card advierte de que la edición es experimental y que la versión reconstruida del 19 de diciembre de 2026 sustituye a una primera build con direcciones por capa.
- No hay datos sobre sesgos conocidos, longitud de contexto ni idiomas soportados, lo que limita la evaluación de riesgos en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ghoncha/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Versión estándar GGUF (AtomicChat): https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-GGUF
- Repositorio de AtomicChat en Hugging Face: https://huggingface.co/AtomicChat/Muse-Glimmer-1.5-30B-Uncensored-GGUF
- Atomic Chat: https://atomic.chat/?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=btn_atomic
- Repositorio GitHub de Atomic Chat: https://github.com/AtomicBot-ai/Atomic-Chat
- Discord de Atomic Chat: https://discord.gg/8wGSsvmg4V
- X (Twitter) de Atomic Chat: https://x.com/atomic_chat_hq
- API de AI/ML API: https://aimlapi.com/lp/muse-glimmer-1-5-30b-uncensored?utm_source=huggingface&utm_medium=referral&utm_campaign=hf_muse_glimmer_1_5_30b_uncensored&utm_content=bullet_api
- llama.cpp: https://github.com/ggml-org/llama.cpp

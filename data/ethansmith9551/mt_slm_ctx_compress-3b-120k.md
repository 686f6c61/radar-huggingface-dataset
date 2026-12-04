# ethansmith9551/mt_slm_ctx_compress-3b-120k

## Resumen

mt_slm_ctx_compress-3b-120k es un modelo de lenguaje de 3.191.396.096 parámetros desarrollado por el usuario ethansmith9551 como participante en la arena `ctx_compress-3b-120k` de la plataforma Microtensor. Se trata de un ajuste fino mediante LoRA (fusionado posteriormente en los pesos) sobre el modelo base `ibm-granite/granite-4.0-h-micro` de IBM, identificado por el commit `d5f01a3ea75f088947be3aae039f4ad52837dfde` y publicado originalmente bajo licencia Apache 2.0. El objetivo declarado del modelo es la compresión de contexto: mantener información de peticiones largas y recuperarla en la respuesta, evaluada mediante una métrica de recall sobre un conjunto de estudio.

El modelo se distribuye en formato safetensors con pesos en bf16, organizado en 40 capas, y ocupa 6,4 GB en el repositorio. La model card reporta una medición propia de recall limpio de 0,796739 sobre 100 peticiones largas del split de desarrollo del conjunto de estudio, con un recall de 0,799566 y una tasa de nombres inventados de 0,003878; además, ninguna de las 100 respuestas quedó en bucle ni omitió los nueve encabezados exigidos. Es relevante ahora porque ilustra el ecosistema emergente de arenas de evaluación especializadas (Microtensor) y porque documenta un caso de ajuste fino de bajo coste sobre un modelo híbrido MoE de IBM, aunque su adopción general está limitada por una licencia no estándar y una audiencia muy restringida.

El modelo no cuenta con pipeline declarado en Hugging Face, tiene 11 descargas y 0 likes en el momento de la consulta, y su licencia (`microtensor-submission`) no es de código abierto ni Apache 2.0 pese a heredar de un base model con esa licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GraniteMoEHybrid (tag `granitemoehybrid`), transformer híbrido con componentes MoE, 40 capas |
| Parametros totales | 3.191.396.096 |
| Parametros activos | no disponible (el modelo base es un MoE híbrido, pero la model card no desglosa parámetros activos) |
| Longitud de contexto | no disponible (el nombre del arena sugiere 120k, pero no se confirma en la model card) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | `microtensor-submission` (enlace a https://www.microtensor.cloud/terms); el base model es Apache 2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo deriva de `ibm-granite/granite-4.0-h-micro`, un transformer híbrido con mezcla de expertos (MoE) de la familia Granite 4.0 de IBM. El ajuste se realizó mediante LoRA sobre el checkpoint base en el commit `d5f01a3ea75f088947be3aae039f4ad52837dfde`, y los adaptadores se fusionaron en los pesos finales, según el campo `Method` de la model card: "LoRA fine-tuning, merged; no compression; see `training/recipe.json`". No se aplicó compresión de pesos ni destilación.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF o DPO. La model card remite a `training/recipe.json` para los detalles de la receta, pero dicho fichero no se ha proporcionado en la información de referencia. El modelo se entrenó específicamente para la tarea del arena `ctx_compress-3b-120k`, que evalúa la capacidad de retener y recuperar información de contextos largos; la medición reportada se realizó sobre 100 peticiones largas del split de desarrollo del conjunto de estudio, no sobre una época de entrenamiento completa. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal más allá de las inherentes al base model.

## Capacidades

- Generación de texto autoregresiva en formato causal LM (`AutoModelForCausalLM`).
- Compresión y recuperación de contexto: el modelo está especializado en retener información de peticiones largas y reflejarla en la respuesta, con un recall medido de 0,796739.
- Cumplimiento de estructura de salida: en la evaluación reportada, las 100 respuestas incluyeron los nueve encabezados exigidos y ninguna entró en bucle.
- Baja tasa de fabricación de entidades: 0,003878 de nombres inventados en la evaluación propia.
- Herencia de las capacidades del base model Granite 4.0 (razonamiento, código, matemáticas, tool calling), aunque no se documentan explícitamente en esta model card.
- Capacidades multilingües: no disponibles en la información proporcionada.
- No se documenta soporte de visión, audio, thinking mode ni modo agente multi-paso específico para este ajuste.

## Casos de uso

- Evaluación de compresión de contexto en arenas: el modelo sirve como referencia para medir recall sobre contextos largos en el arena `ctx_compress-3b-120k`, comparando su puntuación de 0,796739 con otros participantes.
- Resumen de documentos largos con preservación de entidades: gracias a su especialización en retener información de peticiones extensas, puede emplearse para condensar informes manteniendo nombres propios y cifras, con una tasa de invención medida inferior al 0,4 %.
- Extracción estructurada de datos de contratos o actas: su capacidad para respetar encabezados fijos (los nueve del estudio) lo hace adecuado para generar salidas con formato predecible a partir de entradas largas.
- Investigación sobre ajuste fino eficiente: al ser un LoRA fusionado sobre Granite 4.0 h-micro, sirve como caso de estudio reproducible de bajo coste (3,19B parámetros, 6,4 GB en bf16) para experimentos académicos.
- Generación de respuestas con memoria de conversación en prototipos: su recall medido permite construir demos de asistentes que mantienen información de turnos anteriores en ventanas de contexto amplias.
- Baseline en pruebas de regresión de pipelines de contexto: puede integrarse como modelo de referencia para validar que un sistema de recuperación aumentada (RAG) no degrada la fidelidad de las entidades extraídas.

## Benchmarks y rendimiento

| Metrica | Valor | Conjunto |
|---|---|---|
| Recall limpio | 0,796739 | 100 peticiones largas, split dev del conjunto de estudio |
| Recall | 0,799566 | mismo conjunto |
| Nombres inventados | 0,003878 | mismo conjunto |
| Respuestas en bucle | 0 | mismo conjunto |
| Respuestas sin los nueve encabezados | 0 | mismo conjunto |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras anteriores son mediciones propias del autor y no comparables directamente con evaluaciones de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, entre 8 y 10 GB para contextos moderados.
- En cuantización de 8 bits: en torno a 3,5-4 GB de pesos; en 4 bits, aproximadamente 2 GB, aunque no se publican versiones GGUF/AWQ/GPTQ oficiales.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en producción; RTX 4090 (24 GB) y RTX 3090 (24 GB) para inferencia en bf16 sin problemas de memoria.
- Cabe en GPU de consumo: sí, en RTX 4090, 3090, 4080 (16 GB) e incluso 4070 Ti (12 GB) en bf16 con contexto corto; en 4 bits cabría en GPUs de 8 GB.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (soporte confirmado en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura híbrida concreta y requerirían verificación.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| mt_slm_ctx_compress-3b-120k | 3,19B | no disponible (arena sugiere 120k) | microtensor-submission | Hugging Face, 11 descargas |
| ibm-granite/granite-4.0-h-micro (base) | ~3B (MoE híbrido) | no disponible en esta ficha | Apache 2.0 | Hugging Face, ampliamente adoptado |
| Qwen2.5-3B | 3,09B | 32.768 tokens (hasta 131k con RoPE scaling) | Apache 2.0 | Hugging Face, muy popular |
| Llama-3.2-3B | 3,21B | 131.072 tokens | Llama 3.2 Community License | Hugging Face, ampliamente adoptado |

La comparativa con Qwen2.5-3B y Llama-3.2-3B es aproximada por tamaño, no por tarea: ninguno de los dos está especializado en compresión de contexto ni ha sido evaluado con la métrica de recall del arena de Microtensor. El modelo aquí descrito hereda la arquitectura MoE híbrida de Granite 4.0, lo que lo diferencia estructuralmente de los transformers densos citados.

## Limitaciones y advertencias

- Licencia restrictiva: `microtensor-submission` remite a los términos de Microtensor (https://www.microtensor.cloud/terms), que no son de código abierto; el uso comercial requiere revisar dichos términos, pese a que el base model sea Apache 2.0.
- Audiencia muy limitada: 11 descargas y 0 likes; sin pipeline declarado, sin demo y sin resultados de benchmarks estándar publicados.
- Medición propia no auditada: el recall de 0,796739 procede de una única evaluación del autor sobre 100 peticiones del split de desarrollo, no de un conjunto de test independiente ni de una época completa.
- Riesgo de alucinación: aunque la tasa de nombres inventados medida es baja (0,003878), sigue existiendo y no se ha evaluado en dominios fuera del conjunto de estudio.
- Idiomas no documentados: se desconoce si conserva el multilingüismo del base model o si el ajuste lo ha degradado.
- Contexto no confirmado: el sufijo "120k" del arena sugiere una ventana de 120.000 tokens, pero la model card no lo especifica; no debe asumirse sin verificación.
- Sin cuantizaciones publicadas: no hay GGUF, AWQ ni GPTQ oficiales, lo que dificulta el despliegue en hardware de gama baja.
- Ficheros de entrenamiento (`training/`) no puntuados: la model card advierte que ese contenido es solo registro para validadores y nunca se evalúa; no debe usarse como parte del modelo.
- Fecha de creación futura (2026-11-30): metadato atípico que conviene verificar antes de citar el modelo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/ethansmith9551/mt_slm_ctx_compress-3b-120k
- Modelo base: https://huggingface.co/ibm-granite/granite-4.0-h-micro
- Commit del base model: `d5f01a3ea75f088947be3aae039f4ad52837dfde`
- Términos de licencia Microtensor: https://www.microtensor.cloud/terms
- Receta de entrenamiento: `training/recipe.json` (referenciada en la model card, no incluida en la información disponible)

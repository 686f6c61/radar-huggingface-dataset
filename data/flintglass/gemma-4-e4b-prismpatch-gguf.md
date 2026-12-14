# flintglass/Gemma-4-E4B-PrismPatch-GGUF

## Resumen

Gemma-4-E4B-PrismPatch es un ajuste fino (LoRA fusionado) del modelo google/gemma-4-e4b-it, desarrollado por Flintglass Labs y orientado específicamente a una tarea: el parcheo quirúrgico de código mediante bloques `SEARCH/REPLACE`. El modelo base es un transformer de la familia Gemma 4 en su variante E4B, con aproximadamente 7.460 millones de parámetros según los metadatos del Hub. Este repositorio en concreto contiene las cuantizaciones GGUF del ajuste, pensadas para ejecución local con llama.cpp, Ollama, Aider, Cline y LM Studio.

El problema que resuelve es concreto: los agentes de programación que editan ficheros existentes necesitan generar parches mínimos y aplicables sin reescribir bloques enteros de código. El ajuste se entrenó sobre el corpus PrismPatch-Hard para maximizar la tasa de aplicación exacta de parches y reducir el número de líneas modificadas y de tokens generados por parche. Según la model card, el ajuste logra una tasa de aplicación exacta del 98,20% frente al 96,40% del modelo base sin ajustar, con un 23,2% menos de tokens de media.

La relevancia actual está en el despliegue local de agentes de código: al publicarse en GGUF con licencia Apache-2.0, el modelo puede integrarse en flujos de edición automática sin depender de APIs externas. La información disponible es limitada en cuanto a arquitectura interna, datos de entrenamiento y benchmarks generales; los datos que faltan se indican explícitamente como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B); detalles internos no disponibles |
| Parametros totales | 7.463.013.674 (según metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en BF16 |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del base google/gemma-4-e4b-it mediante LoRA, posteriormente fusionado en BF16 para su evaluación y conversión a GGUF. La model card no detalla la arquitectura interna del transformer base (número de capas, dimensión oculta, mecanismo de atención), por lo que esos datos no están disponibles. El entrenamiento se realizó sobre el dataset flintglass/PrismPatch-Hard-Corpus, un corpus orientado a la generación de parches de código en formato `SEARCH/REPLACE`.

La innovación destacable no está en la arquitectura sino en el objetivo de entrenamiento: el ajuste optimiza la precisión de aplicación de parches (que el bloque generado encaje exactamente con el código original) y la economía de tokens. Según la model card, el modelo ajustado reduce el número medio de líneas cambiadas por parche de 4,56 a 3,18 y el consumo medio de tokens de 139,0 a 106,8. No se especifica en la información disponible si hubo RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Generación de parches de código en formato `SEARCH/REPLACE`, con foco en ediciones quirúrgicas de ficheros existentes.
- Integración con agentes de programación: la model card menciona compatibilidad con Aider, Cline y LM Studio.
- Ejecución local mediante llama.cpp y Ollama, al distribuirse en GGUF.
- Generación de texto conversacional (pipeline text-generation, etiqueta conversational).
- Capacidades multilingües: limitadas al inglés según el campo language de la model card.
- Soporte de tool calling, agentes multi-paso, visión o audio: no disponible en la información proporcionada.
- Modo de razonamiento extendido (etiquetas think): no disponible en la información proporcionada.

## Casos de uso

- Edición automática de código en agentes tipo Aider o Cline: el modelo genera bloques `SEARCH/REPLACE` que el agente aplica directamente sobre el fichero; su entrenamiento específico en este formato y su tasa de aplicación exacta del 98,20% lo hacen adecuado para flujos de edición iterativa.
- Refactorizaciones mínimas en pipelines de CI: dado su bajo número medio de líneas cambiadas (3,18 por parche), puede emplearse para aplicar correcciones puntuales de linting o seguridad sin reescribir ficheros completos.
- Asistente de código en local sin conexión: al estar disponible en GGUF (Q4_K_M de 4,94 GB), puede desplegarse en estaciones de trabajo sin GPU de datacenter, útil en entornos con requisitos de privacidad.
- Corrección de bugs guiada por tests: el modelo puede recibir el fragmento de código relevante y un mensaje de error, y devolver un parche localizado que el agente valida ejecutando la suite de tests.
- Integración en extensiones de IDE: mediante llama.cpp u Ollama como backend local, el modelo puede servir sugerencias de parche dentro de LM Studio o clientes compatibles.
- Automatización de migraciones de código repetitivas: para cambios acotados y bien delimitados (renombrados, actualizaciones de API), el formato `SEARCH/REPLACE` reduce el riesgo de aplicar cambios fuera del ámbito previsto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el conjunto PrismPatch-Hard (n = 500 parches, evaluación en BF16):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| Gemma-4-E4B-PrismPatch (BF16) | 81,40% (+2,20 pts) | 81,40% | 98,20% | 3,18 | 106,8 (-23,2%) |
| google/gemma-4-e4b-it (base sin ajustar) | 79,20% | 81,20% | 96,40% | 4,56 | 139,0 |

Las métricas se midieron sobre el modelo fusionado en BF16; las cuantizaciones GGUF solo se probaron con llama-cli según la model card, por lo que no hay resultados de benchmarks para las versiones cuantizadas. No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5-6 GB para Q4_K_M (4,94 GB de pesos), 6-7 GB para Q5_K_M (5,33 GB) y 8-9 GB para Q8_0 (7,43 GB), incluyendo overhead de contexto y caché KV.
- GPU recomendadas: cualquier GPU consumer con al menos 8 GB de VRAM para Q4_K_M o Q5_K_M (por ejemplo, RTX 3060 Ti, RTX 4060, RTX 4070); Q8_0 requiere 10-12 GB (RTX 4070 Ti Super, RTX 4080). Para despliegue en servidor, A100 o H100 no son necesarias dado el tamaño, pero permitirían mayor paralelismo.
- Cabe en GPU consumer: sí, en las gamas mencionadas; también puede ejecutarse en CPU con llama.cpp, con latencia mayor.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y Aider/Cline como clientes; vLLM y TGI no están confirmados para este formato GGUF en la información disponible.
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Formato |
|---|---|---|---|---|---|
| Gemma-4-E4B-PrismPatch-GGUF | 7,46B | no disponible | Parcheo `SEARCH/REPLACE` | Apache-2.0 | GGUF |
| google/gemma-4-e4b-it | no disponible | no disponible | Asistente general | no disponible en la información | no disponible en la información |
| Alternativas de parcheo de código de tamaño similar | no disponible | no disponible | no disponible | no disponible | no disponible |

La única comparación con datos cuantitativos disponible es contra el modelo base sin ajustar, incluida en la tabla de benchmarks. No se dispone de información sobre otros modelos especializados en parcheo de código comparables.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente en inglés; su rendimiento en castellano u otros idiomas no está documentado y probablemente sea inferior.
- Es un ajuste especializado: fuera de la tarea de generación de parches `SEARCH/REPLACE`, su comportamiento puede degradarse respecto al modelo base.
- Riesgo de alucinación en la generación de parches: aunque la tasa de aplicación exacta es alta (98,20%), un 1,80% de parches no se aplican correctamente y podrían introducir cambios no deseados si no se validan.
- Los benchmarks se midieron en BF16; el rendimiento de las cuantizaciones GGUF (Q4_K_M, Q5_K_M, Q8_0) no está cuantificado, solo se hicieron pruebas de humo con llama-cli.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base google/gemma-4-e4b-it, cuyos términos no se detallan en la información disponible.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad.
- No hay información sobre sesgos, longitud de contexto efectiva ni comportamiento en conversaciones multi-turno largas.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPatch-GGUF
- Modelo base del ajuste: https://huggingface.co/flintglass/Gemma-4-E4B-PrismPatch
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo original de Google: google/gemma-4-e4b-it (referenciado en la model card; sin URL directa en la información disponible)

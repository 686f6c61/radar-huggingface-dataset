# flintglass/Inkling-2-Mini-PrismPatch-GGUF

## Resumen

Inkling-2-Mini-PrismPatch es un modelo de lenguaje especializado en parcheo quirúrgico de código mediante el formato SEARCH/REPLACE, desarrollado por Flintglass Labs. Se trata de un ajuste fino (LoRA fusionado) sobre el modelo base thinkingmachines/Inkling-2-Mini, orientado a tareas de edición de código dentro de agentes de programación como Aider, Cline o LM Studio. El repositorio aquí descrito contiene las cuantizaciones GGUF del modelo para su ejecución local con llama.cpp y Ollama.

El modelo resuelve un problema concreto: los asistentes de código genéricos tienden a reescribir bloques enteros de código cuando solo necesitan modificar unas pocas líneas, lo que genera diffs ruidosos y aumenta el riesgo de errores de aplicación. PrismPatch ha sido entrenado sobre el corpus PrismPatch-Hard para producir parches mínimos y aplicables con alta precisión.

Con 26.070.385.152 parámetros (aproximadamente 26 mil millones) y pesos en BF16 de unos 52 GB, el repositorio ofrece cuantizaciones Q4_K_M (16,28 GB) y Q6_K (21,88 GB), además de un proyector multimodal mmproj en BF16 (0,60 GB). La licencia es Apache-2.0 y el idioma declarado es únicamente inglés.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Inkling-2-Mini; pesos GGUF para llama.cpp) |
| Parametros totales | 26.070.385.152 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q6_K; proyector multimodal mmproj en BF16 |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base en safetensors/LoRA fusionado |
| Tamano del repo | 41,6 GB |
| Modalidad | texto (con proyector mmproj incluido, posible soporte multimodal en el base) |
| Caso de uso declarado | parcheo de código SEARCH/REPLACE para agentes de programación |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base thinkingmachines/Inkling-2-Mini en la documentación proporcionada. El modelo PrismPatch es un ajuste fino mediante LoRA posteriormente fusionado con el modelo base, entrenado sobre el dataset flintglass/PrismPatch-Hard-Corpus, un corpus orientado a tareas de parcheo de código difíciles. El objetivo del entrenamiento es que el modelo emita bloques SEARCH/REPLACE mínimos y exactos en lugar de reescrituras completas de ficheros.

El repositorio GGUF incluye además un proyector multimodal mmproj-Inkling-2-Mini-BF16.gguf de 0,60 GB, lo que sugiere que el modelo base incorpora capacidades de visión; no se detalla en la model card si esas capacidades se conservan íntegramente tras el ajuste. No se especifican el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Generación de parches de código en formato SEARCH/REPLACE con alta tasa de aplicación exacta (99,20% en la evaluación declarada).
- Edición quirúrgica de código: produce diffs mínimos (media de 2,94 líneas cambiadas por parche).
- Integración con agentes de programación: Aider, Cline, LM Studio, llama.cpp y Ollama.
- Ejecución local mediante cuantizaciones GGUF.
- Soporte de conversación multi-turno (tag conversational).
- Posible soporte multimodal a través del proyector mmproj incluido (no confirmado en la model card).
- No se documentan capacidades de tool calling, razonamiento multi-paso explícito ni modo thinking.

## Casos de uso

- Parcheo automático en Aider: el modelo puede conectarse como backend de Aider para aplicar ediciones solicitadas en lenguaje natural sobre ficheros existentes, generando bloques SEARCH/REPLACE que Aider aplica directamente sin reescrituras masivas.
- Integración en Cline y asistentes de IDE: al emitir parches mínimos, reduce el ruido en los diffs revisados por el desarrollador y disminuye el riesgo de conflictos en el control de versiones.
- Refactorizaciones puntuales en pipelines de CI: puede invocarse desde scripts para aplicar cambios acotados (renombrados, correcciones de bugs localizados) sobre el código fuente antes de ejecutar tests.
- Corrección de errores en producción: dado su bajo consumo de tokens por parche (117,6 de media frente a 372,5 del base), resulta económico para tareas de reparación iterativa dentro de bucles de agente.
- Ejecución local en estaciones de trabajo: las cuantizaciones Q4_K_M (16,28 GB) y Q6_K (21,88 GB) permiten desplegar el modelo en equipos con GPU de consumo alta gama o con CPU y suficiente RAM.
- Migraciones de código a pequeña escala: útil para actualizar APIs obsoletas o adaptar firmas de funciones en bases de código donde se requiere precisión y trazabilidad de cada cambio.
- Evaluación de agentes de codificación: sirve como referencia para comparar estrategias de parcheo frente a modelos generalistas en tareas de edición quirúrgica.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre PrismPatch-Hard (n = 500 parches, evaluación en BF16):

| Modelo | Surgical Pass@1 | Exec Pass@1 | Exact Apply Rate | Lineas cambiadas (media) | Tokens (media) |
|---|---:|---:|---:|---:|---:|
| Inkling-2-Mini-PrismPatch (BF16) | 88,80% (+29,60 pts) | 88,80% | 99,20% | 2,94 | 117,6 (-68,4%) |
| thinkingmachines/Inkling-2-Mini (base sin ajustar) | 59,20% | 59,20% | 62,00% | 2,74 | 372,5 |

Las métricas se midieron sobre el modelo BF16 con LoRA fusionado; las cuantizaciones GGUF solo se probaron con llama-cli (smoke test), sin evaluación cuantitativa publicada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 16,3 GB para Q4_K_M y 21,9 GB para Q6_K, más overhead de contexto y del proyector mmproj (0,60 GB) si se usa multimodalidad.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para Q6_K; RTX 4080/4090 o GPUs de 16-24 GB para Q4_K_M.
- Cabe en GPU de consumo: sí, Q4_K_M en GPUs de 16 GB o más (con margen ajustado), Q6_K en GPUs de 24 GB.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama, LM Studio; también puede servirse mediante endpoints compatibles según los tags del Hub.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-PrismPatch | ~26,07 B | no disponible | Parcheo SEARCH/REPLACE | Apache-2.0 | GGUF en HF |
| thinkingmachines/Inkling-2-Mini (base) | no disponible | no disponible | Generación general | no disponible | HF |
| Modelos generalistas de código de tamaño similar | no disponible | no disponible | Generación y edición de código | variable | variable |

No se dispone de datos de benchmarks de terceros ni de comparativas con otros modelos especializados en parcheo dentro de la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo declara soporte de inglés; su rendimiento en castellano u otros idiomas no está evaluado.
- Especialización estrecha: está optimizado para parcheo SEARCH/REPLACE; su rendimiento en generación general, razonamiento o matemáticas no se documenta y podría ser inferior al del modelo base.
- Riesgo de alucinación: como todo modelo generativo, puede producir bloques SEARCH que no coincidan exactamente con el código fuente, provocando fallos de aplicación; la tasa declarada del 99,20% no es del 100%.
- Sesgos: no se documentan análisis de sesgo ni evaluaciones de seguridad.
- Contexto: no se especifica la longitud de contexto soportada, lo que dificulta planificar su uso en ficheros grandes.
- Cuantizaciones: las GGUF solo se han sometido a smoke test; no hay garantía de que mantengan el rendimiento del BF16.
- Licencia: Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini, que podrían imponer restricciones adicionales.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validación muy limitado.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPatch-GGUF
- Modelo base ajustado: https://huggingface.co/flintglass/Inkling-2-Mini-PrismPatch
- Dataset de entrenamiento: https://huggingface.co/datasets/flintglass/PrismPatch-Hard-Corpus
- Modelo original: https://huggingface.co/thinkingmachines/Inkling-2-Mini

# lm-kit/qwen4-35b-a3b-lmk

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje y visión de tipo mezcla de expertos (MoE) desarrollado por Qwen (Alibaba) y convertido a formato GGUF/LMK por lm-kit para su uso con el SDK LM-Kit. El modelo cuenta con 35.000 millones de parámetros totales, de los cuales aproximadamente 3.000 millones se activan por token, e incorpora una tabla de embeddings n-gram de 20.000 millones de parámetros que incrementa notablemente el tamaño del artefacto. Soporta entrada de texto e imágenes, llamada a herramientas y razonamiento configurable en cuatro niveles.

La relevancia de esta conversión radica en que empaqueta el modelo completo (backbone de texto, proyector de visión y borrador de predicción multi-token) en un archivo LMK de 31,7 GiB, listo para su descarga y caché automática desde el SDK. El contexto entrenado alcanza 1.048.576 tokens, aunque el contexto utilizable depende de la configuración de inferencia y de la memoria disponible en el equipo.

Esta ficha se centra en la conversión publicada por lm-kit, que cuantiza el checkpoint BF16 original de Qwen con una receta mixta Q4_K/Q6_K/Q4_0 y distribuye los pesos bajo licencia Apache 2.0. El modelo base es Qwen/Qwen4-35B-A3B, y esta versión sustituye en el catálogo a qwen3.6:35b-a3b.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con backbone transformer, vision projector y prediccion multi-token (MTP); tabla de embeddings n-gram |
| Parametros totales | 35B (backbone) + 20B (tabla n-gram) |
| Parametros activos | Aproximadamente 3B por token |
| Longitud de contexto | 1.048.576 tokens entrenados; el contexto usable depende de la configuracion de inferencia y la memoria |
| Tipos de cuantizacion | Q4_K_S (receta compacta); matrices LM en Q4_K, matriz de salida en Q6_K, tabla n-gram en Q4_0, proyector y borrador en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (.gguf) y archivo LMK (.lmk) |
| Tamano del repositorio | 68,2 GB |
| Tamano del archivo LMK | 34.083.173.812 bytes (31,7 GiB) |
| SHA-256 del archivo LMK | 9818ff95a3ba873d157bd4bdc1f9823ea995967c1ede23e5d13ca2366a6b264e |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de mezcla de expertos sobre un backbone transformer, con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, lo que reduce el coste computacional de la inferencia frente a un modelo denso del mismo tamaño. A esta base se le añade una tabla de embeddings n-gram de 20.000 millones de parámetros, responsable de buena parte del tamaño del artefacto y del incremento en el presupuesto de memoria respecto a la generación anterior. El modelo es multimodal: incorpora un proyector de visión que permite procesar imágenes junto con texto.

La conversión de lm-kit parte del checkpoint BF16 fijado de Qwen y aplica una receta de cuantización mixta: Q4_K para las matrices compatibles del modelo de lenguaje, Q6_K para la matriz de salida, Q4_0 para la tabla n-gram (con filas de 128 elementos) y Q8_0 para el proyector de visión y el borrador de predicción multi-token. Se conservan en coma flotante las capas de normalización y los tensores cuyas dimensiones lo requieren. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en esta conversión.

Entre las innovaciones destacables están el razonamiento configurable en cuatro niveles (off, low, high y xhigh, mapeados en LM-Kit como None, Low, Medium y High) y la presencia de un borrador de predicción multi-token (MTP) que habilita decodificación especulativa para acelerar la generación.

## Capacidades

- Generación de texto y razonamiento con nivel de esfuerzo configurable (off, low, high, xhigh).
- Comprensión de imágenes junto con texto (pipeline image-text-to-text) mediante proyector de visión dedicado.
- Llamada a herramientas y funciones (tool calling), indicado en las etiquetas del repositorio.
- Razonamiento multi-paso y flujos de agente gracias al soporte de tool use y al contexto largo.
- Contexto de hasta 1.048.576 tokens entrenados, útil para documentos extensos y conversaciones multi-turno.
- Decodificación especulativa mediante el borrador MTP incluido en el archivo LMK.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede mantener conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens entrenados), lo que permite arrastrar historial extenso y documentación de producto sin truncar.
- Análisis de documentos con imágenes: al combinar entrada de texto e imagen, puede extraer información de capturas, diagramas o formularios escaneados junto con el texto que los acompaña.
- Generación de código en producción: el soporte de tool calling permite integrarlo en pipelines de CI/CD para invocar linters, ejecutar tests o consultar APIs durante la generación.
- Agentes autónomos multi-paso: los niveles de razonamiento configurables permiten ajustar el esfuerzo computacional según la complejidad de la tarea, reservando el nivel alto para planificación y el bajo para tareas rutinarias.
- Asistentes de investigación: el contexto de un millón de tokens facilita el resumen y la consulta sobre corpus extensos, como varios papers o bases de conocimiento completas.
- Despliegue en aplicaciones .NET: el SDK LM-Kit permite cargar el modelo por identificador de catálogo con `LM.LoadFromModelID("qwen4:35b-a3b")` y cachearlo automáticamente en el primer uso, lo que simplifica la integración en aplicaciones de escritorio o servidor.
- Migración desde qwen3.6:35b-a3b: el modelo sustituye a la generación anterior en el catálogo, por lo que es el candidato natural para actualizar aplicaciones existentes tras revisar el presupuesto de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el archivo LMK ocupa 31,7 GiB en disco; en inferencia hay que sumar el espacio para el contexto y los buffers, por lo que se recomienda al menos 40 GB de memoria combinada (VRAM o VRAM más RAM) para contexto moderado, y más para contextos largos.
- GPU recomendadas: A100 (40/80 GB), H100 (80 GB) o configuraciones multi-GPU para contextos extensos. El tamaño del artefacto hace inviable su carga completa en GPUs de consumo de 24 GB sin offloading a RAM.
- GPU de consumo: no cabe entero en una RTX 4090 (24 GB); requeriría descarga parcial a memoria del sistema, con la penalización de latencia correspondiente.
- Opciones de despliegue: SDK LM-Kit (LM-Kit.NET y LM-Kit One con `lmkit pull qwen4:35b-a3b`); el GGUF base y el proyector de visión pueden usarse con runtimes que soporten la arquitectura y el tokenizador de Qwen4.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (esta conversion, lm-kit) | 35B / ~3B + 20B n-gram | 1.048.576 | Apache 2.0 | GGUF, LMK | Vision, tool calling, razonamiento configurable, MTP |
| Qwen3.6-35B-A3B | No disponible | No disponible | No disponible | No disponible | Generacion anterior en el catalogo LM-Kit; sustituida por Qwen4 |
| Qwen4-35B-A3B (original, Qwen) | 35B / ~3B + 20B n-gram | 1.048.576 | Apache 2.0 | BF16 (safetensors, presumiblemente) | Checkpoint sin cuantizar del que parte esta conversion |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos de otros fabricantes en la información proporcionada, por lo que no es posible una comparación de rendimiento cuantitativa.

## Limitaciones y advertencias

- El tamaño del artefacto (31,7 GiB) y la tabla n-gram de 20B parámetros elevan el presupuesto de memoria; hay que revisarlo antes de migrar desde qwen3.6:35b-a3b.
- El contexto usable es inferior al entrenado (1.048.576 tokens) y depende de la configuración de inferencia y de la memoria disponible; no debe asumirse el máximo en producción.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad del modelo base.
- No se especifican los idiomas soportados, por lo que el rendimiento multilingüe no está verificado.
- La licencia Apache 2.0 permite uso comercial, pero conviene conservar los avisos de atribución a Qwen y a lm-kit.
- El uso del GGUF base requiere un runtime compatible con la arquitectura y el tokenizador de Qwen4; el archivo LMK solo funciona con compilaciones del SDK que incluyan soporte para Qwen4.
- La decodificación especulativa mediante el borrador MTP depende del soporte del runtime; sin él, se pierde la aceleración.

## Enlaces

- Repositorio Hugging Face de esta conversión: https://huggingface.co/lm-kit/qwen4-35b-a3b-lmk
- Modelo base original: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint fijado usado en la conversión: https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920
- Licencia: https://huggingface.co/lm-kit/qwen4-35b-a3b-lmk/blob/main/LICENSE

# lm-kit/qwen4-35b-a3b-lmk

## Resumen

Qwen4 35B-A3B es un modelo de lenguaje y visión de tipo mixto de expertos (MoE) desarrollado por Qwen. La versión aquí descrita, `lm-kit/qwen4-35b-a3b-lmk`, es una conversión a formato GGUF y LMK realizada por LM-Kit a partir del checkpoint oficial en BF16. El modelo cuenta con 35B parámetros totales, de los cuales aproximadamente 3B se activan por token, e incorpora una tabla de embeddings de n-gramas de 20B de parámetros. Su ventana de contexto entrenada alcanza los 1.048.576 tokens.

El modelo resuelve tareas multimodales de texto e imagen, con soporte explícito de tool calling y razonamiento configurable en cuatro niveles (off, low, high, xhigh). La conversión de LM-Kit está pensada para su uso en el runtime LM-Kit (.NET) y en LM-Kit One, e incluye el proyector visual y un borrador de predicción multi-token (MTP) para decodificación especulativa.

La relevancia de esta ficha radica en que ofrece una vía práctica de ejecución local de un modelo multimodal de gran contexto en hardware de consumo, gracias a la cuantización Q4_K_M y al formato GGUF, con licencia Apache 2.0 tanto para los pesos originales como para la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer mixto de expertos (MoE) con tabla de embeddings de n-gramas y proyector visual |
| Parámetros totales | 35B (más 20B en la tabla de embeddings de n-gramas) |
| Parámetros activos | ~3B por token |
| Longitud de contexto | 1.048.576 tokens entrenados (el contexto usable depende de la configuración de inferencia y la memoria disponible) |
| Tipos de cuantización | Q4_K_M (backbone), Q4_0 (tabla de n-gramas y proyector visual), Q8_0 (borrador MTP); fallbacks F16 y F32 en el proyector |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF, LMK (archivo propio de LM-Kit), safetensors (checkpoint original en BF16) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con 35B parámetros totales y aproximadamente 3B activos por token, lo que reduce el coste computacional por paso de decodificación frente a un modelo denso del mismo tamaño. Incorpora una tabla de embeddings de n-gramas de 20B parámetros, una innovación que incrementa el tamaño del artefacto pero no el cómputo por token. El modelo es multimodal: procesa texto e imágenes mediante un proyector visual independiente. Además, incluye un cabezal de predicción multi-token (MTP) que actúa como borrador para decodificación especulativa, acelerando la generación.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de alineación (RLHF, DPO) en la información proporcionada. El checkpoint original está en BF16 y la conversión de LM-Kit aplica cuantización Q4_K_M al backbone, Q4_0 a las filas de 128 elementos de la tabla de n-gramas y Q8_0 a los pesos compatibles del borrador MTP, con fallbacks F16 y F32 en el proyector visual.

## Capacidades

- Generación de texto y razonamiento con niveles configurables (off, low, high, xhigh).
- Comprensión de imágenes: OCR, tablas, gráficos y preguntas espaciales.
- Tool calling y function calling.
- Razonamiento multi-paso y uso en agentes.
- Decodificación especulativa mediante borrador MTP.
- Capacidades multilingües: no disponible en detalle.
- Modo de razonamiento configurable mapeado a etiquetas think internas del modelo.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto muy largo (hasta 1.048.576 tokens entrenados) y tool calling para consultar sistemas internos, lo que permite resolver incidencias sin perder el hilo de la conversación.
- Extracción de datos de documentos escaneados: gracias a sus capacidades de OCR y comprensión de tablas, puede procesar facturas, formularios e informes en imagen y devolver campos estructurados.
- Análisis de gráficos y dashboards: interpreta capturas de gráficos y responde preguntas espaciales o de tendencia, útil en herramientas de business intelligence.
- Asistente de código en pipelines de CI/CD: con tool calling puede invocar linters, tests o APIs de repositorios y razonar sobre errores en varios pasos.
- Agente de automatización de escritorio: combinado con capturas de pantalla, puede interpretar la interfaz y decidir acciones, apoyándose en el proyector visual.
- Procesamiento local en hardware de consumo: la cuantización Q4_K_M (archivo de 33 GiB) permite desplegar el modelo en una estación de trabajo con una sola GPU de gama alta, preservando privacidad de datos.
- Migración desde modelos anteriores: sustituye a `qwen3.6:35b-a3b` en el catálogo de LM-Kit, por lo que sirve para actualizar asistentes existentes con soporte de visión y contexto ampliado.

## Benchmarks y rendimiento

La model card de LM-Kit reporta una comparación interna entre releases sobre 26 prompts de texto y 24 prompts sintéticos de visión (OCR, tablas, gráficos y preguntas espaciales), con decodificación greedy, contexto de 2.048 tokens en una RTX 4080 Super y decodificación especulativa desactivada. Los valores son coincidencias exactas normalizadas.

| Backbone y proyector | Texto | Visión |
|---|---:|---:|
| Q4_K_S y Q8_0 | 16/26 | 21/24 |
| Q4_K_S y Q4_0 | — | 20/24 |
| Q4_K_M y Q4_0 | 17/26 | 20/24 |

Ambos releases obtuvieron 5/6 en OCR. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo LMK del catálogo ocupa 33,0 GiB (35.441.043.916 bytes); se necesita margen adicional para el contexto y los buffers de inferencia. Con contexto de 2.048 tokens la comparación se realizó en una RTX 4080 Super (16 GB), lo que sugiere que el runtime gestiona offloading parcial o que el presupuesto de memoria es ajustado.
- GPU recomendadas: RTX 4080 Super o superior para el archivo cuantizado; A100 o H100 para contexto largo y mayor throughput.
- Cabe en GPU de consumo: sí, en GPUs con suficiente VRAM y gestión de offloading; el tamaño del artefacto exige planificación de memoria.
- Opciones de despliegue: runtime LM-Kit (.NET), LM-Kit One (`lmkit pull qwen4:35b-a3b`), y cualquier runtime que soporte la arquitectura y el tokenizer de Qwen4 con GGUF y proyector visual.
- Latencia y throughput: no disponible de forma numérica; la decodificación especulativa con el borrador MTP puede reducir la latencia, pero la comparación publicada la desactivó.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Qwen4 35B-A3B (LM-Kit) | 35B (+20B n-gramas) | ~3B | 1.048.576 | Apache 2.0 | GGUF, LMK |
| qwen3.6:35b-a3b | no disponible | no disponible | no disponible | no disponible | LMK |
| Modelos densos de ~30-35B | ~30-35B | ~30-35B | variable | variable | safetensors, GGUF |

La comparación con alternativas concretas no está disponible en la información proporcionada; el único punto de referencia documentado es el modelo anterior `qwen3.6:35b-a3b`, que Qwen4 sustituye en el catálogo de LM-Kit.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; la comparación interna muestra fallos en coincidencia exacta por añadir explicaciones, lo que indica tendencia a verbosidad.
- Limitaciones de contexto o idioma: el contexto usable depende de la configuración de inferencia y la memoria; los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del checkpoint original y del runtime LM-Kit.
- El tamaño del artefacto (33 GiB) y la tabla de n-gramas incrementan los requisitos de descarga y memoria; revisar el presupuesto antes de migrar desde `qwen3.6:35b-a3b`.
- La calidad medida en la comparación interna es limitada (17/26 en texto), por lo que conviene validar en el dominio de producción.

## Enlaces

- [Hugging Face: lm-kit/qwen4-35b-a3b-lmk](https://huggingface.co/lm-kit/qwen4-35b-a3b-lmk)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B)
- [Checkpoint fijado (BF16)](https://huggingface.co/Qwen/Qwen4-35B-A3B/tree/849378c8db0d4537b7c6731738147378729d8920)
- [Licencia](LICENSE)

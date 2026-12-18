# lm-kit/nanbeige-4.3-33b-gguf

## Resumen

Nanbeige4.3-33B es un modelo de lenguaje denso de 33.118.977.024 parámetros desarrollado por Nanbeige LLM Lab, orientado a programación agéntica, uso de herramientas de largo alcance y razonamiento. Esta ficha corresponde a la redistribución en formato GGUF publicada por lm-kit (ID `lm-kit/nanbeige-4.3-33b-gguf`), que empaqueta los pesos del release oficial `Nanbeige/Nanbeige4.3-33B` (revisión `df919e1e2cf077a22204c78b6c826bf3db18bc08`) con la plantilla de chat del editor incrustada sin cambios.

El modelo destaca por una ventana de contexto de 524.288 tokens y por un modo de razonamiento activado por defecto: el modelo "piensa" antes de responder y emite llamadas a herramientas en XML. No incluye cabezas de predicción multi-token. Su licencia Apache 2.0 y su tamaño (33B densos, cuantizables a ~20 GB en Q4_K_M) lo sitúan en la categoría de modelos de razonamiento y agentes que caben en una GPU de 24 GB con ventana reducida o en despliegues multi-GPU.

La relevancia actual radica en la combinación de contexto extremadamente largo (524K tokens), soporte nativo de tool calling y razonamiento explícito en un único modelo denso de 33B con licencia permisiva, lo que facilita su integración en pipelines de agentes y automatización de código sin depender de APIs propietarias.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE) |
| Parametros totales | 33.118.977.024 |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | 524.288 tokens |
| Tipos de cuantizacion | Q4_K_M (GGUF), F16 (GGUF) |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

Nanbeige4.3-33B es un transformer denso de 33.000 millones de parámetros, sin mezcla de expertos y sin cabezas de predicción multi-token (MTP). La model card de esta redistribución no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron etapas de RLHF o DPO; esos datos deben consultarse en la model card del modelo base `Nanbeige/Nanbeige4.3-33B`.

La innovación técnica más destacable es el modo de razonamiento por defecto: el modelo genera etiquetas think antes de la respuesta final, y la plantilla de chat conserva el razonamiento de turnos anteriores. Las llamadas a herramientas se emiten en formato XML, y la plantilla declara las funciones, las llamadas y los resultados de herramienta de forma coherente. La redistribución de lm-kit mantiene la plantilla del editor sin modificar y ofrece dos cuantizaciones: Q4_K_M (≈20 GB) y F16.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 524.288 tokens.
- Razonamiento explícito con etiquetas think activado por defecto; puede desactivarse para respuestas directas.
- Tool calling / function calling mediante declaraciones y llamadas en XML.
- Programación y generación de código, con orientación a flujos agénticos.
- Razonamiento multi-paso y uso de herramientas de largo alcance (long-horizon tool use).
- Capacidades multilingües limitadas a inglés (en) y chino (zh).
- Integración con el SDK de LM-Kit (C#) mediante `MultiTurnConversation`, `ReasoningLevel` y `MultiTurnConversation.Tools`.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Asistente de programación en IDE: el modelo puede mantener conversaciones multi-turno con contexto de 524K tokens, lo que permite incluir repositorios completos o historiales largos de cambios y conservar el razonamiento de turnos previos para tareas de refactorización.
- Agentes de automatización de CI/CD: gracias al tool calling en XML, puede invocar funciones registradas (ejecutar tests, consultar logs, abrir PRs) dentro de un bucle multi-paso controlado por el orquestador.
- Atención al cliente técnica multi-turno: la ventana de 524K tokens permite arrastrar el historial completo de una incidencia y documentación asociada sin truncar, manteniendo coherencia en conversaciones largas.
- Generación de código en producción con LM-Kit: el ejemplo oficial en C# muestra cómo cargar el modelo por ID de catálogo (`nanbeige4.3:33b`) y generar código (por ejemplo, una caché LRU thread-safe) con explicación, integrable en herramientas .NET.
- Análisis de documentos extensos en inglés o chino: resúmenes, extracción de entidades y preguntas sobre contratos, informes o bases de código que superan ampliamente los contextos típicos de 32K-128K.
- Razonamiento matemático y lógico con traza: el modo think por defecto permite obtener cadenas de razonamiento auditables antes de la respuesta final, útil en entornos donde se requiere justificar decisiones.
- Despliegue local en estaciones de trabajo: la cuantización Q4_K_M (~20 GB) permite ejecutar el modelo en una GPU de 24 GB con ventana moderada o repartido entre varias GPU mediante `Configuration.FavorDistributedInference`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M ≈ 20 GB de pesos; F16 ≈ 66 GB (33.118.977.024 parámetros × 2 bytes). La caché KV añade ≈ 0,2 MB por token en 16 bits, es decir, ≈ 105 GB para la ventana completa de 524.288 tokens.
- GPU recomendadas: para Q4_K_M, una GPU de 24 GB (por ejemplo RTX 4090) admite el modelo con una ventana reducida; para contexto largo o F16, se recomiendan A100 (40/80 GB) o H100 (80 GB), o repartir el modelo entre varias GPU.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) con Q4_K_M y ventana limitada; no en GPU de 16 GB o menos con Q4_K_M.
- Opciones de despliegue: LM-Kit (C#), llama.cpp y servidores compatibles con GGUF (Ollama, vLLM con backend GGUF, TGI según soporte). El modelo base en safetensors puede servirse con vLLM o TGI.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones completas de modelos comparables en la información proporcionada. La comparación se limita a parámetros, contexto y licencia frente a alternativas de la misma categoría (modelos densos de ~30B orientados a razonamiento y agentes), cuyos valores no están verificados en esta ficha:

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-33B (esta ficha, GGUF) | 33,1B densos | 524.288 | Apache 2.0 | GGUF (Q4_K_M, F16) en lm-kit; safetensors en Nanbeige |
| Alternativas de ~30B densos con tool calling | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Idiomas soportados únicamente inglés y chino; el rendimiento en castellano no está garantizado ni documentado.
- Sesgos conocidos: no disponibles en la información proporcionada; deben evaluarse por separado en el modelo base.
- Riesgo de alucinación: no cuantificado en la información disponible; el modo de razonamiento por defecto no elimina este riesgo.
- La ventana de 524.288 tokens es nominal; la caché KV crece ≈ 0,2 MB por token en 16 bits, por lo que el contexto completo exige memoria muy superior a la de una GPU de 24 GB.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar los términos del modelo base `Nanbeige/Nanbeige4.3-33B` y de la plantilla de chat.
- La redistribución de lm-kit solo ofrece Q4_K_M y F16; no hay cuantizaciones de menor bit en este repositorio.
- El modelo no incluye cabezas de predicción multi-token, por lo que no se beneficia de decodificación especulativa nativa.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es una redistribución reciente y poco validada por la comunidad.

## Enlaces

- Repositorio GGUF de lm-kit: https://huggingface.co/lm-kit/nanbeige-4.3-33b-gguf
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-33B
- Pesos Q4_K_M: https://huggingface.co/lm-kit/nanbeige-4.3-33b-gguf/blob/main/Nanbeige4.3-33B-Q4_K_M.gguf
- Pesos F16: https://huggingface.co/lm-kit/nanbeige-4.3-33b-gguf/blob/main/Nanbeige4.3-33B-F16.gguf

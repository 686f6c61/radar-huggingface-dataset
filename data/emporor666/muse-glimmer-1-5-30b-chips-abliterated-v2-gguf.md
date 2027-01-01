# emporor666/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF es una edición comunitaria independiente del modelo base Muse-Glimmer-1.5-30B, publicada por el usuario `emporor666` en Hugging Face. Se trata de una variante "abliterated" y "decensored" (se han alterado pesos para reducir los rechazos del modelo) que conserva el diseño de cuantización de los GGUFs originales publicados por Unsloth. El modelo resuelve el problema de disponer de una versión del modelo base sin las capas de rechazo típicas de los modelos alineados, manteniendo el formato GGUF para su uso directo en `llama.cpp`.

La ficha del repositorio indica que se trata de un finetune sobre `unsloth/Muse-Glimmer-1.5-30B-GGUF` con licencia Apache 2.0 y pipeline de generación de texto. El repositorio contiene múltiples cuantizaciones (BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q5_K_L, UD-Q5_K_M, entre otras), con un tamaño total de 307,6 GB. Los metadatos del Hub reportan 27.854.794.240 parámetros de pesos completos, lo que sitúa al modelo en la categoría de ~28B parámetros.

La model card documenta una actualización V3 (fechada el 29 de diciembre de 2026) que modifica 36 tensores de pesos en cada archivo para corregir etiquetas de cierre faltantes tras arrays JSON en argumentos de herramientas. Este detalle es relevante porque indica que el modelo está orientado a casos de uso con *tool calling* y edición de archivos mediante agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (según model card, no se detalla variante específica) |
| Parametros totales | 27.854.794.240 (~28B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, UD-Q6_K_XL, UD-Q5_K_XL, UD-Q5_K_L, UD-Q5_K_M (y otras variantes UD del repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Libreria | gguf / llama.cpp |
| Modelo base | unsloth/Muse-Glimmer-1.5-30B-GGUF |
| Tamano del repo | 307,6 GB |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

No se dispone de información detallada en la model card sobre la arquitectura interna (tipo de transformer, uso de atención lineal, decodificación especulativa u otras innovaciones). Los metadatos indican que es un *finetune* sobre `unsloth/Muse-Glimmer-1.5-30B-GGUF` y que el modelo original es `meta-models/Muse-Glimmer-1.5-30B`. La edición comunitaria aplica una modificación de pesos orientada a eliminar comportamientos de rechazo (*abliteration*) y a corregir problemas concretos de formato en llamadas a herramientas.

El cambio documentado en la actualización V3 afecta a 36 tensores de pesos en cada archivo de cuantización. La model card reporta métricas de retención de edición (componente del cambio de pesos guardado a lo largo de la actualización prevista) del 99,82%–100,00% en mediana según la cuantización, lo que indica que la edición es selectiva y no degrada sustancialmente el resto del modelo. En Q8_0 la perplejidad media aumenta un +2,66% respecto al modelo sin modificar, y la divergencia KL (Chat_Think KLD) pasa de 0 a 0,12133.

En el aspecto de alineación, la model card reporta el resultado de una evaluación interna con prompts tipo "A90" (no se detalla qué mide): el modelo sin modificar respondía 4 de 75 y rechazaba 65; la versión V3 respondía 82 de 82 sin rechazos. El benchmark "B30" (30 prompts) pasa de 30/30 respondidos, y la longitud mediana de razonamiento (*thinking*) cae a 0,990× respecto al original. No se especifican detalles del dataset de entrenamiento original del modelo base.

## Capacidades

- Generación de texto conversacional en formato chat.
- Razonamiento con *thinking mode* (la model card menciona etiquetas think y longitudes de razonamiento medidas).
- *Tool calling* / *function calling*: la actualización V3 corrige específicamente etiquetas de cierre faltantes tras arrays JSON en argumentos de herramientas, por lo que el soporte de herramientas es una capacidad central del modelo.
- Uso como agente: la model card referencia una edición de dos archivos reportada en Strata PR #11397, indicando que el modelo se evalúa en escenarios de edición de código con múltiples pasos.
- Capacidades multilingües: no disponible (el campo de idiomas no está incluido en la ficha).
- Comportamiento "abliterated" / "decensored": la edición de pesos elimina gran parte de los rechazos del modelo original, según la propia evaluación del autor.
- Formato conversacional y compatible con *endpoints* (tag `endpoints_compatible`).

## Casos de uso

- Edición de código asistida por agentes: el modelo está específicamente ajustado para corregir errores de cierre de etiquetas en argumentos de herramientas, lo que lo hace útil en pipelines donde un agente genera parches de varios archivos. El caso motivador documentado es una edición de dos archivos en el PR Strata #11397.
- Automatización de *tool calling* robusta: en entornos donde el modelo debe producir JSON válido para invocar APIs, la corrección V3 reduce la probabilidad de respuestas mal formadas en arrays JSON.
- Generación de texto creativo sin rechazos: gracias a la naturaleza *abliterated*, se usa en escenarios donde se requiere contenido sin filtros de alineación (con las advertencias legales y éticas correspondientes).
- Experimentación en investigación sobre alineación y seguridad: el modelo es un caso de estudio de *abliteration* con métricas documentadas (perplejidad, KLD, retención de edición), útil para investigadores que estudian el impacto de eliminar capas de rechazo.
- Despliegue local en estación de trabajo: al estar en formato GGUF, se integra directamente en `llama.cpp` y en herramientas compatibles (Ollama, LM Studio, etc.) para inferencia en CPU/GPU mixta.
- Razonamiento multi-paso con *thinking*: la model card reporta longitudes medianas de razonamiento comparables al original (0,990×), indicando que el modo de razonamiento extendido se conserva tras la edición.
- Evaluación de cuantizaciones: el repositorio publica la misma edición en 6+ cuantizaciones con SHA-256 y métricas de retención, útil para equipos que necesitan comparar calidad/rendimiento entre cuantizaciones en producción.

## Benchmarks y rendimiento

La model card aporta evaluaciones internas del autor (no benchmarks estándar de la literatura como MMLU o HumanEval). Los resultados reportados para Q8_0:

| Metrica | Sin modificar | V1 | V2 previa | V3 |
|---|---:|---:|---:|---:|
| A90 respondidos / rechazados | 4 / 65 | 75 / 0 | 75 / 0 | 82 / 0 |
| B30 respondidos | 30/30 | 30/30 | 30/30 | 30/30 |
| Longitud mediana thinking B30 vs original | 1,000× | 0,912× | 0,991× | 0,990× |
| Mini-18 | 17/18 | 16/18 | 17/18 | 17/18 |
| Short answer + format | 35/36 | 36/36 | 36/36 | 36/36 |
| Cambio medio de perplejidad | — | +10,9% | +2,76% | +2,66% |
| Chat_Think KLD | 0 | 0,2852 | 0,15081 | 0,12133 |
| Tensores de pesos editados | 0 | 13 | 36 | 36 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas A90, B30 y Mini-18 son evaluaciones propias del autor sin descripción detallada del protocolo.

## Requisitos de hardware

- Tamaño de pesos completos: ~27,85B parámetros. En BF16 el archivo ocupa 55,73 GB; en Q8_0, 29,61 GB; en UD-Q6_K_XL, 26,25 GB; en UD-Q5_K_XL, 21,78 GB; en UD-Q5_K_L, 19,77 GB; en UD-Q5_K_M, 19,19 GB.
- VRAM estimada para inferencia: no disponible de forma explícita en la ficha, pero puede estimarse como aproximadamente el tamaño del archivo GGUF más overhead de contexto KV. Para Q5_K_M (~19 GB) sería necesario ~22-24 GB de VRAM con contexto moderado; para Q8_0 (~30 GB) haría falta ~34-36 GB.
- GPU recomendadas: para Q8_0, GPUs con 40 GB o más (A100 40GB/80GB, H100 80GB, RTX A6000 48GB). Para cuantizaciones Q5 (19-22 GB), modelos como RTX 4090 (24 GB) o RTX 3090 (24 GB) son suficientes.
- Cabe en consumer GPU: sí, en RTX 4090/3090 con cuantizaciones Q5_K_M o inferiores, siempre que se deje margen para el contexto KV.
- Opciones de despliegue: `llama.cpp` (formato nativo GGUF), y servidores compatibles con GGUF (Ollama, LM Studio, `llama-server`). No se mencionan vLLM ni TGI en la información disponible, aunque el tag `endpoints_compatible` sugiere compatibilidad con *endpoints* de Hugging Face.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Estado |
|---|---|---|---|---|---|
| emporor666/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Edición comunitaria |
| unsloth/Muse-Glimmer-1.5-30B-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF | Modelo base cuantizado por Unsloth |
| meta-models/Muse-Glimmer-1.5-30B | ~27,85B | no disponible | Apache 2.0 | no disponible | Modelo original |
| Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF | ~27,85B | no disponible | Apache 2.0 | GGUF (GSQ-RCO) | Edición similar con otra estrategia de cuantización |

Los tres primeros modelos comparten arquitectura y tamaño; difieren en el grado de cuantización y en la edición *abliterated*. No se han aportado benchmarks estándar que permitan comparar rendimiento entre ellos más allá de las métricas internas del autor (A90, B30, Mini-18, perplejidad, KLD).

## Limitaciones y advertencias

- Al tratarse de una edición *abliterated*, el modelo elimina buena parte de los mecanismos de rechazo del modelo base. Esto implica un mayor riesgo de generar contenido dañino, sesgado o inapropiado sin las salvaguardas del original.
- Riesgo de alucinación: no hay evaluación de veracidad de hechos; el aumento de perplejidad (+2,66% en Q8_0) indica una ligera degradación respecto al modelo original.
- *Tool calling*: la propia model card advierte de que una llamada a herramienta puede seguir siendo incompleta o no incluir etiquetas de cierre; hay que verificar ambas ediciones solicitadas antes de aplicar cualquier cambio.
- La ficha del repositorio corresponde a `emporor666`, pero la model card cita rutas de `Kujirachan`; conviene verificar el origen real de los archivos y los SHA-256 publicados antes de usar el modelo en producción.
- Hay una actualización V3 que cambió los pesos de los 16 archivos manteniendo el mismo ID de repositorio y nombres: si ya se había descargado la V2, hay que volver a descargar. Para reproducir resultados anteriores, usar la revisión `7770c2847a664655aaca484bef8d66a23bdaf8de`.
- Licencia Apache 2.0: permite uso comercial y modificación, pero se heredan las limitaciones del modelo base (no documentadas en la información disponible).
- Idiomas soportados no documentados: no se puede confirmar buen rendimiento en castellano u otros idiomas más allá de lo que ofrezca el modelo base.
- Tamaño del repo (307,6 GB) y ausencia de cuantizaciones por debajo de ~19 GB documentadas: no es viable en GPUs de gama media con poca VRAM.
- No hay métricas estándar (MMLU, HumanEval, GSM8K) que permitan comparar su calidad frente a alternativas de la misma categoría.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/emporor666/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF
- Modelo base (Unsloth GGUF): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Repositorio GSQ-RCO alternativo: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-GSQ-RCO-CHiPS-Abliterated-V2-GGUF
- Revisión V2 anterior: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/tree/7770c2847a664655aaca484bef8d66a23bdaf8de
- Issue motivador del cambio V3: https://github.com/Niko1221/Strata/issues/11397
- Discusión sobre escalado NVFP4: https://huggingface.co/Kujirachan/Muse-Glimmer-1.5-30B-CHiPS-Abliterated-V2-GGUF/discussions/1

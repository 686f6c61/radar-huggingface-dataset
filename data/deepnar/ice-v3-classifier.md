# Deepnar/ice-v3-classifier

## Resumen

ICE v3 classifier es la cabeza clasificadora de prompts del sistema de memoria conversacional ICE v3, publicada por Deepnar (Deepesh Sonar) como parte del material reproducible del articulo *Rashomon Recall: What Makes a Memory System Win, Architecture or Benchmark?* (arXiv:2612.34986, 2026). No es un modelo generativo, sino un clasificador de texto que decide, junto con otras senales, si un mensaje necesita memoria y que etiquetas de topico, intencion y dependencia de contexto le corresponden.

Tecnicamente es una cabeza pequena (663.067 parametros) montada sobre el encoder congelado `Qwen/Qwen3-Embedding-0.6B` (1024 dimensiones nativas). Produce tres salidas independientes con activacion sigmoide: 11 etiquetas de topico, 12 de intencion y 4 de dependencia de contexto. Su relevancia radica en que permite reproducir exactamente el clasificador evaluado en el articulo y sirve como componente de enrutamiento en sistemas de memoria conversacional.

El modelo se distribuye como un unico fichero de pesos PyTorch (`ice_classifier_v4_schema2.pt`), con licencia Apache 2.0 y soporte unicamente para ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabeza MLP sobre encoder congelado Qwen3-Embedding-0.6B |
| Parametros totales | 663.067 (solo la cabeza; el encoder base no esta incluido en el fichero) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; heredada del encoder Qwen3-Embedding-0.6B. En ICE se usa como contexto las ultimas tres interacciones, con limite de palabras |
| Tipos de cuantizacion | No disponible (pesos en punto flotante PyTorch; no se documentan cuantizaciones) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch checkpoint (`.pt`), con pesos, nombres de etiquetas y puntuaciones; sin texto de entrenamiento |

## Arquitectura y entrenamiento

La cabeza es un MLP de dos capas: `Linear(1024, 512) -> GELU -> Dropout(0.2) -> Linear(512, 256) -> GELU -> Dropout(0.2)`, seguido de tres cabezas de salida con sigmoide. Las salidas son: topico (11 clases), intencion (12 clases) y dependencia de contexto (4 probabilidades independientes: Needs_Memory, Temporal_Recall, Needs_Live_Info, High_Complexity). Las etiquetas de topico e intencion se asignan con umbral 0.65 (`tag_threshold` en el checkpoint) o, si ninguna lo supera, la etiqueta de mayor probabilidad. Las cuatro probabilidades de contexto se usan tal cual. El encoder `Qwen/Qwen3-Embedding-0.6B` (revision `97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`) permanece congelado; el prompt se renderiza con la plantilla de entrada version 2 de ICE (o la plantilla con contexto si hay historial) y se codifica con el pooling y la normalizacion propios del encoder.

El entrenamiento se realizo sobre 23.756 prompts (validacion: 4.386): 14.856 de registros publicos de chat (WildChat, ShareGPT, LMSYS), 7.971 de chats del propio autor y 929 sinteticos o escritos a mano. El etiquetado fue triple: dos modelos de familias distintas etiquetaron cada prompt y un tercero resolvio las discrepancias. La etiqueta `Codebase_Query` se elimino antes del entrenamiento (documentado en `label_schema.json`). No se menciona RLHF ni DPO; es un entrenamiento supervisado de clasificacion.

## Capacidades

- Clasificacion de topico en 11 categorias (Software_&_Tech, STEM_&_Academics, Business_&_Finance, Creative_&_Media, Admin_&_Productivity, Lifestyle_&_Health, Social_&_Relationships, World_&_Current_Events, Meta_AI, Null_Noise, General_Reference_&_Trivia).
- Clasificacion de intencion en 12 categorias (Factual_Retrieval, Troubleshooting, Generation, Ideation, Analysis_&_Summarization, Strategic_Planning, Decision_Making, Emotional_Processing, Utility_Formatting, Casual_Banter, Open_Exploration, Code_Change).
- Prediccion de dependencia de contexto: Needs_Memory, Temporal_Recall, Needs_Live_Info y High_Complexity como probabilidades independientes.
- Decision de enrutamiento de memoria: en ICE determina, junto con otras senales, si un mensaje requiere memoria.
- Soporte de contexto conversacional opcional (ultimas tres interacciones bajo presupuesto de palabras).
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es exclusivamente un clasificador.

## Casos de uso

- Enrutamiento de memoria en asistentes conversacionales: antes de invocar un sistema de recuperacion, el clasificador evalua Needs_Memory y Temporal_Recall para decidir si merece la pena buscar en el historial, ahorrando latencia y coste en turnos que no lo requieren.
- Deteccion de consultas que necesitan informacion en vivo: la probabilidad Needs_Live_Info permite derivar la peticion a una API o buscador en lugar de responder solo con conocimiento parametrico.
- Clasificacion de intencion para enrutado de herramientas: las 12 etiquetas de intencion (por ejemplo Troubleshooting frente a Generation o Code_Change) pueden seleccionar la cadena de herramientas o el prompt de sistema adecuado en un pipeline multiagente.
- Segmentacion de registros de chat para analitica: con 11 topicos y 12 intenciones, se pueden etiquetar logs de conversaciones (WildChat, ShareGPT, trafico propio) para construir dashboards de uso o filtrar conjuntos de datos.
- Filtrado de ruido en datasets: la etiqueta Null_Noise y la intencion Casual_Banter permiten descartar mensajes sin contenido informativo antes de alimentar un pipeline de entrenamiento o evaluacion.
- Reproduccion de investigacion: al ser el fichero exacto evaluado en el articulo (SHA-256 `532474dbab1be545732b44e3574db1d4f507783f8bd0dde5e42342138f29462c`), permite replicar los resultados de ICE v3 sin reentrenar.
- Priorizacion de conversaciones complejas: la senal High_Complexity puede marcar turnos que requieren un modelo mayor o razonamiento multi-paso, reservando el modelo pequeno para el resto.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test retenido, con umbral 0.65:

| Tarea | Metrica | Valor |
|---|---|---|
| Topico (11 clases) | Macro F1 | 0.65 |
| Intencion (12 clases) | Macro F1 | 0.52 |
| Dependencia de contexto (4 senales) | Macro F1 | 0.65 |

No se han publicado resultados de benchmarks comparativos con otros clasificadores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el fichero de la cabeza es minimo (663.067 parametros); el consumo real lo determina el encoder `Qwen3-Embedding-0.6B` (aproximadamente 0,6 mil millones de parametros), que en FP16 ocupa del orden de 1,2 GB de VRAM mas overhead de activaciones. El repositorio indica un tamano de 0.0 GB, coherente con un checkpoint de cabeza pequeno.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente; tambien A100/H100 si se integra en un servicio compartido con el encoder.
- Cabe en GPU consumer: si, con holgura, incluso en GPU de 4-6 GB en FP16.
- Opciones de despliegue: inferencia directa con PyTorch y `sentence-transformers` (segun `inference.py`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplica al ser un clasificador, no un modelo generativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ICE v3 classifier (este) | 663.067 (cabeza) + encoder Qwen3-Embedding-0.6B | No disponible explicitamente | Macro F1: topico 0.65, intencion 0.52, contexto 0.65 | Apache 2.0 | Hugging Face y GitHub (Deepnar/ice-research) |
| ICE v2 classifier | No disponible | No disponible | No disponible | No disponible | Hugging Face (Deepnar/ice-v2-classifier) |
| Clasificadores basados en Qwen3-Embedding-0.6B | ~0,6 mil millones (encoder) | No disponible | No disponible | Apache 2.0 (modelo base) | Hugging Face |

La unica alternativa directamente comparable documentada es el clasificador de ICE v2, del mismo autor y del articulo LSREP anterior; la model card advierte explicitamente de que no son el mismo modelo. No se dispone de datos de rendimiento de ICE v2 en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- El Macro F1 de intencion es 0.52, bajo para produccion en escenarios donde la intencion determine acciones criticas; conviene calibrar o combinar con otras senales.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de clasificacion erronea: el umbral 0.65 puede dejar prompts sin etiqueta de topico o intencion (se devuelve la de mayor probabilidad, aunque sea poco fiable).
- Los datos de entrenamiento incluyen 7.971 chats del propio autor, entre ellos los cinco historiales de test del articulo; el articulo mide el efecto de reentrenar sin ellos (Apendice B), pero es un caveat de sesgo y de validez de la evaluacion.
- El fichero no contiene texto de entrenamiento, solo pesos, nombres de etiquetas y puntuaciones.
- La cabeza depende de una revision concreta del encoder (`97b0c614be4d77ee51c0cef4e5f07c00f9eb65b3`) y de la plantilla de entrada version 2 de ICE; usar otra revision o plantilla puede alterar las probabilidades.
- Licencia Apache 2.0: permite uso comercial, pero debe conservarse el aviso de licencia y la atribucion.
- El modelo es un componente de ICE v3, no un sistema autonomo: su utilidad depende de integrarlo con el resto de senales del sistema de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Deepnar/ice-v3-classifier
- Repositorio de codigo: https://github.com/Deepnar/ice-research
- Tag evaluado: https://github.com/Deepnar/ice-research/tree/v3-z3-freeze
- Release con el paper y el fichero: https://github.com/Deepnar/ice-research/releases/tag/rashomon-v1
- Articulo: https://arxiv.org/abs/2612.34986
- Clasificador ICE v2: https://huggingface.co/Deepnar/ice-v2-classifier
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B

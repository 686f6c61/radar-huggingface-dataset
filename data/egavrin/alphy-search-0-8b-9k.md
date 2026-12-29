# egavrin/alphy-search-0.8b-9k

## Resumen
Alphy Search 0.8B 9K es un ajuste fino de Qwen3.5 0.8B, desarrollado por el usuario egavrin, orientado a la generacion de respuestas breves en ruso a partir de listas numeradas de hechos en ingles. El modelo responde preguntas de tipo escolar citando en cada frase la fuente numerica correspondiente y, cuando ningun hecho de la lista responde directamente a la pregunta, devuelve una frase fija de rechazo en ruso ("В базе нет ответа на этот вопрос.").

Se trata de un fine-tune completo de los parametros de texto (752.393.024 parametros) a partir de un checkpoint nativo de Qwen3.5 0.8B, sin adaptadores LoRA. El modelo esta etiquetado con los casos de uso de generacion aumentada por recuperacion (RAG), grounding y citation, y se distribuye tanto en pesos nativos de Transformers como en GGUF para Ollama, con la variante Q4_K_M utilizada en la evaluacion de referencia.

Es relevante para desarrolladores que construyan asistentes de preguntas y respuestas con citas verificables sobre corpus pequenos: un modelo de menos de 1.000 millones de parametros ejecutable en hardware modesto y con un contrato de salida muy acotado (respuesta corta en ruso con citas, o rechazo explicito). No obstante, la evaluacion es automatica, parcialmente solapada con entrenamiento y con tasas de invencion relevantes, por lo que requiere verificacion contra las fuentes citadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformers (checkpoint nativo Qwen3.5 0.8B); la model card no detalla si es transformer denso o hibrido |
| Parametros totales | 752.393.024 parametros de texto actualizados; el resto de tensores (168) conservan los valores originales |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF publicado y usado en la evaluacion); pesos nativos safetensors sin cuantizar |
| Idiomas soportados | ruso (salida) e ingles (entrada y hechos de referencia) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors) y GGUF (alphy-qwen3.5-0.8b-Q4_K_M.gguf) |

## Arquitectura y entrenamiento
El modelo parte de un checkpoint nativo concreto de Qwen3.5 0.8B (revision 2fc06364715b967f1860aea9cf38778875588b17) y aplica un fine-tune completo sobre los 752.393.024 parametros de texto; los 168 tensores restantes no se modifican. No utiliza adaptadores, de modo que el despliegue se hace directamente con los pesos nativos o con la version GGUF cuantizada.

El entrenamiento usa el dataset propio egavrin/alphy-search-0.8b-9k, con ejemplos formateados como una pregunta en ruso seguido de una lista numerada de hechos en ingles, supervisando respuestas cortas en ruso con citas por frase o el rechazo fijo cuando ninguno de los hechos responde a la pregunta. La model card no indica numero de tokens de entrenamiento, composicion detallada del dataset ni si hubo tecnicas de alineacion como RLHF o DPO. El prompt de sistema en ruso y la plantilla de chat con thinking desactivado se incluyen en el Modelfile para Ollama.

## Capacidades
- Generacion de respuestas breves en ruso a preguntas de tipo escolar a partir de hechos numerados en ingles.
- Citas por frase: cada oracion de la respuesta referencia el numero de hecho correspondiente.
- Rechazo explicito entrenado para preguntas no respondibles: si ningun hecho responde, devuelve la frase fija "В базе нет ответа на этот вопрос.".
- Formato de conversacion de un turno (pregunta + lista de hechos); no se documenta soporte para multi-turno.
- Sin soporte documentado de tool calling, function calling ni uso como agente.
- Sin capacidades de vision, audio ni thinking (la plantilla de chat se aplica con thinking desactivado).
- El procesamiento de hechos es en ingles y la generacion en ruso; el pipeline del repositorio es text-generation, aunque los tags incluyen image-text-to-text heredados del modelo base.

## Casos de uso
- Asistente de preguntas sobre un corpus escolar en ruso: el desarrollador pasa una lista numerada de hechos extraidos de una base documental y el modelo produce una respuesta corta con citas, adecuado por su tamano reducido y su contrato de salida acotado.
- RAG con citas verificables: integrado como generador final tras un recuperador que devuelve chunk numerados, permitiendo que el usuario compruebe cada afirmacion contra el chunk citado.
- Formularios de respuesta no encontrada: en bases con cobertura limitada, el rechazo fijo entrenado evita respuestas inventadas cuando no hay evidencia, algo critico en atencion al publico o consultas internas.
- Evaluacion automatizada de calidad de recuperadores: al medir la tasa de rechazos correctos frente a respuestas respaldadas, sirve como sonda para un pipeline RAG de bajo coste.
- Educacion y refuerzo escolar en ruso: respuestas breves y citadas a preguntas de temario, utiles como ejercicio de verificacion de fuentes.
- Despliegue en entornos con recursos limitados: al ser un modelo de 0.8B, puede ejecutarse en Ollama en equipos de escritorio o contenedores sin GPU dedicada para tareas de pregunta-respuesta simples.
- Generacion de borradores en ruso a partir de fichas en ingles: normalizacion linguistica de resumenes con trazabilidad a la fuente numerada.

## Benchmarks y rendimiento
| Prueba | Resultado | Notas |
|---|---|---|
| Conjunto congelado de 537 prompts (comparacion Q4) | 408/537 | Variante Q4_K_M publicada; requiere respuesta respaldada y relevante en formato ruso o rechazo correcto |
| Comparativa con Q4 anterior (egavrin/alphy-search-0.8b) | 335/537 | Mismo conjunto; el 0.8b-9k mejora en 73 prompts |
| Preguntas respondibles (367) | 277 respuestas utiles | Medido sobre los prompts respondibles del conjunto |
| Preguntas no respondibles (170) | 131 rechazos correctos | Esperado: "В базе нет ответа на этот вопрос." |
| Invenciones sustantivas | 21 marcadas por juez ciego | Detectadas por evaluacion ciega automatizada |

Los resultados proceden de una evaluacion automatizada generada y puntuada con DeepSeek Flash, con juez anonimo. El conjunto principal comparte evidencia con el entrenamiento; el informe (REPORT.md) incluye una prueba adicional sobre materias no vistas, aunque la model card no reporta el resultado numerico de esa prueba. Solo se evaluaron respuestas en ruso a partir de texto en ingles.

## Requisitos de hardware
- VRAM estimada: no disponible; la model card no ofrece cifras de memoria ni latencia. Como referencia orientativa y sin datos verificados del autor, un modelo de ~752 millones de parametros en GGUF Q4_K_M suele ocupar aproximadamente 0.5-0.7 GB de pesos, pero esta cifra no procede de la informacion publicada.
- GPU recomendadas: no disponible en la informacion proporcionada; el despliegue documentado es mediante Ollama (CPU o GPU segun el backend configurado) y Transformers.
- Compatibilidad con GPU de consumo: no documentada explicitamente; el tamano reducido del modelo hace plausible su ejecucion en GPUs de consumo, pero no hay confirmacion en el material publicado.
- Opciones de despliegue: Ollama (con los archivos alphy-qwen3.5-0.8b-Q4_K_M.gguf y Modelfile), Transformers con los pesos nativos y plantilla de chat con enable_thinking=False y add_generation_prompt=True. La generacion usa decodificacion voraz y un cap de 120 tokens nuevos; temperatura 0 en el Modelfile.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento en la suite citada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Alphy Search 0.8B 9K (egavrin) | 752.393.024 de texto | no disponible | 408/537 en el conjunto Q4 de 537 prompts | Apache 2.0 | Hugging Face, GGUF + Ollama |
| Alphy Search 0.8B (version anterior) | 0.8B (fine-tune) | no disponible | 335/537 en el mismo conjunto | Apache 2.0 | Hugging Face |
| Qwen3.5 0.8B (modelo base) | 0.8B | no disponible | no evaluado en esta suite como generador RAG | Apache 2.0 (segun repositorio base) | Hugging Face |

El modelo base y la version anterior son los dos unicos puntos de comparacion explicitos en la informacion disponible; no se han publicado comparativas con otros modelos de RAG con citas.

## Limitaciones y advertencias
- Evaluacion automatica: las referencias y la puntuacion se generaron o revisaron con DeepSeek Flash, y el juez fue ciego; no es una evaluacion humana independiente.
- Contaminacion del conjunto: el test principal comparte evidencia con el entrenamiento; el informe incluye una prueba de materias no vistas, pero sus resultados no se detallan en la model card.
- Errores observados por el autor: salida en ruso incorrecto, citas equivocadas, detalles no respaldados y rechazos innecesarios. Se recomienda verificar las afirmaciones importantes contra la fuente citada.
- Invenciones: el juez ciego marco 21 invenciones sustantivas en el conjunto de evaluacion.
- Ambito linguistico y de tarea: solo se evaluaron respuestas en ruso a partir de hechos en ingles; no hay evidencia de calidad en otros idiomas ni en tareas ajenas al QA con citas.
- Formato fijo: pensado para un unico turno con lista numerada de hechos; no hay soporte documentado de multi-turno, herramientas ni agentes.
- Licencia: Apache 2.0; no se documentan restricciones adicionales de uso comercial en la model card.
- Despliegue: la salida requiere aplicar el prompt de sistema ruso y la plantilla de chat con thinking desactivado; usarlo sin ese formato puede degradar el comportamiento de rechazo.
- Los dos ficheros publicados incluyen hashes SHA-256 en la model card; conviene comprobarlos en produccion.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/egavrin/alphy-search-0.8b-9k
- Dataset de entrenamiento: https://huggingface.co/datasets/egavrin/alphy-search-0.8b-9k
- Checkpoint nativo del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/tree/2fc06364715b967f1860aea9cf38778875588b17
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Version Q4 anterior: https://huggingface.co/egavrin/alphy-search-0.8b/tree/845878df8df1069160496a4bbaccaeb13123a9cd/full
- Informe de evaluacion (REPORT.md): https://huggingface.co/egavrin/alphy-search-0.8b-9k/blob/main/REPORT.md

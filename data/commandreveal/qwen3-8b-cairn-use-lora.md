# commandreveal/qwen3-8b-cairn-use-lora

## Resumen

`commandreveal/qwen3-8b-cairn-use-lora` es un adaptador LoRA de rango 32 sobre el modelo base `Qwen/Qwen3-8B`, desarrollado por el usuario commandreveal para la competición White Circle Halo (pista `ft-hf`). El adaptador especializa al modelo en la respuesta a preguntas sobre préstamos hipotecarios comerciales (CMBS whole-loan) distribuidos entre fideicomisos de titulización, apoyándose en ocho herramientas MCP (búsqueda de tablas, descripción, consulta, paginación, recepción de filing, linaje, búsqueda de entidades y feedback).

El modelo resuelve un problema muy concreto: el modelo base apenas acierta entre el 5,6% y el 14,7% en un conjunto de 143 preguntas expertas, mientras que el adaptador alcanza entre el 98,6% y el 100% en las mismas condiciones. La mejora se logra mediante SFT con la librería Halo 1.3.0 sobre 3.438 episodios de uso de herramientas generados por una política scriptada, sin intervención de ningún modelo de lenguaje en la generación de datos.

Es relevante como ejemplo de adaptación eficiente (0,4 GB de pesos) de un modelo de 8.000 millones de parámetros para una tarea de tool-use muy delimitada, con licencia Apache 2.0 y un coste de entrenamiento de una sola H100 durante dos épocas. No obstante, su alcance es estrecho: funciona sobre el esquema y los tipos de pregunta exactos con los que fue entrenado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rango 32) sobre transformer decoder-only Qwen3-8B |
| Parametros totales | 8.000 millones (modelo base); adaptador LoRA de 0,4 GB |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen3-8B) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite las cuantizaciones habituales de Qwen3-8B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere el base en safetensors o GGUF |
| Libreria | peft |
| Tamano del repositorio | 0,4 GB |
| Modelo base | Qwen/Qwen3-8B |
| Fecha de creacion | 2026-12-05 |
| Descargas | 5 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `Qwen/Qwen3-8B`, un transformer decoder-only de 8.000 millones de parámetros. El entrenamiento consistió en SFT con Halo 1.3.0, LoRA de rango 32, 2 épocas, tasa de aprendizaje 1e-4 y semilla 0, ejecutado en una sola GPU H100 en Modal. La configuración está publicada en `scripts/cairn_use/configs/sft-qwen3-8b-tools-lora.yaml`.

El conjunto de entrenamiento consta de 3.438 episodios de tool-use escritos por una política scriptada que invocaba `twinning mcp` v0.9.3 para cada respuesta de herramienta; ningún modelo de lenguaje generó datos de entrenamiento. El adaptador aprende a emitir llamadas a ocho herramientas (búsqueda de tablas, describe, query, paginación, recepción de filing, linaje, búsqueda de entidades y feedback) para responder a una lista fija de tipos de pregunta sobre préstamos whole-loan repartidos entre fideicomisos de titulización. No se documentan innovaciones arquitectónicas adicionales más allá del uso de LoRA y del pipeline de datos sintéticos scriptado.

## Capacidades

- Generación de texto y razonamiento multi-paso orientado a la resolución de preguntas sobre datos estructurados.
- Tool calling / function calling sobre ocho herramientas MCP concretas (búsqueda de tablas, describe, query, paginación, recepción de filing, linaje, búsqueda de entidades, feedback).
- Razonamiento agéntico de varios pasos: encadena llamadas a herramientas hasta obtener la respuesta.
- Consulta de esquemas de tablas y columnas de un catálogo de datos financieros.
- Respuesta a una lista fija de tipos de pregunta sobre préstamos hipotecarios comerciales.
- Capacidades multilingües: no disponibles (no se documentan).
- No se documenta modo thinking, visión ni audio.

## Casos de uso

- Automatización de consultas sobre carteras CMBS: el adaptador traduce preguntas en lenguaje natural a llamadas de consulta sobre el catálogo de préstamos y fideicomisos, devolviendo la respuesta concreta en lugar de obligar al analista a escribir SQL.
- Asistente interno para equipos de análisis de titulizaciones: permite a un analista preguntar por el linaje de un dato o por la ficha de un préstamo concreto y obtener la respuesta con trazabilidad de la herramienta usada.
- Extracción de datos de filings: usa la herramienta de recepción de filing y la de paginación para localizar y devolver información de documentos regulatorios.
- Búsqueda de entidades en un catálogo financiero: resuelve identificadores de préstamos, fideicomisos y contrapartes mediante la herramienta de entity look-up.
- Generación de informes de catálogo: responde a look-ups de catálogo (106 en la evaluación) con un 99,1% de acierto, útil para documentación automática de esquemas.
- Base para pipelines de evaluación de agentes tool-use: al estar entrenado con una política scriptada y publicar scripts de reproducción, sirve como referencia reproducible para medir la calidad de un stack MCP.
- Prototipado de asistentes sobre esquemas de datos propios: la receta (LoRA rango 32, SFT con Halo, datos scriptados) es reutilizable para otros dominios con un mapeo de nombres de tabla y columna por delante.

## Benchmarks y rendimiento

Resultados publicados en la model card. Todas las llamadas a herramientas fueron respondidas por `twinning mcp` v0.9.3 sobre los datos de `commandreveal/cairn-use`, en una H100 con decodificación greedy.

| Conjunto de preguntas | Modelo base | Este adaptador |
|---|---|---|
| 143 preguntas expertas con guía (headline, semilla 0) | 14,7% | 98,6% |
| 143 preguntas nuevas de préstamos reservados (semilla 1) | 10,5% | 98,6% |
| 143 preguntas nuevas de préstamos reservados (semilla 2) | 14,7% | 99,3% |
| Las 143 headline sin guía | 5,6% | 100% |
| 106 look-ups de catálogo | 68,9% | 99,1% |
| 500 preguntas simples (dos tipos nunca enseñados) | 11,0% | 96,0% |

Nota de la model card: las puntuaciones del modelo base en semilla 0 sin guía, look-up y 500 preguntas se midieron sobre una versión anterior del stand-in que devolvía enteros como flotantes (`1.0` en lugar de `1`); las semillas 1 y 2 y todas las puntuaciones del adaptador corresponden a la versión actual.

Comparación cualitativa declarada: el adaptador es tan preciso como Claude Haiku 5.5 con la misma guía en el conjunto headline (141 de 143 cada uno, ambos a través de twinning v0.9.3), con un coste por pregunta similar en GPU alquilada y más lento (Haiku: mediana de 8,5 segundos por pregunta; un adaptador anterior de la misma receta: 16,9 segundos pregunta a pregunta).

## Requisitos de hardware

- El adaptador pesa 0,4 GB, pero requiere cargar el modelo base Qwen3-8B completo para inferencia.
- VRAM estimada: no disponible en la información proporcionada. Como referencia de orden de magnitud para un modelo de 8.000 millones de parámetros, la inferencia en FP16 requiere del orden de 16 GB de pesos más caché KV; en cuantización de 4 bits, del orden de 5-6 GB de pesos. Estas cifras son estimaciones generales, no datos publicados por el autor.
- GPU recomendadas: el autor entrenó en una H100. No se especifican requisitos de inferencia.
- Cabe en GPU de consumo: no confirmado por el autor; dependería de la cuantización del base, que no se documenta.
- Opciones de despliegue: PEFT (librería declarada); no se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia: 16,9 segundos por pregunta en un adaptador anterior de la misma receta (pregunta a pregunta); no se publica throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento headline | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen3-8B + LoRA Cairn) | 8.000 M + LoRA rango 32 | no disponible | 98,6% (143 preguntas con guía) | Apache 2.0 | Hugging Face, 5 descargas |
| Qwen/Qwen3-8B (base) | 8.000 M | no disponible | 14,7% en la misma tarea | Apache 2.0 | Hugging Face |
| Claude Haiku 5.5 (con la misma guía) | no disponible | no disponible | 141 de 143 (98,6%) | propietaria | API |
| Adaptador anterior de la misma receta (esquema renombrado) | 8.000 M + LoRA | no disponible | 0 de 145 en esquema renombrado | no disponible | no disponible |

La comparación con Haiku 5.5 es la única referencia de modelo generalista publicada por el autor; no se ofrecen comparaciones con otros adaptadores LoRA de tool-use.

## Limitaciones y advertencias

- Responde solo a los tipos de pregunta que se le enseñaron: en dos tipos más difíciles excluidos del entrenamiento, en una ejecución anterior separada, obtuvo 0 de 26.
- Escribe consultas contra los nombres de tabla y columna con los que fue entrenado: en un esquema renombrado, un adaptador anterior de la misma receta obtuvo 0 de 145; una capa de mapeo por delante restaura los nombres.
- Evaluado contra un stand-in offline, no contra los servidores en vivo.
- Las preguntas y claves de respuesta fueron escritas por los propios scripts de la entrada; las preguntas de test comparten plantillas con las de entrenamiento y solo difieren en los préstamos preguntados, lo que limita la generalización fuera de ese formato.
- Más lento que Claude Haiku 5.5 (16,9 s frente a 8,5 s de mediana por pregunta en una comparación previa).
- Sesgos conocidos: no documentados.
- Riesgo de alucinación: no cuantificado; el diseño fuerza respuestas a través de herramientas, lo que reduce pero no elimina el riesgo.
- Restricciones de licencia: Apache 2.0, permite uso comercial; el modelo base Qwen3-8B también es Apache 2.0.
- Idiomas soportados: no disponibles; la evaluación es en inglés.
- Descargas muy bajas (5) y sin likes: poca validación externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/commandreveal/qwen3-8b-cairn-use-lora
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Dataset de referencia: `commandreveal/cairn-use` (referenciado en la model card; no se proporciona URL directa)
- Script de reproducción: `scripts/cairn_use/reproduce.py` (en el repositorio de la entrada; no se proporciona URL directa)
- Configuración de entrenamiento: `scripts/cairn_use/configs/sft-qwen3-8b-tools-lora.yaml` (no se proporciona URL directa)
- Herramienta MCP: `twinning mcp` v0.9.3 (no se proporciona URL directa)
- Librería de entrenamiento: Halo 1.3.0 (no se proporciona URL directa)

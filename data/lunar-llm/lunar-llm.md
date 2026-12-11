# LUNAR-LLM/LUNAR-LLM

## Resumen

LUNAR-LLM es un repositorio de Hugging Face publicado por el colectivo de investigación independiente LUNAR-LLM (identificador `LUNAR-LLM/LUNAR-LLM`), creado el 11 de diciembre de 2026. La model card no describe un modelo entrenado con pesos publicados, sino un programa de investigación centrado en hacer observable la red feed-forward (FFN) de los transformers: dividirla en bloques conmutables, dotar al modelo de una señal para asignar anchura de forma aprendida y medir qué ocurre cuando se eliminan partes. El autor declara explícitamente que no reclama un modelo mejor, sino uno medible.

El repositorio se presenta como la cabecera de una serie de proyectos (STAR, LUNA, NOVA, SUPERNOVA y un repositorio de papers) que describen cuánto del transformer se reescribe, no el tamaño del modelo. En el momento de la consulta no hay información pública sobre arquitectura concreta, número de parámetros, longitud de contexto, dataset de entrenamiento, licencia ni idiomas soportados. Las descargas y likes son cero, y no se ha publicado ningún resultado de benchmarks.

Por tanto, esta ficha documenta el estado real del artefacto: un proyecto de investigación en fase temprana, con repositorios planificados o en progreso, sin pesos ni métricas verificables. Cualquier dato técnico que no figure en la model card se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con FFN segmentada en bloques conmutables (según la model card); detalles no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

La model card describe una línea de investigación sobre la red feed-forward de transformers estándar. La propuesta consiste en dividir la FFN en bloques conmutables, introducir una señal que permita al modelo asignar anchura por capa de forma aprendida (en lugar de fijarla a priori) y medir el comportamiento al eliminar bloques para estudiar complementariedad, redundancia e interconexión entre ellos. Los ejes de investigación declarados son estructura, asignación de anchura, modos de fallo bajo optimización agresiva y observabilidad mediante intervenciones testeables.

No se especifican datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO), ni innovaciones concretas como decodificación especulativa o atención lineal. El objetivo declarado es construir un banco de pruebas pequeño y reproducible que quepa en una única GPU de consumo, con controles y semillas, y publicar tanto resultados positivos como negativos junto con las herramientas para replicarlos. La serie NOVA (bloques modificados) figura como "in progress" y SUPERNOVA (reconstrucción completa) como "exploratory"; ni STAR ni LUNA tienen pesos publicados en el momento de la consulta.

## Capacidades

- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas o visión en la información disponible.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documentan capacidades multilingües.
- No se documentan modos especiales (thinking, visión, audio).
- La única capacidad verificable en la model card es la de servir como banco de pruebas para investigación sobre la FFN: segmentación en bloques, asignación aprendida de anchura y experimentos de ablación.

## Casos de uso

- Investigación sobre interpretabilidad de la FFN: usar el repositorio como base para experimentos de ablación por bloques y medir el impacto en la pérdida y en tareas downstream, aprovechando que el proyecto está diseñado para caber en una GPU de consumo.
- Reproducción de resultados en hardware modesto: el objetivo declarado de "single consumer GPU" permite a grupos pequeños replicar experimentos sin clústeres, algo relevante para validar hallazgos sobre asignación de anchura.
- Estudio de poda estructurada: la segmentación en bloques conmutables facilita experimentos controlados de pruning y la comparación entre estrategias de eliminación de bloques frente a controles con semillas fijas.
- Docencia e investigación formativa: el diseño reproducible y la publicación de resultados negativos lo hacen adecuado como material para cursos de arquitecturas de transformers y metodología experimental.
- Desarrollo de tooling de observabilidad: el repositorio de papers y las herramientas asociadas pueden servir para construir instrumentación reutilizable en otros proyectos de investigación.
- Comparación de arquitecturas híbridas: la serie NOVA (bloques modificados) y SUPERNOVA (reconstrucción completa) ofrecen, cuando estén disponibles, un marco para comparar variantes arquitectónicas bajo el mismo protocolo experimental.
- No es adecuado, en su estado actual, para despliegues en producción de atención al cliente, generación de código, agentes u otras aplicaciones de inferencia, al no haber pesos ni métricas publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no hay pesos publicados).
- GPU recomendadas: no disponible.
- El objetivo declarado del proyecto es que el banco de pruebas quepa en una única GPU de consumo, pero no se especifica modelo ni VRAM concreta.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No hay información pública sobre parámetros, contexto, rendimiento ni licencia de LUNAR-LLM que permita una comparación fundamentada con alternativas de la misma categoría. Los resultados de búsqueda web devuelven únicamente servicios no relacionados (Lunar Client para Minecraft, Lunar Bank), sin relación con este proyecto de investigación.

## Limitaciones y advertencias

- Ausencia de pesos publicados: el repositorio no contiene, según la información disponible, un modelo entrenado listo para inferencia.
- Ausencia de licencia declarada: no se puede determinar si el uso comercial está permitido; debe consultarse con el autor antes de cualquier uso.
- Ausencia de datos de arquitectura, parámetros, contexto e idiomas: imposibilita evaluar su idoneidad para tareas concretas.
- Riesgo de confusión de nombre: "Lunar" aparece asociado a productos comerciales no relacionados (Lunar Client, Lunar Bank), lo que puede dificultar búsquedas y atribuciones.
- Proyecto en fase temprana: varias series figuran como "planned", "in progress" o "exploratory"; los plazos y la disponibilidad de artefactos no están garantizados.
- Sin benchmarks ni métricas verificables: no es posible validar afirmaciones de rendimiento ni comparar con alternativas.
- Sin información sobre sesgos, alucinación o limitaciones lingüísticas, al no existir un modelo desplegable que evaluar.
- Para producción: no recomendado en su estado actual por falta de artefactos, licencia y métricas.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/LUNAR-LLM/LUNAR-LLM
- Serie STAR (ultra-pequeña, edge): https://huggingface.co/LUNAR-LLM/STAR
- Serie LUNA (arquitectura convencional): https://huggingface.co/LUNAR-LLM/LUNA
- Serie NOVA (híbrida, bloques modificados): https://huggingface.co/LUNAR-LLM/NOVA
- Serie SUPERNOVA (reconstrucción completa): https://huggingface.co/LUNAR-LLM/SUPERNOVA
- Repositorio de papers y notas: https://huggingface.co/datasets/LUNAR-LLM/papers

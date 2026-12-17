# crazyizzy/jihaz-1b

## Resumen

JIHĀZ-1B (`jihaz-1b`) es un ajuste fino de `meta-llama/Llama-3.2-1B-Instruct` desarrollado por el usuario crazyizzy, orientado a la síntesis de telemetría en un flujo OSINT local-first. El modelo no actúa como analista, sino como formateador: recibe telemetría ya extraída y verificada de forma determinista por código Python y la organiza en un informe de tres secciones (`KEY IDENTIFIERS`, `EXPOSURE & RISKS`, `NEXT PIVOTS`).

Con 1.235.814.432 parámetros y distribuido como GGUF cuantizado en Q4_K_M, está pensado para ejecutarse íntegramente en local mediante Ollama sobre CPU, con `temperature 0.1` y `num_ctx 4096`. Su relevancia radica en el patrón de diseño: arquitectura externa determinista combinada con un modelo pequeño y acotado, lo que reduce el riesgo de alucinación frente al uso de LLM generalistas sobre datos no confiables.

El ajuste se realizó con 600 ejemplos ShareGPT generados de forma procedural y 100 % sintética, sin datos reales de brechas ni objetivos. El repositorio tiene un tamaño de 0,8 GB y declara licencia MIT, aunque el modelo base mantiene sus términos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama-3.2-1B-Instruct) |
| Parametros totales | 1.235.814.432 (~1,2 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens (configurado en Ollama con `num_ctx 4096`) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponibles |
| Licencia | MIT (metadatos del repo); el modelo base mantiene su licencia upstream |
| Formato de pesos | GGUF (`Llama-3.2-1B-Instruct.Q4_K_M.gguf`) y `Modelfile` para Ollama |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-1B-Instruct`, un transformer decoder-only de 1,2 B de parámetros, y se distribuye cuantizado en Q4_K_M para inferencia en CPU. La innovación no está en la arquitectura, sino en el diseño del sistema que lo rodea: Python extrae de forma determinista entidades con atribución de fuente a SQLite, construye fragmentos de telemetría acotados y contabilizados en tamaño, y el modelo nunca ve páginas crudas de varios megabytes. El modelo únicamente reorganiza esa entrada verificada en el informe de tres partes.

El entrenamiento se realizó con 600 ejemplos ShareGPT generados proceduralmente (100 % sintéticos), publicados en el dataset `crazyizzy/jihaz-1b-telemetry-dataset`, que incluye `osint_train.jsonl` y el generador `build_osint_dataset.py`. No se documenta el uso de RLHF, DPO ni datos adicionales. La pipeline v2 del proyecto añade prefiltros deterministas de entrada, delimitadores para telemetría no confiable, contabilidad explícita de truncamiento, un grounding guard que marca identificadores ausentes en la telemetría suministrada y un informe de respaldo determinista cuando el modelo devuelve salida de relleno.

## Capacidades

- Generación de texto conversacional orientada a la síntesis estructurada de telemetría OSINT en tres secciones: `KEY IDENTIFIERS`, `EXPOSURE & RISKS` y `NEXT PIVOTS`.
- Formateo de entidades previamente extraídas y atribuidas a fuentes, sin acceso a datos crudos no procesados.
- Ejecución offline en local mediante Ollama, con soporte de CPU.
- Integración como modelo opcional o preferido (legacy) en la estación de trabajo JIHĀZ v2, que admite cualquier tag de modelo local de Ollama.
- Capacidad conversacional heredada del modelo base Llama-3.2-1B-Instruct (etiquetas think no mencionadas en la model card).
- No se documentan capacidades de tool calling, function calling, agentes multi-paso, visión, audio ni multilingüismo explícito.

## Casos de uso

- Síntesis de informes OSINT locales: el modelo recibe fragmentos de telemetría acotados y contabilizados por el pipeline Python y devuelve un informe estructurado en tres secciones, adecuado porque el trabajo analítico pesado ya lo hace el código determinista.
- Estación de trabajo OSINT en entornos aislados: al ejecutarse offline con Ollama sobre CPU, permite procesar telemetría sensible sin salida a red, con `temperature 0.1` para reducir variabilidad.
- Formateo de entidades extraídas a SQLite: convierte registros ya atribuidos a fuentes en bloques legibles de identificadores clave, riesgos y próximos pivotes, encajando en flujos donde el modelo nunca ve páginas crudas.
- Validación con grounding guard: en pipelines que marcan identificadores ausentes en la telemetría, el modelo actúa como capa de presentación y el guard verifica la fidelidad de la salida.
- Integración en JIHĀZ v2 como modelo legacy: proyectos que ya usan este tag pueden mantenerlo mientras migran a otros modelos locales compatibles con Ollama.
- Prototipado de pipelines de telemetría sintética: el dataset y el generador `build_osint_dataset.py` permiten reproducir y ampliar el ajuste para dominios concretos de telemetría.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1,2 B parámetros en Q4_K_M y un repo de 0,8 GB, el peso de los pesos ronda los 0,8 GB, por lo que cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no disponibles en la model card; el modelo está diseñado para ejecutarse en CPU vía Ollama.
- Cabe en GPU de consumo: sí, por tamaño de pesos (Q4_K_M); no se especifican modelos concretos.
- Opciones de despliegue: Ollama (`ollama run hf.co/crazyizzy/jihaz-1b` o `ollama create jihaz-1b -f Modelfile`); no se documentan vLLM, llama.cpp, TGI ni otros.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| JIHĀZ-1B | 1,2 B | 4096 tokens (configurado) | MIT (repo); base con licencia upstream | GGUF en Hugging Face, Ollama | Ajuste fino para síntesis de telemetría OSINT |
| Llama-3.2-1B-Instruct | 1,2 B | no disponible en la información | Licencia Llama 3.2 | Pesos originales en Hugging Face | Modelo base; capacidades generales, sin ajuste OSINT |
| Alternativas de 1 B para tareas OSINT | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

## Limitaciones y advertencias

- Un modelo de 1 B es un formateador de hechos ya extraídos, no un analista; su salida debe verificarse manualmente contra la evidencia.
- Los datos de entrenamiento son pequeños y basados en plantillas: se espera generalización limitada y posible alucinación fuera de la distribución de entrenamiento.
- No debe tratarse ninguna salida del modelo como inteligencia verificada; debe usarse solo en el ámbito OSINT autorizado y manteniendo todo el trabajo en local.
- La licencia del repositorio es MIT, pero el modelo base `meta-llama/Llama-3.2-1B-Instruct` sigue sujeto a sus términos de licencia upstream, lo que condiciona el uso comercial.
- Los idiomas soportados no están documentados; no hay garantía de comportamiento multilingüe.
- La pipeline v2 incluye un fallback determinista para cuando el modelo devuelve salida de relleno, lo que indica que la salida del modelo no es fiable por sí sola en todos los casos.
- No se documentan sesgos conocidos de forma explícita.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/crazyizzy/jihaz-1b
- Dataset de entrenamiento: https://huggingface.co/datasets/crazyizzy/jihaz-1b-telemetry-dataset
- Repositorio JIHĀZ OSINT: https://github.com/crazyizzy/jihaz-osint
- Documentación de informes IA (sección del README): https://github.com/crazyizzy/jihaz-osint#ai-briefs
- Ollama: https://ollama.com

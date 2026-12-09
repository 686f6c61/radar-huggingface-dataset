# flintglass/PrismSQL-27B-v2-GGUF

## Resumen

PrismSQL-27B-v2 es un modelo especializado en text-to-SQL desarrollado por flintglass, construido sobre la arquitectura Qwen3 con 27.320.697.856 parámetros totales. Su propósito es traducir lenguaje natural a consultas SQL correctas, con especial énfasis en SQLite, y forma parte de la pila de modelos del autor bajo la marca PrismSQL. El modelo base es `flintglass/PrismSQL-27B-v2`, del cual esta ficha describe la versión cuantizada en formato GGUF publicada para inferencia local.

La relevancia de esta versión GGUF radica en que permite ejecutar un modelo de 27B parámetros en hardware de consumo: la cuantización Q4_K_M ocupa aproximadamente 16 GB y cabe en GPUs de 24 GB de VRAM o en Apple Silicon. Según la model card, el modelo alcanza un 82,00 % en el conjunto original PrismSQL (2,50 puntos por encima del modelo base) y un 90,38 % en el conjunto fuera de distribución PrismSQL-Hard, compuesto por 717 consultas complejas, con un 100 % de SQL crudo y una reducción del 30 % en tokens respecto al base.

El modelo está publicado bajo licencia Apache 2.0 y declara únicamente el idioma inglés. La información disponible no detalla la longitud de contexto nativa del modelo base ni los detalles de su entrenamiento, por lo que varios apartados de esta ficha se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3, segun tags del repositorio) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (el ejemplo de la model card usa `--ctx-size 16384`) |
| Tipos de cuantizacion | Q4_K_M (~16 GB), Q5_K_M (~19 GB), Q6_K (~21 GB) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (safetensors para el modelo base) |

## Arquitectura y entrenamiento

El modelo es una derivación de la familia Qwen3, tal como indican los tags del repositorio, con 27.320.697.856 parámetros totales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base. La model card de esta versión GGUF no incluye detalles de arquitectura interna más allá de la referencia a Qwen3.

La innovación destacable, según la información proporcionada, es la especialización en generación de SQL: el modelo produce SQL crudo (100 % en el conjunto PrismSQL-Hard) y reduce el consumo de tokens en un 30 % respecto al modelo base, lo que sugiere un ajuste orientado a salidas concisas y directamente ejecutables. Las cuantizaciones publicadas se describen como verificadas con `llama-cli`.

## Capacidades

- Generación de consultas SQL a partir de lenguaje natural (text-to-SQL), con foco en SQLite.
- Producción de SQL crudo sin envoltorios, lo que facilita su ejecución directa en pipelines.
- Razonamiento sobre esquemas y consultas complejas, evidenciado por los resultados en el conjunto PrismSQL-Hard (717 consultas complejas).
- Salidas eficientes en tokens (reducción del 30 % frente al modelo base).
- Capacidad conversacional (tag `conversational` en el repositorio).
- Compatibilidad con endpoints (`endpoints_compatible` en los tags).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según la metadata.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Asistentes de analítica de datos: el modelo traduce preguntas de negocio en lenguaje natural a consultas SQL ejecutables sobre bases SQLite, lo que permite a usuarios no técnicos consultar datos sin escribir SQL.
- Integración en herramientas de BI y notebooks: se puede desplegar con `llama-server` y exponer un endpoint HTTP para que una interfaz de explotación de datos genere consultas bajo demanda.
- Generación de consultas en pipelines ETL: dado su enfoque en SQL crudo y su reducción de tokens, encaja en flujos automatizados que necesitan consultas concisas y directamente ejecutables sin post-procesado.
- Migración y refactorización de consultas: el modelo puede reescribir o adaptar consultas existentes a partir de una descripción en lenguaje natural del objetivo, útil en tareas de mantenimiento de esquemas.
- Educación y formación en SQL: sirve como generador de ejemplos de consultas para materiales docentes o para validar el aprendizaje de estudiantes comparando su SQL con el generado.
- Despliegue local en estaciones de trabajo: gracias a la cuantización Q4_K_M (~16 GB), se puede ejecutar en una GPU de 24 GB o en Apple Silicon para prototipos y entornos con requisitos de privacidad que impiden enviar esquemas a la nube.
- Automatización de informes internos: un servicio interno puede recibir preguntas en inglés y devolver resultados de consultas sobre una base SQLite de reporte, con la ventaja de que el modelo produce SQL limpio y verificable.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| PrismSQL (original) | 82,00 % | +2,50 puntos frente al modelo base |
| PrismSQL-Hard (OOD) | 90,38 % | 717 consultas complejas |
| SQL crudo en PrismSQL-Hard | 100,0 % | Salida sin envoltorios |
| Reducción de tokens | -30 % | Frente al modelo base |
| Récord 2-suite | 86,19 % | Primer puesto declarado por el autor |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~16 GB con Q4_K_M, ~19 GB con Q5_K_M y ~21 GB con Q6_K.
- GPU recomendadas: RTX 4090 (24 GB) para Q4_K_M y Q5_K_M; workstations con 32 GB o más (por ejemplo, A100 40 GB, RTX A6000, H100) para Q6_K.
- Cabe en GPU de consumo: sí, la cuantización Q4_K_M cabe en una RTX 4090 y en Apple Silicon con memoria unificada suficiente.
- Opciones de despliegue: llama.cpp (`llama-server`, `llama-cli`), Ollama y cualquier runtime compatible con GGUF.
- Ejemplo de arranque indicado en la model card: `llama-server -hf flintglass/PrismSQL-27B-v2-GGUF:Q4_K_M --port 8080 --ctx-size 16384 --jinja`.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismSQL-27B-v2 (GGUF) | 27,3B | no disponible | Text-to-SQL (SQLite) | Apache 2.0 | GGUF en Hugging Face |
| Modelo base PrismSQL-27B-v2 | 27,3B | no disponible | Text-to-SQL | Apache 2.0 | Safetensors en Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos de la misma categoría (text-to-SQL de tamaño similar) en los datos proporcionados, por lo que no se puede establecer una comparativa con cifras verificables.

## Limitaciones y advertencias

- El modelo declara únicamente inglés como idioma soportado; el rendimiento en otros idiomas no está garantizado.
- Está especializado en text-to-SQL y SQLite; su comportamiento en otros dialectos SQL (PostgreSQL, MySQL, etc.) no está documentado en la información disponible.
- Riesgo de alucinación en la generación de consultas: puede producir SQL sintácticamente válido pero semánticamente incorrecto, por lo que conviene validar las consultas antes de ejecutarlas en producción.
- No se dispone de información sobre sesgos conocidos del modelo base ni sobre evaluaciones de seguridad.
- La longitud de contexto nativa no está documentada; el ejemplo de la model card usa 16 384 tokens, pero no se confirma que sea el máximo.
- Aunque la licencia es Apache 2.0 y permite uso comercial, el modelo base y sus datos de entrenamiento no están detallados, lo que limita la trazabilidad para auditorías.
- Las cifras de benchmarks proceden de la model card del autor y no se han verificado de forma independiente.
- Las cuantizaciones Q5_K_M y Q6_K requieren más VRAM; en GPUs de 24 GB la opción recomendada es Q4_K_M.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismSQL-27B-v2-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismSQL-27B-v2
- llama.cpp: no disponible en la información proporcionada
- Ollama: no disponible en la información proporcionada
- Paper, blog o demo: no disponible en la información proporcionada

# flintglass/PrismJQ-27B-GGUF

## Resumen

PrismJQ-27B es un modelo de lenguaje especializado en la generación de filtros `jq`, el procesador de JSON de linea de comandos, desarrollado por Flintglass Labs. El modelo parte de una base Qwen (la model card cita `Qwen/Qwen3.8-27B` como base sin ajustar) y se afina mediante LoRA sobre un corpus propio denominado `PrismJQ-Hard-Corpus`, orientado a tareas de transformación JSON de dificultad elevada. El repositorio que nos ocupa, `PrismJQ-27B-GGUF`, contiene las cuantizaciones GGUF del modelo original para su ejecución local con `llama.cpp`, Ollama y agentes de terminal.

La propuesta de valor es concreta: en lugar de pedir a un modelo generalista que escriba `jq`, PrismJQ se entrena especificamente para producir filtros válidos y exactos a partir de una descripción en lenguaje natural y un JSON de entrada. Segun la model card, alcanza un 66,40% de Pass@1 en la métrica "All-3 Exec" sobre el benchmark `PrismJQ-Hard` (500 tareas, 1.500 ejecuciones), frente al 60,00% de la base sin ajustar, con una tasa de `jq` válido del 93,60%.

El modelo tiene 27.320.697.856 parámetros, licencia Apache-2.0 y está pensado exclusivamente para inglés. Su relevancia radica en el nicho: automatización de pipelines DevOps, procesamiento de JSON en terminal y agentes CLI que necesitan manipular estructuras de datos sin escribir código ad hoc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen, ajuste LoRA; detalles de capas y atención no disponibles) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q6_K (GGUF) |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repositorio de cuantizaciones); BF16 en el modelo base |
| Tamano del repositorio | 59,1 GB |
| Modelo base | flintglass/PrismJQ-27B (a su vez basado en Qwen/Qwen3.8-27B) |
| Dataset de ajuste | flintglass/PrismJQ-Hard-Corpus |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna más allá de que se trata de un transformer decoder-only heredado de la familia Qwen (la model card referencia `Qwen/Qwen3.8-27B` como base sin ajustar). El ajuste se realizó mediante LoRA sobre el corpus `PrismJQ-Hard-Corpus`, un conjunto de tareas de transformación JSON con descripciones en lenguaje natural y filtros `jq` de referencia. No se especifica el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo fases de RLHF o DPO.

La innovación principal no es arquitectónica sino de especialización: el modelo se evalúa con ejecución real de los filtros generados sobre JSON de prueba (métrica "All-3 Exec"), lo que mide corrección funcional y no solo similitud textual. La model card indica que las métricas se midieron sobre el modelo BF16 fusionado tras el LoRA, y que las cuantizaciones GGUF solo se probaron con `llama-cli` (smoke test), sin evaluación completa.

## Capacidades

- Generación de filtros `jq` a partir de descripciones en lenguaje natural y JSON de entrada.
- Transformación y consulta de estructuras JSON: selección de campos, filtrado, agregación, reestructuración.
- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Integración en flujos de terminal y agentes CLI (tags `cli`, `devops`).
- Compatible con `llama.cpp` y Ollama mediante los ficheros GGUF.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de visión, audio o modo thinking: no disponible.
- Multilingüismo: limitado a inglés.

## Casos de uso

- Automatización de pipelines DevOps: el modelo traduce una instrucción como "extrae los nombres de los servicios con estado unhealthy" a un filtro `jq` ejecutable, que se inserta en scripts de CI/CD o en tareas de orquestación sin escribir la expresión a mano.
- Procesamiento de logs JSON en terminal: dada la salida estructurada de herramientas como `kubectl`, `docker inspect` o APIs REST, el modelo genera el filtro para aplanar, filtrar o agregar campos antes de pasarlos a otra herramienta.
- Agentes CLI interactivos: integrado en un agente de terminal, permite al usuario describir en inglés la transformación deseada sobre un JSON y obtener el comando `jq` listo para ejecutar, reduciendo la curva de aprendizaje de la sintaxis.
- Enriquecimiento de datos en scripts ETL: para transformaciones repetitivas sobre lotes de JSON, el modelo genera filtros reutilizables que se validan y almacenan como plantillas dentro del pipeline.
- Asistencia en documentación técnica: generación de ejemplos de `jq` correctos y ejecutables para guías de API, manuales de operaciones o runbooks, con la ventaja de que el filtro se puede verificar ejecutándolo.
- Formación y soporte interno: responder consultas de ingenieros sobre cómo expresar una transformación JSON concreta, con respuestas en forma de comando ejecutable en lugar de explicaciones abstractas.
- Preprocesamiento en pipelines de datos: normalización de respuestas JSON heterogéneas de múltiples APIs antes de cargarlas en un almacén, generando el filtro adecuado para cada esquema.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre `PrismJQ-Hard` (n = 500 tareas, 1.500 ejecuciones JSON, evaluación en BF16):

| Modelo | All-3 Exec Pass@1 | Sample Exact | Tasa de `jq` válido | Tokens medios |
|---|---:|---:|---:|---:|
| PrismJQ-27B (BF16) | 66,40% (+6,40 pts) | 73,00% | 93,60% | 79,4 (-3,9%) |
| Qwen/Qwen3.8-27B (base sin ajustar) | 60,00% | 66,00% | 87,40% | 82,6 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las cifras corresponden al modelo BF16 fusionado; las cuantizaciones GGUF no se evaluaron con el benchmark completo.

## Requisitos de hardware

- VRAM estimada para inferencia (pesos + overhead de contexto, aproximada):
  - Q4_K_M (15,84 GB): en torno a 18-20 GB de VRAM.
  - Q5_K_M (18,29 GB): en torno a 21-23 GB de VRAM.
  - Q6_K (20,89 GB): en torno a 24-26 GB de VRAM.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para las cuantizaciones mayores con contexto amplio; RTX 4090 (24 GB) puede alojar Q4_K_M y Q5_K_M con contexto moderado.
- GPU de consumo: Q4_K_M es la opción más viable en tarjetas de 24 GB; por debajo de 20 GB habría que recurrir a offloading parcial a CPU o a cuantizaciones más agresivas no publicadas en este repositorio.
- Opciones de despliegue: `llama.cpp` (probado por el autor con `llama-cli`), Ollama, y servidores compatibles con la API de endpoints (tag `endpoints_compatible`). vLLM y TGI no se mencionan para el formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PrismJQ-27B | 27,3 B | no disponible | 66,40% Pass@1 (All-3 Exec) | Apache-2.0 | GGUF en HF |
| Qwen/Qwen3.8-27B (base) | ~27 B | no disponible | 60,00% Pass@1 (All-3 Exec) | según modelo Qwen (no disponible en la información) | pesos originales |
| Modelos generalistas tipo Llama o Mistral de ~27-30 B | ~27-30 B | variable | sin datos específicos de `jq` en la información disponible | variable | amplia |

La comparación directa solo es posible con la base Qwen citada en la model card. No se dispone de datos de otros modelos especializados en `jq` para contrastar.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado a `jq` y JSON; su rendimiento en tareas generales de razonamiento o código puede degradarse respecto a la base Qwen.
- Solo inglés: las descripciones de tareas y la documentación asociada deben formularse en inglés.
- Benchmark propio: las métricas provienen de un corpus del propio autor (`PrismJQ-Hard`), sin validación independiente; el 66,40% de Pass@1 implica que aproximadamente un tercio de las tareas no se resuelven correctamente en las tres ejecuciones.
- Riesgo de alucinación en sintaxis `jq`: aunque la tasa de filtros válidos es del 93,60%, un 6,4% de las salidas no son `jq` ejecutable, por lo que todo filtro generado debe validarse antes de usarse en producción.
- Las cuantizaciones GGUF solo se han sometido a smoke test con `llama-cli`; no hay garantía de que mantengan las métricas del BF16.
- Sin datos sobre sesgos, contexto máximo ni comportamiento en conversaciones largas.
- Licencia Apache-2.0: permite uso comercial y modificación, pero conviene verificar las obligaciones de atribución y las condiciones de la licencia del modelo base Qwen subyacente.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario inexistentes.

## Enlaces

- Repositorio GGUF: https://huggingface.co/flintglass/PrismJQ-27B-GGUF
- Modelo base: https://huggingface.co/flintglass/PrismJQ-27B
- Dataset de ajuste: https://huggingface.co/datasets/flintglass/PrismJQ-Hard-Corpus
- Modelo base de referencia citado: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.

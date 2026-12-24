# ethanblackburn/tangent-qwen36-reap-gguf

## Resumen

Tangent Qwen3.6-35B-A3B REAP-Pruned es una familia de variantes podadas y cuantizadas en GGUF del modelo MoE Qwen/Qwen3.6-35B-A3B, publicada por el desarrollador independiente Ethan Blackburn. El modelo está especializado en triaje de seguridad de punto final en macOS dentro de la aplicación Tangent: un juez JSON de un solo turno y un revisor SQL multi-turno con llamadas a herramientas (`read_file`, `report`).

La construcción parte de un Qwen3.6-35B-A3B multimodal, del que se eliminan la torre de visión y la cabeza MTP, y se podan los expertos enrutados de 256 a 64 o 48 por capa mediante el método REAP, basado en la saliencia de expertos medida sobre resúmenes reales de Endpoint Security de macOS. Los modelos resultantes conservan las 40 capas (30 de atención lineal GatedDeltaNet y 10 de atención completa) y los expertos compartidos, y se "curan" con LoRA multitarea más ajuste de routers antes de su cuantización a 4 y 3 bits.

Su relevancia práctica radica en que consigue un modelo de 8,5-10,5B parámetros totales con 3B activos ejecutable en local (macOS, Magnitude) a ~96-109 tok/s, con buenos resultados declarados en detección de ataques no vistos y baja tasa de falsos positivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido: 30 capas de atención lineal GatedDeltaNet + 10 capas de atención completa, 40 capas en total, con expertos compartidos |
| Parametros totales | 10,5B (variante k64) / 8,5B (variante k48); 8.471.114.368 en los metadatos del repo |
| Parametros activos | 3B |
| Longitud de contexto | 32K (k64 Q4_K_M); 16K recomendado en k48 Q3_K_M |
| Tipos de cuantizacion | Q4_K_M y Q3_K_M (GGUF, vía llama.cpp) |
| Idiomas soportados | No disponible (el modelo base Qwen3.6-35B-A3B es multilingüe, pero no se detalla en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido: 40 capas, de las cuales 30 usan atención lineal GatedDeltaNet y 10 usan atención completa, con 256 expertos enrutados por capa. El proceso de construcción consta de dos fases. Primero se eliminan la torre de visión y la cabeza MTP (text-only) y se perfila la saliencia REAP por capa (`gate_weight * ||expert_output||_2`) sobre resúmenes reales de Tangent macOS Endpoint Security, tras lo cual se podan los expertos enrutados de 256 a 64 (k64, 10,5B totales) o a 48 (k48, 8,5B totales), manteniendo intactos los expertos compartidos y todas las capas.

La segunda fase es de recuperación multitarea: se entrena un LoRA (`r=16, alpha=32`) sobre las proyecciones de atención, GatedDeltaNet y expertos compartidos, y se desbloquean los routers MoE (`mlp.gate`), sobre 466 ejemplos de Judge JSON y 580 turnos multi-turno de SQL/`read_file`/`report` grabados en máquinas virtuales macOS reales, excluyendo de forma estricta familias de ataque retenidas y sus gemelas. El adaptador se fusiona en BF16 y se cuantiza después con `llama.cpp`.

## Capacidades

- Triaje de seguridad de punto final en macOS: clasificación JSON de un solo turno ("Judge").
- Revisión SQL multi-turno con llamadas a herramientas (`read_file`, `report`) como "SQL Reviewer".
- Razonamiento multietapa con uso de herramientas dentro de una conversación.
- Generación de código SQL sobre eventos de seguridad.
- Soporte de endpoints compatibles (`endpoints_compatible`) para despliegue como API.
- Capacidad multilingüe heredada del modelo base: no disponible en detalle en la model card.
- Capacidades de visión eliminadas (torre de visión descartada); tampoco se conserva la cabeza MTP.

## Casos de uso

- Triaje automatizado de alertas de seguridad en macOS: el modelo clasifica cada resumen de Endpoint Security en un JSON estructurado con la decisión del juez, ejecutándose en local con el runtime Magnitude.
- Evaluación de ataques no vistos: validado en 5/5 ataques retenidos extremo a extremo (Judge + SQL Reviewer) con la variante k64 en Magnitude 0.3.50.
- Reducción de falsos positivos en familias concretas: la variante k48 reporta 0/52 falsas alertas sobre `clickfix-twin` y `shai-hulud-twin`.
- Investigación de incidentes guiada por herramientas: el SQL Reviewer encadena consultas SQL y `read_file` sobre los registros antes de emitir `report`, útil para reconstruir cadenas de ejecución sospechosas.
- Despliegue en equipos macOS con recursos limitados: las variantes Q4_K_M (5,3-6,5 GB) y Q3_K_M (4,3 GB) caben en memoria unificada de Apple Silicon y se sirven con llama.cpp.
- Pipelines SOC locales sin salida de datos: el modelo procesa telemetría sensible sin conectarse a la nube, gracias a que la inferencia se hace íntegramente en local.
- Revisión de consultas SQL en informes forenses: el modelo produce consultas y resúmenes legibles que un analista puede auditar, con contexto de 16-32K para sesiones largas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. Los únicos datos de evaluación proporcionados son pruebas específicas de la aplicación: 5/5 ataques no vistos en k64, 0/52 falsas alertas en k48 (twins) y tasas de generación declaradas de ~102 tok/s (k64, Q4_K_M, 32K de contexto), ~96 tok/s (k48, Q4_K_M) y ~109 tok/s (k48, Q3_K_M, ~5,7 GB de memoria en Magnitude a 16K de contexto).

## Requisitos de hardware

- VRAM/memoria estimada: ~6,5 GB para k64 Q4_K_M, ~5,3 GB para k48 Q4_K_M, ~4,3 GB para k48 Q3_K_M (~5,7 GB de memoria del runtime Magnitude con 16K de contexto).
- GPU recomendadas: no se indica ninguna específica; el objetivo declarado es macOS local (Apple Silicon con memoria unificada). Afinidad a GPUs de consumo por tamaño, pero no está validado.
- Opciones de despliegue: `llama.cpp` (formato GGUF) y Magnitude 0.3.50 como runtime de referencia.
- Rendimiento: ~96-109 tok/s en las condiciones descritas; no proporcionan datos de latencia por token ni de throughput en lotes.

## Comparativa con modelos similares

| Modelo | Parametros (activos) | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tangent Qwen3.6-35B-A3B k64 | 10,5B (3B) | 32K | 5/5 ataques no vistos end-to-end (~102 tok/s) | Apache 2.0 | GGUF en HF |
| Tangent Qwen3.6-35B-A3B k48 | 8,5B (3B) | 16K recomendado | 0/52 falsas alertas en twins (~96-109 tok/s) | Apache 2.0 | GGUF en HF |
| Qwen/Qwen3.6-35B-A3B (base) | 35B totales (3B activos) | No disponible en esta fuente | No disponible | Apache 2.0 | HF, safetensors |

No se han encontrado otros modelos comparables especializados en triaje de seguridad macOS o podados con REAP en la información disponible.

## Limitaciones y advertencias

- El modelo está especializado en dos tareas concretas (Judge JSON y SQL Reviewer) sobre datos de Tangent/Magnitude; no se conservan la torre de visión ni la cabeza MTP, por lo que no sirve para tareas multimodales.
- El ajuste se hizo sobre datos de seguridad de macOS; el rendimiento fuera de ese dominio no está evaluado y el riesgo de alucinación en tareas generales no está caracterizado.
- Las familias de ataque retenidas y sus gemelas se excluyeron del entrenamiento deliberadamente; los resultados declarados de 5/5 y 0/52 se refieren a ese conjunto reducido y no a un benchmark público reproducible.
- Licencia Apache 2.0, sin restricciones adicionales declaradas para uso comercial, pero se recomienda revisar también la licencia del modelo base y de los datos de entrenamiento no publicados.
- La cuantización a 3 y 4 bits degrada la precisión frente a BF16; no se reportan comparativas con la versión sin cuantizar.
- El repositorio tiene 16,1 GB y 0 descargas en el momento de la ficha; el modelo no está ampliamente validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ethanblackburn/tangent-qwen36-reap-gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Proyecto Tangent: https://github.com/EthanBlackburn/tangent
- Runtime Magnitude: https://magnitude.dev
